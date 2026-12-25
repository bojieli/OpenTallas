"""derive() of qc_fabric_transport with the plan key qc_bt_lat_st_b (QC-START 12-24, option Z): st_a regions r0..r3 keep the plan pin
(BT_LAT 3), st_b regions r4..r7 were built at qc_bt_lat_st_b (1), so the bt_q return shift of an st_b region must differ from its
region shift by bt_b - bt (= -2) and by 0 for st_a.  Real derive() on a fake view; the cluster helpers are stubbed (their maths is
not under test)."""
import importlib.util, os, types, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "..", "physical", "die_plan", "qwen_compute", "bind", "qc_fabric_transport.py")
SUB = "dvs_E0.u_core.u_sub"


def load():
    spec = importlib.util.spec_from_file_location("qcft_derive_under_test", P)
    q = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(q)
    q.SLICES = ["E0"]
    q._column_pads = lambda view, s, side: (0, 0, 0, 0)
    q._cluster = lambda view, s, k, pads: (10, [])
    q._heads = lambda view, s, side: [f"{SUB}.u_xh{c}" for c in range(4)]
    return q


class View:
    def __init__(self, bt_b, bt_delta, bt=3, bt_define=2):
        self.bt_b, self.bt_delta, self.bt, self.bt_define = bt_b, bt_delta, bt, bt_define

    def delta(self, path, port, bits=None):
        if port == "bt_q_p" and path.startswith(f"{SUB}.u_r"):
            return self.bt_delta.get(int(path.rsplit("u_r", 1)[1]), 0)
        return 0

    def hi_pad_targets(self):
        return {}

    def bt_lat_targets(self):
        return {f"{SUB}.u_r{r}": (self.bt, self.bt_define) for r in range(8)}

    def bt_lat_st_b(self):
        return self.bt_b

    def has_port(self, path, port):
        return False


def run(bt_b, st_b_shift, **kw):
    """bt_q shift of regions 4..7 = st_b_shift (dict r -> shift overrides the 4..7 default)"""
    d = {r: (st_b_shift if r >= 4 else 0) for r in range(8)} if not isinstance(st_b_shift, dict) else st_b_shift
    return load().derive(View(bt_b, d, **kw))[0]


class DeriveKey(unittest.TestCase):
    def test_key_set_correct_shift_gives_3_and_1(self):
        p = run(1, -2)
        self.assertEqual([p[f"{SUB}.u_r{r}"]["BT_LAT"] for r in range(8)], [3, 3, 3, 3, 1, 1, 1, 1])

    def test_boundary_r3_with_the_st_b_shift_is_refused(self):
        with self.assertRaisesRegex(ValueError, r"u_r3.*differs.*needs 0"):
            run(1, {**{r: (-2 if r >= 4 else 0) for r in range(8)}, 3: -2})

    def test_boundary_r4_with_the_st_a_shift_is_refused(self):
        with self.assertRaisesRegex(ValueError, r"u_r4.*needs -2"):
            run(1, {**{r: (-2 if r >= 4 else 0) for r in range(8)}, 4: 0})

    def test_off_by_one_both_ways_is_refused(self):
        for bad in (-1, -3):
            with self.assertRaises(ValueError, msg=f"shift {bad}"):
                run(1, {**{r: (-2 if r >= 4 else 0) for r in range(8)}, 5: bad})

    def test_sign_of_the_expected_shift(self):
        # st_b built LATER than st_a (bt_b 4 vs 3): the shift is +1, not -1
        p = run(4, 1)
        self.assertEqual(p[f"{SUB}.u_r4"]["BT_LAT"], 4)
        with self.assertRaises(ValueError):
            run(4, -1)

    def test_key_absent_is_the_legacy_single_bt_lat(self):
        p = run(None, 0)
        self.assertEqual({p[f"{SUB}.u_r{r}"]["BT_LAT"] for r in range(8)}, {3})
        with self.assertRaises(ValueError):
            run(None, -2)

    def test_pin_one_means_no_bt_lat_param_for_st_a_and_key_value_for_st_b(self):
        # r0 pins BT_LAT 1 (no btab define): want = bt_b - 1; st_a rows carry no BT_LAT, st_b rows the key value
        p = run(2, 1, bt=1, bt_define=0)
        self.assertNotIn("BT_LAT", p[f"{SUB}.u_r0"])
        self.assertEqual(p[f"{SUB}.u_r4"]["BT_LAT"], 2)


if __name__ == "__main__":
    unittest.main()
