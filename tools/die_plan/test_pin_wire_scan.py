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

    def test_exempt(self):
        self.assertTrue(P.exempt("a", "a", ()))
        self.assertTrue(P.exempt("a", None, {"a"}))
        self.assertFalse(P.exempt("a", None, {"b"}))

    def test_bbox(self):
        a = ["x", "--bbox", "1,2,3.5,4", "y"]
        self.assertEqual(P.parse_bbox(a), (1.0, 2.0, 3.5, 4.0))
        self.assertEqual(a, ["x", "y"])
        self.assertIsNone(P.parse_bbox(["x"]))
        with self.assertRaises(ValueError):
            P.parse_bbox(["--bbox", "3,2,1,4"])


if __name__ == "__main__":
    unittest.main()
