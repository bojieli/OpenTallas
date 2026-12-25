"""SWITCH-NO-EFFECT 12-25: a switch in a type's row that has no effect stops the counting S81 bind of that type (type_define_effect.bind_check).
Cases from T28: leaf t11 (XRB, XSWPRE in the row, module elaborated without them), slices c1x t3 .. lepw_mu t1 (x-buffer switches no source of the tree knows)."""
import json
import re
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import type_define_effect as TDE  # noqa: E402

VPW = """module ot_s81sl_vp();
`ifdef OT_S81SL_VP_XRB
 vpw #(.XRB(1)) u();
`else
 vpw u();
`endif
endmodule
"""
ROWS = {"leaf__t11": ["OT_S81SL_VP_XRB"], "c1x_C__t3": ["OT_S81SL_XS_XBPIPE4", "OT_S81SL_XS_GFLOCAL"], "lepw_mu_C__t1": ["OT_S81SL_XS4_NARROW"],
        "old__t1": ["OT_SHADOW"], "fw__t1": ["OT_ST_QNALT", "OT_DLY_CPL"], "clean__t1": ["OT_DIEWIDE"], "plain__t1": []}


@pytest.fixture
def case(tmp_path, monkeypatch):
    for v in ("OT_BIND_TYPE_DEFINES", "OT_STAGE", "OT_STAGE1_STRICT"):
        monkeypatch.delenv(v, raising=False)
    rtl = tmp_path / "rtl"
    rtl.mkdir()
    (rtl / "vp.sv").write_text(VPW)
    (rtl / "xs.sv").write_text("module ot_s81sl_xs();\n`ifdef OT_S81SL_XS_GFLOCAL\n`endif\nendmodule\n")
    (rtl / "crr.sv").write_text("module crr();\n`ifdef OT_SHADOW\n`endif\nendmodule\n")
    (tmp_path / "portfix_crr.sv").write_text("module crr();\nendmodule\n")
    out = tmp_path / "out"
    out.mkdir()
    src = dict(tops=[], full=[str(rtl / "vp.sv")], lib=[str(rtl / "xs.sv"), str(tmp_path / "portfix_crr.sv")])
    (out / "asbuilt_sources.json").write_text(json.dumps(src))
    plan = {"partition_types": {t: {"verilog_defines": d} for t, d in ROWS.items()}}
    ab = {"top": "die", "dissolve": ["ot_s81sl_vp"], "defines": ["OT_DIEWIDE"]}

    def go(*types, die="s81", trial=False, **env):
        for k, v in env.items():
            monkeypatch.setenv(k, v)
        return TDE.bind_check(plan, ab, out, tmp_path, die=die, requested=set(types) or None, trial=trial)
    go.plan, go.ab, go.out, go.base = plan, ab, out, tmp_path
    return go


def names(lines):
    return {(m[1], m[2], m[3]) for x in lines for m in [re.match(r"TYPE_DEFINE_NOEFFECT (\S+): (\S+) ([A-Z_]+)", x)] if m}


T11 = ("leaf__t11", "OT_S81SL_VP_XRB", "BIND_IGNORED")
XB = ("c1x_C__t3", "OT_S81SL_XS_XBPIPE4", "DEAD")
NARROW = ("lepw_mu_C__t1", "OT_S81SL_XS4_NARROW", "DEAD")
SHADOW = ("old__t1", "OT_SHADOW", "NOT_SELECTED")


@pytest.mark.parametrize("t,want", [("leaf__t11", T11), ("c1x_C__t3", XB), ("lepw_mu_C__t1", NARROW), ("old__t1", SHADOW)])
@pytest.mark.parametrize("env", [{}, {"OT_BIND_TYPE_DEFINES": "on"}, {"OT_BIND_TYPE_DEFINES": "on", "OT_STAGE": "2"}, {"OT_BIND_TYPE_DEFINES": "off"}])
def test_counting_bind_stops_for_its_own_type_only(case, t, want, env):
    err, warn = case(t, **env)
    assert want in names(err)
    if env.get("OT_STAGE") != "2":                                     # stage 2 with "on" refuses every finding, as before
        assert names(err) == {want}
    if env.get("OT_BIND_TYPE_DEFINES") != "off":
        assert names(err + warn) >= {T11, XB, NARROW, SHADOW}          # nothing is lost
    assert want[1] in err[0] and "take" in err[0]


def test_the_message_names_the_module_and_what_to_do(case):
    (x,), _ = case("leaf__t11")
    assert "ot_s81sl_vp" in x and "bind.py elab with OT_S81SL_VP_XRB in the as-built `defines`" in x


@pytest.mark.parametrize("t", ["clean__t1", "plain__t1", "fw__t1"])
def test_types_whose_switches_work_pass(case, t):
    err, warn = case(t)
    assert err == [] and T11 in names(warn)


def test_a_switch_a_kit_file_reads_is_no_finding(case):
    err, warn = case("c1x_C__t3")
    assert not [x for x in err + warn if "GFLOCAL" in x]


def test_a_trial_lists_but_stops_for_the_x_buffer_switches(case):
    assert case("leaf__t11", trial=True)[0] == [] and T11 in names(case("leaf__t11", trial=True)[1])
    assert case("old__t1", trial=True)[0] == []
    assert names(case("c1x_C__t3", trial=True)[0]) == {XB}
    assert names(case("lepw_mu_C__t1", trial=True, OT_BIND_TYPE_DEFINES="off")[0]) == {NARROW}


@pytest.mark.parametrize("die", ["qwen_kvsys", "s81_head", None])
def test_other_dies_and_full_binds_keep_the_old_behaviour(case, die):
    assert case("leaf__t11", die=die)[0] == [] and T11 in names(case("leaf__t11", die=die)[1])
    assert case()[0] == [] and XB in names(case()[1])
    assert case("leaf__t11", die=die, OT_BIND_TYPE_DEFINES="off") == ([], []) and case() == ([], [])


def test_requested_names_variants_patterns_and_typos(case):
    plan = {"partition_types": {"a__t1": {}, "a__t2": {}, "b__v1": {}, "c__cl0": {"split_of": "c"}}}
    f = lambda *r: TDE.bound_types(plan, r)      # noqa: E731
    assert f("a__t1") == {"a__t1"} and f("a__t1__v1") == {"a__t1"} and f("a__*") == {"a__t1", "a__t2"}
    assert f("b__v1") == {"b__v1"} and f("c") == {"c__cl0"}
    assert f("a__t1", "typo") == set(plan["partition_types"])
    assert names(case("leaf__t11__v1")[0]) == {T11}


def test_a_realized_switch_passes(case):
    (case.out / "asbuilt.json").write_text("{}")
    (case.out / TDE.RECEIPT).write_text(json.dumps(dict(verdict="REALIZED", realized=[["leaf__t11", "OT_S81SL_VP_XRB"]],
                                                        asbuilt_sha256=TDE._sha(case.out / "asbuilt.json"), request_scope=TDE.request_scope(case.plan))))
    assert case("leaf__t11")[0] == []


def test_missing_source_record_is_not_a_pass(case):
    (case.out / "asbuilt_sources.json").unlink()
    err, _ = case("leaf__t11")
    assert len(err) == 1 and err[0].startswith("TYPE_DEFINE_SOURCES_MISSING")
    assert case("leaf__t11", trial=True) == ([], err)
    assert case("plain__t1") == ([], []) and case("leaf__t11", die="qwen_kvsys") == ([], [])


@pytest.mark.parametrize("name", sorted(TDE.GENERATOR_READS))
def test_generator_switches_are_read_by_the_file_named(name):
    text = (HERE / TDE.GENERATOR_READS[name]).read_text()
    assert f'"{name}"' in text or f"`ifdef {name}" in text


@pytest.mark.skipif(not shutil.which("docker"), reason="no docker for Yosys")
def test_a_real_bind_passes_die_types_and_trial(tmp_path, monkeypatch):
    """the small die as an S81 die: a counting bind of the type stops, a trial and the neighbour's bind do not"""
    import bind
    import test_type_define_effect as T
    plan = T._tiny(tmp_path, {"ta": ["OT_TDX"]})
    d = json.loads(Path(plan).read_text())
    d["die"]["name"] = "s81"
    Path(plan).write_text(json.dumps(d))
    seen = {}
    real = TDE.bind_check

    def spy(*a, **k):
        seen.update(k)
        return real(*a, **k)
    monkeypatch.setattr(TDE, "bind_check", spy)
    out = tmp_path / "o"
    assert bind.main(["elab", str(plan), "--out", str(out), "--mem", "4"]) == 0
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "ta")
    assert bind.main(["bind", str(plan), "--out", str(out), "--mem", "4", "--strict"]) != 0
    assert (seen["die"], seen["requested"], bool(seen["trial"])) == ("s81", {"ta"}, False)
    assert any("OT_TDX BIND_IGNORED" in e for e in json.loads((out / "bind_report.json").read_text())["errors"])
    monkeypatch.setenv("OT_BIND_TRIAL", "1")
    bind.main(["bind", str(plan), "--out", str(out), "--mem", "4", "--strict"])
    assert seen["trial"] and not any("OT_TDX" in e for e in json.loads((out / "bind_report.json").read_text())["errors"])
