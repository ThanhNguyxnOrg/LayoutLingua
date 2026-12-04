from http.client import HTTPConnection
from unittest.mock import Mock

import pytest

from layoutlingua.server import LayoutLinguaHandler, start_server


@pytest.fixture(scope="module")
def server_address():
    with start_server(port=0) as server:
        try:
            yield server.server_address
        finally:
            server.shutdown()


def request(server_address, method, headers):
    conn = HTTPConnection(*server_address, timeout=2)
    try:
        conn.putrequest(method, "/api/health", skip_host=True)
        for name, value in headers:
            conn.putheader(name, value)
        conn.endheaders()
        response = conn.getresponse()
        response.read()
        return response.status, response.getheader("Access-Control-Allow-Origin")
    finally:
        conn.close()


@pytest.mark.parametrize(
    ("host", "origin"),
    [
        ("localhost", None),
        ("LOCALHOST:3000", "http://localhost"),
        ("127.0.0.1", "https://127.0.0.1:3000"),
        ("127.0.0.1:8765", None),
        ("[::1]", None),
        ("[::1]:8765", "http://[::1]:3000"),
    ],
)
def test_allows_loopback_requests(server_address, host, origin):
    headers = [("Host", host)]
    if origin is not None:
        headers.append(("Origin", origin))

    assert request(server_address, "GET", headers) == (200, origin or "*")


@pytest.mark.parametrize(
    "headers",
    [
        [],
        [("Host", "example.test")],
        [("Host", "192.0.2.1:8765")],
        [("Host", "localhost.example.test")],
        [("Host", "localhost:port")],
        [("Host", "localhost"), ("Host", "localhost")],
        [("Host", "localhost"), ("Origin", "http://example.test")],
        [("Host", "localhost"), ("Origin", "https://tauri.localhost.example.test")],
        [("Host", "localhost"), ("Origin", "http://localhost/path")],
        [("Host", "localhost"), ("Origin", "null")],
        [("Host", "localhost"), ("Origin", "")],
        [("Host", "localhost"), ("Origin", "http://localhost"), ("Origin", "http://localhost")],
    ],
)
def test_rejects_invalid_host_or_origin(server_address, headers):
    assert request(server_address, "GET", headers) == (403, None)


@pytest.mark.parametrize("method", ["POST", "OPTIONS"])
def test_rejects_untrusted_origin_before_method_dispatch(server_address, method):
    headers = [("Host", "localhost"), ("Origin", "http://example.test")]
    assert request(server_address, method, headers) == (403, None)


def test_cors_header_strips_line_breaks():
    handler = Mock(headers={"Origin": "http://localhost\r\n"})

    LayoutLinguaHandler._send_cors_headers(handler)

    handler.send_header.assert_any_call("Access-Control-Allow-Origin", "http://localhost")
