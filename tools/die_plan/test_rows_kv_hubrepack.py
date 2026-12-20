#!/usr/bin/env python3
"""tests of rows_kv_hubrepack.py: channel solver, seat protection, buried-point re-site, designed moves (no plan data needed)."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hubrepack as R  # noqa: E402


def pins(name, face, n, w, h):
    out = []
    for i in range(n):
        s = (i + 0.5) / n
        x, y = {"W": (0.04, s * h), "E": (w - 0.04, s * h), "S": (s * w, 0.04), "N": (s * w, h - 0.04)}[face]
        out.append(dict(name=f"{name}[{i}]", x=x, y=y))
    return out


def make(root, gap=10.0, n=700, extra=None):
    (root / "a.json").write_text(json.dumps(pins("a", "E", n, 100, 100)))
    (root / "b.json").write_text(json.dumps(pins("b", "W", n, 100, 100)))
    t = dict(outline_um=[864.0, 864.0], clock={}, hard_cores=[
        dict(inst="a", outline_um=[103.68, 103.68], origin_um=[259.2, 259.2], pins_file="a.json"),
        dict(inst="b", outline_um=[103.68, 103.68], origin_um=[259.2 + 103.68 + gap, 259.2], pins_file="b.json")])
    t.update(extra or {})
    return t


class Solver(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        self.d.cleanup()

    def test_rule(self):
        self.assertEqual(R.req_um(1001), 150.0)
        self.assertEqual(R.req_um(64), 60.0)
        self.assertEqual(R.req_um(63), 30.0)

    def test_narrow_loaded_channel_opens_inside_outline(self):
        t = make(self.root)
        macros, rec = R.solve_type(t, "synthetic", self.root)
        self.assertEqual(rec["loaded_before"], 1)
        self.assertEqual(rec["loaded_after"], 0)
        self.assertEqual(rec["stuck"], [])
        self.assertEqual(t["outline_um"], [864.0, 864.0])
        for m in macros:
            self.assertTrue(0 <= m.x and m.x + m.w <= 864.0 and 0 <= m.y and m.y + m.h <= 864.0)
            self.assertAlmostEqual((m.x - m.x0) / R.G, round((m.x - m.x0) / R.G), places=6)

    def test_legal_type_does_not_move(self):
        t = make(self.root, gap=86.4, n=100)
        _m, rec = R.solve_type(t, "synthetic", self.root)
        self.assertEqual(rec["moves"], [])

    def test_solver_keeps_off_planned_seats(self):
        seats = {f"u_x/q[{i}]": [259.2 + 103.68 + 10 + 103.68 + 12.0 + i, 300.0] for i in range(60)}
        t = make(self.root, extra=dict(relay_sites=seats))
        macros, rec = R.solve_type(t, "synthetic", self.root)
        self.assertEqual(rec["loaded_after"], 0)
        for m in macros:
            x0, y0, x1, y1 = m.box()
            self.assertFalse([p for p in seats.values() if x0 < p[0] < x1 and y0 < p[1] < y1])

    def test_content_macro_moves_in_plan(self):
        t = make(self.root, gap=86.4, n=100)
        (self.root / "s.json").write_text(json.dumps(pins("s", "W", 100, 43.2, 43.2)))
        t["contents"] = [dict(inst="ram", lef="s.lef", pins_file="s.json", origin_um=[259.2, 366.0], outline_um=[43.2, 43.2])]
        macros, rec = R.solve_type(t, "synthetic", self.root)
        self.assertEqual(R.apply_content_moves(t, macros), 1)
        self.assertNotEqual(t["contents"][0]["origin_um"], [259.2, 366.0])


class SelfCheck(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        self.d.cleanup()

    def check(self, tn="kv3_hub_Wi", **kw):
        return R.self_check(dict(partition_types={tn: make(self.root, **kw)}), [tn], self.root)

    def test_demand_formula(self):
        self.assertAlmostEqual(R.demand_um(1791, True), 43.05, 1)
        self.assertAlmostEqual(R.demand_um(925, False), 35.04, 1)
        self.assertEqual(R.demand_um(5, True), 15.0)

    def test_channel_under_demand_fails_and_wide_one_passes(self):
        bad = self.check(gap=10.0, n=700)                      # 1,374 pins in the facing span: 33 um wanted
        self.assertEqual(list(bad), ["kv3_hub_Wi"])
        self.assertIn("channel a | b: 10.00 um, 1374 pins, demand 33.0 um", bad["kv3_hub_Wi"][0])
        R._PINCACHE.clear()
        self.assertEqual(self.check(gap=40.0, n=700), {})

    def test_reserved_site_on_a_macro_fails_and_beside_it_passes(self):
        on = dict(clock=dict(reserved_sites_um=[dict(kind="die_clock_tree", rect_um=[270.0, 270.0, 272.0, 271.0])]))
        bad = self.check(gap=200.0, extra=on)
        self.assertIn("kind die_clock_tree on macro a", bad["kv3_hub_Wi"][0])
        R._PINCACHE.clear()
        off = dict(clock=dict(reserved_sites_um=[dict(kind="die_clock_tree", rect_um=[100.0, 100.0, 102.0, 101.0])]))
        self.assertEqual(self.check(gap=200.0, extra=off), {})

    def test_other_types_are_not_judged(self):
        self.assertEqual(self.check(tn="kv3_hgi_v5", gap=10.0), {})


class SharedReservationCheck(unittest.TestCase):
    def macro(self, face="W", n=410):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        root = Path(d.name)
        R._PINCACHE.clear()
        (root / "a.json").write_text(json.dumps(pins("a", face, n, 100, 100)))
        t = dict(outline_um=[864.0, 864.0], clock={}, hard_cores=[dict(inst="a", outline_um=[103.68, 103.68], origin_um=[300.0, 300.0], pins_file="a.json")])
        return R.macros_of(t, root)[0]

    def test_footprint_and_pin_face_distance(self):
        m = self.macro("W")
        self.assertEqual(R.rect_vs_macro([310, 350, 312, 351], m), "footprint")
        self.assertEqual(R.rect_vs_macro([297, 350, 299, 351], m, 2.0), "pin face W")        # 1 um in front of the pin face
        self.assertEqual(R.rect_vs_macro([298.9, 350, 299.9, 351], m, 2.0), "pin face W")    # touching the 2 um limit side
        self.assertIsNone(R.rect_vs_macro([296, 350, 297.9, 351], m, 2.0))                   # 2.1 um in front: clear
        self.assertIsNone(R.rect_vs_macro([297, 350, 299, 351], m, 0.0))                     # access 0 = footprint only
        self.assertIsNone(R.rect_vs_macro([297, 100, 299, 101], m, 2.0))                     # beside the pin span, not in front of it
        self.assertIsNone(R.rect_vs_macro([404.2, 350, 406.0, 351], m, 2.0))                 # east face carries no pins: not a pin face

    def test_conflicts_cover_sites_islands_and_bays_and_filter_kinds(self):
        m = self.macro("W")
        t = dict(clock=dict(reserved_sites_um=[dict(kind="die_clock_tree", rect_um=[310, 350, 312, 351]),
                                               dict(kind="channel_keepout", rect_um=[310, 350, 312, 351]),
                                               dict(kind="die_clock_tree", rect_um=[10, 10, 12, 11])],
                            die_islands_um=[[310, 350, 312, 351]], die_bays_um=[[296.5, 350, 298.5, 351]]))
        got = R.reservation_conflicts(t, [m], 2.0)
        self.assertEqual(sorted((c["where"], c["index"]) for c in got), [("die_bays_um", 0), ("die_islands_um", 0), ("reserved_sites_um", 0), ("reserved_sites_um", 1)])
        only = R.reservation_conflicts(t, [m], 2.0, kinds=("die_clock_tree",))
        self.assertEqual(sorted((c["where"], c["index"]) for c in only), [("die_bays_um", 0), ("die_islands_um", 0), ("reserved_sites_um", 0)])


class FakeSR:
    @staticmethod
    def _project_out(pts, boxes, bounds):
        q = pts.copy()
        for i, (x, y) in enumerate(q):
            for bx0, by0, bx1, by1 in boxes:
                if bx0 < x < bx1 and by0 < y < by1:
                    q[i] = (bx1 + 0.01, y)
        return q


class Buried(unittest.TestCase):
    def test_points_and_reserved_rows_leave_every_macro(self):
        box = [(100.0, 100.0, 200.0, 200.0)]
        t = dict(outline_um=[500.0, 500.0], relay_sites={"u/q": [150.0, 150.0], "v/q": [50.0, 50.0]},
                 ft_slots=[dict(regs_um=[[120.0, 130.0]], bit_sites_um=[[[121.0, 130.0]]])],
                 clock=dict(reserved_sites_um=[dict(rect_um=[140.0, 140.0, 142.0, 150.0], stack_um=[[140.0, 140.0, 142.0, 141.0]])],
                            landing_contract=dict(collector_tree=dict(relays=[dict(xy=[199.0, 101.0])]))))
        n = R.resite_buried(FakeSR, t, box)
        self.assertEqual(n, {"relay_sites": 1, "ft_slots.regs": 1, "ft_slots.bit_sites": 1, "collector_tree": 1, "reserved_sites": 1})
        self.assertEqual(t["relay_sites"]["v/q"], [50.0, 50.0])
        self.assertGreater(t["relay_sites"]["u/q"][0], 200.0)
        row = t["clock"]["reserved_sites_um"][0]
        self.assertGreater(row["rect_um"][0], 200.0)
        self.assertAlmostEqual(row["stack_um"][0][0], row["rect_um"][0])      # the stack window moves with its row


class BitCellsAndPins(unittest.TestCase):
    def test_bit_cell_left_of_a_macro_is_resited_clear_of_it(self):
        t = dict(outline_um=[500.0, 500.0], ft_slots=[dict(regs_um=[], bit_sites_um=[[[99.5, 150.0]]])], clock={})
        n = R.resite_buried(FakeSR, t, [(100.0, 100.0, 200.0, 200.0)])
        self.assertEqual(n, {"ft_slots.bit_sites": 1})

    def test_ft_ends_come_from_an_r0_instance_of_a_replicated_type(self):
        plan = dict(partitions=[dict(name="a", type="x", orient="MY", origin_um=[900.0, 0.0]), dict(name="b", type="x", origin_um=[0.0, 1000.0])],
                    ports=[dict(window_um=[1010.0, 1012.0], dst=dict(part="b", bus="ft0_i")), dict(window_um=[1100.0, 1102.0], src=dict(part="b", bus="ft0_o"))])
        t = dict(outline_um=[300.0, 400.0], ft_slots=[dict(name="ft0", in_face="E", out_face="W")])
        self.assertEqual(R.ft_pin_ends(plan, "x", t), {0: ((300.0, 11.0), (0.0, 101.0))})


class FtWindows(unittest.TestCase):
    def test_a_slot_end_is_the_chain_end_not_the_face_centre(self):
        t = dict(outline_um=[1000.0, 800.0], ft_slots=[dict(name="ft6", in_face="N", out_face="S", regs_um=[[415.0, 800.0], [415.0, 300.0]]),
                                                       dict(name="ft7", in_face="E", out_face="W", in_window_um=[5.0, 7.0], regs_um=[[0.0, 20.0]])])
        added = R.inject_ft_windows(dict(), "x", t)
        self.assertEqual(added, [(0, "in_window_um"), (0, "out_window_um"), (1, "out_window_um")])
        self.assertEqual(t["ft_slots"][0]["out_window_um"], [415.0, 415.0])
        self.assertEqual(t["ft_slots"][1]["in_window_um"], [5.0, 7.0])
        self.assertEqual(t["ft_slots"][1]["out_window_um"], [20.0, 20.0])


class SpinePins(unittest.TestCase):
    def test_covered_spine_pins_get_distinct_sites_and_others_return_to_base(self):
        rows = [dict(name="a", layer="M7", sites_um=[[150.0, 150.0]]), dict(name="b", layer="M7", sites_um=[[150.0, 158.64]]),
                dict(name="c", layer="M7", sites_um=[[50.0, 50.0]])]
        t0 = dict(outline_um=[500.0, 500.0], reset_spine_pins=rows)
        t = json.loads(json.dumps(t0))
        for r in t["reset_spine_pins"]:
            r["sites_um"] = [[201.0, 150.0]]          # what the push-out did: all on one site
        n = R.reseat_spine_pins(t0, t, [(100.0, 100.0, 200.0, 200.0)])
        self.assertEqual(n, 2)
        sites = [tuple(r["sites_um"][0]) for r in t["reset_spine_pins"]]
        self.assertEqual(len(set(sites)), 3)
        self.assertEqual(sites[2], (50.0, 50.0))
        for x, y in sites[:2]:
            self.assertFalse(100.0 < x < 200.0 and 100.0 < y < 200.0)


class ChainSites(unittest.TestCase):
    def test_added_stages_get_sites_and_consistent_chains_are_left(self):
        t0 = dict(internal_stations=[dict(regs_um=[[10.0, 10.0], [20.0, 10.0]], bit_sites_um=[[[11.0, 10.0]], [[21.0, 10.0]]]),
                                     dict(regs_um=[[0.0, 0.0]], bit_sites_um=[[[1.0, 0.0]]])])
        t = json.loads(json.dumps(t0))
        t["internal_stations"][0]["regs_um"] = [[10.0, 50.0], [15.0, 50.0], [20.0, 50.0]]
        self.assertEqual(R.regen_chain_sites(t0, t), [0])
        s = t["internal_stations"][0]
        self.assertEqual(len(s["bit_sites_um"]), len(s["regs_um"]))
        for reg, bank in zip(s["regs_um"], s["bit_sites_um"]):
            self.assertAlmostEqual(bank[0][0] - reg[0], 1.0)
            self.assertAlmostEqual(bank[0][1], reg[1])
        self.assertEqual(t["internal_stations"][1], t0["internal_stations"][1])


class FakeRSConn:
    def __init__(self, conns, pins):
        self.REF_DIRS, self.conns, self.pins = [], conns, pins

    def load_conns(self, die_dir, path, plan_dir, refs):
        return self.conns

    def core_pins(self, h, die_dir, repo):
        return self.pins.get(h["inst"], [])


class Connectivity(unittest.TestCase):
    def plan(self, *insts):
        return dict(partition_types=dict(x=dict(hard_cores=[dict(inst=i, pins_file="pins/%s.json" % i) for i in insts])))

    def test_missing_pin_sidecar_is_fatal_and_names_it(self):
        rs = FakeRSConn(dict(x=dict(a=dict(o=["core:b"]))), dict(a=[("o", 0, 0)]))
        with self.assertRaises(SystemExit) as e:
            R.connectivity_check(rs, self.plan("a", "b"), ["x"], "die", "repo", "pdir")
        self.assertIn("pins/b.json", str(e.exception))

    def test_missing_core_conns_is_fatal(self):
        with self.assertRaises(SystemExit):
            R.connectivity_check(FakeRSConn({}, {}), self.plan("a"), ["x"], "die", "repo", "pdir")
        rs = FakeRSConn(dict(other={}), dict(a=[("o", 0, 0)]))
        with self.assertRaises(SystemExit) as e:
            R.connectivity_check(rs, self.plan("a"), ["x"], "die", "repo", "pdir")
        self.assertIn("no core_conns entry", str(e.exception))

    def test_found_and_landing_only_types_are_reported(self):
        rs = FakeRSConn(dict(x=dict(a=dict(o=["core:b", "bus:z"]))), dict(a=[("o", 0, 0)], b=[("i", 0, 0)], cl_1=[("d", 0, 0)]))
        got = R.connectivity_check(rs, self.plan("a", "b"), ["x"], "die", "repo", "pdir")
        self.assertEqual((got["x"]["connectivity_found"], got["x"]["links_seen"]), ("yes", 2))
        got = R.connectivity_check(FakeRSConn(dict(other={}), dict(cl_1=[("d", 0, 0)])), self.plan("cl_1"), ["x"], "die", "repo", "pdir")
        self.assertEqual(got["x"]["connectivity_found"], "no")


class PlanDir(unittest.TestCase):
    def test_a_later_row_in_a_chain_uses_the_trees_plan_of_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            por = root / "physical/die_plan/qwen_kvsys/plan_of_record"
            por.mkdir(parents=True)
            (por / "core_conns.json").write_text("{}")
            (root / "work").mkdir()
            self.assertEqual(R.plan_dir_of(root / "work/apply_0.json", root), por)
            self.assertEqual(R.plan_dir_of(por / "plan.json", root), por.resolve())
            self.assertEqual(R.plan_dir_of(root / "work/p.json", root / "nowhere"), (root / "work").resolve())


class PlanDirArg(unittest.TestCase):
    """a gate row's input sits in work/, the pin tables elsewhere"""
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        base = Path(self.d.name)
        self.side, self.work, self.tree = base / "side", base / "work", base / "tree"
        for p in (self.side, self.work, self.tree):
            p.mkdir()
        R._PINCACHE.clear()
        t = make(self.side)
        (self.work / "plan.json").write_text(json.dumps(dict(partition_types=dict(x=t))))
        (self.work / "mv.json").write_text(json.dumps(dict(x=dict(b=[86.4, 0.0]))))
        self.env = dict(KV_HUBREPACK_TARGETS=str(self.work / "mv.json"), KV_HUBREPACK_SOLVE_ONLY="1", OT_KVS_TOOLS=str(self.tree))

    def tearDown(self):
        R.PLAN_DIR[:] = []
        R.EXTRA_ROOTS[:] = []
        self.d.cleanup()

    def run_row(self, *extra):
        cwd = os.getcwd()
        os.environ.update(self.env)
        try:
            os.chdir(self.tree)
            return R.main([str(self.work / "plan.json"), str(self.work / "out.json"), str(self.work / "rep.json"), *extra])
        finally:
            os.chdir(cwd)
            for k in self.env:
                os.environ.pop(k, None)

    def test_without_the_argument_the_missing_pin_table_is_named(self):
        with self.assertRaises(SystemExit) as e:
            self.run_row()
        self.assertIn("referenced file(s) missing", str(e.exception))
        self.assertIn("x pins_file=a.json", str(e.exception))
        self.assertFalse((self.work / "out.json").exists())

    def test_plan_dir_resolves_them(self):
        self.assertEqual(self.run_row("--plan-dir", str(self.side)), 0)
        self.assertTrue((self.work / "out.json").exists())
        self.assertTrue(list(self.side.glob("*_hubrepack_in.json")))

    def test_one_missing_file_with_plan_dir_stops_the_row(self):
        (self.side / "b.json").unlink()
        with self.assertRaises(SystemExit) as e:
            self.run_row("--plan-dir=%s" % self.side)
        self.assertIn("x pins_file=b.json", str(e.exception))

    def test_bad_arguments_are_refused(self):
        for extra in (("--plan-dir", str(self.work / "nope")), ("--plan-dir",), ("--plandir", "x")):
            with self.assertRaises(SystemExit):
                self.run_row(*extra)


class BinsDir(unittest.TestCase):
    def test_bins_stay_in_the_tree_as_a_relative_path(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "tree"
            por = root / "physical/die_plan/qwen_kvsys/plan_of_record"
            por.mkdir(parents=True)
            got = R.bins_dir_for(por, Path(d) / "gate/work/out.json", root)
            self.assertEqual(got, "physical/die_plan/qwen_kvsys/plan_of_record/street_rule_bins")
            out = Path(d) / "work" / "out.json"
            self.assertEqual(R.bins_dir_for(Path(d) / "side", out, root), str(out.resolve().parent / "street_rule_bins"))


class BinsRelative(unittest.TestCase):
    def test_absolute_paths_inside_the_tree_become_relative_others_stay(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "tree"
            root.mkdir()
            inside, outside = str(root.resolve() / "por/street_rule_bins/a__1.json"), str(Path(d).resolve() / "work/b.json")
            plan = dict(partition_types=dict(a=dict(clock=dict(sink_bins_file=inside)), b=dict(clock=dict(sink_bins_file=outside)),
                                             c=dict(clock=dict(sink_bins_file="por/sink_bins/c.json")), d=dict(clock={})))
            got = R.relativize_bins(plan, ["a", "b", "c", "d"], root)
            self.assertEqual(got, dict(a="por/street_rule_bins/a__1.json"))
            self.assertEqual([plan["partition_types"][t]["clock"].get("sink_bins_file") for t in "abcd"],
                             ["por/street_rule_bins/a__1.json", outside, "por/sink_bins/c.json", None])


class DesignedMoves(unittest.TestCase):
    def test_targets_env_replaces_the_solver(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            R._PINCACHE.clear()
            t = make(root)
            (root / "plan.json").write_text(json.dumps(dict(partition_types=dict(x=t))))
            (root / "mv.json").write_text(json.dumps(dict(x=dict(b=[86.4, 0.0]))))
            env = dict(KV_HUBREPACK_TARGETS=str(root / "mv.json"), KV_HUBREPACK_SOLVE_ONLY="1", OT_KVS_TOOLS=str(root))
            cwd = os.getcwd()
            os.environ.update(env)
            try:
                os.chdir(root)
                R.main([str(root / "plan.json"), str(root / "out.json"), str(root / "rep.json")])
            finally:
                os.chdir(cwd)
                for k in env:
                    os.environ.pop(k, None)
            out = json.loads((root / "out.json").read_text())["partition_types"]["x"]
            self.assertAlmostEqual(out["hard_cores"][1]["origin_um"][0], t["hard_cores"][1]["origin_um"][0] + 86.4)
            self.assertEqual(out["outline_um"], [864.0, 864.0])




class StableTapNames(unittest.TestCase):
    """--stable-tap-names (KV-PV2NE 12-16): names frozen on the legalised output, covered taps re-sited, receipt read by tap_rebind"""

    def setUp(self):
        import types as _t
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        self.saved = sys.modules.get("schema")
        stub = _t.ModuleType("schema")

        class Plan:
            def __init__(self, raw, path=None):
                self.raw, self.types = raw, raw["partition_types"]
        stub.Plan = Plan
        stub.tap_grid = lambda P, tn: [(n, x, y) for n, x, y in P.raw["_test_taps"]]     # the pre-move density solve
        stub.type_tap_clear = lambda t: 8.64
        stub.bare_hard_single_tap = lambda t: False
        sys.modules["schema"] = stub

    def tearDown(self):
        if self.saved is None:
            sys.modules.pop("schema", None)
        else:
            sys.modules["schema"] = self.saved
        self.d.cleanup()

    def plans(self):
        t = dict(outline_um=[400.0, 400.0], clock=dict(tap_mode="density", added_taps=[dict(name="clk_t2", xy=[300.0, 300.0])]),
                 hard_cores=[dict(inst="m", outline_um=[50.0, 50.0], origin_um=[20.0, 20.0])])
        orig = {"partition_types": {"H": t}, "_test_taps": [["clk", 200.0, 200.0], ["clk_t1", 110.0, 40.0], ["clk_t2", 300.0, 300.0]]}
        out = json.loads(json.dumps(orig))
        out["partition_types"]["H"]["hard_cores"][0]["origin_um"] = [80.0, 20.0]       # the legaliser moved m over clk_t1
        out["partition_types"]["H"]["clock"]["added_taps"] = [dict(name="clk_t3", xy=[300.0, 300.0])]   # and renumbered
        return orig, out

    def test_flag_is_parsed_and_off_by_default(self):
        R.parse_args(["a", "b", "c"])
        self.assertEqual(R.STABLE_TAPS, [])
        R.parse_args(["a", "b", "c", "--stable-tap-names"])
        self.assertEqual(R.STABLE_TAPS, [True])
        R.parse_args(["a", "b", "c"])

    def test_names_frozen_only_covered_tap_moves_recipe_kept(self):
        import apply_hard_core_move_override as HC
        orig, out = self.plans()
        real = HC.freeze_taps
        HC.freeze_taps = lambda *a, **k: real(*a, **dict(k, validate=False))         # no placement helpers in a unit test
        try:
            freeze, bad = R.stable_tap_names(orig, out, str(self.root / "p.json"), ["H"], self.root)
        finally:
            HC.freeze_taps = real
        self.assertEqual(bad, [])
        ck = out["partition_types"]["H"]["clock"]
        rows = [p for p in ck["taps"] if p.get("kind") != "core"]
        self.assertEqual([r["name"] for r in rows], ["clk", "clk_t1", "clk_t2"])
        self.assertEqual(rows[0]["xy"], [200.0, 200.0])
        self.assertEqual(rows[2]["xy"], [300.0, 300.0])
        self.assertEqual(ck["tap_mode"], "explicit")
        self.assertEqual(ck["tap_recipe"], "density")
        self.assertNotIn("added_taps", ck)
        sm = freeze["H"]["site_moves"]
        self.assertEqual([m["name"] for m in sm], ["clk_t1"])
        x, y = sm[0]["to"]
        self.assertFalse(80.0 - 8.64 < x < 130.0 + 8.64 and 20.0 - 8.64 < y < 70.0 + 8.64)   # clear of the moved core
        self.assertLessEqual(abs(x - 110.0) + abs(y - 40.0), R.STABLE_TAP_RADIUS_UM)

    def test_a_tap_with_no_site_in_reach_refuses(self):
        import apply_hard_core_move_override as HC
        orig, out = self.plans()
        real = HC.freeze_taps
        HC.freeze_taps = lambda *a, **k: real(*a, **dict(k, validate=False, nearest_um=1.0))
        try:
            _freeze, bad = R.stable_tap_names(orig, out, str(self.root / "p.json"), ["H"], self.root)
        finally:
            HC.freeze_taps = real
        self.assertTrue(bad and "no legal site" in bad[0])

    def test_new_collector_reach_finding_refuses(self):
        import apply_hard_core_move_override as HC
        orig, out = self.plans()
        real_f, real_c = HC.freeze_taps, HC.collector_findings_new
        HC.freeze_taps = lambda *a, **k: real_f(*a, **dict(k, validate=False))
        HC.collector_findings_new = lambda t0, t1, tn: [dict(kind="edge", src="a", dst="b", hop_um=500.0, why="new")]
        try:
            _freeze, bad = R.stable_tap_names(orig, out, str(self.root / "p.json"), ["H"], self.root)
        finally:
            HC.freeze_taps, HC.collector_findings_new = real_f, real_c
        self.assertTrue(bad and "collector_reach edge" in bad[0])

    def test_receipt_binds_the_written_plan_and_tap_rebind_reads_its_site_moves(self):
        import hashlib
        import tap_rebind as TRB
        pin, pout = self.root / "in.json", self.root / "out.json"
        pin.write_text("{}")
        pout.write_text('{"x": 1}')
        sm = [dict(name="clk_t1", **{"from": [110.0, 40.0], "to": [140.0, 40.0]}, k=1)]
        R.write_receipt(str(pin), str(pout), str(self.root / "rep.json"), {"H": dict(mode="explicit", taps=3, site_moves=sm)})
        rc = json.loads((self.root / "out.json.receipt.json").read_text())
        self.assertEqual(rc["out_sha256"], hashlib.sha256(pout.read_bytes()).hexdigest())
        self.assertEqual(rc["plan_in_sha256"], hashlib.sha256(pin.read_bytes()).hexdigest())
        got = TRB.chain_site_moves(TRB.receipt_chain(str(pout)))
        self.assertEqual(got, {"H": {"clk_t1": ((110.0, 40.0), (140.0, 40.0))}})
        before = {"clk_t1": (110.0, 40.0)}
        self.assertEqual([x[0] for x in TRB.judge("H", before, {"clk_t1": (140.0, 40.0)}, [], {}, site_moves=got["H"])["site_moved"]],
                         ["clk_t1"])


class Finalize(unittest.TestCase):
    """finalize (COORD 12-16): the receipt binds the FINAL bytes; a caller edit after the row is re-judged before it is receipted"""

    def setUp(self):
        import types as _t
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        self.saved = sys.modules.get("schema")
        stub = _t.ModuleType("schema")

        class Plan:
            def __init__(self, raw, path=None):
                self.raw, self.types = raw, raw["partition_types"]

        def tap_grid(P, tn):
            ck = P.types[tn].get("clock") or {}
            if ck.get("tap_mode") == "explicit":
                return [(p["name"], p["xy"][0], p["xy"][1]) for p in ck["taps"] if p.get("kind") != "core"]
            return [(n, x, y) for n, x, y in P.raw["_test_taps"]]
        stub.Plan, stub.tap_grid = Plan, tap_grid
        stub.type_tap_clear = lambda t: 8.64
        sys.modules["schema"] = stub

    def tearDown(self):
        if self.saved is None:
            sys.modules.pop("schema", None)
        else:
            sys.modules["schema"] = self.saved
        self.d.cleanup()

    def write(self, moved_tap_to=(140.0, 40.0), core_x=80.0, names=("clk", "clk_t1")):
        base = {"_test_taps": [["clk", 200.0, 200.0], ["clk_t1", 110.0, 40.0]], "partition_types": {"H": dict(
            outline_um=[400.0, 400.0], clock=dict(tap_mode="density"),
            hard_cores=[dict(inst="m", outline_um=[50.0, 50.0], origin_um=[20.0, 20.0])])}}
        final = json.loads(json.dumps(base))
        t = final["partition_types"]["H"]
        t["hard_cores"][0]["origin_um"] = [core_x, 20.0]
        t["clock"] = dict(tap_mode="explicit", tap_recipe="density", tap_max_sinks=1500, taps=[
            dict(name=names[0], xy=[200.0, 200.0]), dict(name=names[1], xy=list(moved_tap_to))])
        pin, pout = self.root / "in.json", self.root / "out.json"
        pin.write_text(json.dumps(base))
        pout.write_text(json.dumps(final, indent=1) + "\n")
        return pin, pout

    def test_finalize_after_a_caller_edit_binds_the_final_bytes(self):
        import hashlib
        import tap_rebind as TRB
        pin, pout = self.write()
        R.finalize(str(pin), str(pout), None, ["H"])
        pout.write_text(pout.read_text().replace("\n", "\n ", 1))         # a caller re-indent after the row: receipt now stale
        self.assertIn("FAIL TAPREBIND-RECEIPT", TRB.receipt_mismatch(str(pout)))
        freeze, bad = R.finalize(str(pin), str(pout), None, ["H"])        # the caller's last write: finalize again
        self.assertEqual(bad, [])
        self.assertIsNone(TRB.receipt_mismatch(str(pout)))
        rc = json.loads((self.root / "out.json.receipt.json").read_text())
        self.assertEqual(rc["out_sha256"], hashlib.sha256(pout.read_bytes()).hexdigest())
        self.assertEqual(freeze["H"]["site_moves"], [{"name": "clk_t1", "from": [110.0, 40.0], "to": [140.0, 40.0]}])

    def test_finalize_refuses_renamed_taps_and_writes_no_receipt(self):
        pin, pout = self.write(names=("clk", "clk_t9"))
        _freeze, bad = R.finalize(str(pin), str(pout), None, ["H"])
        self.assertTrue(bad and "names" in bad[0])
        self.assertFalse((self.root / "out.json.receipt.json").exists())

    def test_finalize_refuses_a_tap_moved_off_no_moved_core(self):
        pin, pout = self.write(core_x=300.0)                               # m moved far away: clk_t1's old site is under no core
        _freeze, bad = R.finalize(str(pin), str(pout), None, ["H"])
        self.assertTrue(bad and "under no moved core" in bad[0])

    def test_finalize_cli(self):
        pin, pout = self.write()
        self.assertEqual(R.finalize_main([str(pin), str(pout), "--types", "H"]), 0)
        self.assertTrue((self.root / "out.json.receipt.json").exists())
        with self.assertRaises(SystemExit):
            R.finalize_main([str(pin)])

    def test_gate_has_no_receipt_finding_without_a_receipt(self):
        import tap_rebind as TRB
        _pin, pout = self.write()
        self.assertIsNone(TRB.receipt_mismatch(str(pout)))


class BandMovesAndReview(unittest.TestCase):
    """PR #65 review fixes + designed band moves (COORD option a)"""

    def typ(self):
        return dict(outline_um=[400.0, 400.0], hard_cores=[dict(inst="m", outline_um=[50.0, 50.0], origin_um=[100.0, 100.0])],
                    clock=dict(landing_contract=dict(bands=dict(
                        a=dict(rect_um=[160.0, 100.0, 200.0, 120.0]), b=dict(rects_um=[[260.0, 100.0, 300.0, 120.0]])))))

    def test_band_move_shifts_rects_and_is_recorded(self):
        t = self.typ()
        recs = R.apply_band_moves(t, {"a": [-25.92, 0.0], "b": [0.0, 30.0]})
        self.assertEqual(t["clock"]["landing_contract"]["bands"]["a"]["rect_um"], [134.08, 100.0, 174.08, 120.0])
        self.assertEqual(t["clock"]["landing_contract"]["bands"]["b"]["rects_um"], [[260.0, 130.0, 300.0, 150.0]])
        self.assertEqual([r["band"] for r in recs], ["a", "b"])

    def test_band_move_checks_outline_cores_and_other_bands(self):
        t0, t1 = self.typ(), self.typ()
        R.apply_band_moves(t1, {"a": [-25.92, 0.0]})                   # 134.08.. overlaps core m (100..150)
        cores = {"m": (100.0, 100.0, 150.0, 150.0)}
        self.assertTrue(any("hard core m" in x for x in R.band_move_findings(t0, t1, ["a"], cores)))
        t1 = self.typ()
        R.apply_band_moves(t1, {"a": [100.0, 0.0]})                    # 260.. overlaps band b
        self.assertTrue(any("band b" in x for x in R.band_move_findings(t0, t1, ["a"], cores)))
        t1 = self.typ()
        R.apply_band_moves(t1, {"a": [250.0, 0.0]})                    # 410.. leaves the outline
        self.assertTrue(any("outline" in x for x in R.band_move_findings(t0, t1, ["a"], cores)))
        t1 = self.typ()
        R.apply_band_moves(t1, {"a": [0.0, 100.0]})                    # a clean move
        self.assertEqual(R.band_move_findings(t0, t1, ["a"], cores), [])

    def test_moved_hard_ring_owns_only_its_single_footprint(self):
        t0, t1 = self.typ(), self.typ()
        band = t1["clock"]["landing_contract"]["bands"]["a"]
        band.update(hard_core="cl_a", instance="u_cland_a", rect_um=[200, 100, 240, 120])
        core = dict(inst="cl_a", physical_inst="u_bound.u_cland_a", origin_um=[200, 100], outline_um=[40, 20])
        t1["hard_cores"].append(core)
        cores = {"cl_a": [200, 100 + 1e-12, 240, 120]}

        def check():
            return R.band_move_findings(t0, t1, ["a"], cores)

        self.assertEqual(check(), [])
        for obj, field, value in [
            (band, "hard_core", None),
            (band, "instance", "u_cland_b"),
            (core, "physical_inst", "u_bound.u_cland_b"),
            (band, "rect_um", [200, 100, 240, 120.001]),
            (band, "rects_um", [band["rect_um"], [300, 300, 305, 305]]),
        ]:
            with self.subTest(field=field):
                saved = obj.copy()
                obj[field] = value
                self.assertTrue(any("hard core cl_a" in s for s in check()))
                obj.clear()
                obj.update(saved)
        core["inst"] = "foreign"
        self.assertTrue(any("hard core cl_a" in s for s in check()))
        core["inst"] = "cl_a"
        t1["hard_cores"].append(dict(core, inst="duplicate"))
        self.assertTrue(any("hard core cl_a" in s for s in check()))
        t1["hard_cores"].pop()
        cores["foreign"] = cores["cl_a"]
        self.assertTrue(any("hard core foreign" in s for s in check()))
        t1["clock"]["landing_contract"]["bands"]["b"]["rects_um"] = [band["rect_um"]]
        self.assertTrue(any("overlaps band b" in s for s in check()))

    def test_unknown_band_refuses(self):
        with self.assertRaises(SystemExit):
            R.apply_band_moves(self.typ(), {"nope": [1.0, 0.0]})

    def test_nearest_sites_bounded_in_phase_and_edge_first(self):
        import apply_hard_core_move_override as HC
        box = (100.0, 100.0, 150.0, 150.0)
        got = list(HC.nearest_sites(120.0, 110.0, 20.0, boxes=[box]))
        self.assertTrue(got and got[0][0] == 0)                          # an edge-of-box candidate comes first
        for _k, (x, y) in got:
            self.assertLessEqual(abs(x - 120.0) + abs(y - 110.0), 20.0 + 1e-6)
            for v, q in ((x - 120.0, HC.SITE_X), (y - 110.0, HC.SITE_Y)):           # whole sites / rows: the tap's own phase
                self.assertLess(abs(v / q - round(v / q)), 1e-3)
        self.assertLess(len(got), 2 * (20.0 / HC.NEAREST_RING_UM + 1) ** 2 + 10)

    def test_chain_site_moves_compose_oldest_first(self):
        import tap_rebind as TRB
        old = (Path("x.receipt.json"), {"report": {"type": "H", "tap_freeze": {"site_moves": [
            {"name": "t", "from": [0.0, 0.0], "to": [10.0, 0.0]}]}}})
        new = (Path("y.receipt.json"), {"tap_freeze": {"H": {"site_moves": [{"name": "t", "from": [10.0, 0.0], "to": [20.0, 0.0]}]}}})
        self.assertEqual(TRB.chain_site_moves([new, old]), {"H": {"t": ((0.0, 0.0), (20.0, 0.0))}})   # chain is newest first


class ReceiptGate(unittest.TestCase):
    def test_unreadable_or_stale_receipt_fails_the_gate(self):
        import tap_rebind as TRB
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "p.json"
            p.write_text("{}")
            Path(str(p) + ".receipt.json").write_text("{not json")
            self.assertIn("unreadable", TRB.receipt_mismatch(str(p)))
            Path(str(p) + ".receipt.json").write_text(json.dumps({"out_sha256": "0" * 64}))
            self.assertIn("FAIL TAPREBIND-RECEIPT", TRB.receipt_mismatch(str(p)))


if __name__ == "__main__":
    unittest.main()
