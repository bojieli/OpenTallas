"""TRIAL-OPTS 12-24 (COORD, S81 LIVE patched spec.json by hand): private-spec --trial / --validate-scope type reach the spec's gen_args / gen_env (as the recorded
A/B key OT_PLAN_VALIDATE_SCOPE), so no lane edits spec.json.  private_spec_cmd runs with private_spec stubbed; the changed lines execute."""
import subprocess
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def test_scope_adds_the_recorded_ab_key_and_needs_trial():
    assert KW.trial_scope_ab([], "", True, "type") == (["OT_PLAN_VALIDATE_SCOPE=type"], KW.PLAN_SCOPE_WHY)
    ab, why = KW.trial_scope_ab(["OT_X=1"], "mine", True, "type")
    assert ab == ["OT_X=1", "OT_PLAN_VALIDATE_SCOPE=type"] and why.startswith("mine; ")
    assert KW.trial_scope_ab(["a=b"], "w", True, "") == (["a=b"], "w")
    assert KW.trial_scope_ab([], "", False, "") == ([], "")
    with pytest.raises(ValueError, match="TRIAL"):
        KW.trial_scope_ab([], "", False, "type")
    with pytest.raises(ValueError, match="only 'type'"):
        KW.trial_scope_ab([], "", True, "all")
    assert KW.trial_scope_ab(["OT_PLAN_VALIDATE_SCOPE="], "w", True, "type") == (["OT_PLAN_VALIDATE_SCOPE="], "w")      # the lane's own --ab wins


def test_trial_goes_into_gen_args_once():
    sp = {"gen_args": ["--types", "t1"]}
    assert KW.add_trial_arg(sp, True)["gen_args"] == ["--types", "t1", "--trial"]
    assert KW.add_trial_arg(sp, True)["gen_args"] == ["--types", "t1", "--trial"]
    assert KW.add_trial_arg({"gen_args": ["x"]}, False)["gen_args"] == ["x"]


def run_cmd(monkeypatch, tmp_path, **kw):
    seen = {}
    spec = {"gen_args": ["--types", "t1"], "gen_env": {}}

    def fake_private_spec(cfg, die, item, hub, **k):
        seen.update(k)
        if k["ab"]:
            spec["gen_env"]["OT_PLAN_VALIDATE_SCOPE"] = "type"
        return spec

    cfgf = tmp_path / "cfg.json"
    cfgf.write_text("{}")
    monkeypatch.setattr(KW, "load_config", lambda t: {})
    monkeypatch.setattr(KW, "private_spec", fake_private_spec)
    monkeypatch.setattr(KW, "pre_fork_plan", lambda *a, **k: None)
    monkeypatch.setattr(KW, "private_outline_guard", lambda *a, **k: {"verdict": "REFUSE", "why": "stop here"})     # the lines under test ran before it
    a = types.SimpleNamespace(die="d", item="t1", hub="h", config=str(cfgf), lane="l", host=None, tree="/x", fork=None, wave_host=True, ab=[], why="", plan=None,
                              overlay=[], work=None, kind="type", src_sha=None, bind_out=None, src_manifest=None, rt=None, goal=None, prep_dir=None,
                              stdin=False, **kw)
    rc = KW.private_spec_cmd(a)
    return rc, seen, spec


def test_private_spec_cmd_passes_trial_and_scope_to_the_spec(monkeypatch, tmp_path):
    rc, seen, spec = run_cmd(monkeypatch, tmp_path, trial=True, validate_scope="type")
    assert rc == 3                                                  # stopped by the stubbed outline guard, after the trial lines
    assert seen["ab"] == ["OT_PLAN_VALIDATE_SCOPE=type"] and KW.PLAN_SCOPE_WHY in seen["why"]
    assert spec["gen_args"] == ["--types", "t1", "--trial"]


def test_private_spec_cmd_without_the_options_changes_nothing(monkeypatch, tmp_path):
    rc, seen, spec = run_cmd(monkeypatch, tmp_path)
    assert rc == 3 and seen["ab"] == [] and spec["gen_args"] == ["--types", "t1"]


def test_scope_without_trial_is_refused_before_a_spec_is_made(monkeypatch, tmp_path, capsys):
    rc, seen, spec = run_cmd(monkeypatch, tmp_path, trial=False, validate_scope="type")
    assert rc == 2 and not seen and "TRIAL" in capsys.readouterr().err


def test_the_options_are_on_the_command_line():
    out = subprocess.run([sys.executable, "-I", str(Path(KW.__file__)), "private-spec", "--help"], capture_output=True, text=True, timeout=120).stdout
    assert "--trial" in out and "--validate-scope" in out
