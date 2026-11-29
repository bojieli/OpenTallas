"""Replay gate on rt/current moves: timeout fails open, a real failure keeps the old current, retries are capped, replays never stack."""
import fcntl, importlib.machinery, importlib.util, json, os, pathlib, subprocess, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
P = str(HERE / "ot-tools-sync")


def load():
    ld = importlib.machinery.SourceFileLoader("ot_tools_sync_rp", P)
    spec = importlib.util.spec_from_loader("ot_tools_sync_rp", ld)
    m = importlib.util.module_from_spec(spec)
    ld.exec_module(m)
    return m


class Replay(unittest.TestCase):
    def setUp(self):
        self.m = m = load()
        t = self.t = pathlib.Path(tempfile.mkdtemp())
        m.RT, m.MQ = t / "rt", t / "mq"
        m.RT.mkdir()
        self.d = m.RT / "abc123abc123"
        (self.d / "tools").mkdir(parents=True)
        (self.d / "tools/test_a.py").write_text("")
        (self.d / "tools/test_b.py").write_text("")
        m.current = lambda root=None: "old000old000"
        m.commit_lane = lambda c: "LANE-X"
        self.posts, self.calls = [], []
        self.rc, self.out = 0, ""

    def runner(self, cmd, cwd=None, timeout=0, env=None):
        self.calls.append((cmd, cwd, timeout, env))
        return subprocess.CompletedProcess(cmd, self.rc, self.out, "timeout" if self.rc == 124 else "")

    def gate(self, **k):
        return self.m.replay_gate(self.d, "abc123abc123", runner=self.runner, poster=self.posts.append, tests=["tools/test_*.py"], **k)

    def test_pass_runs_in_candidate_with_private_basetemp(self):
        v, _ = self.gate()
        self.assertEqual(v, "ok")
        cmd, cwd, to, env = self.calls[0]
        self.assertEqual(cwd, self.d)
        self.assertEqual(to, self.m.REPLAY_TIMEOUT_S)
        self.assertEqual(self.m.REPLAY_TIMEOUT_S, 480)
        self.assertIn("-p", cmd); self.assertIn("no:cacheprovider", cmd)
        bt = [c for c in cmd if c.startswith("--basetemp=")][0]
        self.assertFalse(bt.split("=", 1)[1].startswith(str(self.d)))
        self.assertEqual(env["PYTHONDONTWRITEBYTECODE"], "1")
        self.assertEqual(sorted(c for c in cmd if c.startswith("tools/")), ["tools/test_a.py", "tools/test_b.py"])
        self.assertEqual(self.posts, [])

    def test_timeout_fails_open_with_warn(self):
        self.rc = 124
        v, note = self.gate(timeout_s=1)
        self.assertEqual(v, "warn")
        self.assertEqual(self.calls[0][2], 1)
        self.assertEqual(len(self.posts), 1)
        self.assertTrue(self.posts[0].startswith("WARN") and "fail-open" in self.posts[0])
        self.assertFalse((self.m.RT / ".replay-state.json").exists())     # a timeout never counts as a failure

    def test_infra_error_fails_open(self):
        self.rc, self.out = 3, "usage error"
        self.assertEqual(self.gate()[0], "warn")

    def test_failure_keeps_current_and_posts_one_needs_action(self):
        self.rc, self.out = 1, "FAILED tools/test_a.py::test_x - boom\nFAILED tools/test_b.py::test_y\n"
        v, line = self.gate()
        self.assertEqual(v, "fail")
        self.assertEqual(len(self.posts), 1)
        self.assertTrue(self.posts[0].startswith("NEEDS-ACTION"))
        for s in ("tools/test_a.py::test_x", "tools/test_b.py::test_y", "abc123abc123", "old000old000"):
            self.assertIn(s, self.posts[0])

    def test_retry_cap_then_blocked(self):
        self.rc, self.out = 1, "FAILED tools/test_a.py::test_x\n"
        self.assertEqual([self.gate()[0] for _ in range(3)], ["fail"] * 3)     # first run + 2 retries
        self.assertTrue(self.posts[-1].startswith("ALERT"))
        n = len(self.calls)
        v, note = self.gate()
        self.assertEqual(v, "blocked")
        self.assertEqual(len(self.calls), n)                                   # not run again
        self.assertEqual(sum(p.startswith("NEEDS-ACTION") for p in self.posts), 1)
        # a newer sha is tried normally
        self.rc, self.out = 0, ""
        self.assertEqual(self.m.replay_gate(self.d, "def456def456", runner=self.runner, poster=self.posts.append, tests=["tools/test_*.py"])[0], "ok")

    def test_pass_after_failure_clears_state(self):
        self.rc, self.out = 1, "FAILED tools/test_a.py::test_x\n"
        self.gate()
        self.rc = 0
        self.assertEqual(self.gate()[0], "ok")
        self.assertEqual(json.loads((self.m.RT / ".replay-state.json").read_text()), {})

    def test_running_replay_does_not_stack(self):
        f = open(self.m.RT / ".replay.lock", "w")
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            v, _ = self.gate()
        finally:
            f.close()
        self.assertEqual(v, "busy")
        self.assertEqual(self.calls, [])

    def prep(self, verdict):
        m = self.m
        flips = []
        m.materialize = lambda full: self.d
        m.smoke = lambda d, tests=True: []
        m.flip = lambda root, name: flips.append(name)
        m.mark_rollout_attempt = lambda: None
        m.log = lambda msg: None
        m.replay_gate = lambda d, name: (verdict, f"{verdict} note")
        tok = m.REPLAY_ACTIVE.set(True)
        try:
            rc = m.prepare_rollout("abc123abc123" + "0" * 28, False, False, coalesce=False)
        finally:
            m.REPLAY_ACTIVE.reset(tok)
        return rc, flips

    def test_prepare_rollout_flips_only_when_gate_lets_it(self):
        self.m.current = lambda root=None: ""
        for verdict, flipped in (("ok", True), ("warn", True), ("fail", False), ("blocked", False), ("busy", False)):
            rc, flips = self.prep(verdict)
            self.assertEqual(bool(flips), flipped, verdict)
            if verdict in ("fail", "blocked"):
                self.assertEqual(rc, 6)
            if verdict == "busy":
                self.assertIsNone(rc)

    def test_manual_sync_not_gated(self):
        m = self.m
        m.current = lambda root=None: ""
        m.materialize = lambda full: self.d
        m.smoke = lambda d, tests=True: []
        m.flip = lambda root, name: None
        m.mark_rollout_attempt = lambda: None
        m.log = lambda msg: None
        m.replay_gate = lambda d, name: self.fail("gate must not run outside follow")
        m.prepare_rollout("abc123abc123" + "0" * 28, False, False, coalesce=False)


if __name__ == "__main__":
    unittest.main()
