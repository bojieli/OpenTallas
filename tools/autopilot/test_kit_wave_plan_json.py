"""P-APPLY-GUARD: kit_wave plan --json helper plan_visual_waits reports the picked rows launch() would park at WAIT-PLAN-VISUAL."""
import kit_wave as KW


def test_plan_visual_waits_names_only_parked_picks(monkeypatch):
    monkeypatch.setattr(KW.PVR, "read_ledger", lambda hub: "ledger")
    monkeypatch.setattr(KW, "spec_for", lambda cfg, die, item, hub, kind="type": {"die": die, "item": item})
    seen = {}

    def refusal(sp, out, hub, plan_shas=None, ledger=None, record=True):
        seen["record"], seen["ledger"] = record, ledger
        if sp["item"] == "boom":
            raise KeyError("no spec")
        return "WAIT-PLAN-VISUAL: missing fresh plan image verdict for d/b" if sp["item"] == "b" else ""
    monkeypatch.setattr(KW, "_plan_visual_refusal", refusal)
    res = [("d", True, "ok", [{"item": "a", "kind": "type"}, {"item": "b", "kind": "type"}, {"item": "boom", "kind": "core"}], {}),
           ("off", False, "stop", [{"item": "z", "kind": "type"}], {})]
    out, err = KW.plan_visual_waits({}, res, "hub")
    assert "not judged for 1 pick" in err and "boom" in err and "KeyError" in err
    assert out == {"d": {"b": "WAIT-PLAN-VISUAL: missing fresh plan image verdict for d/b"}}
    assert seen == {"record": False, "ledger": "ledger"}


def test_unreadable_ledger_returns_an_error_not_empty_waits(monkeypatch):
    def boom(hub):
        raise OSError("ssh hub: connection refused")
    monkeypatch.setattr(KW.PVR, "read_ledger", boom)
    monkeypatch.setattr(KW, "spec_for", lambda *a, **k: (_ for _ in ()).throw(AssertionError("nothing is judged without the ledger")))
    out, err = KW.plan_visual_waits({}, [("d", True, "ok", [{"item": "a", "kind": "type"}], {})], "hub")
    assert out == {} and "ledger unreadable" in err and "connection refused" in err


def test_plan_json_line_carries_every_key_apply_guard_reads():
    import json
    res = [("d", True, "ok", [{"item": "a", "kind": "type"}], {"w": ["b"]})]
    d = json.loads(KW.plan_json_line(res, {"d": {"a": "WAIT"}}, "ledger down", 7, "hub").split(" ", 1)[1])
    assert d["visual_error"] == "ledger down" and d["state_items"] == 7 and d["hub"] == "hub"
    assert d["dies"]["d"] == {"ok": True, "why": "ok", "picks": ["a"], "skip": {"w": ["b"]}, "visual_waits": {"a": "WAIT"}}
