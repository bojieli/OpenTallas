"""criterion "pins" of clock_free_bays equals die_real_block_check RULE=column on the same raster shapes"""
import random

import numpy as np

import clock_free_bays as C
from die_real_block_check import column_for

CELLS = {"INV": {"width_nm": 1620, "pins": [["A", [[90, 63, 108, 207]]], ["Y", [[1300, 99, 1500, 117], [1480, 63, 1498, 207]]]]},
         "TIGHT": {"width_nm": 540, "pins": [["A", [[72, 117, 270, 153]]], ["Y", [[200, 117, 380, 153]]]]}}


def gate(blocked, x, y, cell, orient, mirror):
    """the checker on one placed cell: blocked pixels and the two M2 followpin rails are the hits, pins share nothing"""
    c = CELLS[cell]
    w = c["width_nm"]
    hits = [(i * C.PX, j * C.PY, (i + 1) * C.PX, (j + 1) * C.PY) for j, i in blocked]
    hits += [(0, y - 9, 10 ** 6, y + 9), (0, y + C.ROW - 9, 10 ** 6, y + C.ROW + 9)]
    taken = []
    for _, rects in c["pins"]:
        placed = []
        for x0, y0, x1, y1 in rects:
            if mirror:
                x0, x1 = w - x1, w - x0
            if orient == "FS":
                y0, y1 = C.ROW - y1, C.ROW - y0
            placed.append((x + x0, y + y0, x + x1, y + y1))
        got = column_for(placed, hits, taken)
        if got is None:
            return False
        taken.append(got)
    return True


def test_pin_ok_equals_the_column_gate_on_random_metal():
    rnd = random.Random(7)
    seen = set()
    for trial in range(120):
        NX, NY, y = 80, 18, 6 * C.PY
        blk = np.zeros((NY, NX), bool)
        for _ in range(rnd.choice((0, 5, 20, 60, 140))):
            blk[rnd.randrange(4, 14), rnd.randrange(NX)] = True
        blocked = [tuple(p) for p in np.argwhere(blk)]
        xs = np.arange(2, 40, 1)
        for name in CELLS:
            for o in ("N", "FS"):
                got = C.pin_ok(np, blk, y, xs, {name: CELLS[name]}, o)
                want = [all(gate(blocked, int(i) * C.PX, y, name, o, m) for m in (False, True)) for i in xs]
                assert got.tolist() == want, (trial, name, o)
                seen.update(want)
    assert seen == {True, False}


def test_two_clear_columns_away_from_the_pins_are_not_enough():
    blk = np.zeros((18, 80), bool)
    y, xs = 6 * C.PY, np.array([10])
    assert C.pin_ok(np, blk, y, xs, {"INV": CELLS["INV"]}, "N")[0]
    blk[6:12, 10:14] = True          # metal over pin A only: the rest of the 1.62 um body still holds many clear columns
    assert not C.pin_ok(np, blk, y, xs, {"INV": CELLS["INV"]}, "N")[0]
