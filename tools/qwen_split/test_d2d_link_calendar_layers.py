"""d2d_link_calendar: all 36 layers of the RoPE token run have one length, also when a service pad lifts the later ones above the floor."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from d2d_link_calendar import equal_layer_starts  # noqa: E402


def steps(starts, end):
    return {b - a for a, b in zip(starts, starts[1:] + [end])}


class LayerStarts(unittest.TestCase):
    def test_floor(self):                                          # images of record: every need lies below the floor
        s, end = equal_layer_starts(1693, 8012, [7000] + [7500] * 35)
        self.assertEqual((len(s), s[0], steps(s, end)), (36, 1693, {8012}))

    def test_first_layer_follows_the_longer_ones(self):            # n30: L0 needs less than L1..L35
        s, end = equal_layer_starts(1693, 8012, [8206] + [8466] * 35)
        self.assertEqual(steps(s, end), {8466})
        self.assertEqual(end, 1693 + 36 * 8466)

    def test_any_layer_sets_the_length(self):
        for i in (0, 17, 35):
            need = [8100] * 36
            need[i] = 8300
            self.assertEqual(steps(*equal_layer_starts(0, 8012, need)), {8300})


if __name__ == '__main__':
    unittest.main()
