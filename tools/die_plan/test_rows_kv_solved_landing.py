import contextlib
import copy
import io
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import rows_kv_solved_landing as row


class SerializedLandingTests(unittest.TestCase):
    def test_separated_pin_view_records_branches_on_raw_plan(self):
        branch = {
            "name": "origin",
            "consumers": ["origin"],
            "base": "stale",
            "stages": [{"original": "old_terminal", "xy_um": [20, 2]}],
        }
        raw = {
            "partition_types": {
                "hgi": {
                    "outline_um": [100, 100],
                    "clock": {"landing_raw_branches": [branch]},
                }
            }
        }
        # schema.Plan detaches a type when it has to separate infrastructure pins.
        view = SimpleNamespace(types=copy.deepcopy(raw["partition_types"]))
        side = {"collector": {"types": {"hgi": {"mask": {"inputs": ["in", "near"]}, "bus_geometry": {}}}}}
        rtl = [
            "ot_dp_rrelay u_base (.clk(clk), .d(arst_n), .q(rst_rl_0));",
            "ot_dp_rrelay u_tap (.clk(clk), .d(rst_rl_0), .q(rst_n_t0));",
            "ot_dp_rrelay u_mid (.clk(clk), .d(rst_rl_0), .q(rst_rl_1));",
            "ot_dp_rrelay u_near (.clk(clk), .d(rst_rl_1), .q(rst_n_t1));",
        ]
        with contextlib.ExitStack() as stack:
            for obj, name, value in [
                (row.schema, "Plan", view),
                (row.rt, "for_type", {"depth": 2}),
                (row.rt, "rtl_lines", rtl),
                (row.rt, "start_relays", [{"q": "rst_rl_0", "xy": [10, 2]}, {"q": "rst_rl_1", "xy": [20, 2]}]),
                (row.cl, "ring_taps", []),
                (row, "placement_boxes", {}),
                (row.hr, "Raster", None),
            ]:
                stack.enter_context(patch.object(obj, name, return_value=value))
            # The nearer terminal adds a reset cycle. Only the original phase is admissible.
            stack.enter_context(patch.object(row.origin_raw, "band_reset_site",
                                            side_effect=lambda t, bus, taps, geom: (int(bus == "near"), [18, 2])))
            stack.enter_context(patch.object(row.hr, "OBSTACLE_AWARE", False))
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            with self.assertRaisesRegex(ValueError, "differs from branch terminal"):
                row.derive_selected(raw, Path("plan.json"), side, "hgi", keep_origin=True)
            self.assertFalse(row.hr.OBSTACLE_AWARE)
            result = row.derive_selected(raw, Path("plan.json"), side, "hgi")
            self.assertEqual(raw["partition_types"]["hgi"]["clock"].pop("landing_origin_raw"), "rst_n_t0")
            kept = row.derive_selected(raw, Path("plan.json"), side, "hgi", keep_origin=True)
            self.assertEqual(result, kept)
            self.assertFalse(row.hr.OBSTACLE_AWARE)
        self.assertEqual(result["hgi"]["maxhop"], 10)
        self.assertNotIn("landing_origin_raw", raw["partition_types"]["hgi"]["clock"])
        self.assertEqual(branch["base"], "rst_rl_0")
        self.assertEqual(branch["stages"][0]["original"], "rst_n_t0")


if __name__ == "__main__":
    unittest.main()
