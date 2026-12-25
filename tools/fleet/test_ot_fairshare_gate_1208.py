"""REVIEW-R23: bind gates / probes run ahead of long builds, inside the cap, and get their resume turn"""
import ot_fairshare as F


def job(k, **kw):
    d = dict(key=k, threads=16, stage=6, type=k, die=False, late=False, idle=False, locked=False, running=True, age=1000)
    d.update(kw)
    return d


def test_gate_is_recognised_builds_are_not():
    assert F.is_gate("bash /x/S81-WIDEN-BIND/chanB/bind.sh", 8, 1e8)
    assert F.is_gate("/x/QC-STAGE/gate2/run.sh", 1, 1e9) and F.is_gate("kvgrt-arm3", 4, 12e9)
    assert not F.is_gate("bash /x/S81-WIDEN-BIND/t5/gen/run_kit.sh", 8, 1e9)
    assert not F.is_gate("/x/probe/route.sh", 16, 1e9) and not F.is_gate("/x/probe/r.sh", 4, 200e9)


def test_gates_run_first_in_a_bounded_share():
    builds = [job("b%d" % i) for i in range(8)]
    gates = [job("g%d" % i, threads=8, gate=True, running=False, late=True, paused_for=60) for i in range(5)]
    keep = F.plan(builds + gates, 128, 0.0)
    assert len([k for k in keep if k.startswith("g")]) >= 3 and sum(16 for k in keep if k.startswith("b")) < 128


def test_a_gate_gets_the_single_resume_of_the_tick():
    jobs = [job("old", tier=0), job("gate", threads=8, gate=True, tier=2, stage=0, age=1)] + [job("r%d" % i, tier=0) for i in range(12)]
    keys = {j["key"] for j in jobs}
    keep = F.memory_guard(jobs, set(keys), {"old", "gate"}, 200, F.DEFAULTS)
    assert "gate" in keep and "old" not in keep
