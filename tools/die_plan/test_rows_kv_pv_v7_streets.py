import copy
import tempfile
import unittest
from pathlib import Path

from rows_kv_pv_v7_streets import collector_drop_list, east_corridor_targets, keep_interface, route_response_station, sync_input_landings, targets


class StreetsTest(unittest.TestCase):
    def test_input_declarations_follow_checked_existing_physical_pins(self):
        source = "fclk_in_i_astk_W__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data"
        ring = "fclk_in_i_slg_W_N_rsp_d1"
        edges = [{"port": source, "tap_um": [2.144, 271.968]}, {"port": ring, "tap_um": [2.144, 1409.824]}]
        pins = [{"name": e["port"], "dir": "in", "kind": "clock", "xy_um": [3.104, e["tap_um"][1]]} for e in edges]
        clock = {"edge_clocks": edges, "landing_contract": {"pins": pins}}
        original = copy.deepcopy(edges)
        changes = sync_input_landings(clock)
        self.assertEqual(len(changes), 2)
        self.assertEqual(edges, original)
        self.assertEqual([pin["xy_um"] for pin in pins], [e["tap_um"] for e in edges])
        edges[0]["tap_um"][0] = 3.104
        with self.assertRaisesRegex(ValueError, "unexpected input clock geometry"):
            sync_input_landings(clock)

    def test_declare_only_rebuilt_collector_rows(self):
        from compose_drop_guard import findings_for_pre

        old = {"relays": [{"name": "u_rrl_0", "tap": 0}, {"name": "u_rrl_1", "tap": 1}],
               "tap_depth": {"0": 2, "1": 3}, "tap_roles": {"0": "leaf", "1": "leaf"}}
        def plan(tree):
            return {"partition_types": {"kv3_pv_v7": {"clock": {"landing_contract": {"collector_tree": tree}}}}}
        base = plan(old)
        new = plan({"relays": [{"name": "u_rrl_0", "tap": None}],
                    "tap_depth": {"0": 2}, "tap_roles": {"0": "leaf"}})
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "row.json"
            self.assertEqual(collector_drop_list(base, new, out), 4)
            self.assertEqual(findings_for_pre(base, new, drop_list=str(out) + ".drop_list"), [])
            base["unrelated_row"] = {"value": 123}
            with self.assertRaisesRegex(ValueError, "outside rebuilt collector"):
                collector_drop_list(base, new, out)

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

    def test_two_macro_profile_keeps_response_depth_and_checks_geometry(self):
        from types import SimpleNamespace
        coords = [(648.0, 95.04), (648.0, 820.8), (146.88, 267.84)]
        dims = [(380.16, 190.08), (380.16, 190.08), (46.224, 49.68)]
        model = SimpleNamespace(n=3, core_origin=coords.__getitem__, dim=dims, W=1080.0, H=1520.64)
        cols = [{"inst": name, "origin_um": xy} for name, xy in
                (("pvg2_p3", [648, 43.2]), ("pvg2_p0", [648, 803.52]))]
        station = {"conn": "bus:o_astk_W__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p",
                   "from_um": [0, 271.829], "to_um": [1080, 271.728], "regs_um": [[381.444, 271.829], [762.889, 271.829]]}
        tile = {"hard_cores": cols, "internal_stations": [station]}
        moved, flipped = east_corridor_targets(tile)
        self.assertEqual(moved, {"pvg2_p3": [648, 95.04], "pvg2_p0": [648, 820.8]})
        self.assertEqual(flipped, {})
        route_response_station(model, tile)
        self.assertEqual(station["regs_um"], [[345.6, 324.0], [734.4, 324.0]])
        coords[2] = (340.0, 318.0)
        with self.assertRaises(ValueError):
            route_response_station(model, tile)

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
