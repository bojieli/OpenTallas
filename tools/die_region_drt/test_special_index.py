import array

import region_drt as R


def test_window_select_matches_the_box_rule():
    boxes = array.array("q")
    for b in ((10, 10, 20, 20), (0, 10, 30, 12), (200, 200, 210, 210), (95, 50, 105, 60)):
        boxes.extend(b + (0, 0))
    _, inside, over = R.window_select(boxes, (0, 0, 100, 100))
    assert inside.tolist() == [True, True, False, False]
    assert over.tolist() == [True, True, False, True]
