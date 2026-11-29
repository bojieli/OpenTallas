"""SHARED-CODE 11-28: launch_safe refusals are die-scoped (a launch clears only its die), per-tick memos are not key inputs,
and rt_tools_fields memoizes bind_rt_follow for the tick"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


class FakeAP:
    DRY = False
    COORD = None
    AP_DIR = None

    def log(self, m):
        pass


def setup(monkeypatch, result):
    calls = []
    monkeypatch.setattr(KW, "_launch_safe_run", lambda AP, cfg, st, die, r, hub, delay_s=0.0: calls.append((die, r["item"])) or result(die, r))
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/x", "a" * 40))
    monkeypatch.setattr(KW, "tools_content_key", lambda *a, **k: "t1", raising=False)
    KW.launch_safe_cache_clear()
    cfg = {"dies": {"s81": {"event": "e1"}, "kv": {"event": "e2"}}}
    return calls, cfg, {"items": {}}, {"item": "a", "block_sha": "b1", "kind": "type"}


def go(cfg, st, die, r):
    return KW.launch_safe(FakeAP(), cfg, st, die, r, "hub")


def test_launch_clears_only_its_die(monkeypatch):
    calls, cfg, st, r = setup(monkeypatch, lambda die, r_: {"unit": "u"} if r_["item"] == "go" else None)
    go(cfg, st, "kv", r)                                  # kv refusal cached
    go(cfg, st, "s81", r)                                 # s81 refusal cached
    go(cfg, st, "s81", dict(r, item="go"))                # s81 launch
    assert all(k.startswith("kv|") for k in KW.LAUNCH_SAFE_CACHE) and KW.LAUNCH_SAFE_CACHE
    go(cfg, st, "kv", r); assert len(calls) == 3          # kv refusal still served
    go(cfg, st, "s81", r); assert len(calls) == 4         # s81 refusal re-evaluated


def test_legacy_unscoped_key_dropped_on_launch(monkeypatch):
    calls, cfg, st, r = setup(monkeypatch, lambda die, r_: {"unit": "u"})
    KW.LAUNCH_SAFE_CACHE["0" * 64] = 1e18
    go(cfg, st, "s81", r)
    assert "0" * 64 not in KW.LAUNCH_SAFE_CACHE


def test_memo_dicts_not_key_inputs(monkeypatch):
    calls, cfg, st, r = setup(monkeypatch, lambda die, r_: None)
    go(cfg, st, "s81", r)
    cfg["_tool_skew"] = {"s81": {"ok": True}}
    cfg["_rt_tools_fields"] = {("s81", "x", "{}"): {}}
    go(cfg, st, "s81", r); assert len(calls) == 1
    cfg["_alt_spent"] = {"epyc7": ["s81"]}                # a real tick field still keys
    go(cfg, st, "s81", r); assert len(calls) == 2


def test_rt_tools_fields_memoizes_bind_follow(monkeypatch):
    n = []
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/x", "a" * 40))
    monkeypatch.setattr(KW, "bind_rt_follow", lambda cfg, die, f: n.append(die) or dict(f, tools_rt="/rt/bind"))
    cfg = {"dies": {"s81": {"event": "e1"}}}
    a = KW.rt_tools_fields(cfg, "s81")
    a["tools_rt"] = "mutated"
    b = KW.rt_tools_fields(cfg, "s81")
    assert b["tools_rt"] == "/rt/bind" and n == ["s81"]
    cfg["dies"]["s81"]["event"] = "e2"                    # die config change -> new measurement
    KW.rt_tools_fields(cfg, "s81"); assert n == ["s81", "s81"]
