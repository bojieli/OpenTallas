#!/usr/bin/env python3
"""tests of rows_kv_hgiland.py on a synthetic hgi type: only landing macros move, flags clear, outline and head core unchanged."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hgiland as H  # noqa: E402
import rows_kv_hubrepack as R  # noqa: E402


def pins(face, n, w, h):
    out = []
    for i in range(n):
        s = (i + 0.5) / n
        x, y = {"W": (0.04, s * h), "E": (w - 0.04, s * h), "S": (s * w, 0.04), "N": (s * w, h - 0.04)}[face]
        out.append(dict(name=f"p[{i}]", x=x, y=y))
    return out


def make(root, gap=8.64, edge=9.92):
    (root / "head.json").write_text(json.dumps(pins("N", 600, 216.0, 216.0)))
    (root / "land.json").write_text(json.dumps(pins("S", 600, 90.0, 40.0)))
    (root / "top.json").write_text(json.dumps(pins("N", 550, 90.0, 40.0)))
    return dict(outline_um=[864.0, 864.0], clock={}, hard_cores=[
        dict(inst="head0_e0", outline_um=[216.0, 216.0], origin_um=[216.0, 86.4], pins_file="head.json"),
        dict(inst="cl_ft1_i", outline_um=[90.0, 40.0], origin_um=[259.2, 86.4 + 216.0 + gap], pins_file="land.json"),
        dict(inst="cl_ft2_i", outline_um=[90.0, 40.0], origin_um=[518.4, 864.0 - 40.0 - edge], pins_file="top.json")])


class Row(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        self.d.cleanup()

    def test_target_rule(self):
        self.assertEqual(H.target(100, 0), 15)
        self.assertEqual(H.target(1133, 1), 43)
        self.assertEqual(H.target(1807, 0), 44)

    def test_only_landing_macros_move_and_flags_clear(self):
        t = make(self.root)
        moves, before, after = H.solve(t, self.root)
        self.assertEqual(sorted(moves), ["cl_ft1_i", "cl_ft2_i"])
        self.assertEqual(len(before), 2)
        self.assertEqual(after, [])
        self.assertGreater(moves["cl_ft1_i"][1], 0)          # away from the head face
        self.assertLess(moves["cl_ft2_i"][1], 0)             # away from the outline
        for d in moves.values():
            for v in d:
                self.assertAlmostEqual(v / H.STEP, round(v / H.STEP), places=6)

    def test_pinch_opens_west_of_a_head_corner(self):
        t = make(self.root, gap=86.4, edge=86.4)
        (self.root / "ectl.json").write_text(json.dumps(pins("E", 1600, 43.2, 300.0)))
        t["hard_cores"].append(dict(inst="cl_i_ectl_Q_N_tN", outline_um=[43.2, 300.0], origin_um=[156.4, 280.0], pins_file="ectl.json"))
        moves, _before, after = H.solve(t, self.root)
        self.assertEqual(list(moves), ["cl_i_ectl_Q_N_tN"])
        self.assertGreaterEqual(216.0 - (156.4 + moves["cl_i_ectl_Q_N_tN"][0] + 43.2), H.PINCH_GAP)
        self.assertEqual(after, [])

    def test_row_writes_positions_and_keeps_outline_and_head(self):
        t = make(self.root)
        (self.root / "plan.json").write_text(json.dumps(dict(partition_types=dict(kv3_hgi_v4=t))))
        os.environ.update(KV_HGILAND_SOLVE_ONLY="1", OT_KVS_TOOLS=str(self.root))
        cwd = os.getcwd()
        try:
            os.chdir(self.root)
            H.main([str(self.root / "plan.json"), str(self.root / "out.json"), str(self.root / "rep.json")])
        finally:
            os.chdir(cwd)
            os.environ.pop("KV_HGILAND_SOLVE_ONLY", None)
            os.environ.pop("OT_KVS_TOOLS", None)
        out = json.loads((self.root / "out.json").read_text())["partition_types"]["kv3_hgi_v4"]
        self.assertEqual(out["outline_um"], t["outline_um"])
        self.assertEqual(out["hard_cores"][0]["origin_um"], t["hard_cores"][0]["origin_um"])
        self.assertNotEqual(out["hard_cores"][1]["origin_um"], t["hard_cores"][1]["origin_um"])
        self.assertIn("hgiland", json.loads((self.root / "rep.json").read_text()))
        self.assertNotIn("KV_HUBREPACK_TARGETS", os.environ)

    def test_plan_dir_argument_reaches_both_rows_and_missing_files_stop(self):
        side, work = self.root / "side", self.root / "work"
        side.mkdir()
        work.mkdir()
        t = make(side)
        (work / "plan.json").write_text(json.dumps(dict(partition_types=dict(kv3_hgi_v4=t))))
        args = [str(work / "plan.json"), str(work / "out.json"), str(work / "rep.json")]
        os.environ.update(KV_HGILAND_SOLVE_ONLY="1", OT_KVS_TOOLS=str(work))
        cwd = os.getcwd()
        try:
            os.chdir(work)
            with self.assertRaises(SystemExit) as e:
                H.main(args)
            self.assertIn("pins_file=head.json", str(e.exception))
            self.assertEqual(H.main(args + ["--plan-dir", str(side)]), 0)
        finally:
            os.chdir(cwd)
            os.environ.pop("KV_HGILAND_SOLVE_ONLY", None)
            os.environ.pop("OT_KVS_TOOLS", None)
            R.PLAN_DIR[:] = []
            R.EXTRA_ROOTS[:] = []
        self.assertTrue((work / "out.json").exists())


class Banks(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        self.d.cleanup()

    def test_bank_point_formulas(self):
        pts = H.bank_points(1560, dict(origin=[137.0, 1014.0], cols=40, dx=1.35, dy=4.59))
        self.assertEqual(pts[0], [137.0, 1014.0])
        self.assertEqual(pts[41], [round(137 + 1.35, 4), round(1014 + 4.59, 4)])
        self.assertEqual(len({tuple(p) for p in pts}), 1560)
        pts = H.bank_points(1560, dict(rect=[340.0, 968.0, 570.0, 986.0], pitch=1.35))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.assertGreaterEqual(min(xs), 340.0 - 0.054)  # one site of snap
        self.assertLessEqual(max(xs), 570.0 + 0.054)
        self.assertLessEqual(max(ys), 986.0 + 0.27)
        self.assertEqual(len({tuple(p) for p in pts}), 1560)

    def test_rect_bank_seats_lie_on_the_site_grid(self):
        for st in H.PARAMS[r"^kv3_hgi_v1__cl(141fc26e|42bc8b12)$"]["stations"][0]["stages"]:
            pts = H.bank_points(1560, st)
            self.assertEqual(len({tuple(p) for p in pts}), 1560)
            for x, y in pts:
                self.assertLess(abs((x - 4.32) / 0.054 - round((x - 4.32) / 0.054)), 1e-3)
                self.assertLess(abs((y - 4.32) / 0.27 - round((y - 4.32) / 0.27)), 1e-3)

    def test_parameters_are_per_type(self):
        for tn in ("kv3_hgi_v5", "kv3_hgi_v1__cl141fc26e", "kv3_hgi_v1__cl42bc8b12"):
            self.assertIsNotNone(H.params_of(tn))
        for tn in ("kv3_hgi_v4", "kv3_hgi_v3", "kv3_hgi", "kv3_hgi_v8"):
            self.assertIsNone(H.params_of(tn))

    def station_type(self, pts):
        t = make(self.root)
        t["internal_stations"] = [dict(conn="bus:i_ectl_Q_N_tN", bits=1560, from_um=[112.0, 700.0], to_um=[245.0, 120.0], regs_um=[pts])]
        return t

    def test_one_point_station_fails_in_a_parametrised_type_and_is_info_elsewhere(self):
        t = self.station_type([112.0, 640.0])
        strict = H.check_type(t, "kv3_hgi_v5", self.root, set(), True)
        self.assertTrue(any("not a rectangle" in x for x in strict))
        info = H.check_type(t, "kv3_hgi_v4", self.root, set(), False)
        self.assertTrue(info and all(x.startswith("INFO ") for x in info))

    def test_applied_bank_is_a_rectangle_off_macros_and_follows_the_flow(self):
        t = self.station_type([112.0, 640.0])
        p = dict(stations=[dict(conn="bus:i_ectl_Q_N_tN", stages=[dict(origin=[500.0, 400.0], cols=40, dx=1.35, dy=4.59)])])
        rec = H.apply_banks(t, "x", p)
        self.assertEqual(rec["station_bus:i_ectl_Q_N_tN"]["bits"], 1560)
        self.assertEqual(len(t["internal_stations"][0]["bit_sites_um"][0]), 1560)
        self.assertEqual(H.check_type(t, "x", self.root, set(), True), [])
        self.assertEqual(H.check_flow(t, "x", p), [])
        back = dict(stations=[dict(conn="bus:i_ectl_Q_N_tN", stages=[dict(origin=[500.0, 900.0], cols=40, dx=1.35, dy=4.59)])])
        H.apply_banks(t, "x", back)
        self.assertTrue(any("farther from the sink" in x for x in H.check_flow(t, "x", back)))

    def test_seats_inside_a_macro_and_a_site_under_a_moved_macro_fail(self):
        t = self.station_type([0, 0])
        a = t["hard_cores"]
        (self.root / "h.json").write_text(json.dumps(pins("N", 10, 216.0, 216.0)))
        t["hard_cores"] = [dict(inst="cl_ft1_i", outline_um=[216.0, 216.0], origin_um=[400.0, 380.0], pins_file="h.json")]
        p = dict(stations=[dict(conn="bus:i_ectl_Q_N_tN", stages=[dict(origin=[450.0, 400.0], cols=40, dx=1.35, dy=4.59)])])
        H.apply_banks(t, "x", p)
        self.assertTrue(any("inside a macro" in x for x in H.check_type(t, "x", self.root, set(), True)))
        t["clock"] = dict(reserved_sites_um=[dict(kind="die_clock_tree", rect_um=[410.0, 390.0, 412.0, 391.0])])
        self.assertTrue(any("under the moved macro cl_ft1_i" in x for x in H.check_type(t, "x", self.root, {"cl_ft1_i"}, False)))
        self.assertFalse(any("under the moved" in x for x in H.check_type(t, "x", self.root, set(), False)))


class ColumnChannel(unittest.TestCase):
    """KV-HGI-WIDE 12-22: opt-in widening of the street after the first head column"""

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        self.d.cleanup()

    @staticmethod
    def typ(gap=95.04, W=1494.72):
        hc = []
        for i, x in enumerate((190.08, 190.08 + 216.0 + gap, 812.16, 1123.2)):
            hc.append(dict(inst="head2_e%d" % i, outline_um=[216.0, 216.0], origin_um=[x, 17.28]))
        hc.append(dict(inst="cl_ft2_i", outline_um=[165.0, 57.0], origin_um=[207.36, 587.52]))
        return dict(outline_um=[W, 1520.64], hard_cores=hc)

    def test_moves_whole_columns_on_the_lattice(self):
        moves, rec = H.column_channel_moves(self.typ(), 140.0)
        self.assertEqual(set(moves), {"head2_e1", "head2_e2", "head2_e3"})      # landing macro west of the street stays
        self.assertAlmostEqual(rec["widen_um"], 47.52)                            # 11 lattice steps, not 44.96
        self.assertGreaterEqual(rec["new_gap_um"], 140.0)
        self.assertAlmostEqual(rec["widen_um"] / H.STEP, round(rec["widen_um"] / H.STEP))
        self.assertTrue(all(v[1] == 0.0 for v in moves.values()))                 # x only: dy == 0 for every shifted column

    def test_no_move_when_wide_enough(self):
        self.assertEqual(H.column_channel_moves(self.typ(gap=142.56), 140.0)[0], {})

    def test_refuses_to_leave_the_core(self):
        with self.assertRaises(SystemExit):
            H.column_channel_moves(self.typ(W=1380.0), 140.0)

    def test_default_off_and_params_untouched(self):
        os.environ.pop("KV_HGILAND_CHANNEL_UM", None)
        self.assertIsNone(H.column_channel_um())
        self.assertIsNone(H.params_of("kv3_hgi_v8"))                              # strict bank checks stay off for v8
        self.assertIsNotNone(H.channel_params_of("kv3_hgi_v8"))


    def _run_main(self, env):
        t = make(self.root)
        t["outline_um"] = [1000.0, 864.0]
        t["hard_cores"].insert(1, dict(inst="head0_e1", outline_um=[216.0, 216.0], origin_um=[518.4, 86.4], pins_file="head.json"))
        t["hard_cores"][3]["origin_um"] = [750.0, 864.0 - 40.0 - 9.92]          # landing macro east of the street: shifted AND solved
        (self.root / "plan.json").write_text(json.dumps(dict(partition_types=dict(kv3_hgi_v8=t))))
        os.environ.update(KV_HGILAND_SOLVE_ONLY="1", OT_KVS_TOOLS=str(self.root))
        os.environ.pop("KV_HGILAND_CHANNEL_UM", None)
        if env:
            os.environ["KV_HGILAND_CHANNEL_UM"] = env
        cwd = os.getcwd()
        try:
            os.chdir(self.root)
            H.main([str(self.root / "plan.json"), str(self.root / "out.json"), str(self.root / "rep.json")])
        finally:
            os.chdir(cwd)
            for k in ("KV_HGILAND_SOLVE_ONLY", "OT_KVS_TOOLS", "KV_HGILAND_CHANNEL_UM"):
                os.environ.pop(k, None)
        return t, json.loads((self.root / "out.json").read_text())["partition_types"]["kv3_hgi_v8"], json.loads((self.root / "rep.json.hgiland.json").read_text())

    def test_main_env_off_leaves_the_columns(self):
        t, out, rec = self._run_main(None)
        org = {h["inst"]: h["origin_um"] for h in out["hard_cores"]}
        self.assertEqual(org["head0_e1"], [518.4, 86.4])
        self.assertNotIn("column_channel", rec["kv3_hgi_v8"])

    def test_main_env_on_shifts_the_columns_and_merges_the_solver_moves(self):
        t, out, rec = self._run_main("140")
        org = {h["inst"]: h["origin_um"] for h in out["hard_cores"]}
        d = rec["kv3_hgi_v8"]["column_channel"]["widen_um"]
        self.assertAlmostEqual(d, 56.16)                                           # gap 86.4 -> 142.56
        self.assertEqual(org["head0_e0"], [216.0, 86.4])                           # first column and its landing macro stay
        self.assertEqual(org["head0_e1"], [round(518.4 + d, 4), 86.4])
        self.assertAlmostEqual(org["cl_ft2_i"][0], 750.0 + d)                       # shifted with its column
        self.assertNotEqual(org["cl_ft2_i"][1], 864.0 - 40.0 - 9.92)               # and the solver still moved it in y: both merged
        self.assertAlmostEqual(rec["kv3_hgi_v8"]["moves"]["head0_e1"][0], d)
        self.assertEqual(rec["kv3_hgi_v8"]["moves"]["head0_e1"][1], 0.0)


if __name__ == "__main__":
    unittest.main()
