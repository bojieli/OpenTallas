"""KV-STRUCT-TOOLS 12-13: pg_strap_trim planning, Tcl rendering and the hard gates.  The OpenROAD integration test builds a
small database whose VSS M5 straps start at y 66.684 um with a VIA56 under the start (the real pv geometry), runs the
generated trim.tcl and stats.tcl, and gates the result; it is skipped only when no `openroad` binary is on PATH."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pg_strap_trim as T  # noqa: E402

SCAN = {"shorts": 2, "sites": [{"bbox_um": [472.836, 66.684, 472.86, 66.719]}, {"bbox_um": [477.156, 66.684, 477.18, 66.719]}]}
LEF = """VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
UNITS DATABASE MICRONS 1000 ; END UNITS
MANUFACTURINGGRID 0.001 ;
LAYER M5 TYPE ROUTING ; DIRECTION VERTICAL ; PITCH 0.048 ; WIDTH 0.024 ; SPACING 0.024 ; END M5
LAYER V5 TYPE CUT ; SPACING 0.05 ; WIDTH 0.05 ; END V5
LAYER M6 TYPE ROUTING ; DIRECTION HORIZONTAL ; PITCH 0.048 ; WIDTH 0.024 ; SPACING 0.024 ; END M6
VIA VIA56_3_2_66_58 DEFAULT
  LAYER M5 ; RECT -0.03 0 0.03 0.228 ;
  LAYER V5 ; RECT -0.025 0.01 0.025 0.06 ;
  LAYER M6 ; RECT -0.03 0 0.03 0.228 ;
END VIA56_3_2_66_58
END LIBRARY
"""
DEF = """VERSION 5.8 ;
DIVIDERCHAR "/" ;
BUSBITCHARS "[]" ;
DESIGN t ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 2000000 2000000 ) ;
SPECIALNETS 2 ;
- VSS + USE GROUND
  + ROUTED M5 24 + SHAPE STRIPE ( 472836 1500000 ) ( 472836 66684 ) VIA56_3_2_66_58
  NEW M5 24 + SHAPE STRIPE ( 477156 1500000 ) ( 477156 66684 ) VIA56_3_2_66_58
  NEW M5 24 + SHAPE STRIPE ( 481476 1500000 ) ( 481476 100000 ) VIA56_3_2_66_58 ;
- VDD + USE POWER
  + ROUTED M5 24 + SHAPE STRIPE ( 490000 1500000 ) ( 490000 66684 ) ;
END SPECIALNETS
END DESIGN
"""
GOOD_LOG = """SITES 2
STRAPCAND 472824 66684 472848 1500000 new 66770 site 0
VIACAND VIA56_3_2_66_58 472806 66684 472866 66912 site 0
STRAPCAND 477144 66684 477168 1500000 new 66770 site 1
VIACAND VIA56_3_2_66_58 477126 66684 477186 66912 site 1
TRIMMED_STRAPS 2 DESTROYED_VIAS 2 SITES 2
"""
SB = "INST 0 0 0\nNETS 2\nSB\tVDD/M5\t1\t2546684\nSB\tVSS/M5\t3\t7596304\nSB\tVSS/VIA56_3_2_66_58\t3\t3330356\n"
SA = "INST 0 0 0\nNETS 2\nSB\tVDD/M5\t1\t2546684\nSB\tVSS/M5\t3\t7596476\nSB\tVSS/VIA56_3_2_66_58\t1\t1163180\n"
RPT = "violation type: Short\n\tsrcs: net:a net:VSS\n\tbbox = (472.8360, 66.6840) - (472.8840, 66.7190) on Layer M5\n"


class Sites(unittest.TestCase):
    def test_scan_to_nm(self):
        self.assertEqual(T.sites_from_scan(SCAN)[0], (472836, 66684, 472860, 66719))
        self.assertEqual(T.bands_from_scan(SCAN), [(66684, 66719)])

    def test_truncated_scan_list_rejected(self):
        with self.assertRaises(ValueError):
            T.sites_from_scan({"shorts": 5, "sites": SCAN["sites"]})
        with self.assertRaises(ValueError):
            T.sites_from_scan({"sites": [{"x": 1}]})

    def test_bands(self):
        self.assertEqual(T.band_sites(["66.684:66.719"])[0][1:4:2], (66684, 66719))
        with self.assertRaises(ValueError):
            T.band_sites(["66.7:66.6"])


class Plan(unittest.TestCase):
    def test_plan_writes_kit_and_refuses_overwrite(self):
        d = Path(tempfile.mkdtemp()) / "u"
        names = T.plan(d, T.sites_from_scan(SCAN), "post")
        self.assertEqual(names, ["drc.tcl", "plan.json", "run.sh", "sites.txt", "stats.tcl", "trim.tcl"])
        self.assertIn("472836 66684 472860 66719", (d / "sites.txt").read_text())
        tcl = (d / "trim.tcl").read_text()
        self.assertIn("read_db /in/6_final.odb", tcl)
        self.assertIn("$sy1+51", tcl)
        self.assertIn("scan", (d / "run.sh").read_text())
        with self.assertRaises(FileExistsError):
            T.plan(d, T.sites_from_scan(SCAN), "post")

    def test_pre_mode_skips_scan_and_drc(self):
        d = Path(tempfile.mkdtemp()) / "u"
        T.plan(d, T.band_sites(["66.684:66.719"]), "pre")
        sh = (d / "run.sh").read_text()
        self.assertIn("5_1_grt.odb", sh)
        self.assertNotIn("odb_short_scan.py > ", sh)
        self.assertNotIn("drc_before", sh)
        self.assertIn("--mode pre", sh)

    def test_cli(self):
        d = Path(tempfile.mkdtemp())
        (d / "s.json").write_text(json.dumps(SCAN))
        self.assertEqual(T.main(["plan", str(d / "k"), "--scan-json", str(d / "s.json")]), 0)
        (d / "z.json").write_text(json.dumps({"shorts": 0, "sites": []}))
        self.assertEqual(T.main(["plan", str(d / "k2"), "--scan-json", str(d / "z.json")]), 2)


class Gate(unittest.TestCase):
    def work(self, **over):
        files = {"trim.log": GOOD_LOG, "stats_before.txt": SB, "stats_after.txt": SA,
                 "short_scan2.json": json.dumps({"shorts": 0}), "pg_conn.log": "PGCHK VERDICT PASS ok\n",
                 "drc_before.rpt": RPT, "drc_after.rpt": ""}
        files.update(over)
        d = Path(tempfile.mkdtemp()) / "u"
        d.mkdir()
        for k, v in files.items():
            if v is not None:
                (d / k).write_text(v)
        return d

    def test_pass(self):
        g = T.gate_dir(self.work())
        self.assertEqual(g["GATE"], "PASS", g["reasons"])
        self.assertEqual((g["drc_before"], g["drc_after"], g["drc_removed"]), (1, 0, 1))

    def test_each_hard_gate_trips(self):
        cases = {
            "shorts": (dict(**{"short_scan2.json": json.dumps({"shorts": 1})}), "shorts 1"),
            "pg": (dict(**{"pg_conn.log": "PGCHK VERDICT FAIL x\n"}), "pg_not_pass"),
            "pg_absent": (dict(**{"pg_conn.log": None}), "pg_not_pass"),
            "scan_absent": (dict(**{"short_scan2.json": None}), "scan_missing"),
            "new_drc": (dict(**{"drc_after.rpt": RPT.replace("472.8360", "500.0000")}), "drc_new_rows 1"),
            "drc_absent": (dict(**{"drc_after.rpt": None}), "drc_missing"),
            "unmatched": (dict(**{"trim.log": GOOD_LOG.replace("TRIMMED", "SITE_UNMATCHED 1 x\nTRIMMED")}), "sites_unmatched 1"),
            "unfinished": (dict(**{"trim.log": GOOD_LOG.split("TRIMMED")[0]}), "trim_not_finished"),
            "other_net": (dict(**{"stats_after.txt": SA.replace("VDD/M5\t1\t2546684", "VDD/M5\t1\t2546685")}),
                          "unexpected_change VDD/M5"),
            "m5_not_shifted": (dict(**{"stats_after.txt": SA.replace("7596476", "7596304")}), "m5_sum_delta"),
            "via_extra": (dict(**{"stats_after.txt": SA.replace("VIA56_3_2_66_58\t1\t1163180", "VIA56_3_2_66_58\t0\t0")}),
                          "via_count_delta"),
            "inst_moved": (dict(**{"stats_after.txt": SA.replace("INST 0 0 0", "INST 0 5 0")}), "INST_changed"),
            "stats_absent": (dict(**{"stats_before.txt": None}), "stats_missing"),
        }
        for name, (over, needle) in cases.items():
            g = T.gate_dir(self.work(**over))
            self.assertEqual(g["GATE"], "FAIL", name)
            self.assertTrue(any(needle in r for r in g["reasons"]), (name, g["reasons"]))

    def test_via_only_trim_rejected(self):
        """pv_v6e: via destroyed, strap start untouched -> the 7 shorts stay.  Two independent gates must reject it."""
        via_only = "".join(l for l in GOOD_LOG.splitlines(True) if not l.startswith("STRAPCAND")).replace(
            "TRIMMED_STRAPS 2", "TRIMMED_STRAPS 0")
        sa = SA.replace("7596476", "7596304")                          # M5 boxes unchanged, vias destroyed
        g = T.gate_dir(self.work(**{"trim.log": via_only, "stats_after.txt": sa,
                                    "short_scan2.json": json.dumps({"shorts": 2})}))
        self.assertEqual(g["GATE"], "FAIL")
        self.assertTrue(any(r.startswith("via_only_or_strap_missing") for r in g["reasons"]), g["reasons"])
        self.assertIn("shorts 2", g["reasons"])                        # the short-site re-scan gate alone also rejects it
        g = T.gate_dir(self.work(**{"trim.log": via_only, "stats_after.txt": sa}))   # even if the scan wrongly said 0
        self.assertEqual(g["GATE"], "FAIL")

    def test_pre_mode_needs_no_scan_or_drc(self):
        d = self.work(**{"short_scan2.json": None, "drc_before.rpt": None, "drc_after.rpt": None})
        self.assertEqual(T.gate_dir(d, "pre")["GATE"], "PASS")
        self.assertEqual(T.gate_dir(d, "post")["GATE"], "FAIL")
        d = self.work(**{"trim.log": "SITES 1\nTRIMMED_STRAPS 0 DESTROYED_VIAS 0 SITES 1\n", "stats_after.txt": SB})
        self.assertIn("pre_route_trim_changed_nothing", T.gate_dir(d, "pre")["reasons"])


@unittest.skipUnless(shutil.which("openroad"), "no openroad binary")
class Integration(unittest.TestCase):
    def run_or(self, w, tcl, env=None):
        import os
        e = dict(os.environ, **(env or {}))
        r = subprocess.run(["openroad", "-no_init", "-exit", tcl], cwd=w, env=e, capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout

    def build(self, sites):
        w = Path(tempfile.mkdtemp())
        (w / "t.lef").write_text(LEF)
        (w / "t.def").write_text(DEF)
        (w / "mk.tcl").write_text("read_lef t.lef\nread_def t.def\nwrite_db %s/6_final.odb\nexit\n" % w)
        self.run_or(w, "mk.tcl")
        (w / "sites.txt").write_text("".join("%d %d %d %d\n" % s for s in sites))
        tcl = T.render_trim_tcl().replace("/in/", str(w) + "/").replace("/work/", str(w) + "/").replace("/out/", str(w) + "/")
        (w / "trim.tcl").write_text(tcl)
        (w / "stats.tcl").write_text(T.STATS_TCL)
        return w

    def stats(self, w, db, out):
        self.run_or(w, "stats.tcl", dict(ST_ODB=str(w / db), ST_OUT=str(w / out)))

    def test_trim_and_gate_post_and_pre(self):
        for sites, mode in ((T.sites_from_scan(SCAN), "post"), (T.band_sites(["66.684:66.719"]), "pre")):
            w = self.build(sites)
            self.stats(w, "6_final.odb", "stats_before.txt")
            (w / "trim.log").write_text(self.run_or(w, "trim.tcl"))
            self.stats(w, "trim.odb", "stats_after.txt")
            (w / "pg_conn.log").write_text("PGCHK VERDICT PASS\n")
            (w / "short_scan2.json").write_text('{"shorts": 0}')
            (w / "drc_before.rpt").write_text("")
            (w / "drc_after.rpt").write_text("")
            g = T.gate_dir(w, mode)
            self.assertEqual(g["GATE"], "PASS", (mode, g["reasons"]))
            self.assertEqual(g["straps_recreated"], 2)          # the strap starting at y 100000 and the VDD strap are untouched
            self.assertEqual(g["vias_destroyed"], 2)

    def test_site_without_strap_is_unmatched(self):
        w = self.build([(900000, 66684, 900024, 66719)])
        self.stats(w, "6_final.odb", "stats_before.txt")
        (w / "trim.log").write_text(self.run_or(w, "trim.tcl"))
        self.stats(w, "trim.odb", "stats_after.txt")
        (w / "pg_conn.log").write_text("PGCHK VERDICT PASS\n")
        (w / "short_scan2.json").write_text('{"shorts": 0}')
        (w / "drc_before.rpt").write_text("")
        (w / "drc_after.rpt").write_text("")
        g = T.gate_dir(w, "post")
        self.assertEqual(g["GATE"], "FAIL")
        self.assertTrue(any("sites_unmatched" in r for r in g["reasons"]))


if __name__ == "__main__":
    unittest.main()
