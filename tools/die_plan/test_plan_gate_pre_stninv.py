"""C-ISTATION-ORDER (S81-INT-R3-SEQHOST 11-29): PRE STNINV = station_lint INVERTED chains."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G  # noqa: E402


def _plan(regs, launch="u_x soft core", frm=(100.0, 1000.0), to=(100.0, 100.0)):
    # out bus on the N face of a 1000x1000 type; the leaf launches it (core) so kit stage 0 = regs_um[0]
    return {"partition_types": {"t1": {
        "outline_um": [1000, 1000],
        "buses": [{"name": "o0", "dir": "out", "face": "N"}],
        "internal_stations": [{"conn": "bus:o0", "launch": launch, "capture": "face bus o0",
                               "from_um": list(frm), "to_um": list(to), "regs_um": regs}]}}}


def _write(tmp_path, P, name="p.json"):
    f = tmp_path / name
    f.write_text(json.dumps(P))
    return str(f)


def test_face_first_out_chain_is_inverted(tmp_path):
    # written face -> leaf: stage 0 sits at the face, so the chain runs face -> leaf against the out data flow
    p = _write(tmp_path, _plan([[100, 900], [100, 600], [100, 300]]))
    r = G.stninv_findings(p, block=False)
    assert len(r) == 1 and r[0].startswith("WARN STNINV t1 internal_station bus:o0")
    assert G.stninv_findings(p, block=True)[0].startswith("FAIL STNINV ")


def test_launch_first_chain_is_clean(tmp_path):
    p = _write(tmp_path, _plan([[100, 300], [100, 600], [100, 900]], frm=(100.0, 100.0), to=(100.0, 1000.0)))
    assert G.stninv_findings(p, block=True) == []


def test_face_launched_out_bus_is_reversed_by_kit_and_clean(tmp_path):
    # KW-FIX-27: launch 'face bus ...' makes kit_istations reverse regs_um: the same face-first regs that are INVERTED for a core
    # launch are in data-flow order here
    p = _write(tmp_path, _plan([[100, 900], [100, 600], [100, 300]], launch="face bus o0"))
    assert G.stninv_findings(p, block=True) == []


def test_lines_carry_no_coordinates_so_pre_diff_inherits(tmp_path):
    a = G.stninv_findings(_write(tmp_path, _plan([[100, 900], [100, 600], [100, 300]]), "a.json"))
    b = G.stninv_findings(_write(tmp_path, _plan([[110, 880], [110, 610], [110, 320]]), "b.json"))
    assert a == b


def test_unreadable_plan_warns_never_passes(tmp_path):
    f = tmp_path / "bad.json"
    f.write_text("{")
    r = G.stninv_findings(str(f))
    assert r and r[0].startswith("WARN STNINV-UNCHECKED")
    assert "STNINV" in G.CLASSES
