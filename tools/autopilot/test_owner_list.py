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

    def test_every_family_goes_to_a_lane_that_holds_it(self):      # FIX-LEDGER F40 12-08
        want = {("S81", "col_h9_r1__t1"): "COL-CREDIT", ("S81", "ot_s81sl_leaf__t3"): "S81-WIDEN-BIND", ("S81", "ot_s81_spine_h9r2__t1"): "AUTO-CLOSE",
                ("S81", "serdes__t4"): "S81-SERDES", ("S81", "dsdv_x"): "S81-DSDV", ("S81", "svc_lo__t1"): "S81-SVC", ("HEAD", "x"): "HEAD-FIX",
                ("KV", "kv3_pc__cl1"): "KV-PC", ("KV", "kv3_pve"): "KV-PV", ("KV", "kv3_hg"): "KV-AREA", ("KV", "kv3_hg_v1p2"): "KV-AREA",
                ("KV", "kv3_hgi_v5"): "KV-DISPATCH", ("KV", "kv3_hub_C"): "KV-DISPATCH", ("QC", "sle_su_c"): "QC-PLACE", ("QC", "slw_st_a"): "QC-STAGE",
                ("QC", "coll_core"): "SIGN-QC-HEAD", ("QC", "sle_ctl__cl1"): "ATTEND", ("QC", "sle_sc_v2"): "QC-PLACE", ("QC", "qfd_qc_su_lane_w_l3"): "QC-STAGE", ("QC", "sle_su_l1__cl1"): "QC-STAGE", ("HBM", "x"): "PARKED-HBM"}
        self.assertEqual({k: O.owner_of(*k) for k in want}, want)


if __name__ == "__main__":
    unittest.main()
