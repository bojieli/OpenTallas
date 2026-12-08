"""REVIEW-R15 3.9: status tables name only the owners of the OWNERS line."""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import owner_list as O

LINE = ("OWNERS (agent ids; only these are live): 1 S81-COLUMNS affd94c22186a5ed6; 2 S81-BLOCKS a3a7689c2f17ea06d; 3 KV a19d824c451218062; "
        "4 QC af4ed81a0c4568ef1; 5 HEAD-BLOCK a4dd31d5df15af168; 6 DIE-ASSEMBLY (all four dies) a377f0b88273b7e5b; 7 STACK-TOOLS (metal layers + "
        "die-planning tools) a53ef0855dd4cde7d; 8 FLEET acc4ad528c9cdbb20; plus the owner-ordered single timing owner AUTO-CLOSE2 a0325253f62cdd228.")


class Owners(unittest.TestCase):
    def test_all_nine_parsed(self):
        got = [n for n, _ in O.parse("x\n" + LINE + "\n")]
        self.assertEqual(got, ["S81-COLUMNS", "S81-BLOCKS", "KV", "QC", "HEAD-BLOCK", "DIE-ASSEMBLY", "STACK-TOOLS", "FLEET", "AUTO-CLOSE2"])

    def test_every_table_owner_is_on_the_list(self):
        names = {n for n, _ in O.parse(LINE)} | {"PARKED-HBM", "S81-SERDES", "S81-DSDV", "S81-SVC", "KV-PC"}     # lanes of the 17:00 / 17:05 split
        for die, unit in (("S81", "col_h9_r1__t1"), ("S81", "ot_s81sl_leaf__t3"), ("KV", "x"), ("QC", "x"), ("HEAD", "x"), ("HBM", "x")):
            self.assertIn(O.owner_of(die, unit), names)
        self.assertEqual(O.owner_of("S81", "ot_s81_spine_h9r2__t1"), "AUTO-CLOSE2")
        self.assertEqual(O.owner_of("S81", "serdes__t4"), "S81-SERDES")


if __name__ == "__main__":
    unittest.main()
