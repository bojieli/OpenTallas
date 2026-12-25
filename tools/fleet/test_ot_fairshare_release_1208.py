"""R25: a memory hold cannot last for ever on paused memory, and a host short of memory with idle threads resumes one job."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F  # noqa: E402

C = dict(mem_hold_gb=80, mem_release_gb=100, mem_resume_gb=64, mem_pause_gb=50, mem_escape_gb=34, resume_max=1, mem_pause_max=4, mem_min_running=0)


def line(age_min):
    return "epyc9 %s 90 GB available at %s: x\n" % (F.HOLD_TAG, time.strftime("%F %T", time.localtime(time.time() - 60 * age_min)))


def test_old_hold_lifts_with_free_memory_despite_paused():
    s = {"epyc9": dict(mem_avail_gb=250, paused_mem_gb=307)}
    assert "epyc9" in F.hold_lines(line(5), s, C)
    assert "epyc9" not in F.hold_lines(line(45), s, C)


def test_old_hold_stays_when_memory_is_short():
    assert "epyc9" in F.hold_lines(line(45), {"epyc9": dict(mem_avail_gb=60, paused_mem_gb=100)}, C)


def job(k, **kw):
    return dict(dict(key=k, threads=16, stage=5, age=100, idle=False, locked=False), **kw)


def test_escape_resumes_one_and_keeps_it():
    items = [job("p1"), job("p2", stage=3), job("r1")]
    esc = set()
    keep = F.memory_guard(items, {"p1", "p2", "r1"}, {"p1", "p2"}, 46, C, cap=192, escape=esc)
    assert "p1" in keep and "p2" not in keep and esc == {"p1"}
    keep = F.memory_guard(items, {"p1", "p2", "r1"}, {"p2"}, 40, C, cap=192, escape=esc)     # now running: not re-paused
    assert "p1" in keep and "p2" not in keep
    F.memory_guard(items, {"p1", "p2", "r1"}, {"p2"}, 30, C, cap=192, escape=esc)
    assert esc == set()
