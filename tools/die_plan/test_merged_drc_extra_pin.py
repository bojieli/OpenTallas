#!/usr/bin/env python3
"""extra_pin_metal: the core whose pin metal the view lists wins over one carrying an unlisted box (dsfd_node_NNfd 8b35d3fe vs 7446189f)."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_drc_record as R

PIN = ["M4", 43.121, 38.352, 43.2, 38.376]
BOX = ["M4", 43.081, 38.208, 43.121, 38.376]


def view(rects):
    return dict(origin=[0.0, 0.0], size=[43.2, 77.76], pins={"clk[0]": dict(use="CLOCK", rects=rects)})


def core(rects):
    return dict(die=[0.0, 0.0, 43.2, 77.76], bterms={"clk[0]": dict(use="CLOCK", rects=rects)}, pg={})


class T(unittest.TestCase):
    def test_new_view_rejects_box(self):
        self.assertEqual(R.extra_pin_metal(view([PIN]), core([PIN])), 0)
        self.assertEqual(R.extra_pin_metal(view([PIN]), core([PIN, BOX])), 1)

    def test_old_view_unchanged(self):
        self.assertEqual(R.extra_pin_metal(view([PIN, BOX]), core([PIN, BOX])), 0)
        self.assertEqual(R.extra_pin_metal(view([PIN, BOX]), core([PIN])), 0)


if __name__ == "__main__":
    unittest.main()
