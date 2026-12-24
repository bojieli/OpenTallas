"""STAGE-RESUME 12-24 (COORD, QC slw_sc): a resume must take the stage from the spec's recorded launch_env.json / the environment and REFUSE when the kit's stage file
differs (OT_STAGE was only in the controller env, the kit was generated for stage 1, the resume ran stage 1 and no one noticed).  The resume path of _run_item is EXECUTED
here with a stubbed remote shell (the stage-2 kit of the first test is the one that must go on; the stage-1 kit with OT_STAGE=2 recorded must stop)."""
import json
import subprocess

import pytest

import kit_wave as wave
from test_kit_wave import cfg


class Reached(Exception):
    pass


def drive(tmp_path, monkeypatch, kit_stage, fast_on=False, recorded=None, env=None, cts=None, rc=0):
    raw = cfg()
    spec = wave.spec_for(raw, "qwen_kvsys", "kv3_pc", "localhost", kind="type")
    spec.update(work=str(tmp_path / "items/kv3_pc/w"), root=str(tmp_path / "items"), gen_host="epyc7", start_delay_s=0,
                hosts=["epyc7"], roam_hosts=[], place_async=False, kit_self_contained="off")
    folder = tmp_path / "spec"
    folder.mkdir()
    (folder / "spec.json").write_text(json.dumps(spec))
    (folder / "result.json").write_text(json.dumps({"verdict": "FAIL", "stage": "cts", "kit": "epyc8:/k/gen/x", "goal": "grt", "die": "qwen_kvsys", "item": "kv3_pc"}))
    if recorded is not None:
        (folder / wave.LAUNCH_ENV).write_text(json.dumps({"env": {"OT_STAGE": recorded} if recorded else {}, "goal": "grt"}))
    for name in ("bind_plan_refusal", "private_lbl_refusal", "private_plan_visual_policy", "private_spec_stale", "src_skew_check", "resume_prepare",
                 "plan_visual_refusal", "stack13_resume_mode", "stack13_ceiling_refusal"):
        monkeypatch.setattr(wave, name, lambda *a, **k: "")
    monkeypatch.setattr(wave, "hold_generation_directory", lambda *a, **k: __import__("contextlib").nullcontext())
    monkeypatch.setattr(wave, "RUN_ITEM_RESUME_FROM", "cts")
    monkeypatch.setattr(wave, "RUN_ITEM_GOAL", None)
    monkeypatch.delenv("OT_STAGE", raising=False)
    if env is not None:
        monkeypatch.setenv("OT_STAGE", env)
    seen = []

    def fake_run(argv, **kw):
        text = " ".join(argv) if isinstance(argv, (list, tuple)) else str(argv)
        if "KW_KIT_STAGE" in text:
            seen.append("stage_read")
            out = "KW_KIT_STAGE %s\n" % kit_stage + ("KW_STAGE1_FAST_ON\n" if fast_on else "")
            if cts is not None:                      # (4_cts.odb mtime, marker text or 'none')
                out += "KW_CTS_ODB %s\nKW_CTS_MARK %s\n" % cts
            return subprocess.CompletedProcess(argv, rc, stdout=out)
        seen.append("other")
        raise Reached()                       # the resume went on past the stage check
    monkeypatch.setattr(wave.subprocess, "run", fake_run)
    return folder, seen


def go(folder):
    try:
        return wave._run_item(folder / "spec.json", resume_reviewed=False)
    except Reached:
        return "went_on"


def test_a_stage_1_kit_with_stage_2_recorded_and_an_empty_environment_is_refused(tmp_path, monkeypatch, capsys):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="1", recorded="2")
    assert go(folder) != "went_on" and "stage_read" in seen
    res = json.loads((folder / "result.json").read_text())
    assert "LAUNCH-REFUSED (stage)" in json.dumps(res) and "stage file says 1" in json.dumps(res)


def test_a_stage_2_kit_with_stage_2_recorded_and_an_empty_environment_goes_on(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", recorded="2")
    assert go(folder) == "went_on" and "stage_read" in seen


def test_the_environment_naming_another_stage_than_the_recorded_one_is_refused(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", recorded="2", env="1")
    assert go(folder) != "went_on"
    assert "never changes the stage" in (folder / "result.json").read_text()


def test_a_stage_2_resume_over_a_stage1_fast_kit_is_refused(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", fast_on=True, recorded="2")
    assert go(folder) != "went_on" and "stage1_fast.on" in (folder / "result.json").read_text()


def test_nothing_requested_changes_nothing(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="1", recorded=None)
    assert go(folder) == "went_on" and "stage_read" not in seen


@pytest.mark.parametrize("env,rec,kit,fast,part", [
    ("", "", "1", False, ""), ("2", "", "2", False, ""), ("", "2", "1", False, "stage file says 1"), ("", "2", "none", False, "nothing"),
    ("2", "1", "2", False, "never changes"), ("3", "3", "3", True, "stage1_fast.on"), ("1", "1", "1", True, ""),
])
def test_stage_resume_why_table(env, rec, kit, fast, part):
    why = wave.stage_resume_why(env, rec, kit, fast)
    assert (part in why) if part else why == ""


def test_a_stage_read_that_failed_is_refused_even_when_the_answer_line_is_there(tmp_path, monkeypatch):
    """pins the mutant 'rc != 0 ignored when KW_KIT_STAGE is present': a failed remote command is not an answer"""
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", recorded="2", rc=1)
    assert go(folder) != "went_on" and "could not be read" in (folder / "result.json").read_text()


@pytest.mark.parametrize("cts,part", [
    (("1000", "none"), "no 4_cts.stage marker"),
    (("1000", "stage=1 odb_mtime=1000"), "stage-1 run"),
    (("1000", "stage=2 odb_mtime=999"), "belongs to another 4_cts.odb"),
    (("1000", "garbage"), "no 4_cts.stage marker"),
])
def test_a_stage_2_resume_that_would_reuse_a_cts_result_needs_its_stage_2_marker(tmp_path, monkeypatch, cts, part):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", recorded="2", cts=cts)
    assert go(folder) != "went_on" and part in (folder / "result.json").read_text()


def test_the_matching_stage_2_marker_lets_the_resume_go_on(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", recorded="2", cts=("1000", "stage=2 odb_mtime=1000"))
    assert go(folder) == "went_on"


def test_no_cts_result_no_marker_needed(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, kit_stage="2", recorded="2")
    assert go(folder) == "went_on"
