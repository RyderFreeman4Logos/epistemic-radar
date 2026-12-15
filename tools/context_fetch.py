"""One anonymous Fx status lookup. Scheduling and public-post policy live upstream."""

import json
import math
import re
import time
from datetime import UTC
from email.utils import parsedate_to_datetime
from http.client import HTTPException, HTTPSConnection

_MAX_BYTES = 4 * 1024 * 1024


def _retry_after(header: str | None) -> int:
    if not header:
        return 0
    value = header.strip()
    if re.fullmatch(r"[0-9]{1,18}", value):
        return int(value)
    try:
        when = parsedate_to_datetime(value)
        if when.tzinfo is None:
            when = when.replace(tzinfo=UTC)
        return max(0, math.ceil(when.timestamp() - time.time()))
    except (OSError, TypeError, ValueError, OverflowError):
        return 0


def _remaining(deadline: float) -> float:
    seconds = deadline - time.monotonic()
    if seconds <= 0:
        raise TimeoutError
    return seconds


def fetch_status(
    identity: str, *, timeout: float = 12.0
) -> tuple[int, bytes | None, int]:
    """Return the HTTP/Fx status, successful raw envelope and retry delay in seconds."""
    if not isinstance(identity, str) or not re.fullmatch(r"[0-9]{1,30}", identity):
        return 0, None, 0
    delay = 0
    try:
        if not math.isfinite(timeout) or timeout <= 0:
            return 0, None, 0
        deadline = time.monotonic() + timeout
        # A direct HTTPSConnection never follows redirects or reads proxy credentials.
        connection = HTTPSConnection("api.fxtwitter.com", timeout=timeout)
        try:
            connection.request(
                "GET",
                f"/2/status/{identity}",
                headers={
                    "Accept": "application/json",
                    "Accept-Encoding": "identity",
                    "User-Agent": "EpistemicRadar/1.0 (public status context)",
                },
            )
            # getresponse() can detach the socket for a connection-close response.
            sock = connection.sock
            if sock is None:
                return 0, None, 0
            sock.settimeout(_remaining(deadline))
            with connection.getresponse() as response:
                delay = _retry_after(response.getheader("Retry-After"))
                _remaining(deadline)
                if not 100 <= response.status <= 599:
                    return 0, None, delay
                if response.status != 200:
                    return response.status, None, delay
                if (
                    response.getheader("Content-Encoding", "identity").lower()
                    != "identity"
                ):
                    return 0, None, delay
                length = response.getheader("Content-Length")
                if length is not None and (
                    not length.isascii()
                    or not length.isdecimal()
                    or int(length) > _MAX_BYTES
                ):
                    return 0, None, delay
                data = bytearray()
                while len(data) <= _MAX_BYTES:
                    sock.settimeout(_remaining(deadline))
                    chunk = response.read1(min(65536, _MAX_BYTES + 1 - len(data)))
                    if not chunk:
                        break
                    data.extend(chunk)
                    if response.isclosed():
                        break
                _remaining(deadline)
                if (
                    len(data) > _MAX_BYTES
                    or length is not None
                    and len(data) != int(length)
                ):
                    return 0, None, delay
        finally:
            connection.close()
        envelope = json.loads(data)
        code = envelope.get("code") if isinstance(envelope, dict) else None
        if type(code) is not int or not 100 <= code <= 599:
            return 0, None, delay
        if code != 200:
            return code, None, delay
        post = envelope.get("status") or envelope.get("tweet")
        if not isinstance(post, dict) or not post:
            return 0, None, delay
        return 200, bytes(data), delay
    except (
        OSError,
        HTTPException,
        ValueError,
        TypeError,
        OverflowError,
        RecursionError,
    ):
        return 0, None, delay
