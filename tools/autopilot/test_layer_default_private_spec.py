"""LAYER-DEFAULT 12-17: a PRIVATE spec built through kit_wave.private_spec with a wave env that carries OT_GEN_M8_GRANT=1 but no OT_GEN_STACK13 /
OT_GEN_STACK13_MAX (the hub_Wi / hub_C / S81 t1 / dsdv t4 case) builds an M9 kit with the stack13 files; an explicit M8 request is refused at
private-spec time, at launch time and after gen, unless OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON (logged into the kit).
    python3 -m pytest -q tools/autopilot/test_layer_default_private_spec.py"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW                      # noqa: E402
from test_kit_wave import cfg              # noqa: E402
from test_stack13_postgen import m8_kit, plan, rt, runner, step   # noqa: E402

D, I = "qwen_kvsys", "kv3_pc"
LOW = {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "fixture: listed low-stack exception"}


@pytest.fixture(autouse=True)
def _no_plan_probe(monkeypatch):
    monkeypatch.setattr(KW, "plan_names", lambda AP, st, d: {"flags": {}, "deps": {}})


def wave_cfg(**gen_env):
    c = cfg()
    c["dies"][D]["die_gen_env"] = dict({"OT_GEN_M8_GRANT": "1"}, **gen_env)
    return c


def test_private_spec_with_only_the_m8_grant_builds_an_m9_stack13_kit(tmp_path):
    sp = KW.private_spec(wave_cfg(), D, I, "intel2", plan=str(tmp_path / "plan.json"), tree=str(tmp_path / "tree"), lane="LD")
    assert sp["gen_env"]["OT_GEN_M8_GRANT"] == "1"
    assert "OT_GEN_STACK13" not in sp["gen_env"] and "OT_GEN_STACK13_MAX" not in sp["gen_env"]     # the case that used to come out M8
    assert KW.stack13_requested(sp) == ("default", "M9")
    k, calls = m8_kit(tmp_path), []                                  # the M8-grant kit an old generator writes for this env
    ok, line = step(sp, k, plan(tmp_path), rt(tmp_path), calls, run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PATCHED"), line
    cfg_txt = (k / "config.mk").read_text()
    assert "export MAX_ROUTING_LAYER = M9" in cfg_txt and "override export TECH_LEF = /work/stack13.lef" in cfg_txt
    for n in ("stack13_kit.json", "stack13.lef", "stack_ceiling.json"):
        assert (k / n).is_file(), n
    assert json.loads((k / "stack_ceiling.json").read_text())["max_layer"] == "M9"


@pytest.mark.parametrize("ab", [["OT_GEN_STACK13_MAX=M8"], ["OT_GEN_STACK13=0"], ["OT_GEN_STACK13_MAX=M7"]])
def test_private_spec_refuses_an_explicit_low_ceiling(tmp_path, ab):
    with pytest.raises(ValueError, match="OT_ALLOW_LOW_STACK"):
        KW.private_spec(wave_cfg(), D, I, "intel2", ab=ab, why="A/B: low stack")
    with pytest.raises(ValueError, match="OT_ALLOW_LOW_STACK"):                       # also when the die config itself carries it
        KW.private_spec(wave_cfg(**dict(kv.split("=") for kv in ab)), D, I, "intel2")


def test_private_spec_with_the_override_carries_the_reason_into_the_kit(tmp_path):
    ab = ["OT_GEN_STACK13_MAX=M8"] + [f"{k}={v}" for k, v in LOW.items()]
    sp = KW.private_spec(wave_cfg(), D, I, "intel2", ab=ab, why="A/B: listed low stack")
    assert KW.stack13_ceiling_refusal(sp["gen_env"]) == ""
    k = m8_kit(tmp_path)
    ok, line = step(sp, k, plan(tmp_path), rt(tmp_path), run_sh=runner(tmp_path))
    assert ok and "PATCHED" in line and '"max_routing_layer": "M8"' in line, line
    assert json.loads((k / "stack_ceiling.json").read_text())["low_stack_reason"] == LOW["OT_ALLOW_LOW_STACK_REASON"]


def test_postgen_tool_stack_off_needs_the_reason_and_is_logged(tmp_path, monkeypatch):
    r = rt(tmp_path)
    monkeypatch.syspath_prepend(str(r / "tools" / "die_plan"))
    for m in ("signoff", "stack13", "stack13_postgen", "kit_m9_cap_check", "schema"):
        monkeypatch.delitem(sys.modules, m, raising=False)
    import importlib
    PG = importlib.import_module("stack13_postgen")
    k = m8_kit(tmp_path)
    got = PG.ensure(k, str(plan(tmp_path)), "s81_t", stack_off=True)
    assert got["verdict"] == "FAIL" and "OT_ALLOW_LOW_STACK" in got["reason"], got
    got = PG.ensure(k, str(plan(tmp_path)), "s81_t", stack_off=True, low_reason="fixture reason")
    assert got["verdict"] == "NOTREQ" and "fixture reason" in got["reason"], got
    assert "MAX_ROUTING_LAYER = M8" in (k / "config.mk").read_text() and not (k / "stack13_kit.json").exists()
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["stack13"] is False and rec["low_stack_reason"] == "fixture reason"
    for m in ("signoff", "stack13", "stack13_postgen", "kit_m9_cap_check", "schema"):
        sys.modules.pop(m, None)


@pytest.mark.parametrize("env", [{"OT_GEN_STACK13_MAX": "M8"}, {"OT_GEN_STACK13": "0"}])
def test_run_item_refuses_a_low_ceiling_before_any_gen_or_resume(tmp_path, monkeypatch, env):
    from unittest import mock
    spec = {"die": "s81", "item": "t", "event": "e", "plan": "/p/plan.json", "gen_host": "intel1", "hub": "intel2",
            "src": "/src", "root": "/w", "work": "/w/items/t", "kit_rtl": {}, "gen_args": [], "preflight_args": [],
            "hosts": ["intel1"], "place_prefer": [], "place_mem_gb": 48, "place_threads": 8, "geom_mem_gb": 24,
            "gen_mem_gb": 16, "bind_mem_gb": 24, "ot_run": "/bin/ot-run", "start_delay_s": 0, "gen_env": env}
    (tmp_path / "spec.json").write_text(json.dumps(spec))
    calls = []

    def fake_run(argv, **kw):
        calls.append(argv[-1])
        raise AssertionError(f"a refused spec must not run anything: {argv[-1][:120]}")

    with mock.patch.object(KW.subprocess, "run", side_effect=fake_run), mock.patch.object(KW, "repick_stage_hosts", side_effect=lambda s: s):
        assert KW.run_item(str(tmp_path / "spec.json")) != 0
    res = json.loads((tmp_path / "result.json").read_text())
    assert res["stage"] == "stack13_ceiling" and "OT_ALLOW_LOW_STACK" in res["errors"] + res["tail"], res
    assert calls == []


def test_a_spec_edited_to_m8_after_private_spec_is_still_refused_after_gen(tmp_path):
    sp = KW.private_spec(wave_cfg(), D, I, "intel2")
    sp["gen_env"]["OT_GEN_STACK13_MAX"] = "M8"
    assert KW.stack13_requested(sp)[0] == "refused"
    k = m8_kit(tmp_path)
    ok, line = step(sp, k, plan(tmp_path), rt(tmp_path))
    assert not ok and "OT_ALLOW_LOW_STACK" in line, line
