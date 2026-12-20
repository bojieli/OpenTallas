"""Synthetic archive fixtures replace pinned hashes only inside the test process."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rrh1_archive_proof as proof  # noqa: E402


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.fixture
def evidence(tmp_path, monkeypatch):
    def save(key, relative, obj):
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(obj))
        monkeypatch.setattr(proof, key, sha(path))

    db = tmp_path / "raw"
    db.write_bytes(b"synthetic ODB")
    archive = tmp_path / "db.zst"
    archive.write_bytes(subprocess.check_output(["zstd", "-qc", str(db)]))
    monkeypatch.setattr(proof, "STORED", sha(archive))
    monkeypatch.setattr(proof, "RAW", sha(db))
    stored, raw, unit = proof.STORED, proof.RAW, proof.UNIT
    old = {"verdict": "SIGNED", "name": unit + "_c"}
    save("OLD", "tracked.json", old)
    rows = {
        "RECORD-DB.tsv": f"{proof.OLD[:12]}\t{stored}\tsource",
        "SIGNED-VERIFIED.tsv": f"S81\t{unit}\t{stored}\tyes\t0\tPASS\t{unit}\todb {raw[:12]}",
        "SHORT-SCAN.tsv": f"{stored}\t0\tdef-scan:ECO-SHORT 12-05 (harvest COUNT-EXPORT 12-06) unit s81/{unit} shapes 5147701\t4/7",
    }
    for name, line in rows.items():
        path = tmp_path / name
        path.write_text(line + "\n")
        monkeypatch.setitem(proof.HISTORY, name, sha(path))
    new = dict(old, name="kr_" + old["name"], flow_tag="tag")
    save("PROVENANCE", "official/out/PROVENANCE.json",
         dict(new, as_run_note=proof.OLD, routed_db="raw", routed_db_sha256=raw))
    scan = dict(verdict="PASS", shorts=0, odb_sha256=raw)
    save("NEW", "official/out/signoff/signoff.json",
         dict(new, short_scan=dict(scan, odb="raw", shapes=8, nets_wired=4),
              checks={"short_scan": scan}, inputs={"odb": "raw", "odb_sha256": raw},
              route={"binding": {"odb_sha256": raw}}))
    save("REPORT", "official/out/signoff/short_scan/short_scan.json",
         dict(block=unit, source="odb", shorts=0, shapes=8, stats=dict(wired=4, nets=9, special=2)))
    return tmp_path, archive, db, tmp_path


def test_match_grants_nothing(evidence):
    result = proof.compare(*evidence)
    assert result["result"] == "OFFLINE_MATCH_ONLY"
    assert result["credit"] is result["swap_authorized"] is False
    assert result["historical_wired"] == result["fresh_wired"] == 4


@pytest.mark.parametrize("name", ["db.zst", "raw", "tracked.json", *proof.HISTORY, "official/out/PROVENANCE.json",
                                  "official/out/signoff/signoff.json", "official/out/signoff/short_scan/short_scan.json"])
@pytest.mark.parametrize("action", ["missing", "changed", "symlink"])
def test_reject_evidence(evidence, name, action):
    path = evidence[0] / name
    if action == "missing":
        path.unlink()
    elif action == "changed":
        path.write_bytes(path.read_bytes() + b" ")
    else:
        path.symlink_to(path.rename(path.with_suffix(".copy")))
    with pytest.raises(ValueError):
        proof.compare(*evidence)


@pytest.mark.parametrize("field,value", [("wired", 3), ("nets", 8), ("special", 1)])
def test_wrong_counts_even_with_matching_digest(evidence, monkeypatch, field, value):
    path = evidence[0] / "official/out/signoff/short_scan/short_scan.json"
    report = json.loads(path.read_text())
    report["stats"][field] = value
    path.write_text(json.dumps(report))
    monkeypatch.setattr(proof, "REPORT", sha(path))
    with pytest.raises(ValueError, match="count mismatch"):
        proof.compare(*evidence)


def test_wrong_historical_source(evidence, monkeypatch):
    path = evidence[0] / "SHORT-SCAN.tsv"
    path.write_text(path.read_text().replace("def-scan", "substitute"))
    monkeypatch.setitem(proof.HISTORY, path.name, sha(path))
    with pytest.raises(ValueError, match="source mismatch"):
        proof.compare(*evidence)


def test_archive_and_db_independently_checked(evidence, monkeypatch):
    _, archive, raw, _ = evidence
    raw.write_bytes(b"wrong")
    with pytest.raises(ValueError, match="decoded bytes"):
        proof.compare(*evidence)
    monkeypatch.setattr(proof, "RAW", "0" * 64)
    raw.write_bytes(b"synthetic ODB")
    with pytest.raises(ValueError, match="raw ODB digest"):
        proof.compare_bytes(archive, raw)
    archive.write_bytes(archive.read_bytes()[:-1])
    monkeypatch.setattr(proof, "STORED", sha(archive))
    with pytest.raises(ValueError):
        proof.compare_bytes(archive, raw)
