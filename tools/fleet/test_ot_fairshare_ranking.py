import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F  # noqa: E402


def job(key, **kw):
    return dict(dict(key=key, threads=8, stage=6, type=key, die=False, late=False, idle=False, locked=False, running=True, age=10.0), **kw)


def test_recorded_rebuilds_and_second_builds_pause_before_stage2_and_first_builds():
    jobs = [job("first"), job("dup", type="first", age=1.0), job("eco", late=True), job("recorded", type="r1")]
    assert F.plan(jobs, 16, 0.0, done={"r1"}) == {"first", "eco"}
    assert F.plan(jobs, 24, 0.0, done={"r1"}) == {"first", "eco", "dup"}


def test_on_a_memory_short_host_the_big_job_of_a_tier_runs():
    jobs = [job("small", mem=2e9, age=50.0), job("big", mem=50e9, age=1.0)]
    assert F.plan(jobs, 8, 0.0) == {"small"}
    assert F.plan(jobs, 8, 0.0, mem_short=True) == {"big"}
