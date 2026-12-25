#!/usr/bin/env python3
"""die_wire_reach_gate: injected defects fail; exclusions are counted, never passed silently."""
import unittest

import die_wire_reach_gate as G


def guide(**nets):
    out = []
    for n, boxes in nets.items():
        out += [n, "("] + ["0 0 %d 200 %s" % (int(um * 1000) + 200, layer) for um, layer in boxes] + [")"]
    return out


class T(unittest.TestCase):
    def judge(self, **nets):
        return G.judge(G.read_guide(guide(**nets)))

    def test_short_signal_passes(self):
        self.assertEqual(self.judge(w_a=[(400, "M5")])["verdict"], "PASS")

    def test_518um_on_m5_m7_fails_and_passes_on_m9(self):
        self.assertEqual(self.judge(w_a=[(260, "M5"), (258, "M7")])["verdict"], "FAIL")
        self.assertEqual(self.judge(w_a=[(518, "M9")])["verdict"], "PASS")

    def test_layers_add_up(self):
        self.assertEqual(self.judge(w_a=[(300, "M5"), (700, "M9")])["verdict"], "FAIL")

    def test_unlisted_layer_uses_smallest_reach(self):
        self.assertEqual(self.judge(w_a=[(500, "M11")])["verdict"], "FAIL")

    def test_clock_reset_provisional_counted_not_judged(self):
        r = self.judge(w_a=[(10, "M5")], ck_b1=[(900, "M5")], rstw_x=[(900, "M5")], pst_fE0=[(50000, "M5")])
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual(r["counts"], {"signal": 1, "clock": 1, "reset": 1, "provisional": 1})

    def test_listed_boundary_port_is_open_not_signal(self):
        nets = G.read_guide(guide(w_a=[(10, "M5")], rraw_hg=[(36000, "M9")]))
        self.assertEqual(G.judge(nets)["verdict"], "FAIL")
        r = G.judge(nets, provisional={"rraw_hg"})
        self.assertEqual((r["verdict"], r["counts"]["provisional"]), ("PASS", 1))

    def test_forwarded_clock_uses_slew_table(self):
        self.assertEqual(self.judge(landing_cland_clk__a=[(600, "M9")])["verdict"], "FAIL")
        self.assertEqual(self.judge(w_data=[(600, "M9")])["verdict"], "PASS")
        self.assertEqual(self.judge(landing_cland_clk__a=[(480, "M9")])["verdict"], "PASS")

    def test_no_signal_net_is_not_a_pass(self):
        self.assertEqual(self.judge(ck_b1=[(10, "M5")])["verdict"], "NONE")


if __name__ == "__main__":
    unittest.main()
