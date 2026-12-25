"""EXPORT-GATE 12-12 (COORD): the signoff.py hook that spools every SIGNED record refuses a record held by lanes/EXPORT-HOLD.tsv (record prefix or signed-db entry)."""
import hashlib, json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff as S


def mk(tmp, db="d" * 64, verdict="SIGNED"):
    rec = dict(profile="minimal", verdict=verdict, name="u", inputs=dict(odb_sha256=db), checks={}, reasons=[])
    d = tmp / "so"
    d.mkdir(exist_ok=True)
    p = d / "signoff.json"
    p.write_text(json.dumps(rec))
    return p, rec, hashlib.sha256(p.read_bytes()).hexdigest()


def run(tmp, monkeypatch, hold_text, **kw):
    hold = tmp / "H.tsv"
    hold.write_text(hold_text)
    monkeypatch.setenv("OT_EXPORT_HOLD", str(hold))
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp / "spool"))
    monkeypatch.setattr(S, "stage2_kit_capsule", lambda *a, **k: None)
    p, rec, sha = mk(tmp, **kw)
    return S.auto_export_enqueue(p, rec), sha


def test_held_record_prefix_is_refused(tmp_path, monkeypatch):
    p, rec, sha = mk(tmp_path)
    got, _ = run(tmp_path, monkeypatch, sha[:16] + "\tCOORD\n")
    assert got is None and not (tmp_path / "spool").exists()


def test_non_held_record_is_spooled(tmp_path, monkeypatch):
    got, sha = run(tmp_path, monkeypatch, "0" * 16 + "\tother\n")
    assert got and got.endswith(sha[:16] + ".json")


def test_signed_db_entry_refuses_a_rerun_of_that_database_but_not_a_not_signed_record(tmp_path, monkeypatch):
    got, _ = run(tmp_path, monkeypatch, "signed-db:dddddddddddd\twhy\n")
    assert got is None
    t2 = tmp_path / "b"
    t2.mkdir()
    rec = dict(profile="minimal", verdict="NOT SIGNED", name="u", inputs=dict(odb_sha256="d" * 64), checks={}, reasons=["merged_gds_drc: NOT RUN"])
    p = t2 / "signoff.json"
    p.write_text(json.dumps(rec))
    monkeypatch.setenv("OT_EXPORT_HOLD", str(tmp_path / "H.tsv"))
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(t2 / "spool"))
    monkeypatch.setattr(S, "stage2_kit_capsule", lambda *a, **k: None)
    assert S.auto_export_enqueue(p, rec)                                           # not SIGNED: the routed-tier path stays open
