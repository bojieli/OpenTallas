"""FLEET-UTIL 12-06: the hub is a roam / repin target, repin after 600 s for the small preflight stages, a hub run is copied back."""
import unittest
import kit_wave_roam as R


class Ops:
    def __init__(self):
        self.calls = []
    def size_mb(self, h, p): return 300
    def copy(self, s, d, p, delete=True):
        self.calls.append((s, d, p, delete)); return 0, ""


class Hub(unittest.TestCase):
    def test_hub_is_a_candidate(self):
        ro = R.Roamer(Ops(), "/w", "epyc13", ["epyc13", "intel2", "localhost"], hub_names=("localhost", "intel2"))
        self.assertEqual(ro.others, ["intel2"])
        self.assertEqual(ro.before("preflight_route"), ["epyc13", "intel2"])

    def test_hub_run_is_copied_back(self):
        ops = Ops()
        ro = R.Roamer(ops, "/w", "epyc13", ["epyc13", "intel2"], hub_names=("localhost", "intel2"))
        ok, note = ro.after("geom", "ot-run: RAN on localhost\n")          # ot-run calls the hub localhost
        self.assertTrue(ok); self.assertEqual(ops.calls, [("intel2", "epyc13", "/w", False)])

    def test_admits_alias_and_constants(self):
        a = R.parse_admits("ot-run status: localhost admits 380 GB (x) load 1/112 | epyc7 admits 52 GB (y)")
        self.assertEqual(a["intel2"], 380); self.assertEqual(R.pick_alt(a, 10, {"epyc13"}, ["intel2", "epyc7"]), "intel2")
        self.assertEqual(R.REPIN_S, 600)
        self.assertIn("preflight_route", R.REPIN_STAGES)


if __name__ == "__main__":
    unittest.main()


class Guard(unittest.TestCase):
    def test_slots_bounded_and_kill_switch(self):
        import os, tempfile
        t = tempfile.mkdtemp()
        held = [R.take_slot(2, t), R.take_slot(2, t)]
        self.assertTrue(all(held)); self.assertIsNone(R.take_slot(2, t))
        held[0].close(); self.assertIsNotNone(R.take_slot(2, t))
        old = R.KILL_SWITCH; R.KILL_SWITCH = t + "/repick.off"
        try:
            argv = ["ot-run", "--hosts", "epyc13", "--dir", "/w/a", "--mem", "8"]
            self.assertTrue(R.is_movable(argv, ["epyc7"], "/w"))
            open(R.KILL_SWITCH, "w").close(); self.assertFalse(R.is_movable(argv, ["epyc7"], "/w"))
        finally:
            R.KILL_SWITCH = old
