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


def _resume(k, **kw):
    import subprocess
    p = subprocess.run(["bash", "-c", KW.stack13_resume_cmd(str(k), **kw)], capture_output=True, text=True)
    return p.returncode, p.stdout


@pytest.mark.parametrize("line,ok", [("export MAX_ROUTING_LAYER = M9", True), ("override export MAX_ROUTING_LAYER = M9", True),
                                     ("export MAX_ROUTING_LAYER = M11", True), ("export MAX_ROUTING_LAYER = M8", False),
                                     ("export MAX_ROUTING_LAYER = M7", False), ("export X = 1", False)])
def test_default_resume_refuses_only_a_kit_whose_ceiling_is_below_m9(tmp_path, line, ok):
    """LAYER-DEFAULT review 2: 121 existing kits are config-M9 without stack13 files and must resume; an M8 kit must not"""
    k = tmp_path / "k"
    k.mkdir()
    (k / "config.mk").write_text("export DIE_AREA = 0 0 1 1\n" + line + "\n")
    rc, txt = _resume(k, m9_config_ok=True)
    assert (rc, "STACK13_RESUME_M9CONFIG" in txt, "STACK13_RESUME_MISSING" in txt) == ((0, True, False) if ok else (3, False, True)), (rc, txt)
    rc, txt = _resume(k)                                  # an explicit OT_GEN_STACK13=1 row keeps the strict form
    assert rc == 3 and "STACK13_RESUME_MISSING" in txt
    assert _resume(tmp_path / "gone", m9_config_ok=True)[0] == 3                   # no config.mk: unreadable ceiling is not a pass


def test_a_stack13_kit_resumes_as_before_under_the_default_mode(tmp_path):
    k = tmp_path / "k"
    k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\n")
    (k / "stack13_kit.json").write_text("{}")
    rc, txt = _resume(k, m9_config_ok=True)
    assert rc == 0 and "STACK13_RESUME_NORECEIPT" in txt                           # unchanged: the record decides, the receipt is checked


def test_resume_mode_a_hardened_core_kit_is_not_judged_on_the_default_stack():
    """LAYER-DEFAULT review 3: run_item judges a resume under stack13_resume_mode; a core kit on the default stack is not refused (it keeps its ceiling)"""
    assert KW.stack13_resume_mode({"kind": "core", "gen_env": {}}) == ""
    assert KW.stack13_resume_mode({"kind": "type", "gen_env": {}}) == "default"
    assert KW.stack13_resume_mode({"gen_env": {"OT_GEN_M8_GRANT": "1"}}) == "default"
    assert KW.stack13_resume_mode({"kind": "core", "gen_env": {"OT_GEN_STACK13": "1"}}) == "env"     # an explicit request still binds a core kit


@pytest.mark.parametrize("kind,cfg_line,refused", [("type", "export MAX_ROUTING_LAYER = M8", True), ("type", "export MAX_ROUTING_LAYER = M9", False),
                                                   ("core", "export MAX_ROUTING_LAYER = M5", False)])
def test_run_item_resume_judges_the_kit_ceiling_and_never_a_core_kit(tmp_path, monkeypatch, kind, cfg_line, refused):
    """LAYER-DEFAULT review 2+3, behavioural: run-item --resume-from on the default stack refuses a kit whose config ceiling is below M9, resumes a
    config-M9 kit, and does not even probe a hardened core kit"""
    import subprocess
    from unittest import mock
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "config.mk").write_text(cfg_line + "\n")
    spec = {"die": "s81", "item": "t", "kind": kind, "event": "e", "plan": "/p/plan.json", "gen_host": "intel1", "hub": "intel2", "src": "/src",
            "root": "/w", "work": str(tmp_path / "work"), "kit_rtl": {}, "gen_args": [], "preflight_args": [], "hosts": ["intel1"], "place_prefer": [],
            "place_mem_gb": 48, "place_threads": 8, "geom_mem_gb": 24, "gen_mem_gb": 16, "bind_mem_gb": 24, "ot_run": "/bin/ot-run",
            "start_delay_s": 0, "gen_env": {"OT_GEN_M8_GRANT": "1"}}
    (tmp_path / "spec.json").write_text(json.dumps(spec))
    (tmp_path / "result.json").write_text(json.dumps({"kit": f"intel1:{kit}", "verdict": "FAIL", "stage": "chain"}))
    probes = []
    real_run = subprocess.run

    def fake_run(argv, **kw):
        cmd = argv[-1]
        if "STACK13_RESUME" in cmd or "stack13_kit.json" in cmd:                      # the wave's resume probe: run it for real on the local kit
            probes.append(cmd)
            p = real_run(["bash", "-c", cmd], capture_output=True, text=True)
            return subprocess.CompletedProcess(argv, p.returncode, p.stdout, p.stderr)
        return subprocess.CompletedProcess(argv, 1, "", "stop: the test goes no further than the resume gate")

    monkeypatch.setattr(KW, "RUN_ITEM_RESUME_FROM", "place")
    monkeypatch.setattr(KW, "remote_argv", lambda host, hub, cmd, *a, **kw: ["bash", "-c", cmd])
    with mock.patch.object(KW.subprocess, "run", side_effect=fake_run), mock.patch.object(KW, "repick_stage_hosts", side_effect=lambda s: s):
        assert KW.run_item(str(tmp_path / "spec.json")) != 0
    res = json.loads((tmp_path / "result.json").read_text())
    if refused:
        assert res["stage"] == "stack13_postgen" and "has no stack13_kit.json" in res["errors"] + res["tail"], res
        assert any("STACK13_RESUME" in c for c in probes)
    else:
        assert res["stage"] not in ("stack13_postgen", "stack13_resume"), res
        assert bool(probes) == (kind != "core"), probes                              # a core kit is never probed


def test_an_rt_older_than_the_default_stack_flags_runs_in_the_explicit_env_form(tmp_path):
    """LAYER-DEFAULT review 4: the 12-16 postgen tool rejects --default-stack (argparse rc 2); the wave falls back to the OT_GEN_STACK13=1 form"""
    import subprocess
    r = rt(tmp_path)
    dp = r / "tools" / "die_plan"
    repo = Path(__file__).resolve().parents[2]
    for n in ("stack13.py", "stack13_postgen.py"):
        old = subprocess.run(["git", "-C", str(repo), "show", f"54470e3aba9:tools/die_plan/{n}"], capture_output=True, text=True, check=True).stdout
        (dp / n).write_text(old)
    assert "--default-stack" not in (dp / "stack13_postgen.py").read_text()
    sp = {"gen_env": {"OT_GEN_M8_GRANT": "1"}}
    k, calls = m8_kit(tmp_path), []
    ok, line = step(sp, k, plan(tmp_path), r, calls, run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PATCHED"), line
    assert "--default-stack" in calls[0] and "grep -q -e --default-stack" in calls[0]
    assert "export MAX_ROUTING_LAYER = M9" in (k / "config.mk").read_text() and (k / "stack13_kit.json").is_file()


def test_a_spec_edited_to_m8_after_private_spec_is_still_refused_after_gen(tmp_path):
    sp = KW.private_spec(wave_cfg(), D, I, "intel2")
    sp["gen_env"]["OT_GEN_STACK13_MAX"] = "M8"
    assert KW.stack13_requested(sp)[0] == "refused"
    k = m8_kit(tmp_path)
    ok, line = step(sp, k, plan(tmp_path), rt(tmp_path))
    assert not ok and "OT_ALLOW_LOW_STACK" in line, line
