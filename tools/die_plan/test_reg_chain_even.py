"""REG-CHAIN-EVEN 12-25: plan type key reg_chain_even installs KVLEAF's register-chain hook at PRE_RESIZE; default off, never replaces another hook."""
import copy
import json
import subprocess
from pathlib import Path

import pytest

import gen_phys as G
import schema as S
from test_pad_keepout import _gen, _tree

GATE = "/work/gp_noconverge_gate.tcl"


def _errs(v):
    from test_g2 import PAIR
    d = copy.deepcopy(PAIR)
    d["partition_types"]["fa"]["reg_chain_even"] = v
    return S.validate_structure(d)


@pytest.mark.parametrize("v", [{}, {"hop_um": 300, "fill": 0.4, "bad_um": 500, "report_only": True}])
def test_schema_and_generator_accept(v):
    assert _errs(v) == []
    G.reg_chain_even_cfg({"reg_chain_even": v})


@pytest.mark.parametrize("v", ["on", 1.5, True, False, {"hop": 3}, {"hop_um": 0}, {"fill": 1.2}, {"bad_um": -1}])
def test_schema_and_generator_reject(v):
    assert _errs(v)
    with pytest.raises(ValueError):
        G.reg_chain_even_cfg({"reg_chain_even": v})


@pytest.mark.parametrize("t", [None, {}])
def test_off_writes_nothing(tmp_path, t):
    (tmp_path / "config.mk").write_text("export PRE_RESIZE_TCL = /work/x.tcl\n")
    assert G.install_reg_chain_even(tmp_path, "t", t) is None
    assert [p.name for p in tmp_path.iterdir()] == ["config.mk"] and (tmp_path / "config.mk").read_text() == "export PRE_RESIZE_TCL = /work/x.tcl\n"


def _run_chain(kd, tmp):
    """source the LAST PRE_RESIZE hook of the kit in a real tclsh, /work = the kit; every hook file only reports its name and settings"""
    for f in kd.glob("*.tcl"):
        t = f.read_text().replace("/work/", f"{kd}/")
        if f.name in ("reg_chain_even.tcl", "mine.tcl", "gp_noconverge_gate.tcl"):
            t = 'puts "RAN %s"\nforeach k {OT_RSP_HOP_UM OT_RSP_FILL OT_RSP_BAD_UM OT_RELAY_SPREAD} { if {[info exists ::env($k)]} { puts "$k $::env($k)" } }\n' % f.name
        f.write_text(t)
    last = G._last_hook((kd / "config.mk").read_text().splitlines(), "PRE_RESIZE_TCL")
    r = subprocess.run(["tclsh", last.replace("/work", str(kd))], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stderr
    return r.stdout.split("\n")[:-1]


def test_another_hook_of_the_kit_still_runs_first(tmp_path):
    (tmp_path / "mine.tcl").write_text("")
    (tmp_path / "config.mk").write_text(f"export PRE_RESIZE_TCL = {GATE}\noverride export PRE_RESIZE_TCL = /work/mine.tcl")
    assert G.install_reg_chain_even(tmp_path, "t", {"reg_chain_even": {"hop_um": 250}}) == "reg_chain_even_chain.tcl"
    assert _run_chain(tmp_path, tmp_path) == ["RAN mine.tcl", "RAN reg_chain_even.tcl", "OT_RSP_HOP_UM 250", "OT_RSP_FILL 0.45", "OT_RSP_BAD_UM 405", "OT_RELAY_SPREAD 1"]


def test_kit_without_a_hook_and_report_only(tmp_path):
    (tmp_path / "config.mk").write_text("export X = 1\n")
    G.install_reg_chain_even(tmp_path, "t", {"reg_chain_even": {"report_only": True}})
    out = _run_chain(tmp_path, tmp_path)
    assert out[0] == "RAN reg_chain_even.tcl" and out[-1] == "OT_RELAY_SPREAD 0"


def test_the_hook_itself_sources_no_other_hook():
    code = [ln for ln in Path(G.__file__).with_name("reg_chain_even.tcl").read_text().splitlines() if not ln.startswith("#")]
    assert not [ln for ln in code if ln.lstrip().startswith("source") or " source /" in ln]       # the wrapper chains; a second source would run the gate twice


def test_generated_kit_with_stage1_repair_mode_runs_all_three(tmp_path):
    kd = _gen(tmp_path, "fa", {"reg_chain_even": {}, "repair_mode": "stage1"})
    out = [ln for ln in _run_chain(kd, tmp_path) if ln.startswith("RAN")]
    assert out == ["RAN gp_noconverge_gate.tcl", "RAN reg_chain_even.tcl"]
    mk = (kd / "config.mk").read_text().splitlines()
    assert G._last_hook(mk, "PRE_RESIZE_TCL") == "/work/norepair.tcl"
    assert "reg_chain_even_chain.tcl" in (kd / "norepair.tcl").read_text().splitlines()[0]


def test_generated_kit_without_the_key_is_byte_identical(tmp_path, monkeypatch):
    real = _tree(_gen(tmp_path / "real", "fa", {}))
    monkeypatch.setattr(G, "install_reg_chain_even", lambda *a, **k: None)
    assert len(real) > 50 and "reg_chain_even.tcl" not in real and real == _tree(_gen(tmp_path / "off", "fa", {}))


def test_schema_json_on_disk_in_step():
    assert json.loads(Path(S.__file__).with_name("die_plan.schema.json").read_text()) == json.loads(json.dumps(S.SCHEMA))
