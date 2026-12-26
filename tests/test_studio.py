"""Run from the repository root with python -B -m unittest discover -s tests."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "skills/empty-space-logo-design/scripts/logo.py"
EX = ROOT / "examples/ferry"
DATA = EX / "drafts.json"
BRIEF = EX / "brief.json"


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def cli(self, *args, ok=True):
        r = subprocess.run([sys.executable, "-B", CLI, *args], cwd=self.dir, capture_output=True,
                           env=dict(os.environ, LOGO_API_KEY="test-only", PYTHONUTF8="1"), timeout=20)
        self.assertNotIn(b"test-only", r.stdout + r.stderr)
        self.assertNotIn(b"Traceback", r.stderr)
        self.assertEqual(r.returncode == 0, ok, r.stderr)
        return r.stdout.decode().strip().split()[-1] if ok else None

    def test_counts(self):
        self.cli("inspect", DATA, "B", "--parts", "2", "--holes", "0")
        self.cli("inspect", EX/"bend.json", "B", "--parts", "2", "--holes", "0")
        self.cli("inspect", EX/"bend.json", "C", "--parts", "2", "--holes", "0", ok=False)
        self.cli("inspect", DATA, "D", ok=False)
        self.cli("inspect", DATA, "C", "--parts", "2", ok=False)
        base = json.loads(DATA.read_text(encoding="utf8"))
        base[0]["path"] = "M10 10 H90 V90 H10 Z M25 25 H75 V75 H25 Z"
        f = self.dir/"variants.json"
        f.write_text(json.dumps(base))
        self.cli("inspect", f, "A", "--parts", "1", "--holes", "1")
        self.cli("inspect", f, "A", "--holes", "0", ok=False)
        base[0]["path"] = "M10 10 H90 V90 H10 Z M49 25 H51 V75 H49 Z"
        f.write_text(json.dumps(base))
        self.cli("inspect", f, "A", "--holes", "1", ok=False)


    def test_lock_and_export(self):
        h = self.cli("proof", DATA, "board")
        self.cli("lock", "board", "D", h, "bad", ok=False)
        self.cli("lock", "board", "A", "0"*64, "bad", ok=False)
        token = self.cli("lock", "board", "B", h, "selected")
        self.cli("export", "selected", h, "out", ok=False)
        self.cli("export", "selected", token, "out")
        self.cli("export", "selected", token, "out", ok=False)
        self.cli("verify", "selected", token, "out")
        out = self.dir/"out"
        self.assertEqual((out/"mark.svg").read_bytes(), (self.dir/"board/B.svg").read_bytes())
        for size in [16,24,32,128,512]:
            with Image.open(out/f"mark-{size}.png") as im, Image.open(out/f"reverse-{size}.png") as rev:
                self.assertEqual(im.size, (size,size))
                self.assertEqual(im.getchannel("A").tobytes(), rev.getchannel("A").tobytes())
                self.assertEqual(im.getpixel((0,0))[3], 0)
                self.assertIn((255,255,255,255), list(rev.getdata()))
        (out/"mark.svg").write_bytes(b"changed")
        self.cli("verify", "selected", token, "out", ok=False)
        choice = self.dir/"selected/choice.json"
        choice.write_bytes(choice.read_bytes().replace(b'"B"', b'"A"'))
        self.cli("export", "selected", token, "wrong", ok=False)

    def test_missing_or_swapped(self):
        h = self.cli("proof", DATA, "board")
        folder = self.dir/"board"
        for file in ["compare.png","B.svg","drafts.json"]:
            p = folder/file
            raw = p.read_bytes()
            p.write_bytes(raw+b" ")
            self.cli("lock", "board", "A", h, "wrong", ok=False)
            p.write_bytes(raw)
        (folder/"C.svg").unlink()
        self.cli("lock", "board", "A", h, "wrong", ok=False)

    def test_invalid_paths(self):
        items = json.loads(DATA.read_bytes())
        for d in ["M10 10 H30 Z", "M10 10 H30 V50", "<svg/>", "M1 1 H30 V40 Z",
                  "M10 10H30V30Z"*2, "m3 3h90v60z", items[1]["path"]]:
            with self.subTest(d=d):
                items[0]["path"] = d
                (self.dir/"bad").write_text(json.dumps(items))
                self.cli("proof", "bad", "out", ok=False)
                self.assertFalse((self.dir/"out").exists())

    def test_model_boundary(self):
        seen = []

        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):
                pass

            def do_POST(self):
                seen.append((self.path, self.headers.get("Authorization"),
                             json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
                if self.path.startswith("/redirect/"):
                    self.send_response(307)
                    self.send_header("Location", "/stolen")
                    self.end_headers()
                    return
                content = DATA.read_text(encoding="utf8") if self.path.startswith("/v1/") else "test-only"
                if self.path.startswith("/choose/"):
                    content = '{"pick":"C"}'
                if self.path.startswith("/wrong/"):
                    content = '{"pick":"D"}'
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps({"choices":[{"message":{"content":content}}]}).encode())

        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            try:
                url = f"http://127.0.0.1:{server.server_port}"
                def call(base, *flags, brief=BRIEF, ok=False):
                    self.cli("ask", brief, "answer", "--base", base, "--model", "mock", *flags, ok=ok)
                (self.dir/"private.txt").write_text("never-send-this")
                (self.dir/"extra").write_text(json.dumps(dict(json.loads(BRIEF.read_bytes()),file="secret")))
                call(url, brief="extra")
                call("https://example.invalid/v1")
                call(url.replace("127.0.0.1","user@127.0.0.1"))
                self.assertFalse(seen)
                call(url+"/redirect","--auth")
                call(url+"/invalid")
                self.assertFalse((self.dir/"answer").exists())
                call(url+"/v1","--auth",ok=True)
                self.assertEqual(len(seen),3)
                self.assertIsNone(seen[1][1])
                path, auth, body = seen[-1]
                self.assertEqual((path,auth),("/v1/chat/completions","Bearer test-only"))
                self.assertEqual(set(body), {"messages","model"})
                self.assertNotIn("never-send-this",str(body))
                self.assertEqual(json.loads((self.dir/"answer").read_bytes()),json.loads(DATA.read_bytes()))
                for route, ok in [("wrong", False), ("choose", True)]:
                    self.cli("ask", BRIEF, "pair", "--base", url+"/"+route, "--model", "mock",
                             "--options", DATA, "--schema", ok=ok)
                    body = seen[-1][2]
                    self.assertNotIn("M10 16", str(body))
                    self.assertIn("两个相向", str(body))
                    schema = body["response_format"]["json_schema"]["schema"]
                    self.assertEqual(schema["properties"]["pick"]["enum"], ["B","C"])
                self.assertEqual(json.loads((self.dir/"pair").read_bytes()), json.loads(DATA.read_bytes())[::2])
            finally:
                server.shutdown()
                t.join()
