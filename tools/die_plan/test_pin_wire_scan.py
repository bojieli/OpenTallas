import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pin_wire_scan as P  # noqa: E402


class T(unittest.TestCase):
    def test_overlap(self):
        self.assertTrue(P.overlaps((0, 0, 10, 10), (5, 5, 15, 15)))
        self.assertFalse(P.overlaps((0, 0, 10, 10), (10, 0, 20, 10)))   # abut is not a short
        self.assertFalse(P.overlaps((0, 0, 10, 10), (0, 11, 10, 20)))


if __name__ == "__main__":
    unittest.main()
