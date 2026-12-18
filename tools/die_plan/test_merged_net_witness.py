"""merged_net_witness: net-qualified SAME-PIN landing for the geometric SHORT check (S81-MDRC 12-01)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pytest
import merged_gds_drc as M
import merged_net_witness as NW


def row(pn=None, cn=None, bind=None, cat="SHORT.M4", box=(0, 0, 4, 4)):
    return dict(category=cat, bbox_dbu=list(box), window=0, master="core", inst="i0", count=1,
                parent_nets={n: ["segment"] for n in (pn or [])}, child_nets={n: ["terminal"] for n in (cn or [])}, pin_binding=bind or {})


GOOD = {"p": {"core_net": "cn", "parent_net": "pn"}}


def test_same_pin_on_both_sides_is_a_landing():
    assert NW.witness(row(["pn"], ["cn"], GOOD)) == "p"


def test_foreign_parent_net_control_gates():
    assert NW.witness(row(["other"], ["cn"], GOOD)) is None


def test_foreign_core_net_control_gates():
    assert NW.witness(row(["pn"], ["other"], GOOD)) is None


def test_mixed_or_unresolved_owner_gates():
    assert NW.witness(row(["pn", "x"], ["cn"], GOOD)) is None
    assert NW.witness(row([], ["cn"], GOOD)) is None
    assert NW.witness(row(["pn"], [], GOOD)) is None


def test_pin_bound_to_other_parent_net_gates():
    bind = {"p": {"core_net": "cn", "parent_net": "elsewhere"}}
    assert NW.witness(row(["pn"], ["cn"], bind)) is None


def _out(tmp_path, rows, parent_sha="A"):
    out = tmp_path / "o"
    out.mkdir()
    marks = [dict(category=r["category"], bbox_dbu=r["bbox_dbu"], window=0, master="core", zone="HARDCORE", count=1) for r in rows]
    (out / "new_markers.jsonl").write_text("\n".join(json.dumps(m) for m in marks) + "\n")
    NW.write_witness(out, rows, parent_sha, {})
    return out


def cmp_for(rows):
    per = {}
    for r in rows:
        per.setdefault(r["category"], {"HARDCORE": 0})["HARDCORE"] += 1
    return dict(mode=M.FLAT_MODE, per_category=per, new_hardcore=len(rows))


def test_witnessed_markers_do_not_gate_foreign_ones_still_do(tmp_path):
    rows = [row(["pn"], ["cn"], GOOD, box=(0, 0, 4, 4)), row(["zz"], ["cn"], GOOD, box=(8, 0, 12, 4))]
    out = _out(tmp_path, rows)
    cmp = M.apply_witness(cmp_for(rows), out, "A")
    v = M.judge(cmp, {})
    assert v["verdict"] == "FAIL" and v["new_hardcore"] == 1 and v["same_pin_landings"] == {"SHORT.M4": 1}


def test_all_witnessed_passes(tmp_path):
    rows = [row(["pn"], ["cn"], GOOD)]
    out = _out(tmp_path, rows)
    v = M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})
    assert v["verdict"] == "PASS" and v["same_pin_landings"] == {"SHORT.M4": 1}


def test_stale_witness_is_ignored(tmp_path):
    rows = [row(["pn"], ["cn"], GOOD)]
    out = _out(tmp_path, rows)
    assert M.judge(M.apply_witness(cmp_for(rows), out, "OTHER-DEF"), {})["verdict"] == "FAIL"
    (out / "new_markers.jsonl").write_text((out / "new_markers.jsonl").read_text() + "\n")
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "FAIL"


def test_no_witness_file_is_unchanged(tmp_path):
    out = tmp_path / "o"
    out.mkdir()
    (out / "new_markers.jsonl").write_text("")
    rows = [row(["pn"], ["cn"], GOOD)]
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "FAIL"


def test_default_is_on_and_off_switch_restores_old_judge(tmp_path, monkeypatch):
    rows = [row(["pn"], ["cn"], GOOD)]
    out = _out(tmp_path, rows)
    monkeypatch.delenv("OT_MDRC_NET_WITNESS", raising=False)
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "PASS"
    monkeypatch.setenv("OT_MDRC_NET_WITNESS", "0")
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "FAIL"


def test_negative_control_real_short_between_different_nets_gates(tmp_path):
    """parent net `pn` lands on core metal owned by net `foreign` that no instance pin binds to pn: a real short, must gate; a second marker of the same pin still waives"""
    short = row(["pn"], ["foreign"], {"p": {"core_net": "cn", "parent_net": "pn"}}, box=(0, 0, 4, 4))
    ok = row(["pn"], ["cn"], GOOD, box=(8, 0, 12, 4))
    rows = [short, ok]
    out = _out(tmp_path, rows)
    v = M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})
    assert v["verdict"] == "FAIL" and v["gating_categories"] == {"SHORT.M4": 1} and v["same_pin_landings"] == {"SHORT.M4": 1}


@pytest.mark.parametrize("local", [False, True])
@pytest.mark.parametrize("staged", [False, True])
def test_parent_witness_uses_stream_tech(tmp_path, monkeypatch, local, staged):
    """Stack13 parent DEFs reference OT_PG_V4_M5_120, absent from the stock ASAP7 tech."""
    from types import SimpleNamespace

    if staged:
        (tmp_path / "stack.lef").write_text("VIA OT_PG_V4_M5_120\n")
    macro = tmp_path / "macro.lef"
    macro.touch()
    args = SimpleNamespace(out=str(tmp_path), parent_def=str(tmp_path / "parent.def"), core=[],
                           lef=[str(macro)], local=local, image="test", mem_gb=1)
    monkeypatch.setattr(NW.subprocess, "call", lambda *args, **kw: 1)
    assert NW.run(args) == 2  # Inspect the Tcl without launching OpenROAD.
    out = str(tmp_path) if local else "/out"
    lefdir = str(tmp_path / "witness_lefs") if local else "/lefs"
    lines = (tmp_path / "witness_parent.tcl").read_text().splitlines()
    assert lines[:-2] == ["read_lef " + path for path in M.stream_lefs(tmp_path, out) + [lefdir + "/macro.lef"]]
    assert lines[-2].startswith("read_def ")
