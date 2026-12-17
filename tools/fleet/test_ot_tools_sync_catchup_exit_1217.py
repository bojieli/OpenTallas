"""R78 C1 / PR-REVIEW-150: `ot-tools-sync catchup` exits non-zero when a copy fails, so the systemd unit goes red (was: always 0, 'Finished').
Also: the gate_venv relay pipes donor -> target with pipefail, so a failing donor read cannot look like success."""
import importlib.machinery
import importlib.util
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_venv as G


def load():
    loader = importlib.machinery.SourceFileLoader("ots_catchup_exit", os.path.join(HERE, "ot-tools-sync"))
    spec = importlib.util.spec_from_loader("ots_catchup_exit", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


def run_catchup(ots, hosts, venv):
    err = []
    with mock.patch.object(ots, "catchup", return_value=hosts), \
         mock.patch.object(G, "ensure", return_value=venv), \
         mock.patch.object(sys, "argv", ["ot-tools-sync", "catchup"]), \
         mock.patch("sys.stdout"), mock.patch("sys.stderr"):
        return ots.main()


class CatchupExit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ots = load()

    def test_all_ok_is_zero(self):
        self.assertEqual(run_catchup(self.ots, [["epyc7", True, "ok"]], []), 0)

    def test_disk_floor_skip_is_not_a_failure(self):
        self.assertEqual(run_catchup(self.ots, [["epyc8", False, "SKIP 6 GB free < 50 GB (OT_RT_HOST_MIN_FREE_GB); not copied"]], []), 0)

    def test_failed_host_is_one(self):
        self.assertEqual(run_catchup(self.ots, [["epyc7", False, "rsync rc=255: ssh: Could not resolve hostname"]], []), 1)

    def test_failed_gate_venv_copy_is_one(self):
        self.assertEqual(run_catchup(self.ots, [["epyc7", True, "ok"]], [("intel3", "COPY-FAILED rc 255")]), 1)

    def test_no_donor_is_one(self):
        self.assertEqual(run_catchup(self.ots, [], [("intel3", "NO-DONOR")]), 1)

    def test_a_gate_venv_that_copied_is_zero(self):
        self.assertEqual(run_catchup(self.ots, [], [("intel3", "copied from epyc7")]), 0)


class RelayPipefail(unittest.TestCase):
    def test_relay_command_carries_pipefail_and_runs_both_ends_from_here(self):
        seen = []
        have = {"epyc8": True, "intel3": False}
        run = lambda h, cmd, timeout=300: type("R", (), {"returncode": 0 if have.get(h) and "import pytest" in cmd else 1})()
        def relay(cmd, timeout=600):
            seen.append(cmd)
            return type("R", (), {"returncode": 0})()
        G.ensure(["epyc8", "intel3"], run=run, relay=relay, log=lambda *_: None)
        self.assertTrue(seen[0].startswith("set -o pipefail;"))

    def test_failing_donor_read_fails_the_relay(self):
        # fake ssh: the donor side (host epyc8) fails, the target side (intel3) accepts any stdin and succeeds
        with tempfile.TemporaryDirectory() as tmp:
            fake = os.path.join(tmp, "ssh")
            with open(fake, "w") as fh:
                fh.write('#!/bin/bash\nwhile [ "${1#-}" != "$1" ]; do [ "$1" = -o ] && shift; shift; done\n'
                         'if [ "$1" = epyc8 ]; then exit 3; fi\ncat >/dev/null; exit 0\n')
            os.chmod(fake, os.stat(fake).st_mode | stat.S_IXUSR)
            captured = []
            have = {"epyc8": True, "intel3": False}
            run = lambda h, cmd, timeout=300: type("R", (), {"returncode": 0 if have.get(h) and "import pytest" in cmd else 1})()
            G.ensure(["epyc8", "intel3"], run=run, relay=lambda cmd, timeout=600: captured.append(cmd) or type("R", (), {"returncode": 0})(), log=lambda *_: None)
            env = dict(os.environ, PATH=tmp + os.pathsep + os.environ["PATH"])
            r = subprocess.run(["bash", "-c", captured[0]], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 3, r.stderr)        # the donor's failure survives the pipe


if __name__ == "__main__":
    unittest.main()
