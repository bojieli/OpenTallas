import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_pins as V

WIRE = [(0, 0, 100, 20)]


def pin(inst, name, shapes, box, terms=3):
    return dict(inst=inst, pin=name, net="n_" + name, terms=terms, shapes=shapes, box=box)


def test_touch_is_closed_box_contact():
    assert V.touches(WIRE, (100, 0, 120, 20))          # abutting counts
    assert not V.touches(WIRE, (101, 0, 120, 20))


def test_a_pin_left_unconnected_fails_the_clone():
    good = [pin("c0", "CK", WIRE, (10, 0, 12, 20)), pin("c0", "D", WIRE, (50, 0, 52, 20)), pin("c0", "QN", WIRE, (90, 0, 92, 20))]
    recs, cok, ctot, pok, ptot = V.judge(good + [pin("c1", "CK", WIRE, (10, 0, 12, 20)), pin("c1", "D", WIRE, (50, 0, 52, 20)), pin("c1", "QN", WIRE, (90, 0, 92, 20))])
    assert (cok, ctot, pok, ptot) == (2, 2, 6, 6)
    bad = good + [pin("c1", "CK", [], (10, 0, 12, 20)), pin("c1", "D", WIRE, (50, 0, 52, 20)), pin("c1", "QN", WIRE, (90, 0, 92, 20))]   # CK: net has no wire
    recs, cok, ctot, pok, ptot = V.judge(bad)
    assert (cok, ctot, pok, ptot) == (1, 2, 5, 6) and [r["why"] for r in recs if not r["ok"]] == ["net has no wire"]
    far = good + [pin("c1", "CK", WIRE, (500, 500, 502, 520)), pin("c1", "D", WIRE, (50, 0, 52, 20)), pin("c1", "QN", WIRE, (90, 0, 92, 20))]      # wire exists but not at the pin
    assert V.judge(far)[1:3] == (1, 2)


def test_single_terminal_net_needs_no_wire_and_empty_input_is_not_connected_16_of_16():
    assert V.judge([pin("c0", "Q", [], (0, 0, 1, 1), terms=1)])[1:3] == (1, 1)
    assert V.judge([])[1:5] == (0, 0, 0, 0)
