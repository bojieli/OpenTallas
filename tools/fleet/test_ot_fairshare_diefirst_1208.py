"""a die-level gate ranks ahead of block builds (it was paused 54 min as tier 3)"""
import ot_fairshare as F


def job(k, die, type_="t", **kw):
    return dict(dict(key=k, threads=8, stage=0, type=type_, die=die, late=False, idle=False, locked=False, running=True, age=10, paused_for=0, tile=False), **kw)


def test_die_gate_runs_before_a_block_build():
    jobs = [job("block", False, stage=5, age=900), job("gate", True, "u")]
    run = F.plan(jobs, 8, 0)
    assert "gate" in run and "block" not in run


def test_die_tiles_and_behind_work_keep_their_rank():
    jobs = [job("tile", True, "a", tile=True), job("behind", True, "b", behind=True), job("block", False, "c")]
    F.plan(jobs, 0, 0)
    assert {j["key"]: j["tier"] for j in jobs} == {"tile": 2, "behind": 5, "block": 0}
