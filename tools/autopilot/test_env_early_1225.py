"""ENV-EARLY 12-25 (COORD: eight kits lost 15..40 min each): an environment refusal the spec already decides comes before bind / kit-RTL / generation.  Real specs of
12-24/25 (fixtures/env_early_1225.json): the refused ones are refused early, the ones that passed pass; what only config.mk can tell is listed, not refused."""
import copy
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import env_effect as EE  # noqa: E402
import kit_wave as KW  # noqa: E402
import knob_writers as W  # noqa: E402

FX = json.loads((HERE / "fixtures/env_early_1225.json").read_text())
REF, OK = FX["refused"], FX["passed"]


def sh(host, cmd):
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    return p.returncode, p.stdout


@pytest.fixture
def here(tmp_path, monkeypatch):
    """a fixture spec moved onto this checkout: its tree is the repo, its plan an empty file"""
    monkeypatch.setenv("OT_STAGE", "2")
    monkeypatch.delenv("OT_ENV_EFFECT_CHECK", raising=False)
    (tmp_path / "plan.json").write_text("{}")

    def make(row, **kw):
        sp = copy.deepcopy(row["spec"])
        sp.pop("tools_rt", None)
        return dict(sp, src=str(ROOT), plan=str(tmp_path / "plan.json"), work=str(tmp_path / "w"), **kw)
    return make


def early(sp, sh=sh):
    return KW.env_early_refusal(sp, "/x/spec.json", sh)


def before_1237(monkeypatch):
    d = EE.declared_consumers()
    monkeypatch.setattr(EE, "declared_consumers", lambda root=None: EE._Declared({k: v for k, v in d.items() if k != "OT_PLAN_VALIDATE_SCOPE"}, [p.pattern for p in d.patterns]))


def test_svc_hi_scope_key_is_refused_early_with_the_tools_before_1237_only(here, monkeypatch):
    row = REF["svc_hi_rs_t1"]
    assert early(here(row))["refuse"] == []                                   # current tools: the key is declared
    before_1237(monkeypatch)
    (stage, text), = early(here(row))["refuse"]
    assert stage == "env_effect" and "OT_PLAN_VALIDATE_SCOPE='type' KNOB-NOT-REACHED" in text
    assert [u[0] for u in EE.unreached(row["spec"]["gen_env"], row["cfg"])] == ["OT_PLAN_VALIDATE_SCOPE"]      # the check after generation says the same


@pytest.mark.parametrize("name", ["hub_Wo", "sys_c"])
def test_kv_undeclared_option_is_refused_early(here, name):
    (stage, text), = early(here(REF[name]))["refuse"]
    assert stage == "env_provenance" and "OT_FIRM_RESIZE_FREEZE wave=<unset> kit=1" in text
    fixed = here(REF[name])
    fixed["env_ab"]["keys"].append("OT_FIRM_RESIZE_FREEZE")
    assert early(fixed)["refuse"] == []


@pytest.mark.parametrize("name", sorted(OK))
def test_specs_that_launched_pass(here, name):
    assert len(OK) >= 4
    assert early(here(OK[name]))["refuse"] == []


def test_stage_1_is_advisory_as_later(here, monkeypatch):
    sp = here(REF["hub_Wo"])
    sp["gen_env"]["OT_STAGE"] = "1"
    r = early(sp)
    assert r["refuse"] == [] and any("OT_FIRM_RESIZE_FREEZE" in t for t in r["advisory"])
    monkeypatch.setenv("OT_STAGE", "1")
    before_1237(monkeypatch)
    sp = here(REF["svc_hi_rs_t1"])
    sp["gen_env"]["OT_STAGE"] = "2"                                           # the spec's stage wins over the launcher's
    assert [s for s, _ in early(sp)["refuse"]] == ["env_effect"]
    sp["gen_env"]["OT_STAGE"] = "1"
    r = early(sp)
    assert r["refuse"] == [] and any("OT_PLAN_VALIDATE_SCOPE" in t for t in r["advisory"])


@pytest.mark.parametrize("flag", ["dry_gen", "stop_before_place", "stop_after_synth"])
def test_a_launch_that_never_reaches_place_is_not_refused_for_provenance(here, flag):
    assert early(here(REF["hub_Wo"], **{flag: True}))["refuse"] == []


def test_a_key_only_a_flow_tcl_reads_is_left_to_the_later_check(here):
    # gen_phys.gen_knobs exports it, no literal `export` text exists: "unreached" on an empty config.mk, present in the real one
    sp = here(next(iter(OK.values())))
    sp["env_effect_check"] = True
    sp["gen_env"].update(OT_TAP_GRT_PRE_ITERS="5", OT_NO_SUCH_KNOB_X="1")
    sp["env_ab"] = dict(keys=sorted(sp["gen_env"]), why="t")
    assert {u[0] for u in EE.unreached(sp["gen_env"], "")} >= {"OT_TAP_GRT_PRE_ITERS", "OT_NO_SUCH_KNOB_X"}
    r = early(sp)
    assert len(r["refuse"]) == 1 and "OT_NO_SUCH_KNOB_X" in r["refuse"][0][1] and "OT_TAP_GRT_PRE_ITERS" not in r["refuse"][0][1]
    assert any("OT_TAP_GRT_PRE_ITERS" in t and "tapbal_grt.tcl" in t for t in r["later"])
    Path(sp["plan"]).write_text('{"types": {"t": {"orfs_vars": {"OT_NO_SUCH_KNOB_X": 1}}}}')                    # the plan could carry it into config.mk
    assert early(sp)["refuse"] == []


def test_doubt_never_refuses(here, monkeypatch):
    before_1237(monkeypatch)
    row = REF["svc_hi_rs_t1"]
    assert early(here(row, tools_rt="/nowhere/rt"))["refuse"] == []            # one of the trees cannot be searched
    nop = here(row)
    nop["plan"] += ".gone"
    assert early(nop)["refuse"] == []                                          # the plan cannot be searched
    assert early(here(row, kind="core"))["refuse"] == []
    assert early(here(row), sh=lambda h, c: (255, ""))["refuse"] == []         # host does not answer
    sp = here(REF["hub_Wo"])
    d = Path(sp["work"]) / "gen" / sp["item"] / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    (d / "3_place.odb").write_text("")
    assert early(sp)["refuse"] == []                                           # an already placed kit only warns later


def tree(tmp, files):
    for f, t in files.items():
        (tmp / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp / f).write_text(t)
    return str(tmp)


def test_possible_writers(tmp_path):
    r = tree(tmp_path, {
        "tools/d/a.tcl": "puts $::env(OT_TCL)\n",
        "tools/d/gen.py": '"""OT_DOC"""\n# OT_COMMENT\nimport os, sch\nfor k in ("OT_TABLE",):\n    cfg = f"export {k} = {os.environ[k]}"\nx = sch.NAME_ENV\n',
        "tools/d/sch.py": 'NAME_ENV = "OT_CONST"\nOTHER = "OT_READ"\nmsg = f"the view export {OTHER}"\n',
        "tools/d/tmpl.py": 'T = "if {$::env(OT_EMBED)} {}"\n',
        "tools/d/bad.py": "def (OT_BROKEN\n",
        "tools/d/test_x.py": 'f"export {k}"; "OT_TEST"\n'})
    keys = ["OT_TCL", "OT_TABLE", "OT_CONST", "OT_READ", "OT_EMBED", "OT_BROKEN", "OT_DOC", "OT_COMMENT", "OT_TEST", "OT_NONE"]
    assert sorted(W.writers(r, keys)) == ["OT_BROKEN", "OT_CONST", "OT_EMBED", "OT_TABLE", "OT_TCL"]
    assert W.writers(str(tmp_path / "none"), keys) is None
    (tmp_path / "tools/d/a.tcl").chmod(0)
    if not os.access(tmp_path / "tools/d/a.tcl", os.R_OK):                     # (root reads everything)
        assert W.writers(r, keys) is None                                      # a tree searched in part decides nothing


def test_every_key_of_a_real_config_mk_has_a_generator_or_a_possible_writer():
    keys = {k for g in (REF, OK) for r in g.values() for k in EE.parse_mk(r["cfg"])}
    hard = sorted(keys - EE.known_keys())
    assert len(keys) > 60 and hard and [k for k in hard if k not in W.writers(str(ROOT), hard)] == []


def test_run_item_refuses_before_the_first_build_stage(here, tmp_path, monkeypatch, capsys):
    """the real _run_item with only the bind / landing / label look-ups stubbed"""
    for name, val in (("runitem_bind_landing", None), ("private_lbl_refusal", ""), ("spec_inputs_refusal", None)):
        monkeypatch.setattr(KW, name, lambda *a, _v=val, **k: _v)
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, record=None: None)
    monkeypatch.setattr(KW, "repick_stage_hosts", lambda sp: sp)
    monkeypatch.setattr(KW, "RUN_ITEM_GOAL", "place")
    real = subprocess.run

    def only_the_early_look(argv, *a, **k):                                    # any build command fails the test instead of running
        assert argv[:2] == ["bash", "-c"] and argv[2].startswith(("ls ", "python3 -I -c ")), argv
        assert k.get("timeout") == KW.ENV_EARLY_TIMEOUT_S <= 120, k                # a hung host must not hold the launch for the 600 s of roam_sh
        return real(argv, *a, **k)
    monkeypatch.setattr(KW.subprocess, "run", only_the_early_look)
    sp = here(REF["hub_Wo"], hub="localhost", root=str(tmp_path / "root"), ot_run="/nonexistent/ot-run", place_mem_gb=1, place_threads=1)
    sp["gen_host"] = "localhost"
    d, _ = run_item(tmp_path, sp, monkeypatch)
    assert KW._run_item(str(d / "spec.json")) == 1
    res, text = json.loads((d / "result.json").read_text()), capsys.readouterr().out
    assert res["stage"] == "env_provenance" and res["verdict"] == "FAIL" and "LAUNCH-REFUSED (not built, spec check): ENV-PROVENANCE FAIL" in res["tail"]
    stages = re.findall(r"(?m)^KW_STAGE (\S+)", text)
    assert stages == ["env_provenance"] and not (tmp_path / "w").exists(), text


def test_the_check_after_generation_stays():
    assert "_ee = env_effect_refusal(sp, run, remote, K)" in (HERE / "kit_wave.py").read_text()


def run_item(tmp_path, sp, monkeypatch):
    d = tmp_path / "spec"
    d.mkdir()
    (d / "spec.json").write_text(json.dumps(sp))
    env = {k: v for k, v in os.environ.items() if k != "OT_ENV_EFFECT_CHECK"}
    return d, env


def test_env_check_command(here, tmp_path, monkeypatch):
    sp = here(REF["hub_Wo"])
    sp["gen_host"] = "localhost"
    d, env = run_item(tmp_path, sp, monkeypatch)
    p = subprocess.run([sys.executable, str(HERE / "kit_wave.py"), "env-check", str(d / "spec.json")], capture_output=True, text=True, env=env)
    assert p.returncode == 3 and "REFUSED  ENV-PROVENANCE FAIL" in p.stdout and "LATER" in p.stdout, p.stdout + p.stderr
    sp["env_ab"]["keys"].append("OT_FIRM_RESIZE_FREEZE")
    (d / "spec.json").write_text(json.dumps(sp))
    p = subprocess.run([sys.executable, str(HERE / "kit_wave.py"), "env-check", str(d / "spec.json")], capture_output=True, text=True, env=env)
    assert p.returncode == 0 and "ENV-EARLY OK" in p.stdout, p.stdout + p.stderr


def test_a_host_that_answers_too_late_decides_nothing(here, tmp_path, monkeypatch, capsys):
    before_1237(monkeypatch)
    sp = here(REF["svc_hi_rs_t1"])
    sp["gen_host"] = "localhost"
    d, _ = run_item(tmp_path, sp, monkeypatch)
    real = subprocess.run
    seen = []

    def slow_search(argv, *a, **k):
        seen.append(k.get("timeout"))
        if "python3 -I -c" in argv[-1]:
            raise subprocess.TimeoutExpired(argv, k["timeout"])
        return real(argv, *a, **k)
    monkeypatch.setattr(KW.subprocess, "run", slow_search)
    monkeypatch.setattr(sys, "argv", ["kit_wave.py", "env-check", str(d / "spec.json")])
    assert KW.main() in (0, None)
    assert "could not be searched" in capsys.readouterr().out and seen and set(seen) == {KW.ENV_EARLY_TIMEOUT_S}
