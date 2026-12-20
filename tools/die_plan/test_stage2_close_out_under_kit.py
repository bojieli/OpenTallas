"""SIGN-QC-HEAD-R2 12-16: --out outside --kit cannot run the clock lever to its end (pairs_dump mounts only the kit), so `run` refuses at
argument-parse time and names BOTH paths.  The refusal is grounded in pairs_dump's own rule, which these tests check directly."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage2_close as S2  # noqa: E402


def _kit(tmp_path):
    kit = tmp_path / "kit"
    (kit / "base").mkdir(parents=True)
    (kit / "base" / "6_final.odb").write_bytes(b"odb")
    (kit / "constraint.sdc").write_text("")
    return kit


def test_the_default_and_any_dir_under_the_kit_pass(tmp_path):
    kit = _kit(tmp_path)
    assert S2.out_not_under_kit(kit, kit / "s2close") == ""
    assert S2.out_not_under_kit(kit, kit / "a" / "b") == ""
    assert S2.out_not_under_kit(kit, kit) == ""


def test_an_outside_out_is_refused_and_both_paths_are_named(tmp_path):
    kit = _kit(tmp_path)
    out = tmp_path / "lane" / "unit" / "s2close"
    why = S2.out_not_under_kit(kit, out)
    assert str(out.resolve()) in why and str(kit.resolve()) in why          # BOTH artefacts, on one line
    assert "\n" not in why
    assert str((kit / "s2close").resolve()) in why                          # and what to use instead


def test_run_refuses_at_parse_time_without_touching_docker(tmp_path, capsys):
    kit = _kit(tmp_path)
    out = tmp_path / "lane" / "s2close"
    with pytest.raises(SystemExit) as e:
        S2.main(["run", "--kit", str(kit), "--base", str(kit / "base"), "--name", "dp_u", "--out", str(out)])
    assert e.value.code == 2                                                # argparse error, not a run that starts and fails later
    err = capsys.readouterr().err
    assert str(out.resolve()) in err and str(kit.resolve()) in err
    assert not (out / "S2CLOSE.json").exists()                              # nothing ran


def test_run_with_out_under_the_kit_is_not_refused_by_this_guard(tmp_path, monkeypatch):
    kit = _kit(tmp_path)
    seen = {}
    monkeypatch.setattr(S2, "run", lambda a: seen.setdefault("out", a.out) and 0 or 0)
    assert S2.main(["run", "--kit", str(kit), "--base", str(kit / "base"), "--name", "dp_u", "--out", str(kit / "s2close")]) == 0
    assert seen["out"] == str(kit / "s2close")


def test_pairs_dump_is_why_the_guard_exists(tmp_path):
    """the exact shape the guard forbids: after a kept round the base sits in --out, and pairs_dump refuses it"""
    kit = _kit(tmp_path)
    kept = tmp_path / "lane" / "s2close" / "i0_pads" / "eco" / "so_run" / "results" / "asap7" / "dp_u" / "base"
    kept.mkdir(parents=True)
    (kept / "6_final.odb").write_bytes(b"odb")
    ok, info = S2.pairs_dump(kit, kept, tmp_path / "so", tmp_path / "o")
    assert not ok and "not under the kit" in info["error"]                   # the later refusal the guard pre-empts
    assert S2.out_not_under_kit(kit, tmp_path / "lane" / "s2close") != ""    # and the guard would have caught it at parse time


def _record_of(tmp_path, monkeypatch, out, steps, bypass_parser=False):
    """drive run() to its first finish() without docker (no routed db, no SDC -> FAILED-INPUT) and return the S2CLOSE.json it wrote.
    bypass_parser: take the namespace the parser builds for an accepted invocation and point its --out elsewhere, which is how a kitless
    run reaches run() with the step tree outside the kit (there the kit is built under --out, so the parser cannot check it)."""
    kit = _kit(tmp_path)
    (kit / "constraint.sdc").unlink()                                       # so the run stops at the missing-context check
    (kit / "base" / "6_final.odb").unlink()
    monkeypatch.setattr(S2, "sh", lambda *a, **k: 0)
    monkeypatch.setattr(S2, "wait_for_memory", lambda *a, **k: 0)
    argv = ["run", "--kit", str(kit), "--base", str(kit / "base"), "--name", "dp_u", "--steps", steps, "--no-docker-check"]
    if bypass_parser:
        held = {}
        monkeypatch.setattr(S2, "run", lambda a: held.setdefault("a", a) and 0 or 0)
        S2.main(argv + ["--out", str(kit / "s2close")])                     # accepted, so we get a real namespace
        monkeypatch.undo()
        monkeypatch.setattr(S2, "sh", lambda *a, **k: 0)
        monkeypatch.setattr(S2, "wait_for_memory", lambda *a, **k: 0)
        ns = held["a"]
        ns.out = str(out)
        rc = S2.run(ns)
    else:
        rc = S2.main(argv + ["--out", str(out)])
    return rc, json.loads((Path(out) / "S2CLOSE.json").read_text()), kit


def test_record_carries_whether_the_step_tree_is_under_the_kit(tmp_path, monkeypatch):
    rc, rec, kit = _record_of(tmp_path, monkeypatch, tmp_path / "kit" / "s2close", "pads,clock")
    assert rc == 3 and rec["out_under_kit"] is True and rec["out"] == str(kit / "s2close")


def test_record_says_false_for_a_step_tree_outside_the_kit(tmp_path, monkeypatch, capsys):
    out = tmp_path / "lane" / "s2close"
    rc, rec, _kitp = _record_of(tmp_path, monkeypatch, out, "pads,clock", bypass_parser=True)   # the kitless shape
    assert rc == 3 and rec["out_under_kit"] is False and rec["out"] == str(out)
    assert "clock lever limited" in capsys.readouterr().out


def test_a_run_without_the_clock_step_is_not_refused_anywhere(tmp_path, monkeypatch, capsys):
    """only the clock lever needs the kit mount: --steps pads with --out outside the kit is a working invocation, not an error"""
    out = tmp_path / "lane" / "s2close"
    rc, rec, _kitp = _record_of(tmp_path, monkeypatch, out, "pads")
    assert rc == 3 and rec["out_under_kit"] is False                        # recorded, but no refusal and no advisory
    assert "clock lever limited" not in capsys.readouterr().out


def test_the_parse_time_refusal_only_fires_when_the_clock_step_is_asked_for(tmp_path, monkeypatch):
    kit = _kit(tmp_path)
    out = tmp_path / "lane" / "s2close"
    seen = []
    monkeypatch.setattr(S2, "run", lambda a: seen.append(a.steps) or 0)
    base = ["run", "--kit", str(kit), "--base", str(kit / "base"), "--name", "dp_u", "--out", str(out)]
    assert S2.main(base + ["--steps", "pads,setup"]) == 0 and seen == ["pads,setup"]
    with pytest.raises(SystemExit) as e:
        S2.main(base + ["--steps", "pads,clock"])
    assert e.value.code == 2
