"""TORN-WORD-SCOPED 12-25: the marker of a trial bind reaches the kit: OUT/DO_NOT_COUNT_TORN_WORDS.json -> kit_rtl.json do_not_count (real
kit-rtl on the tiny die) -> kit/DO_NOT_COUNT_PLAN_ERRORS (real write_phys kit loop), the marker every counting place refuses."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "autopilot"))
import gen_phys  # noqa: E402
import schema as S  # noqa: E402
import svc_arrival_check as C  # noqa: E402
from test_kit_library_wire import bound, kit, needs_yosys  # noqa: E402,F401

WORD = "SVC_TORN_WORD dn_09_08: stage counts {'asbuilt 3 landed 3': 682, 'asbuilt 3 landed 13': 123}"


@needs_yosys
def test_kit_rtl_carries_the_marker_of_the_bind(bound, tmp_path):  # noqa: F811
    marker = bound[1] / C.TRIAL_MARKER
    assert kit(bound, tmp_path / "k0") == 0
    assert "do_not_count" not in json.loads((tmp_path / "k0" / "kit_rtl.json").read_text())
    try:
        marker.write_text(json.dumps(dict(do_not_count=True, flag="--trial", findings=[WORD])))
        assert kit(bound, tmp_path / "k1") == 0
        assert json.loads((tmp_path / "k1" / "kit_rtl.json").read_text())["do_not_count"]["findings"] == [WORD]
        marker.write_text("broken")
        assert kit(bound, tmp_path / "k2") == 0
        assert json.loads((tmp_path / "k2" / "kit_rtl.json").read_text())["do_not_count"]["do_not_count"] is True
    finally:
        marker.unlink()


def _phys(monkeypatch, tmp_path, meta):
    kit_dir = tmp_path / "kit_TA"
    (tmp_path / "ta.sv").write_text("module ta; endmodule\n")
    fl = tmp_path / "kit_rtl.f"
    fl.write_text(str(tmp_path / "ta.sv") + "\n")
    (tmp_path / "kit_rtl.json").write_text(json.dumps(meta))

    class P:
        types = {"TA": {"module": "ta"}}
        parts = {"a0": {"type": "TA"}}
    monkeypatch.setattr(S, "validate", lambda r: [])
    monkeypatch.setattr(S, "Plan", lambda r, p=None: type("PL", (), {"types": P.types, "raw": r, "die": {}, "parts": P.parts})())
    monkeypatch.setattr(gen_phys, "_bound_kit_plan", lambda *a, **k: (P, {}))
    monkeypatch.setattr(gen_phys, "write_type_kit", lambda *a, **k: str(kit_dir))
    for name in ("kit_bump_ports", "kit_rtl_defines", "kit_spare_out_bits", "kit_dead_inputs", "kit_rtl_land_slots", "install_bound_native_reset"):
        monkeypatch.setattr(gen_phys, name, lambda *a, **k: None)
    import bound_reset_contract as BRC
    import count_strap_evidence
    monkeypatch.setattr(count_strap_evidence, "write_for_kit", lambda *a, **k: None)
    monkeypatch.setattr(BRC, "kit", lambda *a, **k: None)
    try:
        gen_phys.write_phys(dict(partition_types={"TA": {}}, partitions=[], ports=[], die={}), tmp_path / "o", types=["TA"],
                            kit_rtl={"TA": str(fl)}, trial=True, master_slice=None)
    except Exception as e:  # noqa: BLE001 - what follows the kit loop is out of scope; the loop itself must have run
        assert "plan invalid" not in str(e), e
    assert (kit_dir / "kit_rtl_paths.json").is_file(), "the kit loop did not run"
    return kit_dir / S.PLAN_ERRORS_MARKER


def test_write_phys_marks_the_kit_of_a_trial_bind(monkeypatch, tmp_path):
    m = _phys(monkeypatch, tmp_path, dict(do_not_count=dict(flag="--trial", findings=[WORD])))
    assert m.is_file() and WORD in m.read_text()
    assert WORD in (m.parent / "DO_NOT_COUNT").read_text()                       # the name the hub's counter copy reads


def test_write_phys_leaves_a_clean_kit_unmarked(monkeypatch, tmp_path):
    m = _phys(monkeypatch, tmp_path, dict())
    assert not m.exists() and not (m.parent / "DO_NOT_COUNT").exists()


@pytest.mark.parametrize("marked", [True, False])
@pytest.mark.parametrize("profile", ["minimal", "stage1"])
def test_signoff_and_export_of_a_generated_kit(monkeypatch, tmp_path, marked, profile):
    """the kit the generator just marked: sign-off never says SIGNED, and neither its own spool nor the export takes the record, although the
    report lies OUTSIDE the kit; the same record from a clean kit is spooled (control)"""
    import auto_export as A
    import signoff as SO
    kit = _phys(monkeypatch, tmp_path, dict(do_not_count=dict(flag="--trial", findings=[WORD])) if marked else dict()).parent
    rec = {"corners": {}, "inputs": {"kit": str(kit)}}
    SO.evaluate(rec)
    assert ("plan_errors" in rec["checks"]) is marked
    if marked:
        assert rec["checks"]["plan_errors"]["verdict"] == "FAIL" and rec["verdict"] == "NOT SIGNED"
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "sp"))
    so = tmp_path / "elsewhere" / "so" / "signoff.json"
    so.parent.mkdir(parents=True)
    # a record that claims to pass: the marker alone must hold it back
    good = dict(name="x", generated="2026-12-25T10:00:00+00:00", host=None, inputs=dict(odb=None, kit=str(kit)),
                checks=dict(setup_tt=dict(wns_ps=-1.0), hold_ff=dict(wns_ps=0.0)))
    good.update(dict(profile="minimal", verdict="SIGNED") if profile == "minimal" else dict(profile=SO.STAGE1_PROFILE, tier="ROUTED", verdict="ROUTED"))
    so.write_text(json.dumps(good))
    assert (SO.auto_export_enqueue(so, good) is None) is marked
    assert bool(A.plan_errors_defect(str(so))) is marked and bool(A.marker_defect(str(so), lift=[], rec=good)) is marked
    if marked:
        assert A.enqueue(str(so), die="s81") is None
        assert WORD in (so.parent / "DO_NOT_COUNT").read_text()


def test_a_lone_do_not_count_in_a_kit_is_not_carried(tmp_path):
    """only DO_NOT_COUNT_PLAN_ERRORS marks a kit for carry_do_not_count(); a DO_NOT_COUNT alone keeps its old meaning"""
    import signoff as SO
    kit, rep = tmp_path / "kit", tmp_path / "rep"
    kit.mkdir()
    rep.mkdir()
    (kit / "DO_NOT_COUNT").write_text("private canary\n")
    rec = dict(inputs=dict(kit=str(kit)))
    assert SO.carry_do_not_count(rep, rec) is False and list(rep.iterdir()) == []
    (kit / S.PLAN_ERRORS_MARKER).write_text("x\n")
    assert SO.carry_do_not_count(rep, rec) is True and len(list(rep.iterdir())) == 2
