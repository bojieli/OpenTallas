"""CFG7-CLK / qbank_N 12-08: which pin rectangles are not trusted as pin metal."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odb_short_scan as O  # noqa: E402

SIZE = (30.0, 60.0)


def test_a_face_stub_with_thin_shapes_hanging_off_it_is_the_pin():
    pins = {"ck": [("M5", 0.0, 4.092, 0.12, 4.572), ("M5", 0.096, 4.224, 0.12, 4.252)]}
    assert O.suspect_rects(pins, [], size=SIZE) == {}


def test_an_interior_block_and_a_rect_over_supply_stay_suspect():
    pins = {"clk": [("M5", 15.108, 30.0, 15.156, 30.48), ("M5", 4.464, 29.365, 15.96, 30.899)],
            "k": [("M5", 10.0, 10.0, 10.12, 10.142), ("M5", 10.0, 10.0, 10.024, 10.2)]}
    got = O.suspect_rects(pins, [("M5", 5.0, 4.0, 5.12, 56.0)], size=SIZE)
    assert got["clk"] == [pins["clk"][1]] and got["k"] == [pins["k"][0]]
    face = {"a": [("M5", 0.0, 29.0, 6.0, 31.0), ("M5", 0.0, 29.5, 0.05, 30.0)]}
    assert O.suspect_rects(face, [("M5", 5.0, 4.0, 5.12, 56.0)], size=SIZE)["a"] == [face["a"][0]]
