import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F  # noqa: E402


def job(key, threads, **kw):
    return dict(dict(key=key, threads=threads, stage=6, type=key, die=False, late=False, idle=False, locked=False, running=True, age=10.0), **kw)


def test_reserved_job_runs_outside_the_cap_and_displaces_nobody():
    others = [job("a", 8), job("b", 8)]
    die = job("die", 96, type=None, tile=True, locked=True, reserved=True)
    assert F.plan(others + [die], 16, 0.25, reserved_threads=96) == {"a", "b", "die"}


def test_reserved_share_is_bounded():
    others = [job("a", 8), job("b", 8, age=1.0)]
    die = job("die", 104, type=None, locked=True, reserved=True)
    assert F.plan(others + [die], 16, 0.25, reserved_threads=96) == {"a", "die"}          # the 8 threads over the share count
