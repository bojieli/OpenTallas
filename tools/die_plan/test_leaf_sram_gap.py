import copy, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_sram_gap as G

# t74 core boxes of plan event 33aebeb712 (um)
T74 = {"u_lf.u_vp.u_b0": (717.1, 126.4, 886.5, 155.5), "u_lf.u_vp.u_b1": (812.2, 596.2, 981.5, 625.3),
       "u_lf.u_vn.u_b": (622.1, 198.7, 978.5, 371.5), "u_lf.u_vn.u_a": (613.4, 388.8, 969.8, 553.0)}
ORG = {k: [v[0], v[1]] for k, v in T74.items()}


def core(i, b):
    return dict(inst=i, origin_um=[b[0], b[1]], outline_um=[round(b[2] - b[0], 3), round(b[3] - b[1], 3)], orient="R0")


def plan(boxes=T74, name="ot_s81sl_leaf__t74"):
    return dict(partition_types={name: dict(outline_um=[1494.72, 1226.88], hard_cores=[core(k, v) for k, v in boxes.items()], note="")})


class Topo(unittest.TestCase):
    def test_t74_is_split(self):
        tp = G.topology(T74)
        self.assertEqual((tp["cls"], tp["b0"], tp["b1"]), ("split", "below", "above"))
        self.assertAlmostEqual(tp["gap_um"], 17.3, 1)

    def test_classes(self):
        b = dict(T74); b["u_lf.u_vp.u_b0"] = (717.1, 650.0, 886.5, 679.1)
        self.assertEqual(G.topology(b)["cls"], "same_side")
        b["u_lf.u_vp.u_b0"] = (100.0, 300.0, 269.4, 329.1)
        self.assertEqual(G.topology(b)["cls"], "beside")
        self.assertEqual(G.topology({k: v for k, v in T74.items() if "u_vp" not in k})["cls"], "no_vp_sram")
        b = dict(T74); b["u_lf.u_vn.u_a"] = (100.0, 388.8, 456.4, 553.0)
        self.assertEqual(G.topology(b)["cls"], "nostack")

    def test_t74_moves_match_the_hand_kit(self):
        """court3.py: vn_b -> (622.212, 77.796), b0 -> (799.308, 307.788) (kit frame); the generated seats are within 3 um"""
        mv, info = G.plan_moves(T74, ORG)
        self.assertAlmostEqual(mv["u_lf.u_vn.u_b"][1], 77.74, 1)
        self.assertLess(abs(mv["u_lf.u_vp.u_b0"][0] - 799.308), 3.0)
        self.assertLess(abs(mv["u_lf.u_vp.u_b0"][1] - 307.788), 3.0)
        self.assertAlmostEqual(info["slide_um"], -120.96, 2)
        self.assertAlmostEqual(info["slide_um"] / G.STEP, round(info["slide_um"] / G.STEP), 6)
        x0, y0, x1, y1 = info["bank_box_after"]
        self.assertGreaterEqual(y0 - (T74["u_lf.u_vn.u_b"][3] + info["slide_um"]), G.CLEAR - 0.3)   # clear below
        self.assertGreaterEqual(T74["u_lf.u_vn.u_a"][1] - y1, G.CLEAR - 0.3)                          # clear above
        self.assertGreaterEqual(x0, 613.4); self.assertLessEqual(x1, 969.8 + 0.06)

    def test_mirror_bank_above(self):
        b = {k: (v[0], 1226.88 - v[3], v[2], 1226.88 - v[1]) for k, v in T74.items()}     # b0 above, b1 below
        mv, info = G.plan_moves(b, {k: [v[0], v[1]] for k, v in b.items()})
        self.assertGreater(info["slide_um"], 0)
        self.assertIn("u_lf.u_vn.u_b", mv)

    def test_wide_gap_needs_no_slide(self):
        b = dict(T74); b["u_lf.u_vn.u_b"] = (622.1, 30.0, 978.5, 202.8); b["u_lf.u_vp.u_b0"] = (717.1, 0.5, 886.5, 29.6)
        mv, info = G.plan_moves(b, {k: [v[0], v[1]] for k, v in b.items()})
        self.assertEqual(info["slide_um"], 0.0)
        self.assertEqual(list(mv), ["u_lf.u_vp.u_b0"])

    def test_non_split_refused(self):
        b = dict(T74); b["u_lf.u_vp.u_b0"] = (717.1, 650.0, 886.5, 679.1)
        with self.assertRaises(ValueError):
            G.plan_moves(b, {k: [v[0], v[1]] for k, v in b.items()})


class Row(unittest.TestCase):
    def setUp(self):
        import leaf_resite as R
        self.R, self.keep = R, (R.apply_moves, R.corebox)
        R.corebox = lambda t: {h["inst"]: (h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0], h["origin_um"][1] + h["outline_um"][1]) for h in t["hard_cores"]}

    def tearDown(self):
        self.R.apply_moves, self.R.corebox = self.keep

    def _stub(self, refuse=()):
        def am(P, tn, moves, root=None):
            if tn in refuse:
                return dict(result="REFUSED stub")
            for h in P["partition_types"][tn]["hard_cores"]:
                if h["inst"] in moves:
                    h["origin_um"] = list(moves[h["inst"]])
            return dict(result="moved")
        self.R.apply_moves = am

    def test_row_edits_only_when_all_pass(self):
        P = plan(); P["partition_types"]["ot_s81sl_leaf__t10"] = copy.deepcopy(P["partition_types"]["ot_s81sl_leaf__t74"])
        base = copy.deepcopy(P)
        self._stub(refuse={"ot_s81sl_leaf__t10"})
        with self.assertRaises(ValueError):
            G.plan_row(P, r"leaf__t(74|10)$")
        self.assertEqual(P, base)
        self._stub()
        rep = G.plan_row(P, r"leaf__t(74|10)$")
        self.assertEqual(sorted(rep), ["ot_s81sl_leaf__t10", "ot_s81sl_leaf__t74"])
        t = P["partition_types"]["ot_s81sl_leaf__t74"]
        self.assertEqual(G.topology(self.R.corebox(t))["b0"], "gap")
        self.assertIn("leaf_sram_gap", t["note"])

    def test_row_refuses_same_side_type_and_no_match(self):
        b = dict(T74); b["u_lf.u_vp.u_b0"] = (717.1, 650.0, 886.5, 679.1)
        P = plan(b); base = copy.deepcopy(P)
        self._stub()
        with self.assertRaises(ValueError):
            G.plan_row(P, "t74$")
        self.assertEqual(P, base)
        with self.assertRaises(ValueError):
            G.plan_row(P, "nomatch")

    def test_idempotent_second_run_refuses(self):
        P = plan(); self._stub()
        G.plan_row(P, "t74$")
        with self.assertRaises(ValueError):       # b0 now in the gap: not split any more
            G.plan_row(P, "t74$")


if __name__ == "__main__":
    unittest.main()
