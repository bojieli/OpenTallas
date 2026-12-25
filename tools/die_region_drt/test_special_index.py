import array

import region_drt as R


def test_window_select_matches_the_box_rule():
    boxes = array.array("q")
    for b in ((10, 10, 20, 20), (0, 10, 30, 12), (200, 200, 210, 210), (95, 50, 105, 60)):
        boxes.extend(b + (0, 0))
    _, inside, over = R.window_select(boxes, (0, 0, 100, 100))
    assert inside.tolist() == [True, True, False, False]
    assert over.tolist() == [True, True, False, True]


def test_clipped_boxes_matches_per_box_rule():
    import numpy as np
    arrays = tuple(np.array(v, dtype=np.int64) for v in ((0, 50, 500), (0, 50, 500), (10, 60, 600), (10, 60, 600)))
    assert list(R.clipped_boxes(arrays, (100, 100), (105, 105, 155, 155))) == [(105, 105, 110, 110), (150, 150, 155, 155)]
