"""KV-STRUCT-TOOLS 12-13: pg_strap_trim planning, Tcl rendering and the hard gates.  The OpenROAD integration test builds a
small database whose VSS M5 straps start at y 66.684 um with a VIA56 under the start (the real pv geometry), runs the
generated trim.tcl and stats.tcl, and gates the result; it is skipped only when no `openroad` binary is on PATH."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
import unittest.mock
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
        names = T.plan(d, T.sites_from_scan(SCAN), "post", engine="tcl")
        self.assertEqual(names, ["drc.tcl", "plan.json", "run.sh", "sites.txt", "stats.tcl", "trim.tcl"])
        self.assertIn("472836 66684 472860 66719", (d / "sites.txt").read_text())
        self.assertIn("-exit /work/stats.tcl", (d / "run.sh").read_text())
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


# ------------------------------------------------------------------ python engine on a synthetic in-memory database
class _Named:
    def __init__(self, name):
        self.name = name

    def getName(self):
        return self.name


class _Box:
    def __init__(self, sw, x0, y0, x1, y1, layer=None, via=None, shape="STRIPE"):
        self.sw, self.r, self.layer, self.via, self.shape = sw, (x0, y0, x1, y1), layer, via, shape

    def xMin(self):
        return self.r[0]

    def yMin(self):
        return self.r[1]

    def xMax(self):
        return self.r[2]

    def yMax(self):
        return self.r[3]

    def isVia(self):
        return self.via is not None

    def getTechVia(self):
        return self.via

    def getBlockVia(self):
        return None

    def getTechLayer(self):
        return self.layer

    def getWireShapeType(self):
        return self.shape


class _SWire:
    def __init__(self):
        self.boxes = []

    def getWires(self):
        return list(self.boxes)


class _Net(_Named):
    def __init__(self, name):
        super().__init__(name)
        self.sws = [_SWire()]

    def getSWires(self):
        return list(self.sws)


class _Inst:
    def __init__(self, x, y):
        self.o = (x, y)

    def getOrigin(self):
        return list(self.o)


class _Block:
    def __init__(self, nets, insts=()):
        self.nets, self.insts = nets, list(insts)

    def getNets(self):
        return list(self.nets)

    def getInsts(self):
        return list(self.insts)

    def findNet(self, name):
        return next((n for n in self.nets if n.getName() == name), None)


class FakeOdb:
    """The slice of the OpenROAD `odb` python module the engine uses; read_db / write_db go through `self.files`."""

    def __init__(self):
        self.files = {}
        fake = self

        class dbDatabase:
            @staticmethod
            def create():
                return types.SimpleNamespace(block=None, getChip=lambda: types.SimpleNamespace(getBlock=lambda: fake._blk))
        self.dbDatabase = dbDatabase
        self._blk = None

    def read_db(self, db, path):
        self._blk = copy.deepcopy(self.files[path])

    def write_db(self, db, path):
        self.files[path] = copy.deepcopy(self._blk)

    @staticmethod
    def dbSBox_destroy(b):
        b.sw.boxes.remove(b)

    @staticmethod
    def dbSBox_create(sw, layer, x0, y0, x1, y1, shape):
        sw.boxes.append(_Box(sw, x0, y0, x1, y1, layer=layer, shape=shape))


M5, VIA = _Named("M5"), _Named("VIA56_3_2_66_58")


def fixture_block():
    """The Integration DEF in memory: three VSS M5 straps (two start at y 66684 with a VIA56 under the start, one at
    y 100000) and one VDD M5 strap."""
    vss, vdd = _Net("VSS"), _Net("VDD")
    sw = vss.sws[0]
    for x, y0 in ((472836, 66684), (477156, 66684), (481476, 100000)):
        sw.boxes.append(_Box(sw, x - 12, y0, x + 12, 1500000, layer=M5))
        sw.boxes.append(_Box(sw, x - 30, y0, x + 30, y0 + 228, via=VIA))
    vdd.sws[0].boxes.append(_Box(vdd.sws[0], 489988, 66684, 490012, 1500000, layer=M5))
    return _Block([vss, vdd])


class PythonEngine(unittest.TestCase):
    """Runs the generated strap_engine.py (the exact text plan() writes) against FakeOdb."""

    def run_engine(self, blk, sites, mode="trim"):
        d = Path(tempfile.mkdtemp())
        (d / "sites.txt").write_text("".join("%d %d %d %d\n" % s for s in sites))
        fake = FakeOdb()
        fake.files["/in/6_final.odb"] = blk
        out = []
        env = {"ST_MODE": mode, "ST_SITES": str(d / "sites.txt")}
        src = T.render_py_engine()
        g = {"__name__": "strap_engine"}
        old = sys.modules.get("odb"), sys.modules.get("openroad")
        sys.modules["odb"] = fake
        sys.modules["openroad"] = types.SimpleNamespace(get_db=fake.dbDatabase.create)
        try:
            with unittest.mock.patch.dict("os.environ", env, clear=True), \
                    unittest.mock.patch("builtins.print", lambda *a, **k: out.append(" ".join(map(str, a)))):
                exec(compile(src, "strap_engine.py", "exec"), g)
        finally:
            for name, mod in zip(("odb", "openroad"), old):
                if mod is None:
                    sys.modules.pop(name, None)
                else:
                    sys.modules[name] = mod
        return "\n".join(out) + "\n", fake.files.get("/out/trim.odb"), g

    def gate(self, before, after, log, mode="post"):
        d = Path(tempfile.mkdtemp()) / "u"
        d.mkdir()
        for k, v in {"trim.log": log, "stats_before.txt": T.census(before), "stats_after.txt": T.census(after),
                     "short_scan2.json": '{"shorts": 0}', "pg_conn.log": "PGCHK VERDICT PASS\n",
                     "drc_before.rpt": "", "drc_after.rpt": ""}.items():
            (d / k).write_text(v)
        return T.gate_dir(d, mode)

    def test_census_matches_tcl_stats(self):
        """SB / SA are the stats.tcl outputs of the Integration DEF before / after the two-site trim."""
        self.assertEqual(T.census(fixture_block()), SB)
        log, after, _ = self.run_engine(fixture_block(), T.sites_from_scan(SCAN))
        self.assertEqual(T.census(after), SA)
        self.assertEqual([ln for ln in log.splitlines() if "CAND" in ln or ln.startswith(("SITES", "TRIMMED"))],
                         GOOD_LOG.splitlines())

    def test_one_strap_over_two_sites_cuts_past_both(self):
        """KV-PV-STRAP 12-15: two shorts under one strap.  The strap starts past the higher site, its via goes, and both
        sites are credited (the Tcl engine credits only site 0 and reports site 1 SITE_UNMATCHED)."""
        sites = [(472830, 66684, 472836, 66719), (472840, 66684, 472846, 66760)]
        before = fixture_block()
        log, after, _ = self.run_engine(before, sites)
        self.assertIn("STRAPCAND 472824 66684 472848 1500000 new 66811 site 0 sites 0,1", log)
        self.assertIn("VIACAND VIA56_3_2_66_58 472806 66684 472866 66912 site 0 sites 0,1", log)
        self.assertIn("TRIMMED_STRAPS 1 DESTROYED_VIAS 1 SITES 2", log)
        self.assertNotIn("SITE_UNMATCHED", log)
        m5 = sorted(b.r for b in after.findNet("VSS").sws[0].boxes if not b.isVia())
        self.assertEqual(m5[0], (472824, 66811, 472848, 1500000))
        g = self.gate(before, after, log)
        self.assertEqual(g["GATE"], "PASS", g["reasons"])
        self.assertEqual((g["sites"], g["vias_destroyed"], g["straps_recreated"]), (2, 1, 1))

    def test_short_without_strap_reported_nothing_cut(self):
        before = fixture_block()
        log, after, _ = self.run_engine(before, [(900000, 66684, 900024, 66719)])
        self.assertIn("SITE_UNMATCHED 0 900000 66684 900024 66719", log)
        self.assertIn("TRIMMED_STRAPS 0 DESTROYED_VIAS 0 SITES 1", log)
        self.assertNotIn("CAND", log)
        self.assertEqual(T.census(after), T.census(before))
        g = self.gate(before, after, log)
        self.assertEqual(g["GATE"], "FAIL")
        self.assertIn("sites_unmatched 0", g["reasons"])

    def test_no_short_no_change(self):
        before = fixture_block()
        log, after, _ = self.run_engine(before, [])
        self.assertIn("TRIMMED_STRAPS 0 DESTROYED_VIAS 0 SITES 0", log)
        self.assertEqual(T.census(after), T.census(before))
        log, after, _ = self.run_engine(before, [(472836, 66684, 472860, 66719)], mode="dry")
        self.assertIsNone(after)                                   # dry never writes ...
        self.assertIn("DRY_STRAPS 1 DESTROYED_VIAS 1 SITES 1", log)
        self.assertNotIn("TRIMMED_STRAPS", log)                    # ... and never reads as a finished trim

    def test_strap_starting_outside_the_100nm_window_is_left(self):
        # site y0 101 nm above the strap start: Tcl rule sy0 - 100 <= yMin <= sy0 fails -> unmatched
        log, _, _ = self.run_engine(fixture_block(), [(472836, 66785, 472860, 66819)])
        self.assertIn("SITE_UNMATCHED 0", log)
        log, _, _ = self.run_engine(fixture_block(), [(472836, 66784, 472860, 66819)])   # exactly 100 nm: matched
        self.assertIn("STRAPCAND 472824 66684 472848 1500000 new 66870 site 0", log)

    def test_stats_mode(self):
        fake_dir = Path(tempfile.mkdtemp())
        fake = FakeOdb()
        fake.files["/x.odb"] = fixture_block()
        out = []
        T.engine_main(fake, {"ST_MODE": "stats", "ST_ODB": "/x.odb", "ST_OUT": str(fake_dir / "s.txt")},
                      dict(odb="/in/6_final.odb"), emit=out.append)
        self.assertEqual((fake_dir / "s.txt").read_text(), SB)
        with self.assertRaises(SystemExit):
            T.engine_main(fake, {"ST_MODE": "census"}, {}, emit=out.append)

    def test_plan_default_engine_is_python(self):
        d = Path(tempfile.mkdtemp()) / "u"
        names = T.plan(d, T.sites_from_scan(SCAN), "post")
        self.assertEqual(names, ["drc.tcl", "plan.json", "run.sh", "sites.txt", "strap_engine.py"])
        sh = (d / "run.sh").read_text()
        self.assertEqual(sh.count("-python -exit /work/strap_engine.py"), 3)          # stats before / after + trim
        self.assertIn("ST_MODE=trim", sh)
        self.assertNotIn("stats.tcl", sh)
        self.assertEqual(json.loads((d / "plan.json").read_text())["engine"], "python")
        compile((d / "strap_engine.py").read_text(), "strap_engine.py", "exec")
        d2 = Path(tempfile.mkdtemp())
        self.assertEqual(T.main(["plan", str(d2 / "k"), "--band", "66.684:66.719", "--engine", "tcl"]), 0)
        self.assertTrue((d2 / "k" / "trim.tcl").exists())


class GateMultiSite(unittest.TestCase):
    def test_one_via_covering_two_sites_passes_post_gate(self):
        """The post gate's one-via-per-site rule counts covered sites, not via lines (main: `vias 1 != sites 2`)."""
        log = ("SITES 2\nSTRAPCAND 472824 66684 472848 1500000 new 66811 site 0 sites 0,1\n"
               "VIACAND VIA56_3_2_66_58 472806 66684 472866 66912 site 0 sites 0,1\n"
               "TRIMMED_STRAPS 1 DESTROYED_VIAS 1 SITES 2\n")
        sa = SB.replace("VSS/M5\t3\t7596304", "VSS/M5\t3\t%d" % (7596304 + 66811 - 66684)).replace(
            "VIA56_3_2_66_58\t3\t3330356", "VIA56_3_2_66_58\t2\t%d" % (3330356 - (472806 + 66684 + 472866 + 66912)))
        g = T.gate_dir(Gate.work(None, **{"trim.log": log, "stats_after.txt": sa}))
        self.assertEqual(g["GATE"], "PASS", g["reasons"])
        # Tcl log: both vias on site 0 -> site 1 is not cleared
        g = T.gate_dir(Gate.work(None, **{"trim.log": GOOD_LOG.replace("site 1", "site 0")}))
        self.assertIn("via_site_cover_missing 1", g["reasons"])
        self.assertIn("strap_site_cover_missing 1", g["reasons"])
        # a via over sites 0,1 whose strap covers site 0 only: site 1's strap start never moved
        g = T.gate_dir(Gate.work(None, **{"trim.log": log.replace("site 0 sites 0,1\nVIACAND", "site 0\nVIACAND"),
                                          "stats_after.txt": sa}))
        self.assertEqual(g["reasons"], ["strap_site_cover_missing 1"])
        # one site under the vias of two straps: both straps move, site 0 is credited twice -> fine
        two = GOOD_LOG.replace("VIA56_3_2_66_58 477126 66684 477186 66912 site 1",
                               "VIA56_3_2_66_58 477126 66684 477186 66912 site 0 sites 0,1")
        self.assertEqual(T.gate_dir(Gate.work(None, **{"trim.log": two}))["GATE"], "PASS")
        # more vias than sites
        three = GOOD_LOG.replace("TRIMMED", "STRAPCAND 1 66684 2 1500000 new 66770 site 1\n"
                                 "VIACAND VIA56_3_2_66_58 1 66684 2 66912 site 1\nTRIMMED")
        self.assertIn("vias 3 > sites 2", T.gate_dir(Gate.work(None, **{"trim.log": three}))["reasons"])

    def test_unreadable_scan_fails_not_crashes(self):
        g = T.gate_dir(Gate.work(None, **{"short_scan2.json": '{"shorts": 0, "si'}))
        self.assertIn("scan_unreadable", g["reasons"])


@unittest.skipUnless(shutil.which("openroad"), "no openroad binary")
class Integration(unittest.TestCase):
    def run_or(self, w, tcl, env=None, python=False):
        import os
        e = dict(os.environ, **(env or {}))
        cmd = ["openroad", "-no_init"] + (["-python"] if python else []) + ["-exit", tcl]
        r = subprocess.run(cmd, cwd=w, env=e, capture_output=True, text=True, timeout=300)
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
        (w / "strap_engine.py").write_text(T.render_py_engine())
        return w

    def py(self, w, mode, odb, out):
        return self.run_or(w, "strap_engine.py", dict(ST_MODE=mode, ST_ODB=str(w / odb), ST_OUT=str(w / out),
                                                      ST_SITES=str(w / "sites.txt")), python=True)

    @staticmethod
    def cands(log):
        return [ln for ln in log.splitlines() if ln.startswith(("STRAPCAND", "VIACAND", "SITE_UNMATCHED", "TRIMMED"))]

    def test_tcl_block_via_and_missing_via(self):
        with tempfile.TemporaryDirectory() as td:
            w = Path(td)
            (w / "via.tcl").write_text(T.VIA_NAME_TCL + """
proc block {method} {if {$method eq "getBlockVia"} {return via}; return NULL}
proc via {method} {return VIA56_BLOCK}
proc missing {method} {return NULL}
puts "NAMES [pg_strap_via_name block] [pg_strap_via_name missing]"
exit
""")
            self.assertIn("NAMES VIA56_BLOCK ?", self.run_or(w, "via.tcl"))

    def test_tcl_never_calls_null_for_via_names(self):
        w = self.build(T.sites_from_scan(SCAN))
        # A caught "NULL getName" still triggers Tcl's expensive unknown-command lookup.
        # Supply a trap so that even a swallowed error is observable.
        trap = """set null_calls 0
proc NULL {args} {incr ::null_calls; error "called NULL"}
"""
        for script in ("stats.tcl", "trim.tcl"):
            src = (w / script).read_text()
            (w / script).write_text(trap + src.replace("\nexit\n", '\nputs "NULL_CALLS $null_calls"\nexit\n'))
            log = self.run_or(w, script, dict(ST_ODB=str(w / "6_final.odb"), ST_OUT=str(w / "stats.txt")))
            self.assertIn("NULL_CALLS 0", log)
        self.assertEqual((w / "stats.txt").read_text(), SB)

    def test_python_engine_equals_tcl_engine(self):
        """Same database, same sites: identical stats files before and after, identical candidate lines, and the Tcl
        engine's census of the python output equals its census of its own output."""
        for sites in (T.sites_from_scan(SCAN), T.band_sites(["66.684:66.719"]), [(900000, 66684, 900024, 66719)], []):
            w = self.build(sites)
            self.stats(w, "6_final.odb", "tcl_before.txt")
            self.py(w, "stats", "6_final.odb", "py_before.txt")
            self.assertEqual((w / "py_before.txt").read_text(), (w / "tcl_before.txt").read_text())
            tl = self.run_or(w, "trim.tcl")
            pl = self.py(w, "trim", "6_final.odb", "py_trim.odb")
            self.assertEqual(self.cands(pl), self.cands(tl), sites)
            self.stats(w, "trim.odb", "tcl_after.txt")
            self.stats(w, "py_trim.odb", "tcl_after_of_py.txt")
            self.py(w, "stats", "py_trim.odb", "py_after.txt")
            self.assertEqual((w / "tcl_after_of_py.txt").read_text(), (w / "tcl_after.txt").read_text())
            self.assertEqual((w / "py_after.txt").read_text(), (w / "tcl_after.txt").read_text())

    def test_two_sites_under_one_strap_python_cuts_tcl_leaves(self):
        """The one documented difference: Tcl credits site 0 only (new start 66770, still under site 1's top 66800, so
        the second short stays) and reports site 1 unmatched; python starts the strap past both (66851) and passes."""
        sites = [(472830, 66684, 472836, 66719), (472840, 66684, 472846, 66800)]
        w = self.build(sites)
        tl = self.run_or(w, "trim.tcl")
        self.assertIn("SITE_UNMATCHED 1", tl)
        self.assertIn("new 66770 site 0", tl)
        self.stats(w, "6_final.odb", "stats_before.txt")
        (w / "trim.log").write_text(self.py(w, "trim", "6_final.odb", "trim.odb"))
        self.assertIn("new 66851 site 0 sites 0,1", (w / "trim.log").read_text())
        self.stats(w, "trim.odb", "stats_after.txt")
        for k, v in {"pg_conn.log": "PGCHK VERDICT PASS\n", "short_scan2.json": '{"shorts": 0}', "drc_before.rpt": "",
                     "drc_after.rpt": ""}.items():
            (w / k).write_text(v)
        g = T.gate_dir(w, "post")
        self.assertEqual(g["GATE"], "PASS", g["reasons"])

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
