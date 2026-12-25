"""SHARED-GATES 11-29, P-KNOB-NOT-EXPORTED: a requested OT_* knob must reach the flow (config.mk), be read by a python tool, or be declared with a reference;
anything else is a hard FAIL at kit gen (TOOL-STAGEBAL OT_IST_RANK_BAND=1: recorded in the env record, never exported, four A/B arms placed one DB)."""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import env_effect as EE  # noqa: E402
import kit_wave as KW  # noqa: E402

KNOWN = {"OT_PLACE_MAX_FANOUT"}


def tree(tmp_path, py="", decl=""):
    (tmp_path / "tools/autopilot").mkdir(parents=True)
    (tmp_path / "tools/die_plan").mkdir(parents=True)
    (tmp_path / "tools/die_plan/gen_x.py").write_text(py)
    (tmp_path / "tools/autopilot/knob_consumers.py").write_text(decl or "KNOB_CONSUMERS = {}\n")
    return tmp_path


def test_unexported_tcl_only_knob_is_unreached(tmp_path):
    root = tree(tmp_path, py='import os\nX = os.environ.get("OT_GEN_SIDE", "0")\nTCL = "if {$::env(OT_IST_RANK_BAND)} {}"\n')
    un = EE.unreached({"OT_IST_RANK_BAND": "1", "OT_PLACE_MAX_FANOUT": "64"}, "export OT_PLACE_MAX_FANOUT = 64\n", root=root, known=KNOWN)
    assert [u[0] for u in un] == ["OT_IST_RANK_BAND"]
    assert "KNOB-NOT-REACHED" in EE.describe_unreached(un)


def test_config_mk_python_read_and_declaration_each_reach(tmp_path):
    root = tree(tmp_path, py='import os\nA = os.environ.get("OT_PY_ONLY")\nB = env.get("OT_DICT_ONLY")\nC = f"${OT_SH_ONLY:-1}"\nD = os.environ.get("OT_PY_" + "X")\n',
                decl='KNOB_CONSUMERS = {"OT_LABEL": "label: ref kit_wave.py", "OT_EMPTY": " "}\n')
    env = {"OT_IN_CFG": "1", "OT_PY_ONLY": "1", "OT_DICT_ONLY": "2", "OT_SH_ONLY": "3", "OT_LABEL": "x", "OT_EMPTY": "1", "OT_GEN_THING": "1"}
    un = EE.unreached(env, "export OT_IN_CFG = 1\nexport OT_THING = 1\n", root=root, known=set())
    assert [u[0] for u in un] == ["OT_EMPTY"]                                 # a declaration without a reference does not count; OT_GEN_THING reaches via OT_THING
    assert EE.python_consumers(root)["OT_PY_ONLY"].startswith("tools/die_plan/gen_x.py:")


def test_falsy_values_and_non_ot_keys_are_not_checked(tmp_path):
    root = tree(tmp_path)
    assert EE.unreached({"OT_X": "0", "OT_Y": "", "OT_Z": "off", "NOT_OT": "1"}, "", root=root, known=set()) == []


def test_tcl_reads_do_not_count_as_consumers(tmp_path):
    root = tree(tmp_path, py='TCL = "set x $::env(OT_ONLY_TCL)"\n')
    assert [u[0] for u in EE.unreached({"OT_ONLY_TCL": "1"}, "", root=root, known=set())] == ["OT_ONLY_TCL"]


def test_repo_declarations_all_carry_a_reference():
    d = EE.declared_consumers()
    assert d and all(len(v) > 20 for v in d.values())


def test_the_plan_scope_option_reaches_through_its_constant_and_an_unread_option_is_still_refused(monkeypatch):
    """12-25 (SVC-HI rs t1): schema.py reads OT_PLAN_VALIDATE_SCOPE through PLAN_SCOPE_ENV, which the scan for literal names does not see; every stage-2 trial kit was refused"""
    un = EE.unreached({"OT_PLAN_VALIDATE_SCOPE": "type", "OT_READ_BY_NOBODY_1225": "1"}, "", known=set())
    assert [u[0] for u in un] == ["OT_READ_BY_NOBODY_1225"]
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "die_plan"))
    import schema                                                             # the declaration names a real reader
    monkeypatch.setenv("OT_PLAN_VALIDATE_SCOPE", "type")
    assert schema.PLAN_SCOPE_ENV == "OT_PLAN_VALIDATE_SCOPE" and schema.plan_scope_mode(None, True, ["T"]) == "type"


@pytest.mark.parametrize("key, const, reader", [("OT_GPL_PLAIN_OPTIN", "GPL_PLAIN_OPTIN_FLAG", "gpl_plain_optin_on"), ("OT_GPL_SVC_LO_RECIPE", "SVC_LO_RECIPE_FLAG", "gpl_svc_lo_recipe_on")])
def test_a_placement_option_reaches_through_its_constant_and_an_unused_twin_is_still_refused(monkeypatch, key, const, reader):
    """12-25 (PVSO t1_r9d / t2_r7c): gen_phys.py reads these keys through constants; kits that use one were refused as 'reaches nothing'"""
    un = EE.unreached({key: "1", key + "2": "1"}, "", known=set())
    assert [u[0] for u in un] == [key + "2"]
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "die_plan"))
    import gen_phys                                                           # the declaration names a real reader
    monkeypatch.delenv(key, raising=False)
    assert not getattr(gen_phys, reader)()
    monkeypatch.setenv(key, "1")
    assert getattr(gen_phys, const) == key and getattr(gen_phys, reader)()


def _runner(cfg_text):
    def run(stage, argv, timeout=None, idempotent=False):
        return (0, "KW_STAGE noise\n" + KW.ENV_EFFECT_MARK + "\n" + cfg_text)
    return run


def test_kit_gen_refuses_a_silent_knob_every_kit(monkeypatch):
    """the kit-gen check (kit_wave.env_effect_refusal) is a hard FAIL for a knob that never reached config.mk, also with no generator key in the env"""
    sp = {"gen_env": {"OT_STAGEBAL_FAKE_SILENT": "1", "OT_PLACE_MAX_FANOUT": "32"}}
    msg = KW.env_effect_refusal(sp, _runner("export OT_PLACE_MAX_FANOUT = 32\n"), lambda c: ["sh", c], "/k")
    assert "OT_STAGEBAL_FAKE_SILENT" in msg and "KNOB-NOT-REACHED" in msg
    assert KW.env_effect_refusal(sp, _runner("export OT_PLACE_MAX_FANOUT = 32\nexport OT_STAGEBAL_FAKE_SILENT = 1\n"), lambda c: ["sh", c], "/k") == ""
    assert KW.env_effect_refusal(dict(sp, env_effect_check=False), _runner(""), lambda c: ["sh", c], "/k") == ""      # explicit opt-out kept
    monkeypatch.setenv("OT_ENV_EFFECT_CHECK", "0")
    assert KW.env_effect_refusal(sp, _runner(""), lambda c: ["sh", c], "/k") == ""


def test_check_cli_reports_unreached_with_rc_3(tmp_path, capsys):
    spec, cfg = tmp_path / "s.json", tmp_path / "config.mk"
    spec.write_text(json.dumps({"gen_env": {"OT_NEVER_ANYWHERE_XYZ": "1"}}))
    cfg.write_text("export DESIGN_NAME = x\n")
    assert EE.main(["check", "--spec", str(spec), "--config", str(cfg)]) == 3
    assert "KNOB-NOT-REACHED" in capsys.readouterr().out


def test_kit_wave_identity_tags_are_declared_and_no_flow_script_reads_one():
    """11-29: OT_KW43_FIX / OT_KW40_LANDING_EV refused wave launches although they are labels"""
    import re
    d = EE.declared_consumers()
    assert "OT_KW43_FIX" in d and "OT_KW40_LANDING_EV" in d and "OT_KW43_FIX_" in d and "OT_KWX" not in d
    assert EE.unreached({"OT_KW43_FIX": "lep-7c45adfab1d"}, "", known=set(), declared=d, pyread=set()) == []
    root = Path(__file__).resolve().parents[2]
    read = re.compile(r"env(?:iron)?(?:\(|\[|\.get\(|::env\()\s*['\"]?OT_KW\d+_|\$\{?OT_KW\d+_")
    bad = [str(p) for d_ in ("physical/common_flow", "tools/die_plan") for p in (root / d_).rglob("*.tcl") if read.search(p.read_text(errors="replace"))]
    assert not bad, bad


def test_tap_est_is_declared_set_by_script_and_stage_and_converge_are_not_silent():
    """QC-IDLE-5 12-24: OT_TAP_EST is set by tapbal_grt.tcl itself, OT_STAGE lives in the kit `stage` file, OT_TAP_CONVERGE exists only with clock.tap_grid."""
    real = Path(__file__).resolve().parents[2]
    env = {"OT_TAP_EST": "grt", "OT_TAP_CONVERGE": "1", "OT_STAGE": "2"}
    cfg = "export OT_TT_SETUP_REPAIR = both\n"
    assert EE.unreached(env, cfg, root=real) == []
    mm = EE.mismatches(env, cfg, known=EE.known_keys(real)) + EE.stage_mismatches(env, "2")
    assert [m[0] for m in mm] == ["OT_TAP_CONVERGE"]
    assert "needs clock.tap_grid in the plan row" in EE.describe(mm)
    assert EE.stage_mismatches(env, "1") == [("OT_STAGE", "2", "kit stage file", "1")]
    assert EE.stage_mismatches(env, None)[0][3] is None
    assert EE.stage_mismatches({}, "1") == []


def test_tap_est_declaration_names_its_consumer():
    real = Path(__file__).resolve().parents[2]
    assert "tapbal_grt.tcl" in EE.declared_consumers(real)["OT_TAP_EST"]
    assert "set ::env(OT_TAP_EST) grt" in (real / "tools/die_plan/tapbal_grt.tcl").read_text()


def refusal(tmp, env, cfg, stage, plan_fields=None):
    """runs the REAL remote command of env_effect_refusal with bash on a tmp kit dir (reviewer PR-REVIEW-2)"""
    import subprocess
    k = Path(tmp) / "kit"
    k.mkdir()
    (k / "config.mk").write_text(cfg)
    if stage is not None:
        (k / "stage").write_text(stage)

    def run(name, cmd, idempotent=False):
        r = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
        return r.returncode, r.stdout
    return KW.env_effect_refusal({"gen_env": env, "plan_fields": plan_fields or {}}, run, lambda c: c, str(k))


CFG = "export OT_TT_SETUP_REPAIR = both\nexport OT_TAP_CONVERGE = 1\n"


def test_stage_ok(tmp_path):
    assert refusal(tmp_path, {"OT_STAGE": "2"}, CFG, "2\n") == ""


def test_stage_wrong(tmp_path):
    assert "stage file holds '1'" in refusal(tmp_path, {"OT_STAGE": "2"}, CFG, "1\n")


def test_stage_absent_file_still_judged(tmp_path):
    assert "<absent>" in refusal(tmp_path, {"OT_STAGE": "2"}, CFG, None)


def test_stage_blank(tmp_path):
    assert "<absent>" in refusal(tmp_path, {"OT_STAGE": "2"}, CFG, "\n")


def test_no_stage_request_no_stage_file_keeps_guard_on(tmp_path):
    assert refusal(tmp_path, {"OT_TT_SETUP_REPAIR": "both"}, CFG, None) == ""
    assert "OT_TT_SETUP_REPAIR" in refusal(tmp_path / "b" if (tmp_path / "b").mkdir() is None else tmp_path, {"OT_TT_SETUP_REPAIR": "both"}, "", None)


def test_converge_missing_hint_without_stage_file(tmp_path):
    assert "clock.tap_grid" in refusal(tmp_path, {"OT_TAP_CONVERGE": "1"}, "export OT_TT_SETUP_REPAIR = both\n", None)


def test_tap_est(tmp_path):
    assert refusal(tmp_path, {"OT_TAP_EST": "grt"}, CFG, None) == ""
