"""Record a verified timeline export under the publisher lock, even on a quiet run."""

import json
from pathlib import Path
import re
import subprocess
import sys
import time

if __package__:
    from .reply_context import save_index
else:
    from reply_context import save_index


def record(path, sha, exported, pushed):
    verified = int(time.time())
    if not re.fullmatch("[0-9a-f]{40}", sha) or not 0 < exported <= verified:
        raise ValueError("invalid publication")
    if pushed and not exported <= pushed <= verified:
        raise ValueError("invalid push time")

    try:
        previous = json.loads(path.read_bytes())
    except FileNotFoundError:
        previous = {}
    except ValueError:
        print("Ignoring invalid previous publication receipt.")
        previous = {}
    if not isinstance(previous, dict) or previous.get("sha") != sha:
        previous = {}
    push = pushed or previous.get("push")
    reported = previous.get("reported")
    if type(push) is not int or not 0 < push <= verified:
        push = "unknown"
    if type(reported) is not int or not 0 < reported <= verified:
        reported = None
    receipt = dict(sha=sha, export=exported, push=push, remote_verified=verified, reported=reported)
    save_index(path, receipt)
    if reported and verified - reported < 900:
        return

    status = dict(state="success", context="radar/publication",
                  description=f"export={exported} push={push} verified={verified}")
    command = ["gh", "api", "--hostname", "github.com", "--method", "POST",
               f"repos/RyderFreeman4Logos/epistemic-radar/statuses/{sha}"]
    for key, value in status.items():
        command.extend(["-f", f"{key}={value}"])
    response = subprocess.run(command, capture_output=True, check=True, timeout=30)
    result = json.loads(response.stdout)
    if not isinstance(result, dict) or any(result.get(k) != v for k, v in status.items()):
        raise ValueError("unconfirmed publication status")
    receipt["reported"] = int(time.time())
    save_index(path, receipt)


if __name__ == "__main__":
    try:
        path, sha, exported, pushed = sys.argv[1:]
        record(Path(path), sha, int(exported), int(pushed))
    except subprocess.CalledProcessError as error:
        code = re.search(rb"HTTP ([45][0-9]{2})\b", error.stderr or b"")
        detail = "HTTP " + code[1].decode() if code else f"exit {error.returncode}"
        sys.exit(f"GitHub timeline status write failed ({detail}).")
    except subprocess.TimeoutExpired:
        sys.exit("GitHub timeline status write timed out.")
    except (OSError, ValueError, subprocess.SubprocessError):
        sys.exit("Could not record or confirm the timeline publication status.")
