"""per-host memory floor: no resume below the resume floor, but never leave a host with everything paused above the pause floor"""
import ot_fairshare as F


def job(k, idle=False):
    return dict(key=k, tier=1, stage=3, age=10, idle=idle, locked=False)


def guard(avail, running, paused=("p1", "p2"), memset=None):
    names = ["r%d" % i for i in range(running)] + list(paused)
    return F.memory_guard([job(k) for k in names], set(names), set(paused), avail, F.DEFAULTS, memset=memset)


def test_no_resume_between_floors_while_jobs_run():
    assert not {"p1", "p2"} & guard(42, 20)


def test_one_resume_per_tick_above_the_floor():
    assert len({"p1", "p2"} & guard(60, 20)) == 1


def test_pause_only_at_a_very_low_floor_one_per_tick():
    assert len(guard(40, 20) - {"p1", "p2"}) == 20
    assert len(guard(33, 20)) == 19


def test_never_more_than_a_few_paused_for_memory():
    held = ("m1", "m2", "m3")
    assert len(guard(33, 20, held, set(held)) - set(held)) == 20


def test_stalled_host_still_finishes_something():
    assert len({"p1", "p2"} & guard(40, 3)) == 1
    assert not {"p1", "p2"} & guard(31, 3)


def test_one_host_can_hold_earlier():
    c = dict(F.DEFAULTS, host_hold={"epyc10": [120, 150]})
    summ = {"epyc10": dict(mem_avail_gb=100), "epyc9": dict(mem_avail_gb=100)}
    text = F.hold_lines("", summ, c)
    assert "epyc10" in text and "epyc9" not in text
    assert "epyc10" in F.hold_lines(text, {"epyc10": dict(mem_avail_gb=140)}, c)
    assert "epyc10" not in F.hold_lines(text, {"epyc10": dict(mem_avail_gb=151)}, c)
