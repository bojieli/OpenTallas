"""a small job paused long enough runs, inside the cap, in a bounded share"""
import ot_fairshare as F


def job(k, **kw):
    d = dict(key=k, threads=16, stage=6, type=k, die=False, late=False, idle=False, locked=False, running=True, age=1000, mem=40e9)
    d.update(kw)
    return d


def plan(jobs, cap=64):
    return F.plan(jobs, cap, 0.0, small=F.DEFAULTS)


def test_small_job_waits_then_runs_inside_the_cap():
    big = [job("b%d" % i) for i in range(5)]
    s = job("s", threads=4, stage=0, running=False, late=True, mem=1e9, paused_for=100)
    assert "s" not in plan(big + [s])
    keep = plan(big + [dict(s, paused_for=1000)])
    assert "s" in keep and sum(16 for k in keep if k.startswith("b")) + 4 <= 64


def test_share_is_bounded_and_big_jobs_do_not_use_it():
    small = [job("s%d" % i, threads=8, mem=1e9, paused_for=1000, running=False, late=True) for i in range(6)]
    heavy = job("h", threads=8, mem=60e9, paused_for=1000, running=False, late=True)
    keep = plan([job("b%d" % i) for i in range(8)] + small + [heavy], cap=72)     # no leftover for the fill pass
    assert len([k for k in keep if k.startswith("s")]) == 3 and "h" not in keep
