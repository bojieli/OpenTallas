import unittest

from bftile_kit import CORE_NAMES, Port, canonicalize_cores, make_wrapper, ports, private_plan


class BFTileKitTest(unittest.TestCase):
    def test_core_names_retain_east_west_and_rom_slots(self):
        instances = [f"    {m} {name.replace('u_u_', 'u_region_')} (.clk(clk));"
                     for m, names in CORE_NAMES.items() for name in names]
        original = "\n".join(instances)
        bound, mapping = canonicalize_cores(original)
        for master, names in CORE_NAMES.items():
            for name in names:
                self.assertIn(f"{master} {name} (", bound)
        self.assertEqual(len(mapping), 13)
        with self.assertRaisesRegex(ValueError, "core inventories"):
            canonicalize_cores("\n".join(instances[:-1]))

    def test_wrap_preserves_direction_bit_width_and_every_named_connection(self):
        bound = """module ot_s81_bftile_cut_bound (
    input wire [0:0] i_clk,
    input wire i_rst,
    input wire [14:0] i_cc,
    output wire [1:0] o_so
);
endmodule
"""
        wrapper, buses = make_wrapper(bound, "ot_s81_bftile_test__t1", ["clk_c0"], "i_rst")
        self.assertEqual(buses, [Port("input", "i_cc", 15), Port("output", "o_so", 2)])
        self.assertEqual(ports(wrapper)[:3],
                         [Port("input", "clk_c0", 1), Port("input", "clk", 1), Port("input", "arst_n", 1)])
        self.assertIn(".i_rst(arst_n)", wrapper)
        self.assertIn(".o_so(o_so)", wrapper)
        with self.assertRaisesRegex(ValueError, "scalar reset"):
            make_wrapper(bound, "ot_s81_bftile_test__t1", ["clk_c0"], "i_cc")

    def test_plan_ports_and_window_follow_cut(self):
        tile = {"module": "old", "buses": [{"name": "old_bus", "face": "S", "width": 17,
                                           "window_um": [515.0, 653.4]}],
                "contents": [{"bind": {"old_bus": "bus:old_bus"}}], "relay_rank_sites": {"old": {}}}
        plan = {"partition_types": {"old": tile}, "partitions": [{"type": "old", "name": "bf0"}]}
        private_plan(plan, "new", [Port("input", "i_cc", 15), Port("output", "o_so", 2)])
        self.assertEqual(plan["partitions"][0]["type"], "new")
        self.assertEqual(plan["ports"][0]["dst"], {"part": "bf0", "bus": "i_cc"})
        self.assertEqual(plan["ports"][1]["src"], {"part": "bf0", "bus": "o_so"})
        self.assertLess(tile["buses"][0]["window_um"][1], tile["buses"][1]["window_um"][0])
        self.assertEqual(tile["contents"][0]["bind"]["o_so"], "bus:o_so")
        self.assertNotIn("relay_rank_sites", tile)


if __name__ == "__main__":
    unittest.main()

