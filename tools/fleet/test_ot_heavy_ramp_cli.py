"""Exercise the actual --gate command and admit.log tail with synthetic host files."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

HERE = Path(__file__).resolve().parent


class RampCLI(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.cmd = self.d / "ot-heavy-reconcile"
        source = (HERE / self.cmd.name).read_text()
        for path, local in [("/var/tmp/ot-heavy", self.d), ("/proc/meminfo", self.d / "meminfo"),
                            ("/sys/fs/cgroup", self.d / "cg")]:
            self.assertIn(path, source)
            source = source.replace(path, str(local))
        self.cmd.write_text(source)

    def gate(self, avail, **opts):
        (self.d / "meminfo").write_text(f"MemTotal: {1024 << 20} kB\nMemAvailable: {avail << 20} kB\n")
        env = dict(PYTHONPATH=str(HERE), OT_HEAVY_CONF=os.devnull, THREAD_CAP_FACTOR="0",
                   SIMPLE_ADMIT="1", SIMPLE_PEAK="1", PEAK_RAMP_CHARGE="1", INV_HEADROOM_GB="48",
                   LEDGER="1", LEDGER_RAMP_S="600", CPU_CHARGE="0")
        env.update(opts)
        result = subprocess.check_output([sys.executable, str(self.cmd), "--gate", "64", "--", "candidate"],
                                         cwd=self.d, env=env, text=True, timeout=10)
        self.assertEqual(len(result.splitlines()), 1, result)
        return result.strip()

    def reserve(self, name, size, age=0):
        f = self.d / ("res." + name)
        f.write_text(f"{name} {size}\n")
        (self.d / ("meta." + name)).write_text(f"{size} queued\n")
        os.utime(f, (time.time() - age,) * 2)

    def test_die_slice_in_decision_and_log(self):
        # 120 - 48 - 9 = 63, one short. A slice of 8 admits exactly.
        for size, verdict, free in [(9, "NO", 63), (8, "OK", 64)]:
            out = self.gate(120, DIE_SLICE_GB=str(size))
            self.assertTrue(out.startswith(f"{verdict} 64 candidate "), out)
            self.assertTrue(out.endswith(f"[avail=120 grow=0 charged_growth=0 ceil_peak=64 free={free} ledger=0 class=ordinary]"), out)

    def test_pending_live_and_stale(self):
        self.reserve("oth-live", 80)
        self.reserve("oth-new", 30)
        self.reserve("oth-old", 100, age=700)
        cg = self.d / "cg/user.slice/user-1.slice/user@1.service/app.slice/oth-live.scope"
        cg.mkdir(parents=True)
        (cg / "memory.current").write_text(str(50 << 30))
        now = int(time.time())
        (self.d / "ledger.tsv").write_text(f"{now}\toth-live\t80\tqueued\tdie\t{now+600}\n")
        (self.d / "ledger.tsv").chmod(0o600)
        (self.d / "peaks.tsv").write_text("a\tb\tqueued\t30\t40\tx\t0\n" * 3)
        # Live growth 30 + pending p90 40. The ledger overlaps live growth.
        out = self.gate(182)
        self.assertTrue(out.startswith("OK "), out)
        self.assertTrue(out.endswith("[avail=182 grow=70 charged_growth=70 ceil_peak=64 free=64 ledger=30 class=ordinary]"), out)
        self.assertTrue(self.gate(181).startswith("NO "))

    def test_minimum_history(self):
        (self.d / "peaks.tsv").write_text("a\tb\tcandidate\t64\t90\tx\t0\n" * 3)
        self.assertIn("ceil_peak=64 ", self.gate(120, PEAK_MIN_N="4"))
        self.assertIn("ceil_peak=90 ", self.gate(120, PEAK_MIN_N="3"))

    def test_simple_peak_required(self):
        self.reserve("oth-new", 80)
        out = self.gate(120, SIMPLE_PEAK="0", SIMPLE_FRESH_S="0")
        self.assertIn("| SIMPLE_ADMIT:", out)
        self.assertTrue(out.endswith("[avail=120 grow=0 ledger=0 class=ordinary]"), out)


if __name__ == "__main__":
    unittest.main()
