#!/usr/bin/env python3
"""start_sn_emit / start_sn_bench on a small synthetic START table: netlist equals table, every planted fault is seen."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import start_sn_emit as E

COLS = "node parent x_um y_um kind group step length_um cycle_min cycle_max delay_cells extra_cycles edge clock_TT".split()
#        node, parent, kind, group, step, cycle_min, extra_cycles, edge, clock_TT, delay_cells
NODES = [
    ("t_sn_ROOT__clk", "None", "backbone", "root", "root", 0, "-", "rise", 8000, "-"),
    ("t_sn_S1__clk", "t_sn_ROOT__clk", "backbone", "-", "exact", 1, 0, "rise", 8010, 4),
    ("T1.0", "t_sn_S1__clk", "entry", "1", "SYNC", 3, "-", "rise", 6000, "-"),
    ("T1.1", "T1.0", "group", "1", "exact", 4, 0, "rise", 6100, 2),
    ("T1.2!f", "T1.1", "group", "1", "exact", 5, 0, "fall", 6150, 0),
    ("T1.2", "T1.2!f", "group", "1", "exact", 6, 0, "rise", 6150, 0),
    ("t_bkA__clk_t1", "T1.1", "block", "1", "exact", 5, 0, "rise", 6200, 6),
    ("t_bkB__clk_t2", "T1.2", "block", "1", "exact", 6, -1, "rise", 6900, 0),
    ("t_bkC__clk_t3", "T1.1", "block", "1", "exact", 5, 0, "rise", 6300, 0),
]
#        block, rel_start_cycle, tree_cycles, extra_regs
RANGE = [("bkA", 0, 5, 3), ("bkB", 0, 6, 2), ("bkC", 2, 5, 5)]


def tables(d):
    t = ["\t".join(COLS)]
    for n, p, kind, g, step, cyc, extra, edge, clk, dc in NODES:
        t.append("\t".join(map(str, (n, p, 1.0, 2.0, kind, g, step, 100, cyc, cyc, dc, extra, edge, clk))))
    r = ["block\tgroup\trel_start_cycle\ttree_cycles\textra_regs"]
    r += [f"{b}\t1\t{rel}\t{c}\t{x}" for b, rel, c, x in RANGE]
    (d / "st.tsv").write_text("\n".join(t) + "\n")
    (d / "st.range.tsv").write_text("\n".join(r) + "\n")
    return d / "st.tsv", d / "st.range.tsv"


class T(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.d = Path(self._d.name)
        self.tree, self.rng = tables(self.d)

    def tearDown(self):
        self._d.cleanup()

    def test_netlist_equals_table(self):
        text, doc = E.emit(self.tree, self.rng)
        self.assertEqual(E.check(self.tree, self.rng, text)[0], [])
        self.assertEqual(doc["counts"]["sync_nodes"], 1)
        self.assertEqual(doc["counts"]["extra_flops"], 10)
        self.assertIn("output wire pst_bkA", text)
        self.assertEqual(doc["clock_ports"].count("t_sn_T1_2__clk"), 1)   # x and x!f share one tap

    def test_netlist_check_sees_faults(self):
        for f in ("block_late", "block_early", "sync_in_group", "wrong_edge"):
            text, _ = E.emit(self.tree, self.rng, fault=f)
            self.assertTrue(E.check(self.tree, self.rng, text)[0], f)

    def test_wrong_cycle_sum_refused(self):
        self.rng.write_text(self.rng.read_text().replace("bkA\t1\t0\t5", "bkA\t1\t0\t4"))
        with self.assertRaises(E.StartSnError):
            E.emit(self.tree, self.rng)

    @unittest.skipUnless(shutil.which("iverilog"), "iverilog not installed")
    def test_bench_passes_and_faults_are_red(self):
        import start_sn_bench as B
        for seed in ("0", "1", "all"):
            self.assertEqual(B.run(self.tree, self.rng, self.d / "w", seed)[0], {}, seed)
        for f in E.FAULTS:
            self.assertTrue(B.run(self.tree, self.rng, self.d / "w", "1", f)[0], f)


if __name__ == "__main__":
    unittest.main()
