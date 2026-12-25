"""merged_gds_drc gate and corridor views (CORRIDOR-GATE 12-05): a gated view with no core GDS is never judged as an empty cell,
and a corridor_view.py pack entry puts the corridor LEF sha and receipt into the gate result (hence the sign-off record)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corridor_view as CV  # noqa: E402
import merged_gds_drc as M  # noqa: E402

pytestmark = pytest.mark.skipif(CV.pya is None, reason="klayout Python module not installed")


def _kit(tmp_path, monkeypatch, pack=True, cuts=("V4=45", "V5=55")):
    src = tmp_path / "src"
    src.mkdir()
    lef, gds, _ = CV.synth(src)
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    out = kit / "macros" / "syn_core.lef"
    packd = tmp_path / "pack"
    packd.mkdir()
    a = CV._ns(base_lef=str(lef), gds=str(gds), layer=["M4=40", "M5=50"], cut_layer=list(cuts) or None, window=["8,0,12,20"], out=str(out),
               receipt=str(tmp_path / "r.json"), pack=str(packd) if pack else None)
    assert CV.make(a) == 0
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(packd))
    monkeypatch.setattr(M, "needs_gate", lambda l: True)
    return kit, out, packd


def test_gated_view_without_core_gds_is_not_run(tmp_path, monkeypatch):
    kit, out, _ = _kit(tmp_path, monkeypatch, pack=False)
    kp = M.kit_plan(kit)
    assert kp["no_core_gds"] == ["syn_core.lef"] and "syn_core" in kp["allow_empty"]     # what _selection alone would do
    g = M.gate_check(kit)
    assert g["verdict"] == "NOT RUN" and "EMPTY" in g["reason"] and g["no_core_gds"] == ["syn_core.lef"]


def test_corridor_pack_entry_fills_the_core_and_reports_the_receipt(tmp_path, monkeypatch):
    kit, out, packd = _kit(tmp_path, monkeypatch)
    kp = M.kit_plan(kit)
    assert kp["no_core_gds"] == [] and kp["allow_empty"] == "" and [m for m, _ in kp["cores"]] == ["syn_core"]
    cv = kp["corridor_views"]["syn_core"]
    assert cv["verdict"] == "PASS" and cv["lef_sha256"] == M.sha256_file(out) and cv["guard_nm"] == 48 and cv["odb_sha256"] == "ab" * 32
    g = M.gate_check(kit)                      # no merged verdict yet: NOT RUN, with the corridor receipt in the record fields
    assert g["verdict"] == "NOT RUN" and g["corridor_views"]["syn_core"]["lef_sha256"] == M.sha256_file(out)


def test_corridor_receipt_for_other_bytes_blocks(tmp_path, monkeypatch):
    kit, out, packd = _kit(tmp_path, monkeypatch)
    meta = next(packd.glob("*.gds.json"))
    j = json.loads(meta.read_text())
    j["corridor"]["verdict"] = "FAIL"
    meta.write_text(json.dumps(j))
    g = M.gate_check(kit)
    assert g["verdict"] == "NOT RUN" and "corridor receipt" in g["reason"]


def test_metal_only_corridor_view_is_not_run(tmp_path, monkeypatch):
    """the V5.S.1-2-3 hole (CORRIDOR2 12-05): a view that guards M4/M5 metal only has no cut keep-out, so the gate refuses it"""
    kit, out, packd = _kit(tmp_path, monkeypatch, cuts=())
    cv = M.kit_plan(kit)["corridor_views"]["syn_core"]
    assert cv["verdict"] == "FAIL" and cv["cut_layers_missing"] == ["V4", "V5"]
    g = M.gate_check(kit)
    assert g["verdict"] == "NOT RUN" and "grow-before-clip-v2" in g["reason"]


def test_cut_keepout_corridor_view_passes_the_cut_rule(tmp_path, monkeypatch):
    kit, out, packd = _kit(tmp_path, monkeypatch)
    cv = M.kit_plan(kit)["corridor_views"]["syn_core"]
    assert cv["verdict"] == "PASS" and cv["cut_layers_missing"] == [] and cv["cut_layers"] == {"V4": 45, "V5": 55}
