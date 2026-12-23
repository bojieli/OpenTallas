import csv, io, contextlib, json, math, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(__file__))
import ring_window_check as R

T = 833.0
AP = T / 8


def c(depth, k, a, lo, hi, glo=0, ghi=None, ap=AP, t=T):
    return R.classify(depth, k, dict(A=a, d_lo=lo, d_hi=hi), t, ap, glo, ghi)


class Window(unittest.TestCase):
    def test_in(self):
        self.assertEqual(c(4, 0, 1, 0, 0.5 * T)["status"], "IN")            # L = 1.0 .. 1.5 T

    def test_edges_with_aperture(self):
        self.assertEqual(c(4, 0, 0, 0.5 * T + AP, 0.5 * T + AP + 100)["status"], "IN")
        self.assertEqual(c(4, 0, 0, 0.5 * T + AP - 1, 0.5 * T + AP + 100)["status"], "OUT_LOW")
        self.assertEqual(c(4, 0, 3, 0, 0)["status"], "IN")
        self.assertEqual(c(4, 0, 4, 0, 0)["status"], "OUT_HIGH")

    def test_per_instance_guards(self):
        self.assertEqual(c(8, 0, 5, 0, 0)["status"], "IN")                  # default guards 0..8: 5 T inside 0.5..7.5 T
        self.assertEqual(c(8, 0, 5, 0, 0, glo=0, ghi=4)["status"], "OUT_HIGH")   # GUARD_HI 4: window 0.5..3.5 T
        self.assertEqual(c(8, 0, 1, 0, 0, glo=2, ghi=8)["status"], "OUT_LOW")    # GUARD_LO 2: window 2.5..7.5 T
        self.assertEqual(c(4, 0, 1, 0, 0, glo=0, ghi=1)["status"], "UNKNOWN")    # LO + 2 <= HI violated
        self.assertEqual(c(4, 0, 1, 0, 0, glo=-1, ghi=4)["status"], "UNKNOWN")
        self.assertEqual(c(4, 0, 1, 0, 0, glo=0, ghi=5)["status"], "UNKNOWN")    # HI > DEPTH


class Refusals(unittest.TestCase):
    def unk(self, r):
        self.assertEqual(r["status"], "UNKNOWN", r)

    def test_nan_and_inf_and_types(self):
        nan = float("nan")
        self.unk(c(4, 0, 1, 0, nan))              # max() used to drop the NaN d_hi and say IN
        self.unk(c(4, 0, 1, nan, 0.5 * T))
        self.unk(c(4, 0, 1, 0, float("inf")))
        self.unk(R.classify(4, 0, dict(A=1, d_lo="0", d_hi=100), T, AP))
        self.unk(R.classify(4, 0, dict(A=1, d_lo=True, d_hi=100), T, AP))

    def test_a_must_be_integer(self):
        self.unk(R.classify(4, 0, dict(A=3.9, d_lo=0, d_hi=0), T, AP))      # truncated to 3 = IN, true 3.9 T = OUT
        self.unk(R.classify(4, 0, dict(A="3", d_lo=0, d_hi=0), T, AP))
        self.assertEqual(R.classify(4, 0, dict(A=3.0, d_lo=0, d_hi=0), T, AP)["status"], "IN")

    def test_swapped_and_implausible_d(self):
        self.unk(c(4, 0, 1, 500, 100))
        self.unk(c(4, 0, 1, 0, 1e6))
        self.unk(c(4, 0, 1, -1e6, 0))

    def test_aperture_period_depth(self):
        self.unk(c(4, 0, 9, 0, 0, ap=-5000))       # negative aperture turned A = 9 into IN
        self.unk(c(4, 0, 1, 0, 0, ap=T))           # aperture swallows the window
        self.unk(c(4, 0, 1, 0, 0, t=0.0))
        self.unk(c(4, 0, 1, 0, 0, t=float("nan")))
        for d in (0, 1, 2, 3, 6, 12):
            self.unk(c(d, 0, 1, 0, 0))

    def test_k_strap_range(self):
        self.unk(c(4, 64, -64, 0, 0))              # strap reads K 0: true lag -64 T, never IN
        self.unk(c(4, 32, -32, 0, 0))              # D4 strap range -32..31
        self.unk(c(4, -33, 33, 0, 0))
        self.assertEqual(c(4, 31, -30, 0, 0)["status"], "IN")
        self.assertEqual(c(4, -32, 33, 0, 0)["status"], "IN")
        self.unk(c(8, 64, -63, 0, 0))              # D8 strap range -64..63
        self.assertEqual(c(8, 63, -62, 0, 0)["status"], "IN")


class Cure(unittest.TestCase):
    def test_low_and_high_cured_by_k_and_verified(self):
        for k, lo, hi in ((0, -1.0 * T, -0.5 * T), (9, 0, 0.3 * T)):
            r = c(4, k, 0, lo, hi)
            self.assertEqual(r["cure"], "K", r)
            self.assertEqual(c(4, r["k_cure"], 0, lo, hi)["status"], "IN")

    def test_necessary_condition_is_not_enough(self):
        # spread 2290 ps <= 3 T - 2 ap = 2291, yet no whole shift fits: K 1 gives OUT_HIGH
        r = c(4, 0, 0, 0, 2290)
        self.assertEqual(r["status"], "OUT_LOW")
        self.assertNotEqual(r["cure"], "K")
        self.assertEqual(c(4, 1, 0, 0, 2290)["status"], "OUT_HIGH")
        self.assertEqual(r["cure"], "DEPTH8")
        self.assertEqual(c(8, r["k_cure"], 0, 0, 2290, ghi=8)["status"], "IN")

    def test_depth8_necessary_condition_is_not_enough(self):
        sp = 7 * T - 2 * AP - 1
        r = c(4, 0, 0, 0, sp)
        self.assertEqual(r["cure"], "NONE", r)
        sp8 = 7 * T - 2 * AP - 1
        r = c(8, 0, 0, 0, sp8)
        self.assertNotEqual(r["cure"], "K")

    def test_cure_stays_inside_the_strap(self):
        r = c(4, 31, 0, 0, 0)                      # L = 31 T needs a shift down; K stays <= 31
        self.assertEqual(r["status"], "OUT_HIGH")
        self.assertTrue(-32 <= r["k_cure"] <= 31, r)
        self.assertEqual(c(4, r["k_cure"], 0, 0, 0)["status"], "IN")


def q(k_tie, ka, xlo, xhi, **kw):
    return R.classify_qfd(k_tie, dict(k_abs=ka, x_lo=xlo, x_hi=xhi), kw.get("t", T), kw.get("ap", AP), kw.get("depth", 4))


class Qfd(unittest.TestCase):
    """window measured by RTL sim of ot_qfd_land: -T < L < 3T, L = K_abs*T + x"""

    def test_window_edges(self):                           # K_abs 2: L = 2T + x, window x in [-3T + ap, T - ap]
        self.assertEqual(q(2, 2, -3 * T + AP, -3 * T + AP + 100)["status"], "IN")
        self.assertEqual(q(2, 2, -3 * T + AP - 1, -3 * T + AP + 100)["status"], "OUT_LOW")
        self.assertEqual(q(2, 2, 0, T - AP)["status"], "IN")
        self.assertEqual(q(2, 2, 0, T - AP + 1)["status"], "OUT_HIGH")

    def test_silent_alias_is_out_and_flagged(self):
        r = q(2, 2, 8 * T, 8 * T + 100)                    # window shifted +8T: sim read constant age -8, fault 0
        self.assertEqual(r["status"], "OUT_HIGH")
        self.assertFalse(r["fault_visible"])
        r = q(2, 2, -8 * T, -8 * T + 100)
        self.assertEqual(r["status"], "OUT_LOW")
        self.assertFalse(r["fault_visible"])
        r = q(2, 2, 5 * T - 3 * T + 400, 5 * T - 3 * T + 500)  # L ~ 4.4T: between windows, the ring faults
        self.assertTrue(r["fault_visible"])

    def test_tie_must_match_absolute_k(self):
        self.assertEqual(q(2, 10, 0, 0)["status"], "OUT_HIGH")                                  # 10 = 2 mod 8, L = 10 T
        self.assertEqual(q(3, 10, 0, 0)["status"], "UNKNOWN")                                   # tie 3 != 10 mod 8
        self.assertEqual(q(8, 8, 0, 0)["status"], "UNKNOWN")                                    # tie is 3 bit: 0..7
        self.assertEqual(q(0, 8, -6 * T, -6 * T + 10)["status"], "IN")                          # K 8 -> tie 0 (2D)

    def test_refusals(self):
        nan = float("nan")
        for bad in (q(2, 2, 0, nan), q(2, 2.5, 0, 0), q(2, 2, 100, 0), q(2, 2, 0, 0, depth=8), q(2, 2, 0, 0, ap=-1),
                    q(2, 2, 0, 0, t=0.0), q(2, 2, 0, 1e9), R.classify_qfd(2, None, T, AP)):
            self.assertEqual(bad["status"], "UNKNOWN", bad)

    def test_cure_is_absolute_and_verified(self):
        r = q(2, 2, 0, 0.3 * T)                            # L = 2..2.3T: IN already
        self.assertEqual(r["status"], "IN")
        r = q(2, 2, 3 * T, 3.3 * T)                        # L = 5..5.3 T: OUT_HIGH, shift -3 puts it at 2..2.3 T
        self.assertEqual((r["status"], r["cure"], r["k_cure"]), ("OUT_HIGH", "K", -1))
        self.assertEqual(q((-1) % 8, -1, 3 * T, 3.3 * T)["status"], "IN")
        self.assertEqual(q(2, 2, 0, 4.2 * T)["cure"], "NONE")                                  # spread > D T: no K

    def test_cli_mode(self):
        td = tempfile.TemporaryDirectory()
        tsv, lag = os.path.join(td.name, "c.tsv"), os.path.join(td.name, "l.json")
        write_tsv(tsv, [("p1", 4, 2), ("p2", 4, 2)])
        json.dump({"unit": "ps", "ports": {"p1": dict(k_abs=2, x_lo=0, x_hi=100), "p2": dict(k_abs=10, x_lo=-8 * T, x_hi=-8 * T + 100)}}, open(lag, "w"))
        self.assertEqual(main_rc(tsv, lag, 2, ["--mode", "qfd"])[0], 0)
        json.dump({"unit": "ps", "ports": {"p1": dict(k_abs=2, x_lo=0, x_hi=100), "p2": dict(k_abs=10, x_lo=0, x_hi=100)}}, open(lag, "w"))
        self.assertEqual(main_rc(tsv, lag, 2, ["--mode", "qfd"])[0], 1)
        td.cleanup()


def write_tsv(path, rows, header=("port", "ring_depth", "ring_k")):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(header)
        for r in rows:
            w.writerow(r)


def main_rc(tsv, lag, n, extra=()):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = R.main([tsv, "--period-ps", "833", "--lag", lag, "--expect-count", str(n), *extra])
    return rc, buf.getvalue()


class Main(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.tsv = os.path.join(self.td.name, "c.tsv")
        self.lag = os.path.join(self.td.name, "lag.json")

    def tearDown(self):
        self.td.cleanup()

    def put(self, ports, unit="ps"):
        json.dump({"unit": unit, "ports": ports}, open(self.lag, "w"))

    GOOD = dict(A=1, d_lo=0, d_hi=100)

    def test_all_in_exit_0_only_with_matching_count(self):
        write_tsv(self.tsv, [("p1", 4, 0), ("p2", 4, 0)])
        self.put({"p1": self.GOOD, "p2": self.GOOD})
        self.assertEqual(main_rc(self.tsv, self.lag, 2)[0], 0)
        rc, out = main_rc(self.tsv, self.lag, 3)
        self.assertEqual(rc, 2)
        self.assertIn("!= expected 3", out)

    def test_empty_crossings_is_not_exit_0(self):
        write_tsv(self.tsv, [])
        self.put({})
        self.assertEqual(main_rc(self.tsv, self.lag, 0)[0], 2)
        open(self.tsv, "w").close()                                           # zero bytes
        self.assertEqual(main_rc(self.tsv, self.lag, 0)[0], 2)

    def test_lag_ports_not_in_tsv_are_listed(self):
        write_tsv(self.tsv, [("p1", 4, 0)])
        self.put({"p1": self.GOOD, "ghost": self.GOOD})
        rc, out = main_rc(self.tsv, self.lag, 1)
        self.assertEqual(rc, 2)
        self.assertIn("ghost", out)
        write_tsv(self.tsv, [("p1", 4, 0)])
        self.put({"other": self.GOOD})                                        # names only other ports
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)

    def test_unit_and_schema_required(self):
        write_tsv(self.tsv, [("p1", 4, 0)])
        json.dump({"p1": self.GOOD}, open(self.lag, "w"))                     # no unit wrapper
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)
        self.put({"p1": dict(A=3, d_lo=0.2, d_hi=0.9)}, unit="ns")            # ns would read as IN
        rc, out = main_rc(self.tsv, self.lag, 1)
        self.assertEqual(rc, 2)
        self.assertIn("REFUSED", out)

    def test_nan_in_json_file(self):
        write_tsv(self.tsv, [("p1", 4, 0)])
        open(self.lag, "w").write('{"unit": "ps", "ports": {"p1": {"A": 1, "d_lo": 0, "d_hi": NaN}}}')
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)

    def test_missing_column_and_duplicate(self):
        write_tsv(self.tsv, [("p1", 4)], header=("port", "ring_depth"))
        self.put({"p1": self.GOOD})
        rc, out = main_rc(self.tsv, self.lag, 1)
        self.assertEqual(rc, 2)
        self.assertIn("REFUSED", out)
        write_tsv(self.tsv, [("p1", 4, 0), ("p1", 4, 0)])
        self.assertEqual(main_rc(self.tsv, self.lag, 2)[0], 2)

    def test_non_integer_tsv_fields(self):
        write_tsv(self.tsv, [("p1", 4, "1.5")])
        self.put({"p1": self.GOOD})
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)

    def test_out_gives_exit_1_and_guard_columns(self):
        write_tsv(self.tsv, [("p1", 8, 0, 0, 4)], header=("port", "ring_depth", "ring_k", "guard_lo", "guard_hi"))
        self.put({"p1": dict(A=5, d_lo=0, d_hi=0)})                           # IN with default guards, OUT with HI 4
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 1)

    def test_wreg_column_shifts_k_by_one(self):
        # A=3, d=0.5T: L = (K+3)T + .5T; K_eff 0 -> 3.5T = edge (needs ap): use d=0.1T -> 3.1T IN; K_eff 1 -> 4.1T OUT_HIGH
        hdr = ("port", "ring_depth", "ring_k", "wreg")
        self.put({"p1": dict(A=3, d_lo=0.1 * T, d_hi=0.1 * T)})
        write_tsv(self.tsv, [("p1", 4, 1, 1)], header=hdr)                   # tie 1, wreg 1 -> K_eff 0 -> IN
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 0)
        write_tsv(self.tsv, [("p1", 4, 1, 0)], header=hdr)                   # same tie, no wreg -> K_eff 1 -> OUT
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 1)
        write_tsv(self.tsv, [("p1", 4, 1, 2)], header=hdr)                   # illegal wreg
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)

    def test_wreg_tie_outside_strap_range_is_unknown(self):
        hdr = ("port", "ring_depth", "ring_k", "wreg")
        self.put({"p1": dict(A=3, d_lo=0.1 * T, d_hi=0.1 * T)})
        # D4 strap range -32..31: tie 32 minus wreg 1 would be K 31 (in range): must still be UNKNOWN (exit 2), not judged
        write_tsv(self.tsv, [("p1", 4, 32, 1)], header=hdr)
        rc, out = main_rc(self.tsv, self.lag, 1)
        self.assertEqual(rc, 2)
        self.assertIn("UNKNOWN", out)
        write_tsv(self.tsv, [("p1", 4, -33, 1)], header=hdr)
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)
        write_tsv(self.tsv, [("p1", 8, 64, 1)], header=hdr)                    # D8 range -64..63
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 2)
        write_tsv(self.tsv, [("p1", 4, 31, 1)], header=hdr)                    # edge in range: judged (K_eff 30 -> L 33.1T, OUT)
        self.assertEqual(main_rc(self.tsv, self.lag, 1)[0], 1)

    def test_qfd_mode_refuses_a_wreg_column(self):
        write_tsv(self.tsv, [("p1", 4, 2, 1)], header=("port", "ring_depth", "ring_k", "wreg"))
        json.dump({"unit": "ps", "ports": {"p1": dict(k_abs=2, x_lo=0, x_hi=100)}}, open(self.lag, "w"))
        rc, out = main_rc(self.tsv, self.lag, 1, ["--mode", "qfd"])
        self.assertEqual(rc, 2)
        self.assertIn("wreg", out)
        write_tsv(self.tsv, [("p1", 4, 2)])                                    # without the column it is judged (IN)
        self.assertEqual(main_rc(self.tsv, self.lag, 1, ["--mode", "qfd"])[0], 0)

    def test_bad_cli_numbers(self):
        write_tsv(self.tsv, [("p1", 4, 0)])
        self.put({"p1": self.GOOD})
        self.assertEqual(main_rc(self.tsv, self.lag, 1, ["--aperture-ps", "-5000"])[0], 2)


if __name__ == "__main__":
    unittest.main()
