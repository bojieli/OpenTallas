import importlib.util
from pathlib import Path
import pytest

ROOT=Path(__file__).resolve().parents[2]
path=ROOT/"physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py"
spec=importlib.util.spec_from_file_location("legacy_pin_writer",path)
G=importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

def test_declared_eng_shape_and_center_preserved():
    q=dict(name="out_res[0]",layer="M5",x=4.812,y=267.744)
    shapes={"out_res[0]":("M5",.024,.192,4.8,267.648,4.824,267.84)}
    out,pw,ph,moved=G.planned_pin_geometry(q,shapes,172.8,267.84)
    assert out==q and (pw,ph,moved)==(.024,.192,0)

def test_inset_access_center_rejected_without_projection():
    q=dict(name="rst_n[0]",layer="M5",x=9.564,y=1.076)
    shapes={"rst_n[0]":("M5",.024,2.121,9.552,.016,9.576,2.137)}
    with pytest.raises(SystemExit,match="no implicit projection"):
        G.planned_pin_geometry(q,shapes,172.8,172.8)
    assert q["y"]==1.076

def test_explicit_repin_edge_uses_standard_shape():
    q=dict(name="data",layer="M5",x=4.812,y=.042)
    out,pw,ph,moved=G.planned_pin_geometry(q,{},172.8,172.8)
    assert out==q and (pw,ph,moved)==(.024,.084,0)

def test_legacy_projection_remains_explicit_opt_out():
    q=dict(name="data",layer="M5",x=4.812,y=1.076)
    out,pw,ph,moved=G.planned_pin_geometry(q,{},172.8,172.8,modern=False)
    assert out["y"]==.042 and moved==1 and q["y"]==1.076



def test_plan_pin_offset_default_refuses_and_report_keeps_pin():
    q=dict(name="clk",layer="M5",x=4.812,y=1.076)
    with pytest.raises(SystemExit,match="no implicit projection"):
        G.planned_pin_geometry(dict(q),{},172.8,172.8)
    with pytest.raises(SystemExit,match="no implicit projection"):
        G.planned_pin_geometry(dict(q),{},172.8,172.8,pin_offset="refuse")
    offs=[]
    out,pw,ph,moved=G.planned_pin_geometry(dict(q),{},172.8,172.8,pin_offset="report",offsets=offs)
    assert out==q and moved==0           # exactly where the plan puts it, never projected
    assert len(offs)==1 and offs[0]["port"]=="clk" and offs[0]["face"]=="S"
    assert abs(offs[0]["distance_um"]-(1.076-.042))<1e-3

def test_plan_pin_offset_report_records_nothing_for_an_on_edge_pin():
    q=dict(name="data",layer="M5",x=4.812,y=.042)
    offs=[]
    out,pw,ph,moved=G.planned_pin_geometry(dict(q),{},172.8,172.8,pin_offset="report",offsets=offs)
    assert out==q and moved==0 and offs==[]
    assert G.planned_pin_geometry(dict(q),{},172.8,172.8)==(q,pw,ph,0)   # same result as the default

def test_plan_pin_offset_report_never_changes_legacy_flow():
    q=dict(name="data",layer="M5",x=4.812,y=1.076)
    out,pw,ph,moved=G.planned_pin_geometry(dict(q),{},172.8,172.8,modern=False,pin_offset="report")
    assert out["y"]==.042 and moved==1   # the old-flow opt-out still projects


_REAL_PARSE = G.argparse.ArgumentParser.parse_args

def _parse(argv, monkeypatch):
    """Run main()'s own argparse and stop right after parse_args, returning the namespace."""
    seen = {}
    real = _REAL_PARSE
    def grab(self, *a, **k):
        seen["ns"] = real(self, *a, **k)
        raise KeyboardInterrupt
    monkeypatch.setattr(G.argparse.ArgumentParser, "parse_args", grab)
    monkeypatch.setattr(G.sys, "argv", ["gen"] + argv)
    with pytest.raises(KeyboardInterrupt):
        G.main()
    return seen["ns"]

def test_cli_default_is_refuse_and_report_is_opt_in(monkeypatch):
    assert _parse(["--module", "m"], monkeypatch).plan_pin_offset == "refuse"
    assert _parse(["--module", "m", "--plan-pin-offset", "report"], monkeypatch).plan_pin_offset == "report"

def test_plan_pin_offset_file_and_freeze_sha_match(tmp_path):
    import json, hashlib
    offs = [dict(port="clk", face="S", layer="M5", x=4.8, y=1.0, distance_um=.96)]
    G.write_plan_pin_offset(tmp_path, "refuse", 3, offs)
    assert not (tmp_path / "PLAN_PIN_OFFSET.json").exists()      # default writes nothing
    fz = {}; G.freeze_plan_pin_offset(fz, tmp_path, "refuse", offs)
    assert "plan_pin_offset" not in fz
    G.write_plan_pin_offset(tmp_path, "report", 3, offs)
    d = json.loads((tmp_path / "PLAN_PIN_OFFSET.json").read_text())
    assert d["n_pins"] == 3 and d["n_offset"] == 1 and d["offsets"] == offs
    G.freeze_plan_pin_offset(fz, tmp_path, "report", offs)
    assert fz["plan_pin_offset"]["sha256"] == hashlib.sha256((tmp_path / "PLAN_PIN_OFFSET.json").read_bytes()).hexdigest()
    assert fz["plan_pin_offset"]["n_offset"] == 1 and fz["plan_pin_offset"]["file"] == "PLAN_PIN_OFFSET.json"


def test_main_wires_both_helpers_with_the_cli_mode_and_offsets():
    """Structural: a full main() needs a whole unit (plan, ref_tile, RTL), so check the call sites in main()'s source."""
    import ast, inspect, textwrap
    tree = ast.parse(textwrap.dedent(inspect.getsource(G.main)))
    calls = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("write_plan_pin_offset", "freeze_plan_pin_offset"):
            calls[n.func.id] = ast.unparse(n)
    assert "a.plan_pin_offset" in calls["write_plan_pin_offset"] and "pin_offsets" in calls["write_plan_pin_offset"]
    assert "a.plan_pin_offset" in calls["freeze_plan_pin_offset"] and "pin_offsets" in calls["freeze_plan_pin_offset"]
    assert "pin_offset=a.plan_pin_offset" in ast.unparse(tree) and "offsets=pin_offsets" in ast.unparse(tree)
