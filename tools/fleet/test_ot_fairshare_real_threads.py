import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F  # noqa: E402


def test_measured_cores_count_after_three_samples_when_the_host_has_room():
    F.CORE_HIST.clear()
    got = [F.real_threads("j", c, 16, 16, 100.0, 192, False) for c in (6.2, 7.8, 7.1)]
    assert got == [16, 16, 8]


def test_oversubscribed_host_and_frozen_job_keep_the_estimate():
    F.CORE_HIST.clear()
    for _ in range(4):
        assert F.real_threads("j", 2.0, 16, 16, 180.0, 192, False) == 16
    assert F.real_threads("j", 0.0, 16, 16, 50.0, 192, True) == 16 and "j" not in F.CORE_HIST
