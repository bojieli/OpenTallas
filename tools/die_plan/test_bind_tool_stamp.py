"""BIND-GEN-TOOLSKEW (FLOW-FIX-0400, COORD item 5): bind stamps its tool sha + reset/relay generator hashes; kit prep refuses a skewed gen rt at once."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
import bind_tool_stamp as BS  # noqa: E402


def tree(tmp_path, sha, reset_src="a"):
    root = tmp_path / "rt" / sha
    d = root / "tools" / "die_plan"
    d.mkdir(parents=True)
    (d / "reset_tree.py").write_text(reset_src)
    (d / "bind.py").write_text("x")
    return root


def test_stamp_records_sha_and_generators(tmp_path):
    root = tree(tmp_path, "a" * 40)
    rec = BS.stamp(tmp_path / "bind_out", root)
    assert rec["tools_sha"] == "a" * 40 and list(rec["generators"]) == ["reset_tree.py"]
    assert (tmp_path / "bind_out" / BS.STAMP).exists()


def test_same_sha_or_unchanged_generators_pass(tmp_path):
    r1 = tree(tmp_path, "a" * 40)
    BS.stamp(tmp_path / "b", r1)
    assert BS.check(tmp_path / "b", r1) == ""
    r2 = tree(tmp_path, "b" * 40)                                  # newer rt, reset generators byte-identical
    assert BS.check(tmp_path / "b", r2) == ""


def test_skew_in_a_reset_generator_is_refused_naming_both_shas_and_the_fix(tmp_path):
    r1 = tree(tmp_path, "a" * 40)
    BS.stamp(tmp_path / "b", r1)
    r2 = tree(tmp_path, "b" * 40, reset_src="changed")
    why = BS.check(tmp_path / "b", r2)
    assert why.startswith("BIND-GEN-TOOLSKEW") and "a" * 12 in why and "b" * 12 in why and "reset_tree.py" in why and "rebind on the gen rt" in why
    assert BS.main(["check", "--bind-out", str(tmp_path / "b"), "--tools", str(r2)]) == 3


def test_a_bind_without_a_stamp_is_not_refused(tmp_path):
    (tmp_path / "old").mkdir()
    assert BS.check(tmp_path / "old", tree(tmp_path, "c" * 40)) == ""


def test_kit_wave_classifies_the_refusal_as_a_flow_class_line():
    import kit_wave as KW
    cls, why = KW.classify("bind_toolskew", "BIND-GEN-TOOLSKEW: bind of record /x ran with tools aaaaaaaaaaaa, this gen runs rt bbbbbbbbbbbb; reset / relay generators differ: reset_tree.py")
    assert cls == "FLOW" and "BIND-GEN-TOOLSKEW" in why


def test_bind_py_stamps_and_kit_prep_checks():
    here = Path(__file__).resolve().parent
    assert "bind_tool_stamp" in (here / "bind.py").read_text()
    kw = (here.parent / "autopilot" / "kit_wave.py").read_text()
    assert "bind_tool_stamp.py" in kw and "check --bind-out" in kw and "bind_toolskew" in kw


def _pk_tree(tmp_path, sha, plankey=True):
    root = tree(tmp_path, sha)
    d = root / "tools" / "die_plan"
    (d / "landing_collector.py").write_text("def plan_keyed_collector(plan, c):\n    return c, {}\n" if plankey else "x = 1\n")
    (d / "clock_landings.py").write_text("_LCK.plan_keyed_collector(plan, c)\n" if plankey else "y = 1\n")
    return root


def test_stamp_records_collector_plankey_feature(tmp_path):
    """C-GENDRY-SIDECAR-EVENT 11-29"""
    assert BS.stamp(tmp_path / "n", _pk_tree(tmp_path, "a" * 40, True))["features"] == {"collector_plankey": True}
    assert BS.stamp(tmp_path / "o", _pk_tree(tmp_path, "b" * 40, False))["features"] == {"collector_plankey": False}


def test_collkey_refuses_a_bind_whose_tools_predate_plan_keying(tmp_path):
    old = _pk_tree(tmp_path, "a" * 40, False)
    BS.stamp(tmp_path / "b", old)                                   # bind on tools without plan-keying: marker false
    new = _pk_tree(tmp_path, "b" * 40, True)
    why = BS.collkey_check(tmp_path / "b", new)
    assert why.startswith("C-GENDRY-SIDECAR-EVENT: bind tools predate collector plan-keying") and "rebind on rt/current" in why
    assert BS.main(["collkey", "--bind-out", str(tmp_path / "b"), "--tools", str(new)]) == 3


def test_collkey_missing_marker_is_old_missing_stamp_is_not_judged(tmp_path):
    new = _pk_tree(tmp_path, "b" * 40, True)
    assert BS.collkey_check(tmp_path / "nostamp", new) == ""
    (tmp_path / "legacy").mkdir()
    (tmp_path / "legacy" / BS.STAMP).write_text('{"tools_sha": "c", "generators": {}}')      # stamped before the marker existed
    assert BS.collkey_check(tmp_path / "legacy", new).startswith("C-GENDRY-SIDECAR-EVENT")


def test_collkey_passes_when_bind_plankeyed_or_gate_tools_do_not_key(tmp_path):
    new = _pk_tree(tmp_path, "b" * 40, True)
    BS.stamp(tmp_path / "b", new)
    assert BS.collkey_check(tmp_path / "b", new) == ""
    old = _pk_tree(tmp_path, "a" * 40, False)
    assert BS.collkey_check(tmp_path / "nostamp", old) == ""          # gate tools without plan-keying: nothing to disagree with
