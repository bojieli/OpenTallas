#!/usr/bin/env python3
"""tests of rows_kv_pcdrop.py on a synthetic pc type: only die clock reservations that conflict are dropped, nothing else changes."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pcdrop as D  # noqa: E402
import rows_kv_hubrepack as R  # noqa: E402


def pins(face, n, w, h):
    return [dict(name="p[%d]" % i, x={"W": 0.04, "E": w - 0.04}.get(face, (i + .5) / n * w), y=(i + .5) / n * h if face in "WE" else 0.04) for i in range(n)]


def make(root):
    (root / "sram.json").write_text(json.dumps(pins("W", 410, 100.0, 100.0)))
    sites = [dict(kind="die_clock_tree", rect_um=r, stack_um=[r]) for r in (
        [379.0, 340.0, 381.0, 341.0],      # on the footprint
        [297.0, 340.0, 298.5, 341.0],      # 1.5 um in front of the pin face
        [290.0, 340.0, 292.0, 341.0],      # 8 um in front: kept
        [100.0, 100.0, 102.0, 101.0])]     # far away: kept
    sites.append(dict(kind="channel_keepout", rect_um=[310.0, 340.0, 330.0, 360.0], ref="keep"))
    return dict(outline_um=[864.0, 864.0], note="x", hard_cores=[dict(inst="sram", outline_um=[103.68, 103.68], origin_um=[300.0, 300.0], pins_file="sram.json")],
                clock=dict(reserved_sites_um=sites, die_islands_um=[[310.0, 340.0, 312.0, 341.0], [50.0, 50.0, 52.0, 51.0]], tap_mode="density"))


class Row(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        R.PLAN_DIR[:] = []
        R.EXTRA_ROOTS[:] = []
        self.d.cleanup()

    def run_row(self, plan, *extra):
        (self.root / "plan.json").write_text(json.dumps(plan))
        cwd = os.getcwd()
        try:
            os.chdir(self.root)
            return D.main([str(self.root / "plan.json"), str(self.root / "out.json"), str(self.root / "rep.json"), *extra])
        finally:
            os.chdir(cwd)

    def test_only_conflicting_die_reservations_go_and_everything_else_is_identical(self):
        plan = dict(partition_types={"kv3_pc_x": make(self.root), "kv3_hub_x": make(self.root)}, die=dict(a=1))
        self.assertEqual(self.run_row(plan), 0)
        out = json.loads((self.root / "out.json").read_text())
        t = out["partition_types"]["kv3_pc_x"]["clock"]
        self.assertEqual([r["rect_um"] for r in t["reserved_sites_um"] if r["kind"] == "die_clock_tree"], [[290.0, 340.0, 292.0, 341.0], [100.0, 100.0, 102.0, 101.0]])
        self.assertEqual([r["kind"] for r in t["reserved_sites_um"]].count("channel_keepout"), 1)      # never dropped
        self.assertEqual(t["die_islands_um"], [[50.0, 50.0, 52.0, 51.0]])
        self.assertEqual(out["partition_types"]["kv3_hub_x"], plan["partition_types"]["kv3_hub_x"])       # not a pc type
        self.assertEqual(out["die"], plan["die"])
        a, b = json.loads(json.dumps(plan["partition_types"]["kv3_pc_x"])), json.loads(json.dumps(out["partition_types"]["kv3_pc_x"]))
        for v in (a, b):
            for k in ("reserved_sites_um", "die_islands_um"):
                v["clock"].pop(k)
        self.assertEqual(a, b)
        rep = json.loads((self.root / "rep.json").read_text())
        self.assertEqual(len(rep["types"]["kv3_pc_x"]["dropped"]), 3)
        self.assertEqual(len(rep["types"]["kv3_pc_x"]["channel_keepout_conflicts"]), 1)
        self.assertEqual(rep["self_check"], {})

    def test_default_access_is_4um(self):
        self.assertEqual(R.PIN_ACCESS_UM, 4.0)
        plan = dict(partition_types={"kv3_pc_x": make(self.root)})
        plan["partition_types"]["kv3_pc_x"]["clock"]["reserved_sites_um"].append(dict(kind="die_clock_tree", rect_um=[295.0, 340.0, 296.5, 341.0], stack_um=[]))
        self.run_row(plan)                                  # 3.5 um in front of the pin face: dropped at 4.0, kept at 2.0
        t = json.loads((self.root / "out.json").read_text())["partition_types"]["kv3_pc_x"]["clock"]
        self.assertNotIn([295.0, 340.0, 296.5, 341.0], [r["rect_um"] for r in t["reserved_sites_um"]])
        self.run_row(dict(partition_types={"kv3_pc_x": dict(make(self.root), clock=dict(make(self.root)["clock"], reserved_sites_um=[dict(kind="die_clock_tree", rect_um=[295.0, 340.0, 296.5, 341.0], stack_um=[])]))}), "--access-um", "2.0")
        t = json.loads((self.root / "out.json").read_text())["partition_types"]["kv3_pc_x"]["clock"]
        self.assertEqual(len(t["reserved_sites_um"]), 1)

    def test_idempotent_and_access_zero_keeps_the_pin_face_site(self):
        plan = dict(partition_types={"kv3_pc_x": make(self.root)})
        self.run_row(plan)
        first = (self.root / "out.json").read_text()
        self.run_row(json.loads(first))
        self.assertEqual((self.root / "out.json").read_text(), first)
        self.run_row(dict(partition_types={"kv3_pc_x": make(self.root)}), "--access-um", "0")
        t = json.loads((self.root / "out.json").read_text())["partition_types"]["kv3_pc_x"]["clock"]
        self.assertEqual(len([r for r in t["reserved_sites_um"] if r["kind"] == "die_clock_tree"]), 3)

    def test_missing_pin_table_and_no_pc_type_are_loud(self):
        t = make(self.root)
        (self.root / "sram.json").unlink()
        with self.assertRaises(SystemExit) as e:
            self.run_row(dict(partition_types={"kv3_pc_x": t}))
        self.assertIn("pins_file=sram.json", str(e.exception))
        with self.assertRaises(SystemExit):
            self.run_row(dict(partition_types={"kv3_hub_x": t}))

    def test_self_check_fails_if_a_conflict_could_remain(self):
        t = make(self.root)
        plan = dict(partition_types={"kv3_pc_x": t})
        real = D.drop_type
        D.drop_type = lambda t, m, a: dict(dropped=[], channel_keepout_conflicts=[], kept={})          # a broken drop
        try:
            with self.assertRaises(SystemExit) as e:
                self.run_row(plan)
        finally:
            D.drop_type = real
        self.assertIn("self-check failed", str(e.exception))


if __name__ == "__main__":
    unittest.main()
