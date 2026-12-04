"""The same-pin witness needs the signed core ODB.  A descriptive db string once made it skip silently (hd_host_e, 362 markers)."""
import argparse
import json
import re
from pathlib import Path

import core_gds_pack as P
import merged_gds_drc as M

HERE = Path(__file__).resolve().parent


def _core(tmp_path, meta):
    g = tmp_path / "m.gds"
    g.write_bytes(b"x")
    Path(str(g) + ".json").write_text(json.dumps(meta))
    return [("ot_core", str(g))]


def test_every_committed_core_view_names_its_odb_by_digest():
    for p in sorted((HERE / "lef_overrides").glob("*.gds.json")):
        r = json.loads(p.read_text())
        assert str(r.get("db", "")).endswith(".odb"), p.name
        assert re.fullmatch("[0-9a-f]{64}", r.get("db_sha256", "")), p.name


def test_odb_found_by_digest_in_pack(tmp_path, monkeypatch):
    src = tmp_path / "core.odb"
    src.write_bytes(b"odb bytes")
    pack = tmp_path / "pack"
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(pack))
    monkeypatch.delenv("OT_MDRC_CORE_ODB_MAP", raising=False)
    dst, sha = P.file_odb(pack, "ot_core", str(src))
    assert M.core_odbs(_core(tmp_path, dict(db="signed core, see sha", db_sha256=sha))) == {"ot_core": str(dst)}
    assert M.core_odbs(_core(tmp_path, dict(db=str(src), db_sha256="0" * 64))) == {}


def _witness(tmp_path, monkeypatch, meta, marker):
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(tmp_path / "pack"))
    monkeypatch.delenv("OT_MDRC_CORE_ODB_MAP", raising=False)
    monkeypatch.delenv("OT_MDRC_NET_WITNESS", raising=False)
    out = tmp_path / "out"
    out.mkdir()
    (out / "new_markers.jsonl").write_text(json.dumps(marker, separators=(",", ":")) + "\n")
    M._net_witness(argparse.Namespace(), out, _core(tmp_path, meta))
    return out / "net_witness_error.json"


def test_short_without_core_odb_is_an_error(tmp_path, monkeypatch):
    err = _witness(tmp_path, monkeypatch, dict(db="signed core 6_final.odb sha256 63bb"), dict(category="SHORT.M5", zone="HARDCORE", master="ot_core"))
    assert "no core ODB for ot_core" in json.loads(err.read_text())["error"]


def test_no_short_needs_no_odb(tmp_path, monkeypatch):
    assert not _witness(tmp_path, monkeypatch, dict(db="text"), dict(category="M5.S.5", zone="HARDCORE", master="ot_core")).exists()
