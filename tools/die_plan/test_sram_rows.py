import copy, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sram_rows as S  # noqa: E402
from test_leaf_resite import tiny  # noqa: E402


def with_sram():
    t = tiny()
    t["hard_cores"].append(dict(inst="u_lf.u_vp.u_b0", origin_um=[700.0, 600.0], outline_um=[169.368, 29.16], orient="R0"))
    t["clock"]["soft_reg_banks"].append(dict(id="g_u_x_u", cell_glob="*x*", source="t", bit_site_cell_um=[1.08, 0.27],
                                             bit_sites_um=[[720.0 + k * 1.08, 634.5] for k in range(8)]))
    return t


class SramRows(unittest.TestCase):
    def test_bank_on_a_long_edge_moves_off_it(self):
        t = with_sram()
        r = S.clear_type("t", t, 20.0)
        self.assertEqual((r["result"], r["moved"], r["still_on_edge"]), ("moved", 1, 0), r)
        box = S.X.bank_box(t["clock"]["soft_reg_banks"][-1])
        self.assertTrue(box[1] >= 629.16 + 20.0 - 1e-6 or box[3] <= 600.0 - 20.0 + 1e-6, box)

    def test_nothing_to_move_exits_1_and_writes_no_plan(self):
        t = with_sram()
        t["clock"]["soft_reg_banks"].pop()
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "in.json").write_text(json.dumps(dict(partition_types=dict(t=copy.deepcopy(t)), budgets={})))
            self.assertEqual(S.main([str(p / "in.json"), str(p / "out.json"), str(p / "rep.json"), "--types", "^t$", "--root", d]), 1)
            self.assertFalse((p / "out.json").exists())


if __name__ == "__main__":
    unittest.main()
