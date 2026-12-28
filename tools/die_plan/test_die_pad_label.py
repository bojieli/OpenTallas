"""Equal units must not split because of pad stages that stand in the die top (asbuilt.land_pad_at_die).

Binder._rel_desc is the label two instances of a partition type are compared with.  It used the member's whole pad, so three
QC crossbar types (cbn_q00, cbx_q10, 12-25) fell apart into variants although every instance keeps the same 0 stages inside."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402

LANE = {"iname": "b_d"}


def label(pad=None, die=0, part="p"):
    """the label of input bit 3, landed with `pad` stages of which `die` stand in the die top"""
    b = SimpleNamespace(bitpos={("src", part, 7, "o", 3): (LANE, 3)}, die_lane={(part, "b_d", 3): (die, "src")} if die else {})
    d = ("x", "src", 7, "o", 3, 0, part) + ((pad,) if pad is not None else ())
    return bind.Binder._rel_desc(b, part, d, {}, ())


@pytest.mark.parametrize("pad", [1, 2])
def test_all_stages_in_the_die_reads_like_no_pad(pad):
    assert label(pad, pad) == label() == ("bus", "b_d", 3)


def test_stages_inside_still_tell_units_apart():
    assert label(3, 1) == label(2) == ("bus", "b_d", 3, 2)      # 2 inside either way
    assert label(3) != label(2)
    assert label(3, 1) != label(3)
    assert label(1) != label()


def test_other_instance_or_bit_is_not_used():
    b = SimpleNamespace(bitpos={("src", "p", 7, "o", 3): (LANE, 3)}, die_lane={("q", "b_d", 3): (1, "src"), ("p", "b_d", 4): (1, "src")})
    assert bind.Binder._rel_desc(b, "p", ("x", "src", 7, "o", 3, 0, "p", 2), {}, ()) == ("bus", "b_d", 3, 2)
