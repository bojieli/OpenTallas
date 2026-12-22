import csv, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(__file__))
import ring_window_check as R

T = 833.0
AP = T / 8


def c(depth, k, a, lo, hi):
    return R.classify(depth, k, dict(A=a, d_lo=lo, d_hi=hi), T, AP)


class Ring(unittest.TestCase):
    def test_in(self):
        self.assertEqual(c(4, 0, 1, 0, 0.5 * T)["status"], "IN")           # L = 1.0 T .. 1.5 T

    def test_unknown_never_in(self):
        self.assertEqual(R.classify(4, 2, None, T, AP)["status"], "UNKNOWN")
        self.assertEqual(R.classify(4, 2, dict(A=0, d_lo=1.0), T, AP)["status"], "UNKNOWN")

    def test_edges_with_aperture(self):
        self.assertEqual(c(4, 0, 0, 0.5 * T + AP, 0.5 * T + AP + 100)["status"], "IN")
        self.assertTrue(c(4, 0, 0, 0.5 * T + AP - 1, 0.5 * T + AP + 100)["status"].startswith("OUT"))
        self.assertEqual(c(4, 0, 3, 0, 0)["status"], "IN")                 # 3 T < 3.5 T - ap
        self.assertEqual(c(4, 0, 4, 0, 0)["status"], "OUT_HIGH")           # 4 T > 3.5 T

    def test_low_out_is_cured_by_k_alone(self):
        r = c(4, 0, 0, -1.0 * T, -0.5 * T)                                 # L = -1T..-0.5T
        self.assertEqual((r["status"], r["cure"]), ("OUT_LOW", "K"))
        self.assertEqual(c(4, r["k_cure"], 0, -1.0 * T, -0.5 * T)["status"], "IN")

    def test_high_out_is_cured_by_k_alone(self):
        r = c(4, 9, 0, 0, 0.3 * T)                                         # L = 9T..9.3T
        self.assertEqual((r["status"], r["cure"]), ("OUT_HIGH", "K"))
        self.assertEqual(c(4, r["k_cure"], 0, 0, 0.3 * T)["status"], "IN")

    def test_wide_spread_needs_depth8(self):
        r = c(4, 1, 0, 0, 3.0 * T)                                         # spread 3T > 3T - 2ap
        self.assertEqual((r["status"], r["cure"]), ("OUT_SPREAD", "DEPTH8"))
        self.assertEqual(c(8, r["k_cure"], 0, 0, 3.0 * T)["status"], "IN")

    def test_too_wide_for_both(self):
        self.assertEqual(c(4, 1, 0, 0, 7.0 * T)["cure"], "NONE")

    def test_main_exit_codes_and_count(self):
        with tempfile.TemporaryDirectory() as td:
            tsv = os.path.join(td, "c.tsv")
            with open(tsv, "w", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["port", "ring_depth", "ring_k"])
                w.writerow(["p1", 4, 0])
                w.writerow(["p2", 4, 0])
            lag = os.path.join(td, "lag.json")
            json.dump({"p1": dict(A=1, d_lo=0, d_hi=100)}, open(lag, "w"))
            self.assertEqual(R.main([tsv, "--period-ps", "833", "--lag", lag]), 2)      # p2 unknown
            json.dump({"p1": dict(A=1, d_lo=0, d_hi=100), "p2": dict(A=1, d_lo=0, d_hi=100)}, open(lag, "w"))
            self.assertEqual(R.main([tsv, "--period-ps", "833", "--lag", lag]), 0)
            json.dump({"p1": dict(A=1, d_lo=0, d_hi=100), "p2": dict(A=9, d_lo=0, d_hi=100)}, open(lag, "w"))
            self.assertEqual(R.main([tsv, "--period-ps", "833", "--lag", lag]), 1)


if __name__ == "__main__":
    unittest.main()
