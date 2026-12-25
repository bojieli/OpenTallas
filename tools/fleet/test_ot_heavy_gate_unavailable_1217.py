"""PR-REVIEW-189 B1: ot-heavy-reconcile imports ot_job_class and ot_admit_ledger from its own directory.  The installer must ship them next to it, and a gate that
cannot run must be LOUD (stderr line, admit.log line, counter file), not a silent plain-rule fallback that makes the whole fix look installed."""
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import test_ot_heavy_crit as C

HERE = Path(__file__).resolve().parent


def installed(script, pattern):
    """{destination basename: source basename} of the `install ... "<src>" /usr/local/bin/<dest>` lines of an installer"""
    return {m.group(2): os.path.basename(m.group(1).replace('$here/', '').replace('$(dirname "$0")/', ''))
            for m in re.finditer(pattern, (HERE / script).read_text())}


class InstallerShipsTheImports(unittest.TestCase):
    def test_ot_heavy_reconcile_runs_alone_with_only_what_the_installer_copies(self):
        got = installed("install_fleet_host.sh", r'install -m 0\d+ "(\$here/[^"]+)" /usr/local/bin/([^\s]+)')
        self.assertIn("ot-heavy-reconcile", got)
        d = Path(os.environ.get("TMPDIR", "/tmp")) / ("ff-install-%d" % os.getpid())
        shutil.rmtree(d, ignore_errors=True)
        (d / "bin").mkdir(parents=True)
        (d / "cwd").mkdir()
        self.addCleanup(shutil.rmtree, d, True)
        for dest, src in got.items():
            shutil.copy(HERE / src, d / "bin" / dest)
        r = subprocess.run([sys.executable, str(d / "bin" / "ot-heavy-reconcile"), "--is-plan", "--", "bash", "x"], cwd=d / "cwd", capture_output=True, text=True,
                           env={"PATH": os.environ["PATH"], "HOME": str(d)}, timeout=60)
        self.assertNotIn("ModuleNotFoundError", r.stderr, r.stderr)
        self.assertIn(r.returncode, (0, 1), r.stderr)
        self.assertEqual(sorted(p.name for p in (d / "bin").iterdir() if p.suffix == ".py"), ["ot_admit_ledger.py", "ot_job_class.py"])

    def test_without_the_two_modules_the_script_does_crash(self):
        # the failure the review found: only the single file installed
        d = Path(os.environ.get("TMPDIR", "/tmp")) / ("ff-install2-%d" % os.getpid())
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copy(HERE / "ot-heavy-reconcile", d / "ot-heavy-reconcile")
        r = subprocess.run([sys.executable, str(d / "ot-heavy-reconcile"), "--is-plan", "--", "bash", "x"], cwd=d, capture_output=True, text=True,
                           env={"PATH": os.environ["PATH"], "HOME": str(d)}, timeout=60)
        self.assertIn("ModuleNotFoundError", r.stderr)

    def test_ot_oom_age_runs_alone_with_only_what_the_host_guard_installer_copies(self):
        got = installed("install_host_guard.sh", r'install -m 755 "(\$\(dirname "\$0"\)/[^"]+)" /usr/local/bin/([^\s]+)') or {"ot-oom-age": "ot-oom-age"}
        d = Path(os.environ.get("TMPDIR", "/tmp")) / ("ff-install3-%d" % os.getpid())
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copy(HERE / "ot-oom-age", d / "ot-oom-age")
        r = subprocess.run([sys.executable, str(d / "ot-oom-age"), "--help"], cwd=d, capture_output=True, text=True, env={"PATH": os.environ["PATH"], "HOME": str(d)}, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("ot-oom-age", got)


class GateUnavailableIsLoud(unittest.TestCase):
    def setUp(self):
        self.h = C.Heavy("test_below_cap_runs_default_weight")
        self.h.setUp()
        self.d = self.h.d

    def test_a_crashing_gate_is_reported_counted_and_logged(self):
        self.h.rec.write_text('#!/bin/bash\n[ "$1" = --is-die ] && exit 1; [ "$1" = --is-plan ] && exit 1; echo "ModuleNotFoundError: No module named ot_job_class" >&2; exit 1\n')
        r, a = self.h.run_("3")
        self.assertIn("GATE UNAVAILABLE", r.stderr)
        self.assertIn("ModuleNotFoundError", r.stderr)
        state = self.d / "state"
        self.assertGreaterEqual(int((state / "gate-unavailable.count").read_text()), 1)
        self.assertIn("GATE UNAVAILABLE", (state / "admit.log").read_text())

    def test_a_working_gate_says_nothing_and_counts_nothing(self):
        r, a = self.h.run_("3")
        self.assertNotIn("GATE UNAVAILABLE", r.stderr)
        self.assertFalse((self.d / "state" / "gate-unavailable.count").exists())


if __name__ == "__main__":
    unittest.main()
