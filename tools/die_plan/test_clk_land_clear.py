import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_clk_land_obs as A  # noqa: E402
import clk_land_clear as C  # noqa: E402


def core(inst, x, y, w, h, obs="M7", halo=2.16):
    return dict(inst=inst, module="m_" + inst, origin_um=[x, y], outline_um=[w, h], orient="R0", obs_max=obs, halo_um=halo,
                lef="physical/none/%s.lef" % inst)


def plan(tap=(400.0, 400.0), relay=None, reserved=None, obs="M7"):
    t = dict(outline_um=[600.0, 600.0], hard_cores=[core("u_cap", 50, 50, 300, 300, obs)],
             clock=dict(taps=[dict(name="u_cap.ck", kind="core", xy=list(tap)), dict(name="clk_t1", xy=[500.0, 500.0])],
                        added_taps=[dict(name="clk_t2", xy=[10.0, 10.0])], reserved_sites_um=reserved or []),
             relay_sites=relay or {})
    return dict(die=dict(name="d", outline_um=[1000, 1000], reach_um=405, layer_budget={"partition_signal_max": "M7"}),
                partition_types={"t": t}, partitions=[], ports=[], lanes=[])


class T(unittest.TestCase):
    def test_flag_absent_apply_not_called_and_types_shared(self):
        import schema
        raw = plan()
        P = schema.Plan(raw)
        self.assertIs(P.types, raw["partition_types"])
        self.assertEqual(P.clk_land_clear_ledger, [])

    def test_hook_moves_tap_out_of_obstructing_core(self):
        import schema
        raw = plan(tap=(100.0, 200.0))
        raw["clk_land_clear"] = {"enable": 1}
        snap = json.dumps(raw, sort_keys=True)
        P = schema.Plan(raw)
        self.assertEqual(json.dumps(raw, sort_keys=True), snap)               # raw untouched
        x, y = P.types["t"]["clock"]["taps"][0]["xy"]
        self.assertFalse(50 < x < 350 and 50 < y < 350)
        self.assertEqual(P.types["t"]["clock"]["taps"][1]["xy"], [500.0, 500.0])   # clear tap unchanged
        self.assertEqual(A.counts(dict(raw, partition_types=P.types)), {})
        self.assertEqual(len(P.clk_land_clear_ledger), 1)

    def test_low_obs_core_is_not_a_hit(self):
        raw = plan(tap=(100.0, 200.0), obs="M4")
        self.assertEqual(A.counts(raw), {})

    def test_edge_pin_not_a_hit(self):
        self.assertEqual(A.counts(plan(tap=(50.2, 200.0))), {})

    def test_relay_body_moves_no_stack(self):
        raw = plan(relay={"a": [100.0, 200.0], "b": [100.0, 200.0], "c": [10, 10]})
        self.assertEqual(A.counts(raw)["t"]["by_cls"]["relay"]["body"], 2)
        types = copy.deepcopy(raw["partition_types"])
        C.apply(types, dict(raw, clk_land_clear={"enable": 1}))
        r = types["t"]["relay_sites"]
        self.assertEqual(r["c"], [10, 10])
        self.assertGreaterEqual(max(abs(r["a"][0] - r["b"][0]), abs(r["a"][1] - r["b"][1])), 0.5)
        self.assertEqual(A.counts(dict(raw, partition_types=types)), {})

    def test_relay_halo_only_is_ignored(self):
        self.assertEqual(A.counts(plan(relay={"a": [351.0, 200.0]})), {})

    def test_reserved_rect_in_halo_moves_with_stack(self):
        rect = [351.0, 200.0, 353.16, 201.35]
        raw = plan(reserved=[dict(rect_um=rect, kind="die_clock_tree", route_layers="M1-M2", stack_layers="M3-M7", stack_um=[rect])])
        self.assertEqual(A.counts(raw)["t"]["by_cls"]["reserved"]["halo"], 1)
        types = copy.deepcopy(raw["partition_types"])
        led = C.apply(types, dict(raw, clk_land_clear={"enable": 1}))
        e = types["t"]["clock"]["reserved_sites_um"][0]
        self.assertEqual(e["stack_um"][0], e["rect_um"])
        self.assertEqual(A.counts(dict(raw, partition_types=types)), {})
        self.assertEqual(len(led), 1)

    def test_apply_noop_keeps_objects(self):
        raw = plan(tap=(400.0, 400.0))
        types = dict(raw["partition_types"])
        before = types["t"]
        self.assertEqual(C.apply(types, dict(raw, clk_land_clear={"enable": 1})), [])
        self.assertIs(types["t"], before)

    def test_types_option_limits_scope(self):
        raw = plan(tap=(100.0, 200.0))
        types = copy.deepcopy(raw["partition_types"])
        self.assertEqual(C.apply(types, dict(raw, clk_land_clear={"enable": 1, "types": ["other"]})), [])
        self.assertEqual(types["t"]["clock"]["taps"][0]["xy"], [100.0, 200.0])

    def test_schema_registers_flag(self):
        import schema
        base = plan()
        e0 = set(schema.validate_structure(base))
        for v in ({"enable": 1}, {"enable": True, "types": ["t"], "classes": ["tap", "relay"], "clear_um": 2.0, "max_move_um": 60}):
            self.assertEqual(set(schema.validate_structure(dict(base, clk_land_clear=v))) - e0, set())
        bad = set(schema.validate_structure(dict(base, clk_land_clear={"enable": 1, "bogus": 1}))) - e0
        self.assertTrue(bad and all("clk_land_clear" in m or "bogus" in m for m in bad), bad)
        self.assertEqual({m for m in e0 if "clk_land_clear" in m}, set())

    def test_unmovable_is_reported(self):
        raw = plan(tap=(100.0, 200.0))
        raw["clk_land_clear"] = {"enable": 1, "max_move_um": 5}
        types = copy.deepcopy(raw["partition_types"])
        led = C.apply(types, raw)
        self.assertIsNone(led[0]["new"])



class TreeRoot(unittest.TestCase):
    """C-CLK-LAND-OBS 11-27 (QC-INT-R3 15:52): a CLI row run inside a gate / compose reads the tree it works on, never the rt."""
    def setUp(self):
        import tempfile
        self.td = Path(tempfile.mkdtemp(prefix="clc-tree-"))
        self.tree = self.td / "tree"
        (self.tree / "physical" / "none").mkdir(parents=True)
        # the tree's LEF says the core only reaches M3: the M7 entry via stack is clear, so the tap must NOT move
        (self.tree / "physical" / "none" / "u_cap.lef").write_text("MACRO m_u_cap\n OBS\n  LAYER M3 ;\n END\nEND m_u_cap\n")
        self.scratch = self.td / "scratch"
        self.scratch.mkdir()

    def _plan(self, where):
        f = where / "plan.json"
        f.write_text(json.dumps(plan(tap=(100.0, 200.0))))
        return f

    def test_resolve_prefers_rt_then_env_then_cwd_tree(self):
        self.assertEqual(C.resolve_tree(str(self.tree), None, cwd=str(self.scratch), env={}), self.tree.resolve())
        self.assertEqual(C.resolve_tree(None, None, cwd=str(self.scratch), env={"OT_REPO_ROOT": str(self.tree)}), self.tree.resolve())
        self.assertEqual(C.resolve_tree(None, str(self._plan(self.scratch)), cwd=str(self.tree), env={}), self.tree.resolve())

    def test_no_tree_fails(self):
        with self.assertRaises(C.TreeAmbiguous):
            C.resolve_tree(None, str(self._plan(self.scratch)), cwd=str(self.scratch), env={})

    def test_cwd_and_plan_trees_disagree_fails(self):
        other = self.td / "other"
        (other / "physical" / "x").mkdir(parents=True)
        pf = self._plan(other / "physical" / "x")
        with self.assertRaises(C.TreeAmbiguous):
            C.resolve_tree(None, str(pf), cwd=str(self.tree), env={})

    def test_cli_without_tree_exits_2(self):
        import os
        pf = self._plan(self.scratch)
        old, oenv = os.getcwd(), os.environ.pop("OT_REPO_ROOT", None)
        try:
            os.chdir(self.scratch)
            rc = C.main([str(pf), "-o", str(self.scratch / "o.json"), "--ledger", str(self.scratch / "l.json"), "--no-pinclear"])
        finally:
            os.chdir(old)
            if oenv is not None:
                os.environ["OT_REPO_ROOT"] = oenv
        self.assertEqual(rc, 2)
        self.assertFalse((self.scratch / "o.json").exists())

    def test_cli_reads_the_cwd_tree_lef_only(self):
        import os
        pf = self._plan(self.scratch)
        old, oenv = os.getcwd(), os.environ.pop("OT_REPO_ROOT", None)
        try:
            os.chdir(self.tree)
            rc = C.main([str(pf), "-o", str(self.scratch / "o.json"), "--ledger", str(self.scratch / "l.json"), "--no-pinclear"])
        finally:
            os.chdir(old)
            if oenv is not None:
                os.environ["OT_REPO_ROOT"] = oenv
        self.assertEqual(rc, 0)
        led = json.loads((self.scratch / "l.json").read_text())
        self.assertEqual([r for r in led["rows"] if r.get("cls") == "tap"], [], led)   # M3-only core: no spurious tap move

    def test_strict_root_uses_only_that_root(self):
        seen = {}
        orig = A.classify

        def spy(t, top, roots):
            seen["roots"] = list(roots)
            return orig(t, top, roots)
        A.classify = spy
        try:
            raw = plan(tap=(100.0, 200.0))
            C.apply(dict(raw["partition_types"]), raw, str(self.scratch / "plan.json"), root=str(self.tree), strict_root=True)
        finally:
            A.classify = orig
        self.assertEqual(seen["roots"], [self.tree])

class TrackOffset(unittest.TestCase):
    """hard_cores[].track_offset_um: body / halo are judged on the PLACED rect (origin + offset).  Core origin (50, 50) 300 x 300,
    offset (-40, -30) -> placed (10, 20)-(310, 320); (50, 50)-(350, 350) is the rect the offset-less test used."""
    PLACED = (10.0, 20.0, 310.0, 320.0)
    ONLY_ORIGIN = [330.0, 200.0]      # inside the offset-less rect, clear of the placed macro
    ONLY_PLACED = [30.0, 200.0]       # inside the placed macro, outside the offset-less rect

    def _plan(self, **kw):
        raw = plan(**kw)
        raw["partition_types"]["t"]["hard_cores"][0]["track_offset_um"] = [-40.0, -30.0]
        return raw

    def _clear(self, raw):
        types = copy.deepcopy(raw["partition_types"])
        led = C.apply(types, dict(raw, clk_land_clear={"enable": 1}))
        return types["t"], led

    def test_macros_are_placed_rects(self):
        m = A.macros(self._plan()["partition_types"]["t"], 7)[0]
        self.assertEqual(m[:4], self.PLACED)
        self.assertEqual(m[7][1:3], self.PLACED[:2])

    def test_content_of_a_hard_core_is_not_a_second_macro(self):
        t = self._plan()["partition_types"]["t"]
        t["contents"] = [dict(t["hard_cores"][0], track_offset_um=None),
                         dict(inst="u_x", module="m", origin_um=[400, 400], outline_um=[10, 10], lef="x.lef")]
        self.assertEqual([m[5] for m in A.macros(t, 7)], ["u_cap", "u_x"])

    def test_clean_site_is_not_flagged_or_moved(self):
        raw = self._plan(relay={"a": list(self.ONLY_ORIGIN)}, tap=tuple(self.ONLY_ORIGIN))
        self.assertEqual(A.counts(raw), {})
        t, led = self._clear(raw)
        self.assertEqual(led, [])
        self.assertEqual(t["relay_sites"]["a"], self.ONLY_ORIGIN)
        self.assertEqual(t["clock"]["taps"][0]["xy"], self.ONLY_ORIGIN)

    def test_real_hit_is_found_and_moved_clear_of_the_placed_rect(self):
        raw = self._plan(relay={"a": list(self.ONLY_PLACED)}, tap=(30.0, 100.0))
        self.assertEqual(A.counts(raw)["t"]["n"], 2)
        t, led = self._clear(raw)
        self.assertEqual({r["cls"] for r in led if r["new"] is not None}, {"relay", "tap"})
        x0, y0, x1, y1 = self.PLACED
        for p in (t["relay_sites"]["a"], t["clock"]["taps"][0]["xy"]):
            self.assertFalse(x0 - 2.16 < p[0] < x1 + 2.16 and y0 - 2.16 < p[1] < y1 + 2.16, p)

    def test_reserved_rect_moves_off_the_placed_halo(self):
        rect = [310.5, 200.0, 312.66, 201.35]      # in the placed halo, deep inside the offset-less body
        raw = self._plan(reserved=[dict(rect_um=rect, kind="die_clock_tree", route_layers="M1-M2", stack_layers="M3-M7", stack_um=[rect])])
        self.assertEqual(A.counts(raw)["t"]["by_cls"]["reserved"], {"body": 0, "halo": 1})
        t, led = self._clear(raw)
        e = t["clock"]["reserved_sites_um"][0]
        self.assertLess(led[0]["move_um"], 5.0)
        self.assertGreaterEqual(e["rect_um"][0], 310.0 + 2.16)
        self.assertEqual(e["stack_um"][0], e["rect_um"])

    def test_clksite_points_cores_are_placed(self):
        import clksite_points as CP
        self.assertEqual(CP._cores(self._plan()["partition_types"]["t"]), [self.PLACED])


class TapSpacing(unittest.TestCase):
    def test_moved_taps_keep_tap_clear_box_spacing(self):
        # PROP-CLKLAND: a moved tap meets the bind explicit-tap rule: >= tap_clear (8.64) from the outline, macros and other taps
        raw = plan(tap=(100.0, 200.0))
        t = raw["partition_types"]["t"]
        t["clock"]["added_taps"] = [dict(name="clk_t2", xy=[100.0, 205.0]), dict(name="clk_t3", xy=[100.0, 210.0])]
        types = copy.deepcopy(raw["partition_types"])
        C.apply(types, dict(raw, clk_land_clear={"enable": 1}))
        ck = types["t"]["clock"]
        pts = [tuple(p["xy"]) for p in ck["taps"] + ck["added_taps"]]
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                self.assertFalse(abs(pts[a][0] - pts[b][0]) < 8.64 - 1e-6 and abs(pts[a][1] - pts[b][1]) < 8.64 - 1e-6, (pts[a], pts[b]))
        for x, y in pts:
            self.assertTrue(8.64 - 1e-6 <= x <= 600 - 8.64 + 1e-6 and 8.64 - 1e-6 <= y <= 600 - 8.64 + 1e-6, (x, y))


if __name__ == "__main__":
    unittest.main()
