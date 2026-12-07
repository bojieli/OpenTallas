"""R17 12-07: the stage-1 record is written as soon as the route is done, not after the abstract steps."""
import re
from pathlib import Path

SRC = (Path(__file__).resolve().parent / "gen_phys.py").read_text()


def test_route_done_is_marked_between_finish_and_abstract():
    i, j = SRC.index("do-finish; rc="), SRC.index("touch /work/route_done")
    k = SRC.index("do-generate_abstract", i)
    assert i < j < k


def test_waiter_starts_before_the_run_and_the_late_block_reuses_its_record():
    w = SRC.index("S1BG=$!")
    assert w < SRC.index("touch /work/route_done")
    assert 'S1O=$(cat "$K/stage1.early"' in SRC and 'kill "$S1BG"' in SRC
