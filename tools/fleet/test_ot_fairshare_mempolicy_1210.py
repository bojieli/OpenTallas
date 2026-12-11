"""MEMPOLICY_1210: freeze only a job that holds >= 16 GB and only when memory is the constraint"""
import ot_fairshare as F


def test_freeze_needs_memory_pressure_and_size():
    big, small = {"mem": 40e9}, {"mem": 3e9}
    assert F.freeze_allowed(big, True)
    assert not F.freeze_allowed(big, False)          # CPU cap alone: a freeze frees no RAM
    assert not F.freeze_allowed(small, True)         # too small to matter
    assert F.freeze_allowed({"mem": 16e9}, True) and not F.freeze_allowed({"mem": 15.9e9}, True)
    assert not F.freeze_allowed({}, True)
    assert F.freeze_allowed({"mem": 8e9}, True, 4)
