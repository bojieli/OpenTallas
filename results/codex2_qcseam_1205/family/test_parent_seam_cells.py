import unittest
from parent_seam_cells import apply

TOP = """module parent (clk);
    input clk;
    wire [2:0] bus;
    wire fwd;
    tx send (
        .y(bus),
        .ckout(fwd)
    );
    rx recv (
        .d(bus),
        .fclk_in_d(fwd)
    );
    rx passive (
        .d(bus),
        .fclk_in_d(fwd)
    );
endmodule
"""
HB = "HB4xp67_ASAP7_75t_R"

class ParentSeamCellTest(unittest.TestCase):
    def test_only_selected_receiver_and_bits_change(self):
        net, counts = apply(TOP, {"recv/d": {"bits": {"1": 2}}}, HB)
        self.assertEqual(counts, {HB: 2})
        self.assertIn(".d({bus[2], qcseco_recv__d[1], bus[0]})", net)
        self.assertIn(".A(bus[1]), .Y(qcseco_recv__d_1_0_n)", net)
        self.assertIn(".A(qcseco_recv__d_1_0_n), .Y(qcseco_recv__d[1])", net)
        self.assertIn("rx passive (\n        .d(bus)", net)
        self.assertIn(".y(bus)", net)

    def test_clock_inverter_has_true_signal_polarity(self):
        net, counts = apply(TOP, {"recv/fclk_in_d": {"invert_clock": True}}, HB)
        self.assertEqual(counts, {"INVx4_ASAP7_75t_R": 1})
        self.assertIn(".A(fwd), .Y(qcseco_recv__fclk_in_d)", net)

    def test_missing_unsupported_and_out_of_range_are_errors(self):
        for var in ({"wrong/d": {"stages": 2}}, {"recv/bad": {"stages": 1}}, {"recv/d": {"bits":{"3": 1}}}, {"recv/d": {"invert_clock":True}}):
            with self.subTest(var=var), self.assertRaises(ValueError):
                apply(TOP, var, HB)

if __name__ == "__main__":
    unittest.main()
