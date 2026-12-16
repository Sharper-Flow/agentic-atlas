import io
import json
import unittest
from contextlib import nullcontext
from pathlib import Path
from unittest.mock import Mock, patch

import probe


class IsolationTests(unittest.TestCase):
    def test_rejects_inherited_configuration(self):
        for name in (".opencode", "opencode.json", "opencode.jsonc", ".omp", ".claude"):
            with self.subTest(name=name):
                with patch.object(Path, "cwd", return_value=Path("/synthetic/work")), \
                     patch.object(Path, "resolve", lambda path: path), \
                     patch.object(Path, "exists", lambda path: path == Path("/synthetic") / name), \
                     patch.object(probe.socket, "if_nameindex", return_value=[]):
                    with self.assertRaisesRegex(SystemExit, "checkout|instruction|config"):
                        probe.require_isolation()

    def test_missing_ipv6_routes_fails_with_isolation_diagnostic(self):
        def open_routes(path, *args, **kwargs):
            if path == "/proc/net/ipv6_route":
                raise FileNotFoundError(path)
            return io.StringIO("Iface Destination Gateway Flags\n")

        with patch.object(Path, "cwd", return_value=Path("/synthetic/work")), \
             patch.object(Path, "resolve", lambda path: path), \
             patch.object(Path, "exists", return_value=False), \
             patch.object(probe.socket, "if_nameindex", return_value=[(1, "lo")]), \
             patch("builtins.open", side_effect=open_routes):
            with self.assertRaisesRegex(SystemExit, "IPv6|ipv6"):
                probe.require_isolation()


class CaptureTests(unittest.TestCase):
    def capture(self, system_messages):
        body = {
            "model": "mock-model",
            "messages": system_messages + [{"role": "user", "content": probe.PROMPT}],
            "tools": [{"type": "function", "function": {"name": "read"}}],
        }
        data = json.dumps(body).encode()

        class Server:
            server_port = 12345

            def __init__(self, address, handler):
                self.handler = handler

            def serve_forever(self):
                pass

            def shutdown(self):
                pass

            def server_close(self):
                pass

        server = None

        def make_server(address, handler):
            nonlocal server
            server = Server(address, handler)
            return server

        def post():
            handler = server.handler.__new__(server.handler)
            handler.path = "/v1/chat/completions"
            handler.headers = {"Content-Length": str(len(data))}
            handler.rfile, handler.wfile = io.BytesIO(data), io.BytesIO()
            handler.send_response = Mock()
            handler.send_header = Mock()
            handler.end_headers = Mock()
            handler.do_POST()
            return b"", b""

        process = Mock(returncode=0)
        process.communicate.side_effect = lambda timeout: post()
        encoder = Mock()
        encoder.encode.return_value = []
        with patch.object(probe, "ThreadingHTTPServer", side_effect=make_server), \
             patch.object(probe.threading, "Thread"), \
             patch.object(probe, "fresh_session", return_value=nullcontext(Path("/synthetic/session"))), \
             patch.object(Path, "mkdir"), \
             patch.object(Path, "write_text"), \
             patch.object(probe.subprocess, "Popen", return_value=process):
            return probe.run_one("/synthetic/omp", "omp", encoder, False)

    def test_rejects_missing_system_or_developer_message(self):
        with self.assertRaisesRegex(RuntimeError, "system|developer"):
            self.capture([])

    def test_rejects_missing_or_non_string_system_content(self):
        for role in ("system", "developer"):
            for value in (None, ["not text"], {"text": "not text"}, 42):
                with self.subTest(role=role, value=value):
                    with self.assertRaisesRegex(RuntimeError, "system|developer"):
                        self.capture([{"role": role, "content": value}])
            with self.subTest(role=role, value="absent"):
                with self.assertRaisesRegex(RuntimeError, "system|developer"):
                    self.capture([{"role": role}])

    def test_measures_valid_system_and_developer_text(self):
        report = self.capture([{"role": "system", "content": "abc"},
                               {"role": "developer", "content": "de"}])
        self.assertEqual(report["system_developer_text"]["characters"], 6)


if __name__ == "__main__":
    unittest.main()
