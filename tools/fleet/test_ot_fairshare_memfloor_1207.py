"""per-host memory floor: no resume below the resume floor, but never leave a host with everything paused above the pause floor"""
import ot_fairshare as F


def job(k, idle=False):
    return dict(key=k, tier=1, stage=3, age=10, idle=idle, locked=False)


def guard(avail, running, paused=("p1", "p2")):
    names = ["r%d" % i for i in range(running)] + list(paused)
    return F.memory_guard([job(k) for k in names], set(names), set(paused), avail, F.DEFAULTS)


def test_no_resume_between_floors_while_jobs_run():
    assert not {"p1", "p2"} & guard(80, 20)


def test_one_resume_when_few_jobs_run():
    assert len({"p1", "p2"} & guard(80, 0)) == 1


def test_below_pause_floor_pauses_and_never_resumes():
    keep = guard(50, 10)
    assert not {"p1", "p2"} & keep and len(keep) == F.DEFAULTS["mem_min_running"]


def test_pauses_at_most_pause_max_per_tick():
    assert len(guard(50, 30)) == 30 - F.DEFAULTS["mem_pause_max"]


def test_stalled_host_below_pause_floor_still_finishes_something():
    assert len({"p1", "p2"} & guard(45, 3)) == 1
    assert not {"p1", "p2"} & guard(35, 3)
