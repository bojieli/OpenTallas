import pathlib
SRC = (pathlib.Path(__file__).resolve().parent / "fail_route.py").read_text()


def test_live_owner_keeps_its_class():
    """P-FAILROUTE-HANDOVER-LOOP 11-29: the sticky-owner rule sits before the record lookup"""
    i, j = SRC.index("P-FAILROUTE-HANDOVER-LOOP"), SRC.index("if not rec and prev and prev_k != rec_k")
    assert i < j and "prev_owner in live" in SRC[i - 200:j]
