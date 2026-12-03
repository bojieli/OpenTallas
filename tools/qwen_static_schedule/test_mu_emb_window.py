"""KV-CAL-C 12-03: tests of the opt-in embedding wait (mu_calendar p["emb_wait"], mu_opcal): a token's first unit is
[embedding wait: the user's compute die fires nothing] + the L0 programme; the matrix unit is booked only for its real
busy edges, the embedding path and the token run's link slots are their own reservations."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qwen_static_schedule import mu_calendar as M
from qwen_static_schedule import mu_opcal as O
from qwen_static_schedule.calendar import ScheduleError

W = M.SOURCED["l0_extra"]
EW = dict(edges=W, d2d_q=[(2, 3), (12, 13), (188, 189)], d2d_o=[(2, 4), (250, 323)], kv_es=(2, 323))
BASE = dict(M.SOURCED, users=4, occupancy="measured", head_chunks=8)
ON = dict(BASE, emb_wait=EW)


def units(p):
    pp = M._need(dict(p, head_tok_ofs=O.EMB_T))
    segs, grp = O.segments(pp)
    return dict(O.token_units(pp, segs, grp, filler=True, layers=2)), segs, grp


def only(b, *res):
    return {r: v for r, v in b["windows"].items() if r in res}


class Block(unittest.TestCase):
    def test_off_unchanged(self):
        b = M.layer_block(BASE, l0=True)
        (a, e), = b["windows"]["me"][:1]
        self.assertEqual(e - a, 167 + W)                   # the as-built booking: qkv busy + the whole excess
        self.assertNotIn(M.EMB_ROW, b["windows"])
        self.assertEqual(b["ops"]["rmsnorm1"], (0, 15))

    def test_on_books_real_edges_only(self):
        off, on = M.layer_block(BASE, l0=True), M.layer_block(ON, l0=True)
        self.assertEqual(on["length"], off["length"])
        for op, span in off["ops"].items():
            if op not in ("rmsnorm1", "qkv"):
                self.assertEqual(on["ops"][op], span, op)           # everything after qkv: same edges
        self.assertEqual(on["ops"]["rmsnorm1"], (W, W + 15))
        self.assertEqual(on["ops"]["qkv"], (W + 15, off["ops"]["qkv"][1]))
        (a, e), = on["windows"]["me"][:1]
        self.assertEqual(e - a, 167)
        self.assertEqual(e, off["windows"]["me"][0][1])             # the last 167 edges of the old booking
        self.assertGreaterEqual(a, W)
        self.assertTrue(all(x >= W for x, _ in on["windows"]["su"]))
        self.assertEqual(on["windows"][M.EMB_ROW], [(0, off["ops"]["qkv"][1])])
        for r in ("d2d_q", "d2d_o"):
            for iv in EW[r]:
                self.assertIn(iv, on["windows"][r])
        self.assertEqual(M.single_user_period(dict(ON, head_tok_ofs=O.EMB_T)),
                         M.single_user_period(dict(BASE, head_tok_ofs=O.EMB_T)))
        self.assertEqual(M.layer_block(ON), M.layer_block(BASE))    # decode layers untouched

    def test_refusals(self):
        with self.assertRaisesRegex(ScheduleError, "must equal the layer-0 excess"):
            M.layer_block(dict(BASE, emb_wait=dict(EW, edges=W - 1)), l0=True)
        with self.assertRaisesRegex(ScheduleError, "never under-book"):
            M.layer_block(dict(BASE, emb_wait=dict(EW, d2d_o=[])), l0=True)
        with self.assertRaisesRegex(ScheduleError, "never under-book"):
            M.layer_block(dict(BASE, emb_wait=dict(EW, d2d_o=[(0, W + 1)])), l0=True)
        with self.assertRaisesRegex(ScheduleError, "es face"):
            M.layer_block(dict(BASE, emb_wait={k: v for k, v in EW.items() if k != "kv_es"}), l0=True)
        with self.assertRaisesRegex(ScheduleError, "op-group frame"):
            M.layer_ops(ON, l0=True)

    def test_from_link(self):
        msg = lambda src, cyc, port, kind: dict(seg=1, src=src, cyc=cyc, tx_port=port, kind=kind, rx_out=cyc + 100)
        row = [msg("K", 200, 2, 8)] + [msg("K", 201 + i, 2, 6) for i in range(64)]
        cal = dict(program=dict(layers=[dict(start=W)], embed=dict(start=0, cycles=W)),
                   messages=row + [msg("C", 2, 2, 15), msg("K", 3, 1, 12), msg("C", W + 5, 0, 1)])
        got = M.emb_wait_from_link(cal)
        self.assertEqual(got, dict(edges=W, d2d_q=[(2, 3)], d2d_o=[(3, 4), (200, 265)], kv_es=(3, 265)))
        with self.assertRaisesRegex(ScheduleError, "not inside the embedding window"):
            M.emb_wait_from_link(dict(cal, messages=row[:40]))
        with self.assertRaisesRegex(ScheduleError, "after the L0 start"):
            M.emb_wait_from_link(dict(cal, messages=row + [dict(msg("K", W - 2, 2, 7))]))
        with self.assertRaisesRegex(ScheduleError, "not the end of the embedding window"):
            M.emb_wait_from_link(dict(cal, program=dict(layers=[dict(start=W)], embed=dict(start=0, cycles=W - 1))))


class Overlap(unittest.TestCase):
    """one user waiting for its embedding; another user's units inside the window"""
    def setUp(self):
        self.on, _, _ = units(ON)
        self.off, _, _ = units(BASE)
        self.first = next(n for n in self.on if n.startswith("L0."))

    def reserve(self, u):
        R = O.CyclicRes(1_000_000)
        R.add(u[self.first]["windows"], 1000, 1)
        return R

    def test_two_embedding_waits_refused(self):
        R = self.reserve(self.on)
        b = self.on[self.first]
        for d in (1, 100, W, b["windows"][M.EMB_ROW][0][1] - 1):
            self.assertIsNotNone(R.collides(b["windows"], 1000 + d, 2), d)
            hit = R.collides(only(b, M.EMB_ROW), 1000 + d, 2)       # the embedding path alone refuses it
            self.assertEqual(hit[0], M.EMB_ROW)
        self.assertIsNone(R.collides(only(b, M.EMB_ROW), 1000 + b["windows"][M.EMB_ROW][0][1], 2))

    def test_other_users_matrix_op_accepted_inside_wait(self):
        g = next(n for n in self.on if n.startswith("L1.o_proj"))
        me_on, me_off = only(self.on[g], "me"), only(self.off[g], "me")
        (a, e), = me_on["me"]
        t = 1000 + 100 - a                                          # its busy edges start 100 edges into the wait
        self.assertLess(e - a + 100, W + 61)
        self.assertIsNone(self.reserve(self.on).collides(me_on, t, 2))
        self.assertIsNone(self.reserve(self.on).collides(self.on[g]["windows"], t, 2))
        self.assertEqual(self.reserve(self.off).collides(me_off, t, 2)[0], "me")    # as built: refused

    def test_real_busy_edges_still_refused(self):
        g = next(n for n in self.on if n.startswith("L1.o_proj"))
        me = only(self.on[g], "me")
        (a, e), = me["me"]
        (x, y), = only(self.on[self.first], "me")["me"][:1]
        for start in (x - (e - a) + 1, x, y - 1):                    # overlaps the waiting user's real qkv edges
            self.assertEqual(self.reserve(self.on).collides(me, 1000 + start - a, 2)[0], "me", start)


class EsFace(unittest.TestCase):
    """the KV PC es face: a token's embedding fetch against another user's KV writer"""
    ROW = dict({k: 100 for k in M.KV_LP_ROOTS}, writer_start=654, expected_quiet=2658, stage_end=8012,
               attention_issue=612, attention_run=616)

    def test_writer_inside_fetch_refused(self):
        self.assertNotIn(M.KV_ES, O.kv_lp_windows(self.ROW, 0))                      # as built: unchanged
        wr = {M.KV_ES: O.kv_lp_windows(self.ROW, 0, True)[M.KV_ES]}
        R = O.CyclicRes(1_000_000)
        R.add({M.KV_ES: [EW["kv_es"]]}, 10_000, 1)
        self.assertEqual(R.collides(wr, 10_000 - 654, 2)[0], M.KV_ES)
        self.assertEqual(R.collides(wr, 10_000 + 322 - 654, 2)[0], M.KV_ES)
        self.assertIsNone(R.collides(wr, 10_000 + 323 - 654, 2))


    def test_frame_check_refuses_other_users_attention_or_writer(self):
        rows = [self.ROW] * M.KV_STAGES
        gaps = [[0] * M.KV_STAGES for _ in range(M.KV_USERS)]
        H = 4 * 36 * 8012
        starts = {0: [0], 1: [36 * 8012 + 100]}
        self.assertEqual(M.check_kv_embedding_fetch(rows, gaps, starts, H, (2, 323)), 2)      # users far apart
        with self.assertRaisesRegex(ScheduleError, "inside user 1's embedding fetch"):
            M.check_kv_embedding_fetch(rows, gaps, {0: [0], 1: [400]}, H, (2, 323))


class Playback(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cal = O.compile_frame(16, p=dict(emb_wait=EW), layers=2)

    def test_fires_on_reserved_edges_and_after_wait(self):
        r = self.cal["emb_wait_checked"]
        self.assertEqual(r["fires"], len(O.playback(self.cal)["fires"]))
        self.assertEqual(r["waits"], sum(self.cal["tokens_per_frame"].values()))
        pb, H = O.playback(self.cal), self.cal["H"]
        for u, seq in self.cal["schedule"].items():
            for n, t0, b in seq:
                if M.EMB_ROW in b["windows"]:
                    self.assertFalse([t for t, uu, _ in pb["fires"] if uu == u and (t - t0) % H < W], (u, n, t0))
                    self.assertIn(((t0 + W) % H, u), [(s % H, uu) for s, uu, *_ in pb["starts"]])

    def test_layer0_rigid_up_to_the_q_group(self):
        seen = 0
        for u, seq in self.cal["schedule"].items():
            if u == 0:
                continue
            for i, (n, t0, b) in enumerate(seq):
                if n.startswith("L0.rmsnorm1"):
                    q = next(x for x in seq[i:] if x[0].startswith("L0.") and "attention" in x[0])
                    self.assertEqual(q[1] - t0, q[2]["l0_at"])
                    seen += 1
        self.assertTrue(seen)
        import copy
        cal = copy.copy(self.cal)
        s = {u: list(v) for u, v in cal["schedule"].items()}
        i = next(i for i, x in enumerate(s[1]) if x[0].startswith("L0.") and "attention" in x[0])
        s[1][i] = (s[1][i][0], s[1][i][1] + 1, s[1][i][2])
        cal["schedule"] = s
        with self.assertRaisesRegex(ScheduleError, "not rigid"):
            O.check_emb_wait(cal)

    def test_leaf_anchor_is_user0_l0_start(self):
        self.assertEqual(self.cal["leaf_anchor"], W)
        pb = O.playback(self.cal)
        self.assertEqual(min(s for s, u, stg, f, n, src, fl in pb["starts"] if u == 0 and stg == 1), W)
        H = self.cal["H"]
        want = sorted((x[0] - W - 1) % H for x in pb["starts"] if x[1] != 0)
        self.assertEqual([x[0] for x in O.leaf_list(self.cal, pb)], want)

    def test_overlapping_fetches_mutant_refused(self):
        import copy
        cal = copy.copy(self.cal)
        s = {u: list(v) for u, v in cal["schedule"].items()}
        i = next(i for i, x in enumerate(s[1]) if M.EMB_ROW in x[2]["windows"])
        j = next(x for x in s[0] if M.EMB_ROW in x[2]["windows"])
        s[1][i] = (s[1][i][0], j[1] + 50, s[1][i][2])
        cal["schedule"] = s
        with self.assertRaisesRegex(ScheduleError, "two embedding fetches overlap"):
            O.check_emb_wait(cal)

    def test_off_frame_has_no_new_keys(self):
        c = O.compile_frame(16, layers=2)
        self.assertNotIn("leaf_anchor", c)
        self.assertNotIn("emb_wait_checked", c)


if __name__ == "__main__":
    unittest.main()
