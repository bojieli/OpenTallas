"""OWNER rule 11-29 ~22:20: a probe-through record with passing numbers counts; the probe mark stays readable as metadata."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import release_tree_plan as p  # noqa: E402

REC = {"profile": "minimal", "verdict": "NOT SIGNED", "probe": True, "checks": {"drc": {"count": 0}, "setup_tt": {"wns_ps": -9.35},
       "hold_ff": {"wns_ps": 1.0, "verdict": "PASS"}}}


def test_probe_record_counts_by_its_numbers():
    judge = p._PROV_NS["counts_signed"]
    assert judge(dict(REC)) and p._PROV_NS["probe_record"](dict(REC))
    assert not judge(dict(REC, checks=dict(REC["checks"], setup_tt={"wns_ps": -80.0})))
    assert not judge(dict(REC, checks=dict(REC["checks"], drc={"count": 3})))
