#!/usr/bin/env python3
"""Offline byte and wired-count comparison for the S81 RR H1 legacy archive.

From the historical lanes directory, extract the three sidecars into HISTORY
using git archive 6e384d53fae0a08b29c65037fb89df99e4cc4898 SHORT-SCAN.tsv
RECORD-DB.tsv SIGNED-VERIFIED.tsv. Run with Python 3 and zstd on PATH:

  python3 -I rrh1_archive_proof.py HISTORY rr.zst 6_final.odb REPLAY

REPLAY contains tracked.json and the released official/out re-sign bundle.
The historical SHORT-SCAN source names a DEF scan. The wired column came
later from a pin-aware sweep with no individual raw report digest here.
Report the agreement only. No planner input, sweep verdict or count authority.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

UNIT = "dsdv_eng_rr_h1"
STORED = "fb5089a9f3700b0241e1ebf1ca2281bbcd476f62b38ff55832cb5c1275c2a584"
RAW = "016f78086baf43f40bfa035d957479d3796e2de480c71ca0630914223b49bd83"
OLD = "38141e01462b83993f8ab09c15dbe8a05e0382ae391b3dbcee681357c2a055fc"
NEW = "4e40d6cbaee336d0a92eb2a2bfceaf0621791b97671a7440b52f97cb4407b56d"
HISTORY = {
    "RECORD-DB.tsv": "0020191835fd25289049bc60590625f60d620e34094e4886bc6e7506e3820d76",
    "SIGNED-VERIFIED.tsv": "67b0c075f732a2379bf7351d64e7aae2cf038c4d1786990581e8b6c1d0fde00c",
    "SHORT-SCAN.tsv": "6f4255efc8626f86c73038e4ebf20dc86ff305d037d65e348f9bb60bee12f849",
}
PROVENANCE = "d230087bd1c8c717754ab849b0d06640a396440fc352eeb602500b3536493618"
REPORT = "2a83839d3f01707b7edb62b286c6e6d68efe84ee662ba6417c3b1eef6c9aa053"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checked(path, digest, limit=8 << 20):
    require(path.is_file() and not path.is_symlink(), f"missing or indirect evidence {path}")
    with path.open("rb") as f:
        data = f.read(limit + 1)
    require(len(data) <= limit and hashlib.sha256(data).hexdigest() == digest, f"digest mismatch {path}")
    return data


def compare_bytes(archive, odb):
    # Decode the very bytes hashed, with bounded memory even for the full ODB.
    import tempfile
    require(odb.is_file() and not odb.is_symlink(), "missing or indirect raw ODB")
    with tempfile.TemporaryFile() as compressed, odb.open("rb") as raw:
        compressed.write(checked(archive, STORED, 48 << 20))
        compressed.seek(0)
        digest = hashlib.sha256()
        with subprocess.Popen(["zstd", "-qdc"], stdin=compressed, stdout=subprocess.PIPE) as proc:
            try:
                for block in iter(lambda: proc.stdout.read(1 << 20), b""):
                    require(raw.read(len(block)) == block, "decoded bytes differ from raw ODB")
                    digest.update(block)
                require(not raw.read(1), "trailing raw ODB bytes")
                require(proc.wait() == 0, "zstd decode failed")
            finally:
                if proc.poll() is None:
                    proc.kill()
        require(digest.hexdigest() == RAW, "wrong raw ODB digest")


def historical(history):
    rows = {}
    for name, digest in HISTORY.items():
        lines = checked(history / name, digest).decode().splitlines()
        matches = [line.split("\t") for line in lines if STORED in line]
        require(len(matches) == 1, f"missing or ambiguous binding in {name}")
        rows[name] = matches[0]
    require(rows["RECORD-DB.tsv"][:2] == [OLD[:12], STORED], "legacy record mismatch")
    require(rows["SIGNED-VERIFIED.tsv"][:7] == ["S81", UNIT, STORED, "yes", "0", "PASS", UNIT]
            and rows["SIGNED-VERIFIED.tsv"][7].endswith("odb " + RAW[:12]), "archive binding mismatch")
    db, shorts, source, counts = rows["SHORT-SCAN.tsv"]
    require(db == STORED and shorts == "0" and source ==
            f"def-scan:ECO-SHORT 12-05 (harvest COUNT-EXPORT 12-06) unit s81/{UNIT} shapes 5147701",
            "historical scan source mismatch")
    wired, total = map(int, counts.split("/"))
    require(0 < wired <= total, "vacuous historical scan")
    return wired, total


def compare(history, archive, odb, replay):
    wired, total = historical(history)
    old = json.loads(checked(replay / "tracked.json", OLD))
    out = replay / "official/out"
    prov = json.loads(checked(out / "PROVENANCE.json", PROVENANCE))
    new = json.loads(checked(out / "signoff/signoff.json", NEW))
    report = json.loads(checked(out / "signoff/short_scan/short_scan.json", REPORT))
    scan, gate = new["short_scan"], new["checks"]["short_scan"]
    require(old["name"] == UNIT + "_c" and prov["name"] == new["name"] == "kr_" + old["name"]
            and OLD in prov["as_run_note"] and prov["flow_tag"] == new["flow_tag"]
            and old["verdict"] == new["verdict"] == prov["verdict"] == "SIGNED", "record mismatch")
    require(RAW == prov["routed_db_sha256"] == new["inputs"]["odb_sha256"] ==
            new["route"]["binding"]["odb_sha256"] == scan["odb_sha256"] == gate["odb_sha256"]
            and prov["routed_db"] == new["inputs"]["odb"] == scan["odb"], "raw binding mismatch")
    require(report["block"] == UNIT and report["source"] == "odb"
            and scan["verdict"] == gate["verdict"] == "PASS"
            and report["shorts"] == scan["shorts"] == gate["shorts"] == 0
            and report["shapes"] == scan["shapes"] > 0, "fresh scan mismatch")
    stats = report["stats"]
    require(stats["wired"] == scan["nets_wired"] == wired and stats["nets"] - stats["special"] == total,
            "wired or non-special net count mismatch")
    compare_bytes(archive, odb)
    return dict(unit=UNIT, archive_sha256=STORED, raw_sha256=RAW, legacy_record=OLD, fresh_record=NEW,
                report_sha256=REPORT, historical_wired=wired, fresh_wired=stats["wired"],
                historical_total=total, fresh_total=stats["nets"], fresh_special=stats["special"],
                result="OFFLINE_MATCH_ONLY", credit=False, swap_authorized=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for arg in ("history", "archive", "odb", "replay"):
        parser.add_argument(arg, type=Path)
    try:
        print(json.dumps(compare(**vars(parser.parse_args())), sort_keys=True))
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        parser.error(str(exc))
