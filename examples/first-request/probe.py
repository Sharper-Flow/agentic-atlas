#!/usr/bin/env python3
"""Capture synthetic first-turn requests. See README.md before running."""

import argparse
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import sys
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PROMPT = "In one short sentence, say hello to the synthetic test."
MODEL = "mock-model"


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def require_isolation():
    cwd = Path.cwd().resolve()
    for parent in (cwd, *cwd.parents):
        if any((parent / x).exists() for x in (
            ".git", "AGENTS.md", "CLAUDE.md", ".opencode", "opencode.json",
            "opencode.jsonc", ".omp", ".claude",
        )):
            raise SystemExit("Run from a blank directory outside checkout, instruction and config ancestry.")
    if {name for _, name in socket.if_nameindex()} != {"lo"}:
        raise SystemExit("Network namespace must contain exactly one interface, lo.")
    with open("/proc/net/route", encoding="ascii") as f:
        if any(line.split()[0] != "lo" for line in list(f)[1:] if line.split()):
            raise SystemExit("Network namespace has a non-loopback IPv4 route.")
    try:
        with open("/proc/net/ipv6_route", encoding="ascii") as f:
            if any(line.split()[-1] != "lo" for line in f if line.split()):
                raise SystemExit("Network namespace has a non-loopback IPv6 route.")
    except FileNotFoundError:
        raise SystemExit("Cannot verify network isolation: IPv6 route table is unavailable.")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))


@contextmanager
def fresh_session():
    root = Path.cwd() / "session"
    root.mkdir(mode=0o700)
    try:
        yield root
    finally:
        shutil.rmtree(root)


def tokenizer():
    if importlib.metadata.version("tiktoken") != "0.14.0":
        raise SystemExit("Requires tiktoken 0.14.0 and an already cached o200k_base.")
    import tiktoken
    import tiktoken.load

    original = tiktoken.load.read_file

    def offline_read(path):
        if str(path).startswith(("https://", "http://")):
            raise RuntimeError("o200k_base cache is missing; no network fetch permitted")
        return original(path)

    tiktoken.load.read_file = offline_read
    return tiktoken.get_encoding("o200k_base")


def measure(text, encoder):
    return {"characters": len(text), "o200k_base_tokens": len(encoder.encode(text, disallowed_special=()))}


def run_one(binary, kind, encoder, inspect):
    bodies = []

    class Stub(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_error(404)

        def do_POST(self):
            length = int(self.headers.get("Content-Length", "0"))
            if self.path != "/v1/chat/completions" or length > 10_000_000:
                self.send_error(404)
                return
            try:
                raw = self.rfile.read(length).decode("utf-8")
                body = json.loads(raw)
            except ValueError:
                self.send_error(400)
                return
            bodies.append((body, raw))
            chunk = {"id": "mock", "object": "chat.completion.chunk", "created": 0,
                     "model": MODEL, "choices": [{"index": 0, "delta": {"content": "Hello."},
                                                   "finish_reason": None}]}
            end = {"id": "mock", "object": "chat.completion.chunk", "created": 0,
                   "model": MODEL, "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}]}
            if body.get("stream"):
                payload = ("data: " + compact(chunk) + "\n\ndata: " + compact(end)
                           + "\n\ndata: [DONE]\n\n").encode()
                content_type = "text/event-stream"
            else:
                payload = compact({"id": "mock", "object": "chat.completion", "created": 0,
                                   "model": MODEL, "choices": [{"index": 0,
                                   "message": {"role": "assistant", "content": "Hello."},
                                   "finish_reason": "stop"}]}).encode()
                content_type = "application/json"
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Stub)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with fresh_session() as root:
            home, project = root / "home", root / "project"
            home.mkdir()
            project.mkdir()
            config, data, cache, temp = (home / x for x in ("config", "data", "cache", "tmp"))
            for path in (config, data, cache, temp):
                path.mkdir()
            env = {"PATH": "/usr/bin:/bin", "HOME": str(home), "XDG_CONFIG_HOME": str(config),
                   "XDG_DATA_HOME": str(data), "XDG_CACHE_HOME": str(cache), "TMPDIR": str(temp),
                   "MOCK_API_KEY": "synthetic-not-a-secret", "LANG": "C.UTF-8"}
            url = f"http://127.0.0.1:{server.server_port}/v1"
            if kind == "omp":
                agent = home / ".omp" / "agent"
                agent.mkdir(parents=True)
                (agent / "models.yml").write_text(
                    f"providers:\n  mock:\n    baseUrl: {url}\n    apiKey: MOCK_API_KEY\n"
                    "    api: openai-completions\n    models:\n      - id: mock-model\n"
                    "        name: mock-model\n        reasoning: false\n        input: [text]\n"
                    "        contextWindow: 128000\n        maxTokens: 1024\n", encoding="utf-8")
                cmd = [binary, "-p", "--offline", "--no-session", "--model=mock/mock-model", PROMPT]
            else:
                opendir = config / "opencode"
                opendir.mkdir()
                cfg = {"update": "disable", "providers": {"mock": {"name": "mock",
                       "env": ["MOCK_API_KEY"], "package": "@opencode/ai/providers/openai-compatible",
                       "settings": {"baseURL": url}, "models": {MODEL: {"name": MODEL,
                       "capabilities": {"tools": True},
                       "limit": {"context": 128000, "input": 128000, "output": 1024}}}}}}
                (opendir / "opencode.json").write_text(json.dumps(cfg), encoding="utf-8")
                cmd = [binary, "run", "--standalone", "--model", "mock/mock-model", PROMPT]
            process = subprocess.Popen(cmd, cwd=project, env=env, stdout=subprocess.PIPE,
                                       stderr=subprocess.PIPE, start_new_session=True)
            try:
                stdout, stderr = process.communicate(timeout=90)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                stdout, stderr = process.communicate()
                print_diagnostics(kind, stdout, stderr)
                raise RuntimeError(f"{kind} timed out; no result accepted")

            def fail(reason):
                print_diagnostics(kind, stdout, stderr)
                raise RuntimeError(f"{kind}: {reason}; exit={process.returncode}; "
                                   f"request_count={len(bodies)}; capture rejected")

            if process.returncode != 0:
                fail("CLI failed")
            matches = [(b, raw) for b, raw in bodies
                       if isinstance(b, dict) and b.get("model") == MODEL
                       and isinstance(b.get("messages"), list)
                       and any(is_prompt(m) for m in b["messages"])]
            tool_matches = [item for item in matches
                            if isinstance(item[0].get("tools"), list) and item[0]["tools"]]
            if len(tool_matches) != 1 or not matches or matches[0] != tool_matches[0]:
                fail(f"expected a unique tool-bearing first main request; "
                     f"main={len(matches)}, tool-bearing={len(tool_matches)}")
            body, raw_body = tool_matches[0]
            messages = body.get("messages", [])
            if not all(isinstance(m, dict) for m in messages):
                fail("invalid message structure")
            user_messages = [m for m in messages if m.get("role") == "user"]
            if len(user_messages) != 1 or not is_prompt(user_messages[0]):
                fail("unexpected user messages")
            tools = body["tools"]
            if not all(isinstance(t, dict) and isinstance(t.get("function"), dict)
                       and isinstance(t["function"].get("name"), str)
                       and t["function"]["name"] for t in tools):
                fail("invalid tool definitions")
            system_messages = [m for m in messages if m.get("role") in ("system", "developer")]
            if not system_messages or any(not isinstance(m.get("content"), str) for m in system_messages):
                fail("missing or non-string system/developer content")
            system = "\n".join(m["content"] for m in system_messages)
            if inspect:
                print(f"\n--- {kind} messages and tools; inspect privately ---\n"
                      f"{json.dumps({'messages': messages, 'tools': tools}, ensure_ascii=False, indent=2)}"
                      "\n--- end ---", file=sys.stderr)
            names = [t["function"]["name"] for t in tools]
            return {"harness": kind, "exit": process.returncode, "requests_seen": len(bodies),
                    "matching_requests": len(matches), "first_match_index": bodies.index(tool_matches[0]),
                    "model": body.get("model"), "message_count": len(messages),
                    "message_roles": [m.get("role") for m in messages],
                    "unexpected_user_messages": 0, "tool_count": len(names),
                    "tool_names": names, "system_developer_text": measure(system, encoder),
                    "tool_definitions_compact_json": measure(compact(tools), encoder),
                    "messages_compact_json": measure(compact(messages), encoder),
                    "body_wire_text": measure(raw_body, encoder),
                    "context_inspection": "Manual inspection of messages and tools is still required."}
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def is_prompt(message):
    if not isinstance(message, dict) or message.get("role") != "user":
        return False
    content = message.get("content")
    return content == PROMPT or (isinstance(content, list) and any(
        isinstance(part, dict) and part.get("type") == "text" and part.get("text") == PROMPT
        for part in content))


def print_diagnostics(kind, stdout, stderr):
    for label, output in (("stdout", stdout), ("stderr", stderr)):
        text = output.decode("utf-8", errors="replace")
        print(f"--- {kind} {label}, first 4000 characters; private ---\n{text[:4000]}\n--- end ---",
              file=sys.stderr)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--omp", required=True, type=lambda x: str(Path(x).resolve()))
    parser.add_argument("--opencode", required=True, type=lambda x: str(Path(x).resolve()))
    parser.add_argument("--runs", type=int, default=2, choices=(1, 2))
    parser.add_argument("--inspect", action="store_true", help="print messages and tools to stderr for private review")
    args = parser.parse_args()
    require_isolation()
    encoder = tokenizer()
    for kind, binary in (("omp", args.omp), ("opencode", args.opencode)):
        for run in range(args.runs):
            report = run_one(binary, kind, encoder, args.inspect)
            report["run"] = run + 1
            print(json.dumps(report, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
