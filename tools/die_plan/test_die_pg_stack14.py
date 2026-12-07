"""die_pg_stack14 geometry.  Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_die_pg_stack14.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_pg_stack14 as P  # noqa: E402
import stack14 as S  # noqa: E402


def test_rows_are_the_block_pad_rows():
    rows = P.m14_rows(100000)
    pads = S.pad_rects((100.0, 100.0), (0.288, 0.096, 8.64, 8.448), 4.32, [])
    pad_y = {round((b + d) / 2 * 1000) for _a, b, _c, d in pads}
    assert pad_y <= {y for y, _ in rows} and [n for _, n in rows[:3]] == ["VDD", "VSS", "VDD"]


def test_contacts_stay_in_the_pad_rows_of_the_same_net():
    rows, s13 = P.m14_rows(100000), P.m13_stripes(100000)
    got, why = P.contacts((21264, 4320, 21552, 95680), "VSS", 0, 100000, rows, s13)
    assert got and all((y - 2160) // 4320 % 2 == 1 and 4411 <= y <= 100000 - 4411 for _x, y, _l in got)
    assert all(x == 21408 for x, _y, _l in got) and not why


def test_other_net_m13_and_block_metal_are_skipped():
    rows, s13 = P.m14_rows(100000), P.m13_stripes(100000)
    x, net = s13[0]                                        # a VDD stripe
    pin = (x - 144, 4320, x + 144, 95680)
    got, why = P.contacts(pin, "VSS", 0, 100000, rows, s13)
    assert not got and why["other_net_m13"] > 0
    got, why = P.contacts(pin, "VDD", 0, 100000, rows, s13)
    assert got and not any(land for *_x, land in got)      # already under its own stripe
    got, why = P.contacts(pin, "VDD", 0, 100000, rows, s13, metal=[(0, 0, 100000, 100000)])
    assert not got and why["block_metal"] > 0


def test_mirrored_placement():
    assert P.place_rect("MY", 1000, 0, 100, 50, (10, 0, 20, 5)) == (1080, 0, 1090, 5)
    assert P.place_rect("MX", 0, 1000, 100, 50, (10, 0, 20, 5)) == (10, 1045, 20, 1050)


def test_blocked_pad_slides_along_its_strap_or_is_dropped():
    assert P.slide(10000, [], 440) == 10000
    assert P.slide(10000, [(9900, 10010)], 440) == 10150            # just above the metal, pad half 100 + spacing 40
    assert P.slide(10000, [(9000, 11000)], 440) is None
    rows, s13 = P.m14_rows(100000), P.m13_stripes(100000)
    got, why = P.contacts((21264, 4320, 21552, 95680), "VSS", 0, 100000, rows, s13, blocked_y=[(0, 100000)])
    assert not got and why["no_free_y"] > 0
    assert P.thin(list(range(10)), 4) == [0, 4, 8, 9]


def test_blocked_list_lookup_by_name_or_map():
    blk = {"mod__t1": {"1": [[0, 1]]}, "plain": {}}
    assert P.blocked_of("plain", blk, {}) == {} and P.blocked_of("m", blk, {"m": "mod__t1"}) == blk["mod__t1"]
    assert P.blocked_of("other", blk, {}) is None
