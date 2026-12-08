"""PRIORITY-1207: near-export jobs, then the named examples in list order, then the rest; pause order is the reverse"""
import ot_fairshare as F


def job(k, **kw):
    d = dict(key=k, threads=16, stage=3, type=k, die=False, late=False, idle=False, locked=False, running=False, age=10)
    d.update(kw)
    return d


def test_near_then_named_in_order_then_rest():
    jobs = [job("old", running=True, age=1000), job("b", first=True, first_rank=1), job("a", first=True, first_rank=0), job("n", near=True)]
    assert F.plan(jobs, 16, 0.25) == {"n"}
    assert F.plan(jobs, 32, 0.25) == {"n", "a"}
    assert F.plan(jobs, 48, 0.25) == {"n", "a", "b"}


def test_named_resume_between_the_floors_and_pause_last():
    jobs = [job("r%d" % i) for i in range(12)] + [job("p", tier=1), job("n", near=True, tier=1)]
    keys = {j["key"] for j in jobs}
    keep = F.memory_guard(jobs, set(keys), {"p", "n"}, F.DEFAULTS["mem_pause_gb"] + 10, F.DEFAULTS)
    assert "n" in keep and "p" not in keep


def test_late_route_passes_are_near():
    assert F.near_text("[INFO DRT-0195] Start 5th optimization iteration.\nCompleting 100% with 120 violations.")
    assert not F.near_text("[INFO DRT-0195] Start 1st optimization iteration.\nCompleting 100% with 90000 violations.")
