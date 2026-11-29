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
    out = KW.plan_visual_waits({}, res, "hub")
    assert out == {"d": {"b": "WAIT-PLAN-VISUAL: missing fresh plan image verdict for d/b"}}
    assert seen == {"record": False, "ledger": "ledger"}
