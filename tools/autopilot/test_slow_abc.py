#!/usr/bin/env python3
"""FLEET-OPS-R5 1.1 P-HUNGWATCH-CANCELS-SLOW-ABC: a synthesis stage whose abc process still gains CPU is RUNNING (report SLOW-ABC), never HANG / cancelled."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import slow_abc as SA  # noqa: E402
import kit_wave as KW  # noqa: E402
import test_kit_wave_hung_watch as T  # noqa: E402


def fake_proc(base, procs, hz=100):
    """procs: {pid: (ppid, utime_ticks, stime_ticks, argv list)} -> a /proc tree under base"""
    for pid, (pp, ut, stt, argv) in procs.items():
        d = Path(base) / str(pid)
        d.mkdir(parents=True, exist_ok=True)
        comm = os.path.basename(argv[0])[:15]
        fields = ["S", str(pp)] + ["0"] * 9 + [str(ut), str(stt), "0", "0"] + ["0"] * 30     # f[11], f[12] = utime, stime
        (d / "stat").write_text("%d (%s) %s\n" % (pid, comm, " ".join(fields)))
        (d / "cmdline").write_bytes(b"\0".join(a.encode() for a in argv) + b"\0")


class Proc(unittest.TestCase):
    def test_abc_cpu_of_the_process_tree(self):
        with tempfile.TemporaryDirectory() as d:
            fake_proc(d, {100: (1, 10, 5, ["bash", "/srv/kw/a/run.sh"]), 101: (100, 500, 100, ["yosys", "-p", "x"]),
                          102: (101, 12000, 300, ["/usr/bin/yosys-abc", "-s", "-f", "s.abc"]), 103: (101, 700, 0, ["abc", "-c"]),
                          200: (1, 99999, 0, ["yosys-abc"]),                                    # another job's abc: not in this tree
                          104: (101, 4000, 0, ["/srv/x/abcdef", "1"])})                          # a name containing abc is not abc
            procs = SA.all_procs(d, hz=100)
            tree = SA.tree_pids({100}, procs)
            self.assertEqual(tree, {100, 101, 102, 103, 104})
            self.assertEqual(SA.abc_cpu(tree, procs), (round(123.0 + 7.0, 2), 2))
            self.assertEqual(SA.abc_cpu({100, 101}, procs), (0.0, 0))

    def test_probe_reports_abc_cpu_from_a_fake_proc(self):
        with tempfile.TemporaryDirectory() as d:
            pr = Path(d) / "proc"
            root = "/srv/kw/a"
            fake_proc(pr, {100: (1, 10, 5, ["bash", root + "/run.sh"]), 101: (100, 500, 100, ["yosys", "-p", "x"]),
                           102: (101, 12000, 300, ["/usr/bin/yosys-abc", "-s"])})
            nodocker = Path(d) / "bin"
            nodocker.mkdir()
            o = subprocess.run([sys.executable, "-I", "-", json.dumps([root])], input=KW.HUNG_PROBE, capture_output=True, text=True, timeout=120,
                               check=True, env=dict(os.environ, PATH=str(nodocker), OT_PROC_ROOT=str(pr))).stdout
            got = json.loads(o.strip().splitlines()[-1])["HUNG_PROBE"][root]
            self.assertEqual((got["pids"], got["abc_pids"], got["abc"]), (3, 1, 123.0))
            self.assertGreater(got["cpu"], got["abc"])


class Judge(unittest.TestCase):
    def test_growth_between_samples_60s_apart(self):
        with tempfile.TemporaryDirectory() as d:
            p = str(Path(d) / "s.json")
            j = lambda ts, cpu, n=1: SA.judge("k", ts, cpu, n, path=p)
            self.assertIsNone(j(1000.0, 100.0))                           # first sight: baseline only
            self.assertIsNone(j(1030.0, 130.0))                           # < 60 s from the stored sample: nothing yet
            self.assertEqual(j(1120.0, 220.0), "SLOW-ABC running (cpu +120 s in 120 s)")
            self.assertEqual(j(1120.0, 220.0), "SLOW-ABC running (cpu +120 s in 120 s)")   # the same cached probe sample repeats the verdict
            self.assertEqual(j(1150.0, 250.0), "SLOW-ABC running (cpu +120 s in 120 s)")   # < 60 s after the new baseline: last verdict kept
            self.assertEqual(j(1300.0, 250.0), "SLOW-ABC running (cpu +30 s in 180 s)")   # measured from the stored baseline (1120 s, 220 s)
            self.assertIsNone(j(1500.0, 250.0))                           # no growth: not slow-ABC (the normal hung rule applies)
            self.assertIsNone(j(1700.0, 255.0))                           # +5 s in 200 s < 5 % of a core
            self.assertIsNone(j(1900.0, 10.0))                            # restart: baseline reset
            self.assertEqual(j(2000.0, 110.0), "SLOW-ABC running (cpu +100 s in 100 s)")
            self.assertIsNone(j(2100.0, 0.0, n=0))                        # abc gone: state dropped
            self.assertNotIn("k", json.load(open(p)))

    def test_state_file_survives_between_processes(self):
        with tempfile.TemporaryDirectory() as d:
            p = str(Path(d) / "s.json")
            SA.judge("r", 100.0, 10.0, 1, path=p)
            self.assertEqual(SA.judge("r", 400.0, 310.0, 1, path=p), "SLOW-ABC running (cpu +300 s in 300 s)")


class Noprog(unittest.TestCase):
    def test_noprog_note_reads_the_container_cgroup(self):
        import noprog_watchdog as nw
        with tempfile.TemporaryDirectory() as d:
            pr, cg = Path(d) / "proc", Path(d) / "cg"
            cg.mkdir()
            (cg / "cgroup.procs").write_text("100\n101\n102\n")
            os.environ["OT_PROC_ROOT"], os.environ["OT_SLOW_ABC_FILE"] = str(pr), str(Path(d) / "s.json")
            try:
                fake_proc(pr, {100: (1, 0, 0, ["bash"]), 101: (100, 0, 0, ["yosys"]), 102: (101, 1000, 0, ["yosys-abc"])})
                self.assertIsNone(nw.slow_abc_note(str(cg), "k", 1000.0))                    # baseline
                fake_proc(pr, {102: (101, 1000 + 9000, 0, ["yosys-abc"])})
                self.assertEqual(nw.slow_abc_note(str(cg), "k", 1900.0), "SLOW-ABC running (cpu +90 s in 900 s)")
            finally:
                os.environ.pop("OT_PROC_ROOT", None)
                os.environ.pop("OT_SLOW_ABC_FILE", None)


class AP2(T.AP):
    """the hung-watch fake host, plus abc CPU from the probe"""
    abc = 0.0

    def sh(self, cmd, timeout=0, input=None):
        rc, out, err = super().sh(cmd, timeout, input)
        if input and "# HUNG_PROBE" in input and out.strip():
            got = json.loads(out)["HUNG_PROBE"]
            host = cmd[cmd.index("ControlPath=none") + 1] if "ControlPath=none" in cmd else "intel2"
            for v in got.values():
                v["abc"], v["abc_pids"] = (self.abc, 1) if host == "epyc9" and self.abc else (0.0, 0)
            out = json.dumps({"HUNG_PROBE": got}) + "\n"
        return rc, out, err


class Wired(unittest.TestCase):
    def setUp(self):
        self._f = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
        self._f.close()
        os.unlink(self._f.name)
        os.environ["OT_SLOW_ABC_FILE"] = self._f.name

    def tearDown(self):
        os.environ.pop("OT_SLOW_ABC_FILE", None)
        if os.path.exists(self._f.name):
            os.unlink(self._f.name)

    def scan(self, d, st, now, cpu, abc):
        ap = AP2(cpu=cpu)
        ap.abc = abc
        marks = {}
        out = KW.reap_dead_scan(ap, T.CFG, st, now=now, watch_out=marks)
        if "a" in marks and "hung_watch" not in st["items"]["a"]:
            st["items"]["a"]["hung_watch"] = marks["a"]          # what reap_dead stores after a pass
        return ap, out

    def test_slow_abc_is_running_not_hang_and_never_cancels(self):
        with tempfile.TemporaryDirectory() as d:
            rec = T.silent_rec(d, 150)
            rec["stage"] = "place"                                     # the wave's label for a row whose job is 1_2_yosys
            st = {"items": {"a": rec}}
            now = time.time()
            self.scan(d, st, now, 1000.0, 0.0)                         # first sample: the CPU mark
            rec["hung_watch"] = dict(rec.get("hung_watch") or {}, cpu=1.0, t=now)
            # without abc the hang rule fires on the same row (the 11-29 cancels): report
            _, out0 = self.scan(d, st, now + 140 * 60, 9000.0, 0.0)
            self.assertTrue(any(k == "HANG-REPORT" for _, k, _w in out0), out0)
            self.scan(d, st, now + 140 * 60 + 30, 9050.0, 100.0)       # abc baseline
            # with abc CPU growing between the samples: SILENT SLOW-ABC, no HANG-REPORT / HUNG / POST6H
            rec.pop("hang_reported", None)
            _, out1 = self.scan(d, st, now + 141 * 60 + 30, 9100.0, 8400.0)
            self.assertEqual([k for _, k, _w in out1], ["SILENT"], out1)
            self.assertIn("SLOW-ABC running (cpu +", out1[0][2])
            # a row already HANG-reported on a frozen log is not cancelled while abc keeps gaining CPU
            rec["hang_reported"] = [now, 0.0]
            _, out2 = self.scan(d, st, now + 300 * 60, 20000.0, 20000.0)
            self.assertNotIn("HUNG", [k for _, k, _w in out2])
            self.assertEqual(out2[0][1], "SILENT")

    def test_no_abc_growth_keeps_the_old_verdicts(self):
        with tempfile.TemporaryDirectory() as d:
            rec = T.silent_rec(d, 400)
            st = {"items": {"a": rec}}
            now = time.time()
            self.scan(d, st, now, 500.0, 100.0)
            self.scan(d, st, now + 129 * 60, 510.0, 100.0)             # abc baseline, flat
            _, out = self.scan(d, st, now + 130 * 60, 520.0, 100.0)    # abc idle too: flat CPU is hung as before
            self.assertEqual([k for _, k, _w in out], ["HUNG"])


if __name__ == "__main__":
    unittest.main()
