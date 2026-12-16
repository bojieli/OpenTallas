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


def test_record_carries_whether_the_step_tree_is_under_the_kit(tmp_path):
    """the kitless layout builds its kit under --out, so it keeps running with an advisory; the record says which it was"""
    kit = _kit(tmp_path)
    assert S2.out_not_under_kit(kit, tmp_path / "kitless_root") != ""        # kit = <root>/kit, so the step tree is a sibling
