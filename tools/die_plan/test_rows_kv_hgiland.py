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
        (self.root / "plan.json").write_text(json.dumps(dict(partition_types=dict(kv3_hgi_v5=t))))
        os.environ.update(KV_HGILAND_SOLVE_ONLY="1", OT_KVS_TOOLS=str(self.root))
        cwd = os.getcwd()
        try:
            os.chdir(self.root)
            H.main([str(self.root / "plan.json"), str(self.root / "out.json"), str(self.root / "rep.json")])
        finally:
            os.chdir(cwd)
            os.environ.pop("KV_HGILAND_SOLVE_ONLY", None)
            os.environ.pop("OT_KVS_TOOLS", None)
        out = json.loads((self.root / "out.json").read_text())["partition_types"]["kv3_hgi_v5"]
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
        (work / "plan.json").write_text(json.dumps(dict(partition_types=dict(kv3_hgi_v5=t))))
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


if __name__ == "__main__":
    unittest.main()
