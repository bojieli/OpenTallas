"""pg_regions.DIRS covers the die's 13-layer stack (M10-M13), read from stack13.lef; a row on an unknown layer is a clear error.

Found 12-23: kit generation of dsdv_slice_lepw_mu_C__t1 on plan_s81_lepwJ_1223.json (die.pg.grid rows M12/M13) died with
KeyError 'M12' in pg_regions.row_spec, reached from m8_grant.kit_grant -> pg_tracks -> die_infra.pg_rects (which builds EVERY die row
although the M8 grant keeps only M8)."""
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_regions as PR  # noqa: E402

LEF = HERE.parents[1] / "physical" / "common_flow" / "stack13" / "stack13.lef"


def lef_dirs():
    out, cur = {}, None
    for ln in LEF.read_text().splitlines():
        m = re.match(r"\s*LAYER\s+(M\d+)\s*$", ln)
        if m:
            cur = m.group(1)
        m = re.match(r"\s*DIRECTION\s+(HORIZONTAL|VERTICAL)", ln)
        if m and cur:
            out[cur] = m.group(1)[0]
            cur = None
    return out


class PgRegionsStack13(unittest.TestCase):
    def test_dirs_match_stack_lef(self):
        want = lef_dirs()
        self.assertEqual(sorted(want, key=lambda k: int(k[1:])), [f"M{i}" for i in range(1, 14)])
        self.assertEqual(PR.DIRS, want)

    def test_die_row_on_m12_m13_has_a_spec(self):
        rect = (0, 0, 200000, 100000)
        for layer, vertical in (("M12", False), ("M13", True)):
            row = dict(layer=layer, nets=["VDD", "VSS"], offset_um=4.32, pitch_um=8.64, width_um=0.48)
            sp = PR.row_spec(row, rect, ("VDD", "VSS"))
            self.assertEqual(sp["V"], vertical)
            self.assertEqual(sp["layer"], layer)

    def test_unknown_layer_is_a_clear_error(self):
        row = dict(layer="M14", nets=["VDD", "VSS"], offset_um=4.32, pitch_um=8.64, width_um=0.48)
        with self.assertRaises(ValueError) as cm:
            PR.row_spec(row, (0, 0, 1000, 1000), ("VDD", "VSS"))
        self.assertIn("M14", str(cm.exception))
        self.assertIn("preferred direction", str(cm.exception))

    def test_window_grid_translates_m12_m13_by_their_own_direction(self):
        """infra_pg.window_grid (die PDNSim window, not a type kit) read DIRS[row['layer']]; M12 (H) shifts by y0, M13 (V) by x0."""
        import infra_pg as G
        rows = [dict(layer=L, nets=["VDD", "VSS"], offset_um=4.32, pitch_um=8.64, width_um=0.48) for L in ("M12", "M13")]
        x0, y0 = 100.0, 50.0
        out = G.window_grid(rows, x0, y0)
        want = {"M12": (PR._d(4.32) - PR._d(y0)) % PR._d(8.64), "M13": (PR._d(4.32) - PR._d(x0)) % PR._d(8.64)}
        for r in out:
            self.assertEqual(PR._d(r["offset_um"]), want[r["layer"]])
        self.assertNotEqual(want["M12"], want["M13"])


if __name__ == "__main__":
    unittest.main()
