"""KV-CAL-A: the brute-force periodic-frame checker must find what a 3-raw-copy check misses."""
import copy
import json
import unittest
from pathlib import Path

from qwen_static_schedule import mu_calendar as M
from qwen_static_schedule import mu_frame_brute as B
from qwen_static_schedule import mu_opcal as O

ROOT = Path(__file__).resolve().parents[2]
KVB = ROOT / "results/rtl/mu_qwen_1018/kvboot"


def three_copy_miss(items, H):
    """the pre-fix pattern: raw copies at -H, 0, +H of each side, adjacent compare"""
    lst = sorted((a + k * H, b + k * H, u) for a, b, u in items for k in (-1, 0, 1))
    return not any(y[0] < x[1] for x, y in zip(lst, lst[1:]))


class Pieces(unittest.TestCase):
    def test_wrap_nested_and_far(self):
        share = lambda x, y: False
        self.assertEqual(B.clashes_of([(95, 105, 0), (5, 9, 1)], 100, share), [])
        self.assertTrue(B.clashes_of([(95, 106, 0), (5, 9, 1)], 100, share))
        self.assertTrue(B.clashes_of([(0, 50, 0), (1, 2, 0), (40, 41, 1)], 100, lambda x, y: x[2] == y[2]))
        self.assertTrue(B.clashes_of([(0, 101, 0)], 100, share))

    def test_unit_past_two_frames_missed_by_three_copies(self):
        far = [(10, 20, 0), (515, 525, 1)]
        self.assertTrue(three_copy_miss(far, 100))
        self.assertTrue(B.clashes_of(far, 100, lambda x, y: False))


class Frame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cal = O.compile_frame(16, layers=2)

    def shifted(self, user, idx, to):
        s = copy.copy(self.cal["schedule"])
        s[user] = list(s[user])
        n, _, b = s[user][idx]
        s[user][idx] = (n, to, b)
        return s

    def test_compiled_frame_clean(self):
        self.assertEqual(B.check_frame(self.cal["schedule"], self.cal["H"])["clashes"], [])

    def test_seeded_collision_and_past_two_frames(self):
        H, s = self.cal["H"], self.cal["schedule"]
        t1, t2 = s[1][0][1], s[2][0][1]
        self.assertTrue(B.check_frame(self.shifted(2, 0, t1), H)["clashes"])             # filler onto filler
        same = self.shifted(2, 0, t2 + 5 * H)                                            # the same cycle, 5 frames on
        r = B.check_frame(same, H)
        self.assertEqual(r["clashes"], [])
        self.assertGreater(r["span_over_H"], 2)
        r = B.check_frame(self.shifted(2, 0, t1 + 5 * H), H)                             # collides, 5 frames on
        self.assertTrue(r["clashes"])
        self.assertEqual(r["clashes"][0]["resource"] != "", True)


class KvCommitted(unittest.TestCase):
    """the committed F2 record of 10-19, from its own bytes (no compiler)"""

    def setUp(self):
        self.rec = json.loads((KVB / "kv_gap_receipt.json").read_text())
        img = [int(x, 16) for x in (KVB / "target1.hex").read_text().split()]
        self.rows = M.kv_rows_from_image(img[:326] + [img[470]])
        self.gaps = [img[326 + 36 * u: 362 + 36 * u] for u in range(4)]
        self.starts = {int(u): v for u, v in self.rec["token_starts"].items()}
        self.H = self.rec["frame"]["H"]

    def run_(self, starts):
        return B.check_kv(self.rows, self.gaps, starts, self.H, 1784, M.KV_LP_ROOTS[:8], M.KV_GO_ROOTS,
                          M.KV_META_HOLD)["clashes"]

    def test_clean_and_mutated(self):
        self.assertEqual(self.run_(self.starts), [])
        st = dict(self.starts, **{})
        st[2] = [self.starts[1][0]]                                                      # user 2 onto user 1
        self.assertTrue(self.run_(st))
        st[2] = [self.starts[1][0] + 7 * self.H]
        self.assertTrue(self.run_(st))
        st[2] = [self.starts[2][0] + 7 * self.H]
        self.assertEqual(self.run_(st), [])


if __name__ == "__main__":
    unittest.main()
