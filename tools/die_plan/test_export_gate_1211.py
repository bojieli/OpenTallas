"""EXPORT-GATE 12-11: export_gate rule (drc + netlist) and the signoff.py exit code."""
import json, os, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import export_gate as EG  # noqa: E402
import signoff as SO  # noqa: E402

A, B = "a" * 64, "b" * 64


def t(sha=A, real=0):
    return dict(odb_sha256=sha, real_candidates=real)


def test_netlist_lec_sha_of_another_netlist_is_a_mismatch():
    assert EG.netlist_mark(dict(lec_shas=[B]), A).startswith("NETLIST-MISMATCH")
    assert EG.netlist_mark(dict(lec_shas=[B, A]), A) is None        # one recorded proof matches
    assert EG.netlist_mark(dict(lec_shas=[B]), None) is None        # nothing to compare


def test_netlist_instance_count_difference_is_a_mismatch():
    assert "100 instances" in EG.netlist_mark(dict(counts=[dict(instances_in_odb=100, recorded_cells=99)]), A)
    assert EG.netlist_mark(dict(counts=[dict(instances_in_odb=99, recorded_cells=99)]), A) is None
    assert EG.netlist_mark(dict(counts=[dict(instances_in_odb=None, recorded_cells=99)]), A) is None


def test_no_recorded_netlist_identity_is_not_a_mismatch_equivalence_pending():
    assert EG.gate(dict(drc_truth=[t()]), A, "s81_head", A) is None
    assert EG.gate(dict(drc_truth=[t()], netlist={}), A, "qwen_compute", A) is None


def test_gate_combines_drc_and_netlist_marks_and_ignores_other_dies():
    m = EG.gate(dict(drc_truth=[t(real=3)], netlist=dict(lec_shas=[B])), A, "s81_head", A)
    assert m.startswith("DRC-FAIL real 3, NETLIST-MISMATCH")
    assert EG.gate(dict(drc_truth=[], netlist=dict(lec_shas=[B])), A, "qwen_kvsys", A) is None
    assert EG.gate(dict(drc_truth=[t(real=3)], counted=True), A, "s81_head", A) is None


def _rec(tmp, truth=None, real=0):
    r = dict(profile="minimal", verdict="SIGNED", inputs=dict(odb_sha256=A), checks={})
    if truth:
        r["checks"]["drc_truth"] = truth
    p = Path(tmp) / "signoff.json"
    p.write_text(json.dumps(r))
    return r, p


def test_signoff_exit_code_is_not_success_when_the_gate_fails(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_EXPORT_DIE", "s81_head")
    r, p = _rec(tmp_path)                                            # no drc_truth
    assert SO.export_gate_rc(r, p, 0) == SO.EXPORT_GATE_RC
    assert "EXPORT-GATE DRC-NOT-RUN" in capsys.readouterr().out
    r, p = _rec(tmp_path, truth=t(real=4))
    assert SO.export_gate_rc(r, p, 0) == SO.EXPORT_GATE_RC
    r, p = _rec(tmp_path, truth=t(sha=B))                            # stale sha
    assert SO.export_gate_rc(r, p, 0) == SO.EXPORT_GATE_RC


def test_signoff_exit_code_stays_zero_with_fresh_zero_other_dies_and_unknown_die(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_EXPORT_DIE", "qwen_compute")
    r, p = _rec(tmp_path, truth=t())
    assert SO.export_gate_rc(r, p, 0) == 0
    r, p = _rec(tmp_path)
    monkeypatch.setenv("OT_EXPORT_DIE", "s81")
    assert SO.export_gate_rc(r, p, 0) == 0
    monkeypatch.delenv("OT_EXPORT_DIE")
    assert SO.export_gate_rc(r, p, 0) == 0
    monkeypatch.setenv("OT_EXPORT_DIE", "s81_head")
    assert SO.export_gate_rc(r, p, 1) == 1                           # NOT SIGNED exit kept


def test_a_record_made_with_the_load_box_rule_is_not_a_measured_record():
    # LOAD-BOX 12-22 (PR #680 review C5): until the owner has ruled, real 0 after dismissals must not sign a unit
    lb = dict(t(), class_l=2, load_box=dict(dismissed=2))
    assert EG.drc_mark([lb], A).startswith("DRC-NOT-RUN (record made with the load-box rule")
    assert EG.drc_mark([dict(t(), load_box=True)], A).startswith("DRC-NOT-RUN (record made")       # the slim form of the host probe
    assert EG.drc_mark([dict(t(), class_l=0)], A).startswith("DRC-NOT-RUN (record made")           # switch on, nothing dismissed: still not ruled
    assert EG.gate(dict(drc_truth=[lb]), A, "qwen_compute", A).startswith("DRC-NOT-RUN")
    assert EG.drc_mark([lb, t()], A) is None                                                        # an ordinary record of the same database decides
    assert EG.drc_mark([lb, t(real=3)], A) == "DRC-FAIL real 3"
    assert EG.drc_mark([dict(t(real=0), load_box=True), t(real=0)], A) is None


def test_the_host_probe_passes_the_load_box_flag_on():
    import re
    src = (Path(__file__).resolve().parents[1] / "autopilot" / "auto_export.py").read_text()
    line = src[src.index('o["drc_truth"] = [dict('):].split("for t in cands")[0]
    make = eval("lambda t: " + re.sub(r"\s+", " ", line.split("= [", 1)[1]))
    assert make(dict(odb_sha256=A, real_candidates=0, load_box={}))["load_box"] is True
    assert make(dict(odb_sha256=A, real_candidates=0, class_l=0))["load_box"] is True
    assert make(dict(odb_sha256=A, real_candidates=0)) == dict(odb_sha256=A, real_candidates=0, error=None)
