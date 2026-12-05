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


def _kit(tmp_path, monkeypatch, pack=True):
    src = tmp_path / "src"
    src.mkdir()
    lef, gds, _ = CV.synth(src)
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    out = kit / "macros" / "syn_core.lef"
    packd = tmp_path / "pack"
    packd.mkdir()
    a = CV._ns(base_lef=str(lef), gds=str(gds), layer=["M4=40", "M5=50"], window=["8,0,12,20"], out=str(out),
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


def test_marked_corridor_requires_gate_and_binds_merged_inputs(tmp_path, monkeypatch):
    kit, lef, pack = _kit(tmp_path, monkeypatch)
    monkeypatch.undo()
    gds = next(pack.glob("*.gds"))
    receipt = gds.with_suffix(".gds.json")
    meta = json.loads(receipt.read_text())
    sha = M.sha256_file(gds)
    assert M.corridor_stream(lef) == sha
    assert M.needs_gate(lef)
    v = dict(core_sha256={"syn_core": sha}, core_db_sha256={"syn_core": meta["db_sha256"]},
             corridor_lef_sha256={"syn_core": M.sha256_file(lef)}, allow_empty="ot_rom_x")
    assert M.corridor_binding(v, [lef])
    assert M.corridor_sources_match([lef], [("syn_core", gds)], v)
    for change in (dict(core_sha256={}), dict(corridor_lef_sha256={}), dict(allow_empty=".*"),
                   dict(allow_empty="ot_rom_x|ot_sram_x"), dict(empty_allowed=["ot_sram_x"])):
        assert not M.corridor_binding(dict(v, **change), [lef])
    for key in ("empty_cells", "db_sha256", "gds_sha256", "master"):
        receipt.write_text(json.dumps({k: value for k, value in meta.items() if k != key}))
        assert not M.corridor_sources_match([lef], [("syn_core", gds)], v)
    receipt.write_text(json.dumps(dict(meta, db_sha256="1" * 64)))
    assert not M.corridor_sources_match([lef], [("syn_core", gds)], v)
    lef.write_text(lef.read_text() + "\n")
    assert not M.corridor_binding(v, [lef])


def test_first_published_views_bind_by_pack_and_sidecar(tmp_path, monkeypatch):
    kit, lef, pack = _kit(tmp_path, monkeypatch)
    lines = lef.read_text().splitlines(keepends=True)
    assert lines[0].startswith("# OT_MACRO_CORRIDOR")
    lef.write_text("".join(lines[1:]))
    sha = M.sha256_file(lef)
    old = next(pack.glob("*.gds"))
    meta = json.loads(old.with_suffix(".gds.json").read_text())
    meta["view_lef_sha256"] = meta["corridor"]["lef_sha256"] = sha
    gds = pack / f"syn_core__{sha[:12]}.gds"
    gds.hardlink_to(old)
    gds.with_suffix(".gds.json").write_text(json.dumps(meta))
    assert M.corridor_inputs([lef]) == {"syn_core": sha}
    assert M.corridor_stream(lef) == meta["gds_sha256"]
    proof = dict(meta["corridor"], gds_sha256=meta["gds_sha256"])
    lef.with_suffix(".corridor.json").write_text(json.dumps(proof))
    assert M.corridor_stream(lef) == meta["gds_sha256"]
    lef.write_text(lef.read_text() + "\n")
    with pytest.raises(ValueError, match="invalid corridor receipt"):
        M.corridor_stream(lef)
