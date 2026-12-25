"""COORD 22:58 11-28: a pending detached bind probe stops blocking launches after BIND_PROBE_RELEASE_S (kit_wave.bind_probe_pending_release)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_wave as KW  # noqa: E402

P = KW.BIND_PREFLIGHT_PENDING + " the bind probe runs detached from the tick"


class _AP:
    def __init__(self):
        self.lines = []

    def log(self, m):
        self.lines.append(m)


def _cfg(reps=None, **opt):
    d = dict(event="ev1", plan="/p.json", src="/s", kit_rtl={"mode": "bind", "bind_out": "/b"}, **opt)
    cfg = {"dies": {"s81": d}}
    if reps is not None:
        cfg["_family_reps"] = {"s81": set(reps)}
    return cfg


def test_waits_then_releases_all_without_families():
    st, cfg = {}, _cfg()
    stale = {"a": P, "b": P, "c": "KIT_TOPOLOGY_BIND_STALE preflight: x"}
    assert KW.bind_probe_pending_release(_AP(), cfg, st, "s81", stale, now=1000) == []
    assert set(stale) == {"a", "b", "c"}
    ap = _AP()
    assert KW.bind_probe_pending_release(ap, cfg, st, "s81", stale, now=1000 + KW.BIND_PROBE_RELEASE_S) == ["a", "b"]
    assert set(stale) == {"c"}                       # a real stale verdict still blocks
    assert any("BIND-PROBE-RELEASE s81" in m for m in ap.lines)


def test_plan_change_restarts_the_wait():
    st, cfg = {}, _cfg()
    KW.bind_probe_pending_release(None, cfg, st, "s81", {"a": P}, now=0)
    cfg["dies"]["s81"]["event"] = "ev2"
    stale = {"a": P}
    assert KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=KW.BIND_PROBE_RELEASE_S + 5) == []
    assert "a" in stale


def test_no_pending_clears_book():
    st, cfg = {"bind_probe_pending_since": {"s81": {"key": "x", "t": 0}}}, _cfg()
    KW.bind_probe_pending_release(None, cfg, st, "s81", {}, now=10)
    assert "s81" not in st["bind_probe_pending_since"]


def test_siblings_wait_for_rep_bind_stage(monkeypatch):
    monkeypatch.setattr(KW, "family_of", lambda die, item: item.split("@")[0])
    st, cfg = {}, _cfg(reps=["f1@r"], family_pilot=True)                     # TICK-FAST 11-29: piloting is opt-in
    KW.bind_probe_pending_release(None, cfg, st, "s81", {"f1@r": P, "f1@s": P}, now=0)
    stale = {"f1@r": P, "f1@s": P}
    assert KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=KW.BIND_PROBE_RELEASE_S) == ["f1@r"]
    assert "f1@s" in stale and "representative f1@r" in stale["f1@s"]
    st["items"] = {"k": {"die": "s81", "item": "f1@r", "event": "ev1", "status": "RUNNING", "stage": "kit_topology", "started": 1}}
    stale = {"f1@s": P}
    assert KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=KW.BIND_PROBE_RELEASE_S) == []
    st["items"]["k"].update(stage="geom")
    stale = {"f1@s": P}
    assert KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=KW.BIND_PROBE_RELEASE_S) == ["f1@s"]
    st["items"]["k"].update(stage="kit_topology", status="FAIL")
    stale = {"f1@s": P}
    assert KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=KW.BIND_PROBE_RELEASE_S) == []


def test_die_opt_out():
    st, cfg = {}, _cfg(bind_probe_release=False)
    KW.bind_probe_pending_release(None, cfg, st, "s81", {"a": P}, now=0)
    stale = {"a": P}
    assert KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=10 ** 6) == []
