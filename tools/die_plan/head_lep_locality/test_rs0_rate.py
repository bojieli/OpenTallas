import unittest

from rs0_rate import model


class Hl1RateTest(unittest.TestCase):
    def test_raw_and_serialized_max_delay(self):
        sdc = """create_clock -name clk -period 833.0000 [get_ports clk]
create_clock -name vclk -period 833.0000
set_input_delay -max -35.1000 -clock vclk $non_clk_in
set_input_delay -33.4000 -clock vclk -max -add_delay [get_ports reset]
set_output_delay 166.6000 -clock vclk -max [get_ports out]
set_input_delay -min -90.0000 -clock vclk $non_clk_in
set_clock_uncertainty 25.0000 -hold [all_clocks]
set_max_delay -ignore_clock_latency 416.5000 -from [get_clocks clk] -to [get_clocks fclk_in_test]
"""
        new = model(sdc)
        self.assertEqual(new.count("-period 6000.0000"), 2)
        for required in ("-max 998.3000", "1000.0000 -clock", "1200.0000 -clock",
                         "-min -90.0000", "25.0000 -hold", "-ignore_clock_latency 3000.0000"):
            self.assertIn(required, new)
