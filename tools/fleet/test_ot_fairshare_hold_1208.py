"""one pause mechanism the controller honours, and capacity use when memory sits just above the pause floor"""
import ot_fairshare as F


def job(**kw):
    return dict(dict(key="u", units=["oth-x-1"], containers=["dpkit-abc-1"], text="/srv/claude/LANE/kit", threads=8, tier=1, stage=3, age=1, idle=False, locked=False), **kw)


def test_hold_then_release(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "CONF_DIR", str(tmp_path))
    monkeypatch.setattr(F, "STATE_DIR", str(tmp_path))
    monkeypatch.setattr(F, "HOLDS", str(tmp_path / "held"))
    F.set_hold("dpkit-abc-1", "LANE", "waits for the new database")
    s = {"paused": {"u": {"since": 1}}}
    assert F.hold_step(s, "u", job(), F.holds(), 5) == "held" and "u" not in s["paused"] and "u" in s["held"]
    F.set_hold("dpkit-abc-1", release=True)
    assert F.hold_step(s, "u", job(), F.holds(), 9) is None and "u" in s["paused"] and not s["held"]


def test_idle_cap_resumes_one_above_the_pause_floor():
    items = [job(key="r%d" % i, threads=4) for i in range(10)] + [job(key="p1"), job(key="p2")]
    keep = {j["key"] for j in items}
    c = dict(F.DEFAULTS, mem_pause_gb=50, mem_resume_gb=64)
    got = F.memory_guard(items, set(keep), {"p1", "p2"}, 55, c, cap=192)
    assert len({"p1", "p2"} & got) == 1
    # R25: below the pause floor with most of the cap idle exactly one still resumes; under the lock floor none does
    assert len({"p1", "p2"} & F.memory_guard(items, set(keep), {"p1", "p2"}, 45, c, cap=192)) == 1
    assert not {"p1", "p2"} & F.memory_guard(items, set(keep), {"p1", "p2"}, 36, c, cap=192)
    assert not {"p1", "p2"} & F.memory_guard(items, set(keep), {"p1", "p2"}, 58, c, cap=40)
