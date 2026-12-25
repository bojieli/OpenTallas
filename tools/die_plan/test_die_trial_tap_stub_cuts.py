#!/usr/bin/env python3
"""--tap-stub-cuts of die_trial.py (HEAD-START-SOLVE 12-24, DIE-HEAD private patch v2e): functions pulled out by ast.  Default off: no file = no cuts, no record."""
import ast, hashlib, json
from pathlib import Path
import pytest

SRC = Path(__file__).with_name("die_trial.py")
tree = ast.parse(SRC.read_text())
want = {"tap_stub_cut_windows", "load_tap_stub_cuts", "check_tap_stub_cuts_types"}


def ns_for(file):
    ns = {"TAP_STUB_CUTS_FILE": file, "_TAP_STUB_CUTS_MEM": {}, "Path": Path, "json": json, "hashlib": hashlib}
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in want:
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    return ns


class P:
    types = {"T1": {}, "T2": {}}


def test_default_is_off_without_file():
    ns = ns_for("")
    assert ns["tap_stub_cut_windows"]("T1") == [] and ns["check_tap_stub_cuts_types"](P) is None


def test_cuts_are_converted_to_um_per_type_and_recorded(tmp_path):
    f = tmp_path / "c.json"
    f.write_text(json.dumps([{"type": "T1", "box_nm": [1000, 2000, 3000, 4000]}, {"type": "T1", "box_nm": [1000, 2000, 3000, 4000]}, {"type": "T2", "box_nm": [0, 0, 500, 500]}]))
    ns = ns_for(str(f))
    assert ns["tap_stub_cut_windows"]("T1") == [(1.0, 2.0, 3.0, 4.0)] and ns["tap_stub_cut_windows"]("T3") == []
    rec = ns["check_tap_stub_cuts_types"](P)
    assert rec["cuts"] == 3 and rec["boxes_unique"] == 2 and rec["per_type"] == {"T1": 2, "T2": 1} and rec["layer"] == "M8"
    assert rec["sha256"] == hashlib.sha256(f.read_bytes()).hexdigest()


@pytest.mark.parametrize("body", ["[]", "{}", "not json", '[{"type": "T1"}]', '[{"type": "T1", "box_nm": [0, 0, 0, 5]}]',
                                  '[{"type": "T1", "box_nm": [0, 0, 1]}]', '[{"type": "T1", "box_nm": [0, 0, "x", 5]}]', '[{"type": 3, "box_nm": [0, 0, 1, 1]}]',
                                  '[{"type": "T1", "box_nm": [0, 0, 1e13, 5]}]'])
def test_a_malformed_file_is_a_hard_stop(tmp_path, body):
    f = tmp_path / "c.json"; f.write_text(body)
    with pytest.raises(SystemExit):
        ns_for(str(f))["tap_stub_cut_windows"]("T1")


def test_missing_file_and_unknown_type_stop(tmp_path):
    with pytest.raises(SystemExit):
        ns_for(str(tmp_path / "nope.json"))["tap_stub_cut_windows"]("T1")
    f = tmp_path / "c.json"; f.write_text(json.dumps([{"type": "ZZ", "box_nm": [0, 0, 1, 1]}]))
    with pytest.raises(SystemExit) as e:
        ns_for(str(f))["check_tap_stub_cuts_types"](P)
    assert "ZZ" in str(e.value)


def test_wiring_is_in_the_source():
    s = SRC.read_text()
    assert 'low_tn["M8"] = sorted(set(map(tuple, low_tn.get("M8", []))) | set(_tsc))' in s      # the cuts reach the abstract cache key
    assert 'meta["tap_stub_cuts"] = dict(TAP_STUB_CUTS_REC[0])' in s and 'globals()["TAP_STUB_CUTS_FILE"]' in s and "TAP_STUB_CUTS_REC[0] = check_tap_stub_cuts_types(P)" in s
