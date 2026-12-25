"""SDC-PROVENANCE-WAIVER (COORD 12-12, OWNER 12-12 03:45 UTC '3. yes'): signoff.postroute_sdc_guard accepts the post-route SDC of ONE unit only
for a waiver row whose unit, database sha256 and kit SDC sha256 all match; every other unit stays blocked."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff as SO  # noqa: E402

DB = "d" * 64
COLS = "unit\todb_sha256\tsdc_path\tsdc_sha256\toverlay_in_min_ps\toverlay_out_min_ps\tcontrol_delta_ps\tdrc_truth_sha256\towner_quote\tdate"


def kit(tmp_path, unit="sle_cland_w457_e_s9", sdc="create_clock x\n", marker=True):
    k = tmp_path / ("kit_" + unit)
    k.mkdir()
    (k / "KITLESS.json").write_text(json.dumps({"unit": unit}))
    (k / "constraint.sdc").write_text(sdc)
    if marker:
        (k / "POSTROUTE_SDC.json").write_text("{}")
    return k


def rec(k, db=DB):
    return {"verdict": "SIGNED", "reasons": [], "local_verdict": "SIGNED", "release_qualified": True, "inputs": {"kit": str(k), "odb_sha256": db}}


def waiver(tmp_path, monkeypatch, rows):
    f = tmp_path / "SDC-PROVENANCE-WAIVER.tsv"
    f.write_text("# rows by COORD only\n" + COLS + "\n" + "".join("\t".join(r) + "\n" for r in rows))
    monkeypatch.setenv("OT_SDC_PROVENANCE_WAIVER", str(f))
    monkeypatch.delenv("OT_POSTROUTE_SDC_SIGNS", raising=False)
    return f


def row(unit="sle_cland_w457_e_s9", db=DB, sdc="create_clock x\n", quote="3. yes", date="2026-12-12"):
    return [unit, db, "/x/6_final.sdc", hashlib.sha256(sdc.encode()).hexdigest(), "0", "-25", "1.2", "e" * 64, quote, date]


def test_row_present_and_sha_match_is_accepted(tmp_path, monkeypatch):
    k = kit(tmp_path)
    waiver(tmp_path, monkeypatch, [row()])
    r = SO.postroute_sdc_guard(rec(k))
    assert r["verdict"] == "SIGNED" and r["release_qualified"] is True and not r["reasons"]
    w = r["sdc_provenance_waiver"]
    assert w["label"] == "RE-MEASURED" and w["odb_sha256"] == DB and w["unit"] == "sle_cland_w457_e_s9"
    assert "SDC provenance: post-route SDC accepted by owner 12-12 03:45 UTC under rules (a)-(d)" in " ".join(r["advisories"])
    assert r["sdc_provenance"] == "post-route SDC, not golden"          # the provenance stays visible


def test_database_sha_mismatch_is_blocked(tmp_path, monkeypatch):
    k = kit(tmp_path)
    waiver(tmp_path, monkeypatch, [row(db="f" * 64)])
    r = SO.postroute_sdc_guard(rec(k))
    assert r["verdict"] == "NOT SIGNED" and "sdc_provenance: post-route SDC, not golden" in r["reasons"]
    assert "sdc_provenance_waiver" not in r and "name database" in r["sdc_provenance_waiver_refused"]


def test_no_row_for_the_unit_is_blocked(tmp_path, monkeypatch):
    k = kit(tmp_path, unit="sle_cland_w517_n_200")
    waiver(tmp_path, monkeypatch, [row()])                               # a row for another unit
    r = SO.postroute_sdc_guard(rec(k))
    assert r["verdict"] == "NOT SIGNED" and r["release_qualified"] is False


def test_no_waiver_file_is_blocked(tmp_path, monkeypatch):
    k = kit(tmp_path)
    monkeypatch.setenv("OT_SDC_PROVENANCE_WAIVER", str(tmp_path / "nofile.tsv"))
    monkeypatch.delenv("OT_POSTROUTE_SDC_SIGNS", raising=False)
    assert SO.postroute_sdc_guard(rec(k))["verdict"] == "NOT SIGNED"


def test_sdc_sha_mismatch_is_blocked(tmp_path, monkeypatch):
    k = kit(tmp_path, sdc="create_clock y\n")                           # the SDC the sign-off timed differs from the row's
    waiver(tmp_path, monkeypatch, [row()])
    r = SO.postroute_sdc_guard(rec(k))
    assert r["verdict"] == "NOT SIGNED" and "differs from the waiver row" in r["sdc_provenance_waiver_refused"]


def test_row_with_an_empty_owner_quote_is_blocked(tmp_path, monkeypatch):
    k = kit(tmp_path)
    waiver(tmp_path, monkeypatch, [row(quote="")])
    r = SO.postroute_sdc_guard(rec(k))
    assert r["verdict"] == "NOT SIGNED" and "lacks owner_quote" in r["sdc_provenance_waiver_refused"]


def test_record_without_database_sha_is_blocked(tmp_path, monkeypatch):
    k = kit(tmp_path)
    waiver(tmp_path, monkeypatch, [row()])
    r = rec(k)
    r["inputs"].pop("odb_sha256")
    assert SO.postroute_sdc_guard(r)["verdict"] == "NOT SIGNED"


def test_golden_sdc_kit_without_the_marker_is_unchanged(tmp_path, monkeypatch):
    k = kit(tmp_path, marker=False)
    waiver(tmp_path, monkeypatch, [row()])
    r = SO.postroute_sdc_guard(rec(k))
    assert r["verdict"] == "SIGNED" and "sdc_provenance" not in r and "sdc_provenance_waiver" not in r


def test_only_the_matching_unit_of_two_rows_is_accepted(tmp_path, monkeypatch):
    a, b = kit(tmp_path, unit="sle_cland_w457_e_s9"), kit(tmp_path, unit="sta_cland_w259_s_s6")
    waiver(tmp_path, monkeypatch, [row(unit="sle_cland_w457_e_s9")])
    assert SO.postroute_sdc_guard(rec(a))["verdict"] == "SIGNED"
    assert SO.postroute_sdc_guard(rec(b))["verdict"] == "NOT SIGNED"


def test_waiver_leaves_sdc_lint_face_guard_and_other_advisories_alone(tmp_path, monkeypatch):
    k = kit(tmp_path)
    waiver(tmp_path, monkeypatch, [row()])
    r = rec(k)
    r["advisories"] = ["sdc_lint: FAIL 1900 forbidden / unknown SDC command (fail-closed)", "face_guard: NOT RUN"]
    r["checks"] = {"sdc_lint": {"verdict": "FAIL"}, "face_guard": {"verdict": "NOT RUN"}}
    out = SO.postroute_sdc_guard(r)
    assert out["verdict"] == "SIGNED"
    assert "sdc_lint: FAIL 1900 forbidden / unknown SDC command (fail-closed)" in out["advisories"] and "face_guard: NOT RUN" in out["advisories"]
    assert out["checks"] == {"sdc_lint": {"verdict": "FAIL"}, "face_guard": {"verdict": "NOT RUN"}}
    assert out["reasons"] == []


def test_blocked_unit_keeps_other_advisories_and_only_adds_the_provenance_reason(tmp_path, monkeypatch):
    k = kit(tmp_path)
    waiver(tmp_path, monkeypatch, [])
    r = rec(k)
    r["advisories"] = ["face_guard: NOT RUN"]
    out = SO.postroute_sdc_guard(r)
    assert out["verdict"] == "NOT SIGNED" and out["reasons"] == ["sdc_provenance: post-route SDC, not golden"]
    assert "face_guard: NOT RUN" in out["advisories"]
