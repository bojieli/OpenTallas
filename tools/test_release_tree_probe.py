"""COORD ruling 11-29: a probe-through kit record never counts (QC glue PROBE record passed rminimal)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import release_tree_plan as p  # noqa: E402

REC = {"profile": "minimal", "verdict": "NOT SIGNED", "checks": {"drc": {"count": 0}, "setup_tt": {"wns_ps": -9.35},
       "hold_ff": {"wns_ps": 1.0, "verdict": "PASS"}}}


def test_probe_markers_never_count(tmp_path):
    judge = p._PROV_NS["counts_signed"]
    assert judge(dict(REC))                                                    # control: the numbers alone pass R-MINIMAL
    assert not judge(dict(REC, probe=True))
    assert not judge(dict(REC, reasons=["probe_through: FAIL probe kit"]))
    assert not judge(dict(REC, verdict="SIGNED", checks=dict(REC["checks"], probe_through={"verdict": "FAIL"})))
    (tmp_path / "probe_through.on").write_text("x")
    assert not judge(dict(REC, inputs={"kit": str(tmp_path)}))
    (tmp_path / "probe_through.on").unlink()
    (tmp_path / "config.mk").write_text("export OT_PROBE_THROUGH = 1\n")
    assert not judge(dict(REC, inputs={"kit": str(tmp_path)}))
    (tmp_path / "config.mk").write_text("export OT_X = 1\n")
    assert judge(dict(REC, inputs={"kit": str(tmp_path)}))
