"""Optional Codex CLI check. A local stub sees the request and returns no work."""

import json
import os
import shutil
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1] / "shared/unscripted"
BODY = (PACKAGE / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()


class Stub(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        # Compare JSON-escaped strings so nesting and line breaks don't matter.
        self.server.loaded.append(json.dumps(BODY)[1:-1] in json.dumps(data["input"]))
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        self.wfile.write(
            b'data: {"type":"response.created","response":{"id":"test"}}\n\n'
            b'data: {"type":"response.completed","response":{"id":"test",'
            b'"status":"completed","output":[]}}\n\n'
        )


def check(root, server):
    home, config, work = root / "home", root / "codex", root / "workspace"
    shutil.copytree(PACKAGE, home / ".agents/skills/unscripted")
    config.mkdir()
    work.mkdir()
    env = {"PATH": os.environ["PATH"], "HOME": str(home), "CODEX_HOME": str(config)}
    provider = (
        'model_providers.fixture={name="Fixture",wire_api="responses",'
        f'base_url="http://127.0.0.1:{server.server_port}/v1",'
        'requires_openai_auth=false,request_max_retries=0,stream_max_retries=0}'
    )
    command = [
        "codex", "exec", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
        "--model", "fixture", "-c", 'model_provider="fixture"', "-c", provider,
        "-c", "project_doc_max_bytes=0",
    ]
    for prompt, expected in [
        ("$unscripted", True),
        ("Can you brainstorm a useful project?", False),
        ("What is two plus two?", False),
        ("Explain $unscripted without running it.", None),
    ]:
        server.loaded = []
        result = subprocess.run(
            command + [prompt], env=env, cwd=work, timeout=45,
            stdin=subprocess.DEVNULL, capture_output=True, text=True,
        )
        if result.returncode:
            raise RuntimeError(f"Codex CLI failed for {prompt!r}\n{result.stderr[-800:]}")
        print(f"{prompt!r}  body present in request: {server.loaded}")
        if not server.loaded or (expected is not None and server.loaded != [expected]):
            raise RuntimeError(f"Unexpected skill loading for {prompt!r}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory, HTTPServer(("127.0.0.1", 0), Stub) as stub:
        threading.Thread(target=stub.serve_forever, daemon=True).start()
        try:
            check(Path(directory), stub)
        finally:
            stub.shutdown()
