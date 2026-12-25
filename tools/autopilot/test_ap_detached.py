import json, os, subprocess, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilot as ap


def call(home, key, code, args):
    env = dict(os.environ, HOME=home)
    r = subprocess.run([sys.executable, "-I", "-", json.dumps({"key": key, "code": code, "args": args})], input=ap.DETACH_WRAPPER, capture_output=True, text=True, env=env, timeout=30)
    line = [l for l in r.stdout.splitlines() if l.startswith("AP_JSON ")][-1]
    return json.loads(line[8:])


CODE = 'import json,sys,time\ntime.sleep(2)\nprint("AP_JSON " + json.dumps({"done": json.loads(sys.argv[1])["v"]}))\n'


class T(unittest.TestCase):
    def test_returns_at_once_then_collects(self):
        home = tempfile.mkdtemp()
        t = time.time()
        r = call(home, "archive-x", CODE, {"v": 7})
        self.assertTrue(r.get("pending"))
        self.assertLess(time.time() - t, 1.5)                    # the slow probe does not hold the caller
        self.assertTrue(call(home, "archive-x", CODE, {"v": 7}).get("pending"))     # still running: no second copy
        time.sleep(3)
        self.assertEqual(call(home, "archive-x", CODE, {"v": 7}), {"done": 7})      # result collected once
        self.assertTrue(call(home, "archive-x", CODE, {"v": 8}).get("pending"))     # next call starts a fresh run

    def test_crashed_probe_reports_error(self):
        home = tempfile.mkdtemp()
        call(home, "k", "import sys\\nsys.exit(3)\n".replace("\\\\n", "\n"), {})
        time.sleep(1.5)
        self.assertIn("error", call(home, "k", "pass", {}))

    def test_archive_does_not_wait_when_pending(self):
        calls = []
        ap.rpy_detached = lambda *a, **k: calls.append(a[3]) or {"pending": True}
        ap.rpy = lambda *a, **k: self.fail("blocking rpy used")
        st = {"jobs": {}}
        j = {"id": "j1", "die": "d", "type": "t", "host": "localhost", "path": "/k", "src": "x@abcdefghijkl", "flow": "", "status": "SIGNED",
             "signoff": {"base": "/b", "path": "/s/signoff.json"}, "chain_version": 1}
        ap.resolve_provenance = lambda *a, **k: {}
        ap.set_status = lambda st, j, s, why="": j.update(status=s)
        ap.archive(st, j)
        self.assertEqual(calls, ["archive-j1"])
        self.assertEqual(j["status"], "SIGNED")
        self.assertTrue(j.get("archive_running"))


if __name__ == "__main__":
    unittest.main()
