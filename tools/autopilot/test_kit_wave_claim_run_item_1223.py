"""12-23 (COORD): the kit-path claim must be EXECUTED through _run_item with a stubbed remote shell; the first version of claim_kit_path crashed with NameError in every run-item."""
import json
import subprocess

import pytest

import kit_wave as wave
from test_kit_wave import cfg


class Reached(Exception):
    pass


def drive(tmp_path, monkeypatch, claim_out, live_out="KW_DEAD\n", takeover_out="KW_CLAIMED\n"):
    """_run_item on a stubbed remote shell: every ssh/bash command is answered by this function; the mkdir of W/logs raises Reached"""
    raw = cfg()
    spec = wave.spec_for(raw, "qwen_kvsys", "kv3_pc", "localhost", kind="type")
    spec.update(work=str(tmp_path / "items/kv3_pc/w"), root=str(tmp_path / "items"), gen_host="epyc7", start_delay_s=0,
                hosts=["epyc7"], roam_hosts=[], place_async=False, kit_self_contained="off")
    folder = tmp_path / "spec"
    folder.mkdir()
    (folder / "spec.json").write_text(json.dumps(spec))
    for name in ("bind_plan_refusal", "private_lbl_refusal", "private_plan_visual_policy", "private_spec_stale", "src_skew_check", "resume_prepare",
                 "plan_visual_refusal"):
        monkeypatch.setattr(wave, name, lambda *a, **k: "")
    monkeypatch.setattr(wave, "repick_stage_hosts", lambda sp: sp)
    monkeypatch.setattr(wave, "private_config_text", lambda *a: json.dumps(raw))
    seen = []

    def fake_run(argv, **kw):
        text = " ".join(argv) if isinstance(argv, (list, tuple)) else str(argv)
        if "KW_HELD" in text and "mkdir -p" in text:
            kind, out = "claim", claim_out
        elif "KW_LOST" in text:
            kind, out = "takeover", takeover_out
        elif "KW_DEAD" in text:
            kind, out = "live", live_out
        elif "/logs" in text and "mkdir -p" in text:
            seen.append("mkdir")
            raise Reached()
        elif "/owner" in text and "printf" in text:
            kind, out = "own", ""
        else:
            kind, out = "other", ""
        seen.append(kind)
        return subprocess.CompletedProcess(argv, 0, stdout=out)
    monkeypatch.setattr(wave.subprocess, "run", fake_run)
    return folder, seen


def go(folder):
    try:
        return wave._run_item(folder / "spec.json")
    except Reached:
        return "mkdir"


def held(owner):
    return "KW_HELD\nKW_AGE=5\n" + owner + "\n"


def test_claimed_reaches_mkdir(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, "KW_CLAIMED\n")
    assert go(folder) == "mkdir" and "claim" in seen and "takeover" not in seen


def test_own_claim_of_a_restart_keeps_it(tmp_path, monkeypatch):
    own = wave.kit_claim_json(tmp_path / "spec", "intel2", 1)
    folder, seen = drive(tmp_path, monkeypatch, held(own))
    assert go(folder) == "mkdir" and seen.count("own") == 1 and "takeover" not in seen and "live" not in seen


def test_a_claim_of_another_live_controller_refuses(tmp_path, monkeypatch):
    other = wave.kit_claim_json(tmp_path / "other_spec", "epyc9", 4242)
    folder, seen = drive(tmp_path, monkeypatch, held(other), live_out="KW_LIVE\n")
    assert go(folder) not in ("mkdir", 0) and "live" in seen and "mkdir" not in seen and "takeover" not in seen


def test_an_unreadable_claim_refuses(tmp_path, monkeypatch):
    folder, seen = drive(tmp_path, monkeypatch, held("not json"))
    assert go(folder) not in ("mkdir", 0) and "mkdir" not in seen and "live" not in seen


def test_an_owner_host_that_cannot_be_asked_refuses(tmp_path, monkeypatch):
    other = wave.kit_claim_json(tmp_path / "other_spec", "epyc9", 4242)
    folder, seen = drive(tmp_path, monkeypatch, held(other), live_out="ssh: connect to host epyc9 port 22: timed out\n")
    assert go(folder) not in ("mkdir", 0) and "mkdir" not in seen and "takeover" not in seen


def test_a_dead_owner_is_taken_over(tmp_path, monkeypatch):
    other = wave.kit_claim_json(tmp_path / "other_spec", "epyc9", 4242)
    folder, seen = drive(tmp_path, monkeypatch, held(other), live_out="KW_DEAD\n")
    assert go(folder) == "mkdir" and seen.index("live") < seen.index("takeover") < seen.index("mkdir")


def test_a_lost_takeover_race_refuses(tmp_path, monkeypatch):
    other = wave.kit_claim_json(tmp_path / "other_spec", "epyc9", 4242)
    folder, seen = drive(tmp_path, monkeypatch, held(other), live_out="KW_DEAD\n", takeover_out="KW_LOST\n")
    assert go(folder) not in ("mkdir", 0) and "takeover" in seen and "mkdir" not in seen
