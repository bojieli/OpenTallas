import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from tap_landing_core import landing
PIN = (1000, 0, 1032, 768); L = "M7"
PORT = ("M9", 1040, 200, 1080, 520)           # the 2b geometry: 40 nm port, 4 nm beside the 32 nm pin; the jog is V8 + M8 + V7


def stack(extra):
    return [("V8", 1042, 240, 1078, 276), ("M8", 1000, 230, 1090, 290)] + extra


def test_jog_lands_on_pin():
    ok, how = landing(PORT, stack([("V7", 1004, 240, 1028, 264), ("M7", 1000, 236, 1032, 268)]), PIN, L)
    assert ok and how == "via_on_pin"
def test_wire_ends_4nm_beside_pin_without_via_fails():
    ok, how = landing(PORT, stack([("M7", 1036, 240, 1100, 264)]), PIN, L)   # same-layer wire that stops 4 nm beside the pin
    assert not ok and how == "path_misses_pin"
def test_tap_moved_1um_away_without_wire_fails():
    ok, how = landing(("M9", 2040, 200, 2080, 520), stack([("V7", 1004, 240, 1028, 264)]), PIN, L)
    assert not ok and how == "no_path"
def test_via_pad_beside_the_pin_fails():
    ok, _ = landing(PORT, stack([("V7", 1040, 240, 1064, 264)]), PIN, L); assert not ok
def test_wire_overlapping_pin_lands():
    ok, how = landing(PORT, stack([("V7", 1040, 240, 1064, 264), ("M7", 1000, 236, 1064, 268)]), PIN, L)
    assert ok and how == "wire_on_pin"
def test_gap_in_the_stack_fails():
    ok, _ = landing(PORT, [("M8", 1000, 230, 1090, 290), ("V7", 1004, 240, 1028, 264)], PIN, L); assert not ok   # no V8 joins M9 to M8
def test_corner_touch_is_no_join():
    ok, _ = landing(PORT, stack([("V7", 1004, 240, 1028, 264), ("M7", 1000, 236, 1032, 268), ("M7", 1032, 768, 1100, 800)]), PIN, L); assert ok   # via already lands; corner shape irrelevant
    ok, _ = landing(PORT, stack([("M7", 1032, 768, 1100, 800)]), PIN, L); assert not ok
def test_wire_abutting_the_pin_edge_is_not_on_it():
    ok, _ = landing(PORT, stack([("V7", 1040, 240, 1064, 264), ("M7", 1032, 240, 1100, 264)]), PIN, L); assert not ok
def test_corner_only_joint_does_not_connect():
    pin = (1064, 264, 1100, 300)
    ok, _ = landing(PORT, stack([("V7", 1040, 240, 1064, 264), ("M7", 1040, 240, 1064, 264), ("M7", 1064, 264, 1100, 300)]), pin, L); assert not ok
    ok, _ = landing(PORT, stack([("V7", 1040, 240, 1064, 264), ("M7", 1040, 240, 1064, 270), ("M7", 1064, 264, 1100, 300)]), pin, L); assert ok   # shares an edge segment
def test_cut_half_beside_the_pin_is_no_landing():
    # pad 36 wide centred on a cut that is half beside the 32 nm pin: the pad overlaps the pin by 18 nm in x (< the 24 nm cut side) -> sliver, not landed
    ok, _ = landing(PORT, stack([("V7", 1020, 240, 1044, 264), ("M7", 1014, 234, 1050, 270)]), PIN, L); assert not ok
def test_cut_wholly_on_pin_with_pad_lands():
    ok, how = landing(PORT, stack([("V7", 1004, 240, 1028, 264), ("M7", 1000, 236, 1032, 268)]), PIN, L); assert ok and how == "via_on_pin"
def test_cut_over_pin_edge_with_wide_pad_but_enough_overlap():
    ok, _ = landing(PORT, stack([("V7", 1008, 240, 1032, 264), ("M7", 998, 232, 1040, 272)]), PIN, L); assert ok   # pad overlaps the pin by 32 x 40
def test_cut_hanging_off_the_pin_end_is_no_landing():
    ok, _ = landing(PORT, [("V8", 1042, 240, 1078, 276), ("M8", 1000, -20, 1090, 290), ("V7", 1004, -14, 1028, 10), ("M7", 1000, -18, 1032, 14)], PIN, L); assert not ok     # pad overlaps the pin end by 14 nm < 24 nm cut side
def test_cut_overlapping_the_pin_by_1nm_is_no_landing():
    ok, _ = landing(PORT, stack([("V7", 1031, 240, 1055, 264), ("M7", 1031, 236, 1067, 268)]), PIN, L); assert not ok
def test_port_on_the_pin_layer_is_not_a_wire_landing():
    ok, _ = landing(("M7", 1000, 100, 1032, 200), [], PIN, L); assert not ok     # the port itself overlapping the pin is the OVERLAP class of the gate, not wire metal
def test_cut_wider_than_the_metal_under_it_is_no_landing():
    ok, how = landing(PORT, stack([("V7", 1004, 240, 1060, 264), ("M7", 1000, 236, 1032, 268)]), PIN, L)
    assert how != "via_on_pin"     # the cut sticks out of pin+pad: not wholly on metal (the pad alone still sits on the pin as wire metal)
def test_cut_off_the_end_of_a_horizontal_pin_is_no_landing():
    hp = (0, 1000, 768, 1032)      # a pin that is long in x: the x direction is the long one, the overlap rule must hold in y AND x
    ok, _ = landing(("M9", 700, 1040, 740, 1080), [("V8", 702, 1040, 738, 1076), ("M8", 690, 1000, 750, 1090), ("V7", 756, 1004, 780, 1028), ("M7", 752, 1000, 784, 1032)], hp, L); assert not ok
    ok, _ = landing(("M9", 700, 1040, 740, 1080), [("V8", 702, 1040, 738, 1076), ("M8", 690, 1000, 750, 1090), ("V7", 700, 1004, 724, 1028), ("M7", 696, 1000, 728, 1032)], hp, L); assert ok
