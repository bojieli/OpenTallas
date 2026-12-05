import unittest

from rs0_translation import solve


class TranslationTest(unittest.TestCase):
    def test_opposing_endpoints_with_unequal_horizontal_lengths(self):
        arcs = [(10, -110, "R", "r0", "r1"), (30, 90, "H", "h0", "h1")]
        result = solve(arcs)
        self.assertEqual(result["minimax_offset_um"], 0)
        self.assertEqual(result["translated"]["max_um"], 120)

    def test_shift_and_horizontal_floor(self):
        result = solve([(406, 800, "R", "r0", "r1")])
        self.assertEqual(result["minimax_offset_um"], 800)
        self.assertEqual(result["translated"], dict(max_um=406, over_405=1, over_580=0))
