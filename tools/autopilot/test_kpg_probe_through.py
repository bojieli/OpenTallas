"""P-KPG-DEMOTES-PROBE-ROUTE (FABLE-FLOW-0447 4.24, PILOT specA t12/t27): the known-problem gate demoted a probe route to place; lanes set
OT_PROBE_THROUGH=1 by hand.  A probe-through spec keeps its route goal, and --probe-only / --probe-through specs carry OT_PROBE_THROUGH=1."""
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402
import launch_gate as G  # noqa: E402


def test_private_goal_keeps_a_probe_through_route(monkeypatch):
    monkeypatch.delenv("OT_KPG_FULL", raising=False)
    monkeypatch.setattr(G, "tables", lambda die, reader=None, hub=None: {})
    monkeypatch.setattr(G, "flags", lambda die, item, T: [{"rule": "SMELL", "proven": True}])
    logs = []
    monkeypatch.delenv("OT_KPG_DEMOTE", raising=False)
    for g in ("route", "finish", "auto"):                                              # KPG-REPORT-1201: kept, warned
        assert G.private_goal("s81", "ot_s81sl_leaf__t12", g, log=logs.append) == g
    assert logs[0].startswith("KPG-WARN s81/ot_s81sl_leaf__t12: known problems SMELL: goal route KEPT")
    monkeypatch.setenv("OT_KPG_DEMOTE", "1")
    assert G.private_goal("s81", "ot_s81sl_leaf__t12", "route", log=logs.append) == "place"
    assert G.private_goal("s81", "ot_s81sl_leaf__t12", "route", log=logs.append, probe=True) == "route"
    assert any(m.startswith("KPG-PROBE-THROUGH s81/ot_s81sl_leaf__t12: goal route kept") for m in logs)
    assert G.private_goal("s81", "ot_s81sl_leaf__t12", "grt", log=logs.append, probe=True) == "grt"


def test_probe_through_ab_default():
    assert KW.probe_through_ab([], "") == ([], "")
    ab, why = KW.probe_through_ab([], "", probe_only=True)
    assert ab == ["OT_PROBE_THROUGH=1"] and why == KW.PROBE_THROUGH_WHY
    ab, why = KW.probe_through_ab(["OT_X=1"], "x test", probe_through=True)
    assert ab == ["OT_X=1", "OT_PROBE_THROUGH=1"] and why == "x test; " + KW.PROBE_THROUGH_WHY
    assert KW.probe_through_ab(["OT_PROBE_THROUGH="], "off on purpose", probe_only=True) == (["OT_PROBE_THROUGH="], "off on purpose")


def test_run_item_passes_the_spec_probe_flag_and_cli_has_it():
    src = inspect.getsource(KW)
    assert 'probe=str((sp.get("gen_env") or {}).get("OT_PROBE_THROUGH", "")).strip() == "1"' in src
    assert '"--probe-through"' in src and "probe_through_ab(a.ab, a.why" in src
