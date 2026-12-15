"""Offline wire fixtures. No test opens a connection or reads real post data."""

import io
import unittest
from http.client import HTTPResponse, IncompleteRead
from unittest.mock import Mock, patch

from tools import context_fetch as fx

GOOD = b'{"code":200,"status":{"id":"12"}}'


class ContextFetchTest(unittest.TestCase):
    def setUp(self):
        self.factory = self.enterContext(patch.object(fx, "HTTPSConnection"))
        self.conn = self.factory.return_value

    def response(self, body=GOOD, *, status=200, headers=None):
        fields = "".join(f"{k}: {v}\r\n" for k, v in (headers or {}).items())
        data = f"HTTP/1.1 {status} Test\r\n{fields}\r\n".encode() + body
        fake = Mock()
        fake.makefile.return_value = io.BytesIO(data)
        response = HTTPResponse(fake)
        response.begin()
        self.conn.getresponse.return_value = response
        return response

    def test_anonymous_fixed_endpoint_and_exact_bytes(self):
        self.response(headers={"Content-Length": len(GOOD)})
        self.assertEqual(fx.fetch_status("12"), (200, GOOD, 0))
        self.factory.assert_called_once_with("api.fxtwitter.com", timeout=12.0)
        self.conn.request.assert_called_once_with(
            "GET",
            "/2/status/12",
            headers={
                "Accept": "application/json",
                "Accept-Encoding": "identity",
                "User-Agent": "EpistemicRadar/1.0 (public status context)",
            },
        )
        self.conn.close.assert_called_once()
        other = GOOD.replace(b"status", b"tweet")
        self.response(other)
        self.assertEqual(fx.fetch_status("12"), (200, other, 0))

    def test_reject_invalid_input_before_connecting(self):
        for value in ("", "１", "12\n", "-1", "1/2", "1?x", "1" * 31, 1, None):
            with self.subTest(value=value):
                self.assertEqual(fx.fetch_status(value), (0, None, 0))
        for value in (0, -1, float("nan"), float("inf")):
            self.assertEqual(fx.fetch_status("12", timeout=value), (0, None, 0))
        self.factory.assert_not_called()

    def test_redirect_not_followed(self):
        self.response(status=302, headers={"Location": "https://invalid.example/path"})
        self.assertEqual(fx.fetch_status("12"), (302, None, 0))
        self.conn.request.assert_called_once()

    def test_http_errors_win_over_body(self):
        for code in (401, 403, 404, 429, 500, 503):
            self.response(status=code, headers={"Retry-After": "203"})
            self.assertEqual(fx.fetch_status("12"), (code, None, 203))

    def test_application_error_and_date(self):
        with patch.object(fx.time, "time", return_value=1.75):
            self.response(
                b'{"code":429}',
                headers={"Retry-After": "Thu, 01 Jan 1970 00:00:09 GMT"},
            )
            self.assertEqual(fx.fetch_status("12"), (429, None, 8))
            for value in ("Thu, 01 Jan 1970 00:00:00 GMT", "-1", "oops"):
                self.response(b'{"code":404}', headers={"Retry-After": value})
                self.assertEqual(fx.fetch_status("12"), (404, None, 0))

    def test_invalid_envelopes(self):
        for body in (
            b"",
            b"html",
            b"[]",
            b"{}",
            b'{"code":"200"}',
            b'{"code":200}',
            b'{"code":200,"status":[]}',
            b'{"code":-1}',
        ):
            self.response(body)
            self.assertEqual(fx.fetch_status("12"), (0, None, 0))

    def test_response_limits_and_truncation(self):
        limit = 4 * 1024 * 1024
        body = GOOD.ljust(limit)
        self.response(body)
        self.assertEqual(fx.fetch_status("12"), (200, body, 0))
        self.response(body + b" ")
        self.assertEqual(fx.fetch_status("12"), (0, None, 0))
        for headers in (
            {"Content-Length": limit + 1},
            {"Content-Length": len(GOOD) + 1},
            {"Content-Encoding": "gzip"},
            {"Content-Length": "broken"},
        ):
            self.response(headers=headers)
            self.assertEqual(fx.fetch_status("12"), (0, None, 0))

    def test_chunked_limit_and_incomplete_stream(self):
        headers = {"Transfer-Encoding": "chunked"}
        chunk = f"{len(GOOD):x}\r\n".encode() + GOOD + b"\r\n"
        self.response(chunk + b"0\r\n\r\n", headers=headers)
        self.assertEqual(fx.fetch_status("12"), (200, GOOD, 0))
        self.response(chunk, headers=headers)
        self.assertEqual(fx.fetch_status("12"), (0, None, 0))
        with patch.object(fx, "_MAX_BYTES", len(GOOD)):
            self.response(chunk + b"1\r\n \r\n0\r\n\r\n", headers=headers)
            self.assertEqual(fx.fetch_status("12"), (0, None, 0))

    def test_timeout_and_transport_error(self):
        self.response()
        with patch.object(fx.time, "monotonic", side_effect=[0, 0.2, 0.3, 3.0]):
            self.assertEqual(fx.fetch_status("12", timeout=2), (0, None, 0))
        for error in (TimeoutError(), OSError(), IncompleteRead(b"")):
            self.conn.getresponse.side_effect = error
            self.assertEqual(fx.fetch_status("12"), (0, None, 0))


if __name__ == "__main__":
    unittest.main()
