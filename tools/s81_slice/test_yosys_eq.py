#!/usr/bin/env python3
"""Tests of the yosys default-form identity gate (tools/s81_slice/yosys_eq/run_eq.sh) with a FAKE yosys, so the gate's own verdict logic is
exercised without a real proof: all expected verdicts -> PASS; a control that comes out PROVEN -> FAIL (exit 1); a proof that is not proven
-> FAIL; a yosys job that dies before writing its status file -> FAIL with a verdict line (not a bare set -e exit); yosys too old -> exit 2."""
import os
import shutil
import stat
import subprocess
import tempfile
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), "..", ".."))
GATE = "tools/s81_slice/yosys_eq/run_eq.sh"
SLICE = "rtl/dsrom_sys/s81_dv/slice"

FAKE = r"""#!/bin/bash
# fake yosys: $FAKE_MODE selects the scenario; job name = basename of the .ys argument
if [ "$1" = "-V" ]; then echo "Yosys ${FAKE_VER:-0.68} (fake)"; exit 0; fi
for a in "$@"; do case "$a" in *.ys) job=$(basename "$a" .ys);; esac; done
proven() { printf '  Of those cells 100 are proven and 0 are unproven.\n  Equivalence successfully proven!\n' > "$job.status"; }
unproven() { printf '  Of those cells 90 are proven and 10 are unproven.\n' > "$job.status"; echo "ERROR: Found 10 unproven \$equiv cells in 'equiv_status -assert'."; exit 1; }
case "$FAKE_MODE:$job" in
  die:xs4) exit 3;;                               # no status file at all
  badproof:xs4) unproven;;
  ctlproven:rstop_ctl) proven; exit 0;;
  *:rstop|*:xs4) proven; exit 0;;
  *:rstop_ctl|*:xs4_ctl) unproven;;
esac
"""


class RunEq(unittest.TestCase):
    def run_gate(self, mode, ver="0.68"):
        d = tempfile.mkdtemp(prefix="yeq_")
        self.addCleanup(shutil.rmtree, d, True)
        fake = os.path.join(d, "yosys")
        with open(fake, "w") as f:
            f.write(FAKE)
        os.chmod(fake, os.stat(fake).st_mode | stat.S_IXUSR)
        bef = os.path.join(d, "bef")
        os.makedirs(bef)
        for n in ("ot_s81sl_xs4.sv", "ot_s81sl_rstopt_xo.sv"):
            shutil.copy(os.path.join(ROOT, SLICE, n), bef)
        env = dict(os.environ, YOSYS=fake, FAKE_MODE=mode, FAKE_VER=ver)
        r = subprocess.run(["bash", GATE, os.path.join(d, "out"), "dir:" + bef], cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
        return r.returncode, r.stdout + r.stderr

    def test_all_expected_verdicts_pass(self):
        rc, out = self.run_gate("ok")
        self.assertEqual(rc, 0, out)
        self.assertIn("YOSYS_EQ_GATE PASS", out)

    def test_control_proven_fails(self):
        rc, out = self.run_gate("ctlproven")
        self.assertEqual(rc, 1, out)
        self.assertIn("rstop_ctl: PROVEN  (negative control must be UNPROVEN)", out)
        self.assertIn("YOSYS_EQ_GATE FAIL", out)

    def test_proof_not_proven_fails(self):
        rc, out = self.run_gate("badproof")
        self.assertEqual(rc, 1, out)
        self.assertIn("xs4: NOT PROVEN", out)
        self.assertIn("YOSYS_EQ_GATE FAIL", out)

    def test_job_dies_without_status_gives_a_verdict_line(self):
        rc, out = self.run_gate("die")
        self.assertEqual(rc, 1, out)             # not 2 (the 'tool missing / too old' code) and not a silent set -e exit
        self.assertIn("YOSYS_EQ_GATE FAIL", out)
        self.assertIn("xs4: NOT PROVEN rc=3", out)

    def test_old_yosys_refused_with_exit_2(self):
        rc, out = self.run_gate("ok", ver="0.9")
        self.assertEqual(rc, 2, out)
        self.assertIn("REFUSE: yosys >= 0.68 required", out)


if __name__ == "__main__":
    unittest.main()
