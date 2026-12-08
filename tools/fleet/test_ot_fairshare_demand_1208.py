"""the cap counts the threads a job really has runnable, not only what it declared"""
import ot_fairshare as F


def test_middle_sample_ignores_a_spike_and_survives_a_pause():
    F.DEMAND.clear()
    for n in (16, 16, 40, 16, 15):
        got = F.demand_threads("j", n, False)
    assert got == 16
    assert F.demand_threads("j", 0, True) == 16
    assert F.demand_threads("new", 0, True) == 0


def test_runnable_threads_counts_this_process():
    import os
    assert F.runnable_threads([os.getpid()]) >= 1 and F.runnable_threads([999999999]) == 0
