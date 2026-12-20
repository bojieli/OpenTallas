"""tests for rows_svc_gutter_block_types.py: exactly budgets.gutter_block_types changes, re-runs are no-ops, conflicts refuse."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_svc_gutter_block_types as R  # noqa: E402


def plan(cur=None):
    return {"budgets": {"gutter_block_types": list(R.COL_TYPES if cur is None else cur), "other": 1},
            "partition_types": {t: {} for t in R.COL_TYPES + R.SVC_TYPES}}


def test_row_constants_are_pinned():
    assert len(R.COL_TYPES) == 12 and len(R.SVC_TYPES) == 24
    assert len(set(R.COL_TYPES + R.SVC_TYPES)) == 36
    assert all(t.startswith("svc_") for t in R.SVC_TYPES)


def test_only_the_list_changes():
    p = plan()
    out, changed = R.edit_plan(p)
    assert changed
    assert list(R.diff_paths(p, out)) == ["/budgets/gutter_block_types"]
    assert out["budgets"]["gutter_block_types"] == sorted(R.COL_TYPES + R.SVC_TYPES)
    assert p == plan(), "input must not be mutated"


def test_rerun_is_a_noop():
    once, _ = R.edit_plan(plan())
    twice, changed = R.edit_plan(once)
    assert not changed and twice == once


def test_unknown_list_refuses():
    for cur in ([], R.COL_TYPES[:5], R.COL_TYPES + ["svc_hi_dsdv_svc_rs__t1"]):
        try:
            R.edit_plan(plan(cur))
        except ValueError:
            continue
        raise AssertionError(f"accepted {cur}")


def test_missing_svc_type_refuses():
    p = plan()
    del p["partition_types"][R.SVC_TYPES[3]]
    try:
        R.edit_plan(p)
    except ValueError as e:
        assert R.SVC_TYPES[3] in str(e)
        return
    raise AssertionError("accepted a plan without the type")


def test_output_is_compact_without_newline(tmp_path):
    pi, po = tmp_path / "i.json", tmp_path / "o.json"
    pi.write_text(json.dumps(plan(), indent=1) + "\n")
    assert R.main([str(pi), str(po)]) == 0
    txt = po.read_text()
    assert not txt.endswith("\n") and ", " not in txt and ": " not in txt
    assert R.main([str(po), str(tmp_path / "o2.json")]) == 0
    assert (tmp_path / "o2.json").read_text() == txt


def test_conflict_exit_code_and_nothing_written(tmp_path):
    pi, po = tmp_path / "i.json", tmp_path / "o.json"
    pi.write_text(json.dumps(plan([])))
    assert R.main([str(pi), str(po)]) == 1
    assert not po.exists()
