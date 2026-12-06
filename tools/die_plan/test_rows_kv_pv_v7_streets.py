import copy
import unittest

from rows_kv_pv_v7_streets import keep_interface, targets


class StreetsTest(unittest.TestCase):
    def test_hold_seam_coordinates_before_collector_reselection(self):
        seam = dict(pins=[{"xy_um": [9, 20]}], collector_root_xy=[10, 20],
                    collector_children=[{"node": "n1", "xy_um": [10, 22]}])
        base = dict(reset_spine_pins=[{"sites_um": [[10, 30]]}], reset={"tap_um": [10, 32]},
                    clock={"tap_um": [10, 34], "landing_contract": seam})
        candidate = copy.deepcopy(base)
        candidate["clock"]["landing_contract"]["pins"][0]["xy_um"][1] += 1
        candidate["clock"]["landing_contract"]["collector_children"][0]["xy_um"][1] += 1
        candidate["reset_spine_pins"][0]["sites_um"][0][1] += 1
        candidate["reset"]["tap_um"][1] += 1
        candidate["clock"]["tap_um"][1] += 1
        keep_interface(base, candidate)
        self.assertEqual(candidate, base)
        candidate["clock"]["landing_contract"]["collector_children"][0]["node"] = "n2"
        self.assertEqual(base["clock"]["landing_contract"]["collector_children"][0]["node"], "n1")

    def test_joins_centered_only_east_column_raised(self):
        cores = []
        for col, x in enumerate((14.736, 648.0)):
            for k, y in enumerate((43.2, 336.96, 803.52, 1097.28)):
                cores.append(dict(inst=f"pair{col}_{k}", module="kv3_pv_pair",
                                  origin_um=[x, y], outline_um=[380.16, 190.08]))
            cores.append(dict(inst=f"join{col}", module="kv3_pv_join",
                              origin_um=[x + 60.48, 604.8], outline_um=[172.8, 172.8]))
        moves, flips = targets(dict(outline_um=[1080.0, 1520.64], hard_cores=cores))
        self.assertEqual(set(moves), {"join0", "join1"} | {f"pair1_{k}" for k in range(4)})
        self.assertEqual(flips, {})
        self.assertEqual(moves["pair1_0"], [648.0, 95.04])
        for col, lower, upper in ((0, 336.96, 803.52), (1, 388.8, 855.36)):
            y = moves[f"join{col}"][1]
            self.assertAlmostEqual(y - lower - 190.08, 51.84)
            self.assertAlmostEqual(upper - y - 172.8, 51.84)


if __name__ == "__main__":
    unittest.main()
