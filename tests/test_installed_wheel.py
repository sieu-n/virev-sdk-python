from __future__ import annotations

import json
import os
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from generate import ANSWERS

from virev import __version__

PKG = Path(__file__).resolve().parents[1]
SUBJECT = "/v2/instagram/creator"
ANSWER = json.loads(ANSWERS.read_text())[SUBJECT]["answer"]

# What a customer's own script does with the package.
CUSTOMER = """
import json, sys
import virev
api = virev.Virev(api_key="kb_live_test", base_url=sys.argv[1], max_retries=0)
answer = api.instagram.creator("example", include="account,posts")
print(json.dumps({
    "file": virev.__file__,
    "version": virev.__version__,
    "username": answer.account.username,
    "captions": [post.caption for post in answer.posts],
    "cost": answer.cost,
}))
"""


def run(*command: str, cwd: Path = PKG, **env: str) -> str:
    done = subprocess.run(command, cwd=cwd, env={**os.environ, **env}, capture_output=True, text=True)
    assert done.returncode == 0, f"{' '.join(command)}\n{done.stdout}{done.stderr}"
    return done.stdout


def test_the_built_wheel_reads_an_answer_in_a_venv_of_its_own(tmp_path: Path):
    # The release builds the sdist, then the wheel from it, so a file either one leaves out is missing here too.
    run("uv", "build", "--out-dir", str(tmp_path / "dist"))
    (wheel,) = (tmp_path / "dist").glob("*.whl")
    # The venv gets the locked runtime dependencies alone, so importing a dev package fails as it would for a customer.
    venv = tmp_path / "venv"
    run("uv", "sync", "--frozen", "--no-dev", "--no-install-project", UV_PROJECT_ENVIRONMENT=str(venv))
    python = venv / "bin" / "python"
    run("uv", "pip", "install", "--no-deps", "--python", str(python), str(wheel))
    run("uv", "pip", "check", "--python", str(python))

    asked = []

    class Api(BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append((self.path, self.headers["Authorization"], self.headers["User-Agent"]))
            body = json.dumps(ANSWER).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Api)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{server.server_port}"
        # -I leaves PYTHONPATH and the working folder out, so only the installed wheel can answer the import.
        read = json.loads(run(str(python), "-I", "-c", CUSTOMER, base, cwd=tmp_path))
    finally:
        server.shutdown()
        server.server_close()
    assert Path(read.pop("file")).is_relative_to(venv)
    assert read == {
        "version": __version__,
        "username": ANSWER["data"]["account"]["username"],
        "captions": [post["caption"] for post in ANSWER["data"]["posts"]["items"]],
        "cost": ANSWER["meta"]["cost"],
    }
    assert asked == [
        (f"{SUBJECT}?handle=example&include=account%2Cposts", "Bearer kb_live_test", f"virev-python/{__version__}")
    ]
