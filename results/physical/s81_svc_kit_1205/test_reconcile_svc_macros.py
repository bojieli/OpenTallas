from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from reconcile_svc_macros import bound_masters, reconcile, reconcile_pdn, write_projection


class ReconcileTest(unittest.TestCase):
    name = "u_b.g_mem[0].u_mem"
    actual = "u_b.genblk2.g_mem[0].u_mem"
    script = "place_macro -macro_name {u_b.g_mem\\[0\\].u_mem} -location {1 2} -orientation R0 -exact\n"

    def fix(self, inventory, source=None):
        return reconcile(self.script if source is None else source, {self.name: "RAM"}, inventory)

    def test_placement_and_idempotence(self):
        inventory = {self.actual: "RAM"}
        fixed, changes = self.fix(inventory)
        self.assertEqual(fixed, self.script.replace("u_b.", "u_b.genblk2."))
        self.assertEqual(changes, [dict(old=self.name, new=self.actual, master="RAM")])
        self.assertEqual(self.fix(inventory, fixed), (fixed, []))

    def test_pdn(self):
        mapping = {"u_b.mem": "u_b.genblk2.mem"}
        grid = r"define_pdn_grid -macro -instances {{^u_b\.mem$} {^u_b\.other$}}"
        result, changes = reconcile_pdn(grid, mapping)
        self.assertEqual(result, grid.replace(r"\.mem$", r"\.genblk2\.mem$"))
        self.assertEqual(len(changes), 1)
        self.assertEqual(reconcile_pdn(result, mapping), (result, []))

    def test_missing_or_duplicate_pdn(self):
        for grid in ("", r"{^u_b\.mem$} {^u_b\.mem$}"):
            with self.assertRaisesRegex(ValueError, "missing or duplicate"):
                reconcile_pdn(grid, {"u_b.mem": "u_b.genblk2.mem"})

    def test_projection_reuse(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "plan.json"
            write_projection(path, {"a": [1]})
            write_projection(path, {"a": [1]})
            with self.assertRaisesRegex(ValueError, "existing projection differs"):
                write_projection(path, {"a": [2]})

    def test_missing(self):
        with self.assertRaisesRegex(ValueError, "0 matching"):
            self.fix({})

    def test_wrong_master(self):
        with self.assertRaisesRegex(ValueError, "0 matching"):
            self.fix({self.actual: "OTHER"})

    def test_ambiguous(self):
        with self.assertRaisesRegex(ValueError, "2 matching"):
            self.fix({self.actual: "RAM", self.actual.replace("genblk2", "genblk3"): "RAM"})

    def test_duplicate_placement(self):
        with self.assertRaisesRegex(ValueError, "duplicate placement"):
            self.fix({self.actual: "RAM"}, self.script * 2)

    def test_unplaced(self):
        with self.assertRaisesRegex(ValueError, "missing placements"):
            self.fix({self.actual: "RAM"}, "")

    def test_unexpected_netlist_macro(self):
        with self.assertRaisesRegex(ValueError, "inventory differ"):
            self.fix({self.actual: "RAM", "other": "RAM"})

    def test_duplicate_bound(self):
        with self.assertRaisesRegex(ValueError, "duplicate bound"):
            bound_masters([" RAM \\u.b  (.clk(clk),"] * 2, {"RAM"})


if __name__ == "__main__":
    unittest.main()
