"""COUNT 12-07: a child landing macro can never credit its parent type (sle_ctl__cla4f6f12f, sle_st_a_v1__cl67389ecd)."""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "explorer", "tools"))
import record_meta as R
import routed_tier as T


class Child(unittest.TestCase):
    def test_the_two_revoked_rows(self):
        self.assertTrue(R.child_macro_credit("sle_ctl__cla4f6f12f", "", "kq_sle_cland_w517_n_s10_synth0"))
        self.assertTrue(R.child_macro_credit("sle_st_a_v1__cl67389ecd", "intel1:/k/macros/landing/sta_cland_w515_s_s10/x.json", ""))

    def test_the_macro_itself_and_ordinary_names_still_count(self):
        self.assertFalse(R.child_macro_credit("sle_cland_w517_n_s10", "h:/k/macros/landing/sle_cland_w517_n_s10/signoff.json", "kq_sle_cland_w517_n_s10_synth0"))
        self.assertFalse(R.child_macro_credit("ot_hgi_coll_gq_land", "", "hbc_ot_hgi_coll_gq_land"))
        self.assertFalse(R.child_macro_credit("ot_s81hd_turn_a", "h:/k/signoff.json", "dp_hd_turn_a"))

    def test_routed_tier_refuses_the_child(self):
        row = dict(die="qwen_compute", element="sle_ctl__cla4f6f12f", record="a" * 64, sha256="b" * 64, status="ARCHIVED-BOTH", db="x")
        out = T.classify_record({"name": "kq_sle_cland_w517_n_s10_synth0"}, row)
        self.assertFalse(out["routed"])
        self.assertIn("child landing macro", out["reason"])


if __name__ == "__main__":
    unittest.main()
