"""test_reflow_kv.py -- unit tests of reflow_kv.py (synthetic stretched plan) + the arm G regression counts (skipped when the plans are absent).
Run: python3 -I -m unittest test_reflow_kv   (from the directory that holds reflow_kv.py)"""
import json, os, sys, unittest, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reflow_kv as R


def types(flip_part="R0"):
    """base type 100 x 100 with cores to y=60; grown +50 in y (strip at the N die edge) and +20 in x"""
    base = {"outline_um": [100, 100], "hard_cores": [{"origin_um": [10, 10], "outline_um": [50, 50]}],
            "clock": {"landing_contract": {"pins": [
                {"name": "n_face", "xy_um": [30, 97.5]},      # on the N face band
                {"name": "inner", "xy_um": [30, 40]},          # interior: stays
                {"name": "s_face", "xy_um": [30, 2.5]},        # S face: stays unless flipped
                {"name": "e_corner", "xy_um": [97, 50]}]}},
            "ft_slots": [{"name": "ft0", "in_face": "N", "out_face": "E", "regs_um": [[40, 98], [40, 60], [97, 50]],
                          "bit_sites_um": [[[40, 60], [41, 60]], [[97, 50], [98, 50]]], "stations": 3}]}
    grown = json.loads(json.dumps(base)); grown["outline_um"] = [120, 150]
    # die_frame_stretch left everything at its old place (strip at the die N/E edge)
    return {"partition_types": {"T": base}, "partitions": [{"name": "p", "type": "T", "orient": flip_part}]}, \
           {"partition_types": {"T": grown}, "partitions": [{"name": "p", "type": "T", "orient": flip_part}]}


class FaceRide(unittest.TestCase):
    def test_unflipped_strip_at_N_E(self):
        b, g = types()
        st = R.face_ride(b, g, {})
        pins = {p["name"]: p["xy_um"] for p in g["partition_types"]["T"]["clock"]["landing_contract"]["pins"]}
        self.assertEqual(pins["n_face"], [30, 147.5])      # +50 with the face
        self.assertEqual(pins["inner"], [30, 40])
        self.assertEqual(pins["s_face"], [30, 2.5])
        self.assertEqual(pins["e_corner"], [117, 50])      # +20 in x
        s = g["partition_types"]["T"]["ft_slots"][0]
        self.assertEqual(s["regs_um"][0], [40, 148])       # first station rides the N in face
        self.assertEqual(s["regs_um"][1], [40, 60])
        self.assertEqual(s["regs_um"][2], [117, 50])       # last station rides the E out face
        self.assertEqual(s["bit_sites_um"][1], [[117, 50], [118, 50]])   # its group moves rigidly with it
        self.assertEqual(s["bit_sites_um"][0], [[40, 60], [41, 60]])
        self.assertGreater(st["ft_station:in_face"], 0)

    def test_flipped_strip_at_S_W(self):
        b, g = types("R180")                                # flipped in x and y: the strip is at the type S / W face
        for p in g["partition_types"]["T"]["clock"]["landing_contract"]["pins"]:
            if p["name"] == "s_face": p["xy_um"][1] += 50   # the stretch shifted it with the contents
        R.face_ride(b, g, {})
        pins = {p["name"]: p["xy_um"] for p in g["partition_types"]["T"]["clock"]["landing_contract"]["pins"]}
        self.assertEqual(pins["s_face"], [30, 2.5])         # back on its face
        self.assertEqual(pins["n_face"], [30, 97.5])        # the N face is not the strip face

    def test_idempotent(self):
        b, g = types()
        R.face_ride(b, g, {}); once = json.dumps(g, sort_keys=True)
        R.face_ride(b, g, {}); self.assertEqual(once, json.dumps(g, sort_keys=True))

    def test_mixed_orientation_is_skipped(self):
        b, g = types()
        g["partitions"].append({"name": "q", "type": "T", "orient": "R180"})
        st = R.face_ride(b, g, {})
        self.assertIn("mixed_or_unused_orient:T", st)


class Relays(unittest.TestCase):
    def test_sub_legs(self):
        pts = R._sub([(0, 0), (1000, 300)], 400)
        self.assertTrue(all(abs(a[0] - b[0]) + abs(a[1] - b[1]) <= 400 + 1e-6 for a, b in zip(pts, pts[1:])))
        self.assertEqual(pts[0], (0, 0)); self.assertEqual(pts[-1], (1000, 300))
        self.assertEqual(R._sub([(0, 0), (100, 0)], 400), [(0, 0), (100, 0)])


class Egress(unittest.TestCase):
    def raw(self, node, xy):
        relays = [{"q": "rst_rl_207", "xy": [760.0, 8.6]}, {"q": "rst_rl_510", "xy": [1585.0, 818.0]}]
        return {"partition_types": {"T": {"clock": {"landing_contract": {
            "collector_tree": {"relays": relays},
            "collector_egress_um": [{"node": "rst_n_t16", "xy_um": [510.5, 8.6]}, {"node": node, "xy_um": xy}, [993.0, 13.0]]}}}}}

    def test_far_remapped_node_goes_back_to_nearest_own_relay(self):         # t40 case: rst_rl_510 sits 1,640 um from the egress site
        raw = self.raw("rst_rl_510", [753.9, 8.6]); st = collections.Counter(); notes = []
        R.egress_nodes(raw, st, notes)
        self.assertEqual(raw["partition_types"]["T"]["clock"]["landing_contract"]["collector_egress_um"][1]["node"], "rst_rl_207")
        self.assertEqual(st["egress_node_remapped"], 1); self.assertEqual(st["egress_leg_over"], 0)

    def test_kv_point_form_is_left_alone(self):                              # KV types: collector_egress_um = [x, y]
        raw = self.raw("rst_rl_207", [760.0, 8.6])
        raw["partition_types"]["T"]["clock"]["landing_contract"]["collector_egress_um"] = [510.5, 8.6]
        st = collections.Counter(); notes = []
        R.egress_nodes(raw, st, notes)
        self.assertEqual(dict(st), {})

    def test_name_missing_from_tree_and_long_leg_reported(self):             # t36 case
        raw = self.raw("rst_rl_785", [753.9, 8.6]); st = collections.Counter(); notes = []
        R.egress_nodes(raw, st, notes)
        self.assertEqual(st["egress_node_remapped"], 1)
        raw = self.raw("rst_rl_207", [760.0, 8.6])
        raw["partition_types"]["T"]["clock"]["landing_contract"]["collector_egress_um"][2] = [1400.0, 8.6]
        st = collections.Counter(); notes = []
        R.egress_nodes(raw, st, notes)
        self.assertEqual(st["egress_leg_over"], 1); self.assertTrue(any("EGRESS-LEG" in n for n in notes))


ARM_G = os.environ.get("KVR_ARM_G_RE")       # reflowed + hop-fixed arm G plan, with its G0 report beside it as ARM_G_G0
ARM_G_G0 = os.environ.get("KVR_ARM_G_G0")


@unittest.skipUnless(ARM_G_G0 and os.path.exists(ARM_G_G0), "arm G G0 report not present")
class ArmGRegression(unittest.TestCase):
    def test_counts(self):
        r = json.load(open(ARM_G_G0))
        c = collections.Counter(f["check"] for f in r["findings"] if str(f.get("level")).startswith("ERR"))
        self.assertLessEqual(r["errors"], 55)               # 1,089 before the re-flow (449 clock_landings, 378 stations, 255 hops, 7 ft_s0_window)
        self.assertEqual(c.get("ft_s0_window", 0), 0)
        self.assertLessEqual(c.get("clock_landings", 0), 37)


if __name__ == "__main__":
    unittest.main()
