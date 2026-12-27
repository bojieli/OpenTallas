import importlib.machinery, importlib.util, os, pathlib, subprocess, sys, tempfile, unittest
from unittest import mock

P = str(pathlib.Path(__file__).with_name("ot-tools-sync"))


def load():
    loader = importlib.machinery.SourceFileLoader("ots_fetch", P)
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ots_fetch", loader))
    loader.exec_module(m)
    return m


class FetchRuntimeMain(unittest.TestCase):
    def setUp(self):
        self.m = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.m.FETCH_LOCK = pathlib.Path(self.tmp.name) / "state" / "fetch.lock"
        self.m.git = lambda *a, **k: "f" * 40 + "\n"
        self.logs = []
        self.m.log = self.logs.append
        self.popen = []
        self.m.S = type("S", (), {"Popen": staticmethod(lambda *a, **k: self.popen.append((a, k))), "DEVNULL": -3, "run": staticmethod(subprocess.run),
                                  "CompletedProcess": subprocess.CompletedProcess, "TimeoutExpired": subprocess.TimeoutExpired})

    def run_with(self, rc, err=""):
        self.m.run = lambda cmd, cwd=None, timeout=900, env=None, input=None: (self.cmds.append((cmd, timeout)) or subprocess.CompletedProcess(cmd, rc, "", err))
        self.cmds = []
        return self.m.fetch_runtime_main()

    def test_normal_fetch_runs_once_under_the_lock_with_the_steady_timeout(self):
        self.assertEqual(self.run_with(0), "f" * 40)
        cmd, timeout = self.cmds[0]
        self.assertEqual(cmd[:4], ["flock", "-n", "-E", "99"])
        self.assertEqual(cmd[4], str(self.m.FETCH_LOCK))
        self.assertEqual(timeout, 300)
        self.assertIn("+refs/heads/main:refs/remotes/origin/main", cmd)
        self.assertFalse(self.popen)

    def test_a_busy_lock_means_no_second_fetch_and_no_error(self):
        self.assertEqual(self.run_with(99), "f" * 40)
        self.assertFalse(self.popen)
        self.assertTrue(any("already running" in x for x in self.logs))

    def test_timeout_hands_the_fetch_to_one_detached_catchup_run(self):
        with mock.patch.dict(os.environ):
            os.environ.pop("INVOCATION_ID", None)
            self.assertEqual(self.run_with(124), "f" * 40)
        self.assertEqual(len(self.popen), 1)
        args, kw = self.popen[0]
        self.assertEqual(args[0][:2], ["timeout", "7200"])
        self.assertEqual(args[0][2:4], ["flock", "-n"])
        self.assertTrue(kw["start_new_session"])

    def run_under_systemd(self, unit_rc):
        def fake(cmd, cwd=None, timeout=900, env=None, input=None):
            self.cmds.append(cmd)
            return subprocess.CompletedProcess(cmd, unit_rc if cmd[0] == "systemd-run" else 124, "", "x")
        self.cmds, self.m.run = [], fake
        with mock.patch.dict(os.environ, {"INVOCATION_ID": "abc"}):
            self.assertEqual(self.m.fetch_runtime_main(), "f" * 40)
        return self.cmds[1]

    def test_under_systemd_the_catchup_is_a_unit_of_its_own_and_waits_for_the_lock(self):
        cmd = self.run_under_systemd(0)
        self.assertEqual(cmd[:3], ["systemd-run", "--user", "--collect"])
        self.assertIn("RuntimeMaxSec=7200", cmd)
        i = cmd.index("flock")
        self.assertEqual(cmd[i:i + 5], ["flock", "-w", "7200", "-E", "99"])
        self.assertIn("+refs/heads/main:refs/remotes/origin/main", cmd)
        self.assertFalse(self.popen)

    def test_a_failed_unit_start_falls_back_to_the_detached_child(self):
        self.run_under_systemd(1)
        self.assertEqual(len(self.popen), 1)
        self.assertTrue(any("catch-up unit not started" in x for x in self.logs))

    def test_a_real_git_failure_still_raises(self):
        with self.assertRaises(RuntimeError):
            self.run_with(128, "fatal: could not read")


class StoreCheck(unittest.TestCase):
    def setUp(self):
        self.m = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.m.HOME = pathlib.Path(self.tmp.name)
        (self.m.HOME / ".local/state").mkdir(parents=True)
        self.logs = []
        self.m.log = self.logs.append
        self.script = pathlib.Path(self.tmp.name) / "check"
        self.m.HUB_GIT_STORE_CHECK = self.script

    def test_absent_check_is_a_pass(self):
        self.assertTrue(self.m.hub_git_store_check())

    def test_fail_is_logged_and_recorded_but_never_raises(self):
        self.script.write_text("print('FAIL tmp_pack garbage 5 GB')\nraise SystemExit(1)\n")
        self.assertFalse(self.m.hub_git_store_check())
        self.assertTrue(any("tmp_pack garbage" in x for x in self.logs))
        self.assertIn("tmp_pack", (self.m.HOME / ".local/state/hub-git-store.fail").read_text())

    def test_pass_clears_an_old_fail_marker(self):
        marker = self.m.HOME / ".local/state/hub-git-store.fail"
        marker.write_text("old")
        self.script.write_text("print('OK')\n")
        self.assertTrue(self.m.hub_git_store_check())
        self.assertFalse(marker.exists())


if __name__ == "__main__":
    unittest.main()
