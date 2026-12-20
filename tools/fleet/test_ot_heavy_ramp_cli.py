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

    def test_idle_host_caps_history_at_available_minus_headroom(self):
        peaks = self.d / "peaks.tsv"
        peaks.write_text("a\tb\tcandidate\t64\t980\tx\t0\n" * 3)
        self.assertTrue(self.gate(1024, PEAK_RAMP_CHARGE="0").startswith("OK "))
        log = self.d / "reconcile.log"
        self.assertFalse(log.exists())
        for avail, budget in [(1024, 976), (128, 80), (112, 64)]:
            out = self.gate(avail)
            self.assertTrue(out.startswith(f"OK {budget} "), out)
            self.assertIn(f"ceil_peak={budget} free={budget}", out)
        self.assertTrue(log.exists())
        self.assertIn("idle cap: candidate peak=980.0 need=80.0", log.read_text())
        # The cap never raises a smaller historical estimate.
        peaks.write_text("a\tb\tcandidate\t64\t72\tx\t0\n" * 3)
        self.assertIn("ceil_peak=72 free=80", self.gate(128))

    def test_idle_cap_preserves_declaration_and_die_slice(self):
        (self.d / "peaks.tsv").write_text("a\tb\tcandidate\t64\t980\tx\t0\n" * 3)
        for avail, reserve, need, free in [(111, 0, 64, 63), (48, 0, 64, 0), (128, 1, 80, 79)]:
            out = self.gate(avail, DIE_SLICE_GB=str(reserve))
            self.assertTrue(out.startswith("NO "), out)
            self.assertIn(f"ceil_peak={need} free={free}", out)

    def test_no_cap_with_pending_or_live_jobs(self):
        (self.d / "peaks.tsv").write_text("a\tb\tcandidate\t64\t980\tx\t0\n" * 3)
        self.reserve("oth-live", 64)
        (self.d / "meta.oth-live").write_text("64 candidate\n")
        pending = self.gate(1024)
        self.assertTrue(pending.startswith("NO "), pending)
        self.assertIn("charged_growth=980 ceil_peak=980 free=-4", pending)
        cg = self.d / "cg/user.slice/user-1.slice/user@1.service/app.slice/oth-live.scope"
        cg.mkdir(parents=True)
        for rss, charge in [(64, 916), (980, 0)]:
            (cg / "memory.current").write_text(str(rss << 30))
            live = self.gate(1024)
            self.assertTrue(live.startswith("NO "), live)
            self.assertIn(f"charged_growth={charge} ceil_peak=980 free={976-charge}", live)

    def test_empty_scope_scan_warns_only_when_active(self):
        log = self.d / "reconcile.log"
        self.gate(120, PEAK_RAMP_CHARGE="0")
        self.assertFalse(log.exists())
        self.reserve("oth-new", 8)
        self.assertIn("charged_growth=8", self.gate(120))
        self.assertTrue(log.exists())
        self.assertEqual(log.read_text().count("no live oth-*.scope"), 1)
        cg = self.d / "cg/user.slice/user-1.slice/user@1.service/app.slice/oth-new.scope"
        cg.mkdir(parents=True)
        (cg / "memory.current").write_text(str(8 << 30))
        self.assertIn("charged_growth=0", self.gate(120))
        self.assertEqual(log.read_text().count("no live oth-*.scope"), 1)

    def test_fractional_decisions_replay(self):
        peaks = self.d / "peaks.tsv"
        self.reserve("oth-live", 100)
        cg = self.d / "cg/user.slice/user-1.slice/user@1.service/app.slice/oth-live.scope"
        cg.mkdir(parents=True)
        for rss, peak, expect, free in [(100, 64, "OK", 64), (100, 64.1, "NO", 64),
                                         (99.75, 64, "NO", 63.75), (100, 64.00000000000001, "NO", 64)]:
            (cg / "memory.current").write_text(str(int(rss * (1 << 30))))
            peaks.write_text(f"a\tb\tcandidate\t64\t{peak}\tx\t0\n" * 3)
            out = self.gate(112)
            self.assertEqual(out.split()[0], expect)
            values = dict(x.split("=") for x in out.rsplit("[", 1)[1][:-1].split())
            self.assertTrue({"free", "ceil_peak", "charged_growth"} <= values.keys(), out)
            self.assertEqual(float(values["free"]), free)
            self.assertEqual(float(values["ceil_peak"]), peak)
            self.assertEqual(float(values["charged_growth"]), 100 - rss)
            self.assertEqual(float(values["free"]) >= float(values["ceil_peak"]), expect == "OK")

    def test_die_shell_warning_and_admit_log(self):
        # Run the actual shell bypass selection, gate, log parser and warning hook.
        shell = (HERE / "ot-heavy").read_text()
        fn = shell[shell.index("# DIE_BURST_FN BEGIN"):shell.index("# DIE_BURST_FN END")]
        gate = shell[shell.index("  _dieby=0"):shell.index("  case \"$RES\" in")]
        gate = gate.replace("/usr/local/bin/ot-heavy-reconcile", f"{sys.executable} {self.cmd}")
        log = shell[shell.index("    # FLEET-FIX 12-17: the real figures"):shell.index("    flock -u 8;", shell.index("    # FLEET-FIX 12-17: the real figures"))]
        env = dict(PYTHONPATH=str(HERE), OT_HEAVY_CONF=os.devnull, _thread_cap_factor="0",
                   SIMPLE_ADMIT="1", SIMPLE_PEAK="1", INV_HEADROOM_GB="48",
                   D=str(self.d), _dieclass="1", UNIT="one", _prio="die", MEM="8",
                   OT_HEAVY_PRIO="die", OT_HEAVY_MEMINFO=str(self.d / "meminfo"))
        (self.d / "meminfo").write_text(f"MemTotal: {1024 << 20} kB\nMemAvailable: {56 << 20} kB\n")
        for peak, enabled, burst, warnings in [(8.1, "0", "4", 0), (8, "1", "4", 0),
                                               (8.1, "1", "4", 1), (8.1, "1", "0", 1)]:
            (self.d / "peaks.tsv").write_text(f"a\tb\tcandidate\t8\t{peak}\tx\t0\n" * 3)
            for name in ("die-admit.log", "die-bypass.log"):
                (self.d / name).write_text("")
            env.update(PEAK_RAMP_CHARGE=enabled, DIE_BURST_N=burst)
            script = fn + gate + '  [ "$V" = OK ] || exit 2\n' + log
            r = subprocess.run(["bash", "-uc", script, "--", "candidate"], cwd=self.d, env=env,
                               capture_output=True, text=True, timeout=10)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(r.stderr.count("DIE-BURST WARNING"), warnings)
            self.assertEqual((self.d / "die-admit.log").read_text().count("DIE-BURST WARNING"), warnings)
            last = (self.d / "admit.log").read_text().splitlines()[-1]
            if enabled == "1":
                self.assertIn(f"ceil_peak={peak}G free=8G:", last)
            else:
                self.assertNotIn("ceil_peak=", last)

    def test_only_first_ramp_refusal_is_recorded(self):
        shell = (HERE / "ot-heavy").read_text()
        start = shell.index("  # Canary evidence:")
        block = shell[start:shell.index("  flock -u 8;", start)]
        refusal = self.gate(100)
        env = dict(D=str(self.d), UNIT="oth-hold", MEM="64", _ramp_hold_logged="0")
        script = 'for GATE in "$@"; do\n' + block + "done"
        cases = [self.gate(100, PEAK_RAMP_CHARGE="0"), self.gate(120), refusal, self.gate(96)]
        subprocess.run(["bash", "-uc", script, "--", *cases], env=env, check=True)
        log = self.d / "ramp-hold.log"
        self.assertTrue(log.exists())
        self.assertEqual(log.read_text().strip().split(" ", 1)[1], f"oth-hold RAMP_HOLD mem 64G {refusal}")

    def test_minimum_history(self):
        (self.d / "peaks.tsv").write_text("a\tb\tcandidate\t64\t90\tx\t0\n" * 3)
        self.assertIn("ceil_peak=64 ", self.gate(160, PEAK_MIN_N="4"))
        self.assertIn("ceil_peak=90 ", self.gate(160, PEAK_MIN_N="3"))

    def test_simple_peak_required(self):
        self.reserve("oth-new", 80)
        out = self.gate(120, SIMPLE_PEAK="0", SIMPLE_FRESH_S="0")
        self.assertIn("| SIMPLE_ADMIT:", out)
        self.assertTrue(out.endswith("[avail=120 grow=0 ledger=0 class=ordinary]"), out)


if __name__ == "__main__":
    unittest.main()
