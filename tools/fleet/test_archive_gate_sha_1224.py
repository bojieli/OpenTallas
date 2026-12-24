"""COUNT-AUDIT p161 12-24: the archive gate keeps ALL INDEX rows of an element and archives a unit when ANY row has the COUNTED database sha and an accepted
status; a candidate row of another database neither unsigns nor signs.  ARCHIVED-STREAM is accepted only with database, signoff.json, a 64-hex sha and a record."""
import json
import pathlib
import sys
import time

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import archive_gate as AG  # noqa: E402

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
A, B, C = "a" * 64, "b" * 64, "c" * 64
REC = "d" * 64
DIE, EL = "qwen_compute", "slw_x__clf1"
REF = "epyc2:/w/%s/signoff/signoff.json SIGNED-NO-TAG" % EL


def row(sha, status, rec=REC, db="/archive/x/6_final.odb", meta="/archive/x/signoff.json", el=EL, src="AUTO-EXPORT"):
    return "\t".join([DIE, el, "t", rec, db, "", "1", sha, "", meta, status, src]) + "\n"


def cache(shas=(A,), refs=(REF,)):
    recs = [dict(path="/w/%s/signoff/signoff.json" % EL, scan_host="epyc2", odb_sha=s) for s in shas]
    return dict(signed_records=recs, plans={"p": dict(die=DIE, signed_types={EL: list(refs)}, signed_cores={}, signed_designs={}, designs={}, plan_types={})})


def run(tmp_path, rows, shas=(A,), refs=(REF,)):
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock": [], "agidock_listed": time.time(), "agidock_index_tsv": HEAD + "".join(rows)}))
    g = AG.Gate(listing=str(p), store=str(tmp_path / "nostore"), coord=str(tmp_path))
    c = AG.apply(cache(shas, refs), g)
    ent = c["plans"]["p"]
    return EL in ent["signed_types"], ent


COUNTED = row(A, "RTX-FULL-AGI-META", rec="e" * 64)
CAND = row(B, "ARCHIVED-STREAM")


def test_counted_row_followed_by_a_candidate_row_stays_signed(tmp_path):
    assert run(tmp_path, [COUNTED, CAND])[0]


def test_candidate_row_first_then_the_counted_row_is_signed_too(tmp_path):
    assert run(tmp_path, [CAND, COUNTED])[0]


def test_a_candidate_only_row_does_not_sign_the_unit(tmp_path):
    ok, ent = run(tmp_path, [CAND])
    assert not ok and EL in ent["pending_archive_types"]


def test_archived_stream_of_the_counted_sha_signs_and_one_of_another_sha_does_not(tmp_path):
    assert run(tmp_path, [row(A, "ARCHIVED-STREAM")])[0]
    (tmp_path / "x").mkdir()
    assert not run(tmp_path / "x", [row(C, "ARCHIVED-STREAM")])[0]


@pytest.mark.parametrize("kw", [dict(rec=""), dict(rec="nothex"), dict(db=""), dict(meta="")])
def test_archived_stream_without_record_database_or_metadata_is_refused(tmp_path, kw):
    ok, ent = run(tmp_path, [row(A, "ARCHIVED-STREAM", **kw)])
    assert not ok and EL in ent["pending_archive_types"]


def test_a_stream_row_without_a_sha256_is_refused(tmp_path):
    assert not AG.row_complete(dict(status="ARCHIVED-STREAM", db="/d", meta="/m", record=REC, sha256=""))


@pytest.mark.parametrize("status", ["ARCHIVED", "STREAMED", "NO-DB", "ARCHIVE-PENDING", "RTX-FULL", ""])
def test_an_unknown_status_is_refused(tmp_path, status):
    assert not run(tmp_path, [row(A, status)])[0]


def test_a_later_incomplete_row_of_the_counted_sha_does_not_unsign_it(tmp_path):
    assert run(tmp_path, [COUNTED, row(A, "NO-DB")])[0]


def test_a_unit_whose_records_carry_no_sha_keeps_the_sha_less_rule(tmp_path):
    assert run(tmp_path, [CAND], shas=())[0]            # nothing to bind to: the last-row rule as before
    assert AG.unit_shas([REF], {}) == set()


def test_variant_rows_are_sha_bound_too(tmp_path):
    ok, ent = run(tmp_path, [row(A, "ARCHIVED-STREAM", el=EL + "_tag__rest")])
    assert ok and "variant" in ent["archive_gate"]["basis"][EL]                    # the variant row holds the counted database
    (tmp_path / "x").mkdir()
    assert not run(tmp_path / "x", [row(B, "RTX-FULL-AGI-META", el=EL + "_tag__rest")])[0]      # a variant row of another database does not help


def test_an_incomplete_variant_row_of_the_counted_sha_does_not_archive(tmp_path):
    assert not run(tmp_path, [row(A, "NO-DB", el=EL + "_tag__rest")])[0]
    (tmp_path / "x").mkdir()
    assert not run(tmp_path / "x", [row(A, "ARCHIVED-STREAM", rec="", el=EL + "_tag__rest")])[0]


# PR-REVIEW on #1017: the hex rule is exactly 64 lowercase hex digits, for the row's sha256 and record and for a counted record's odb_sha
@pytest.mark.parametrize("bad", ["a" * 63, "a" * 65, "A" * 64, "g" * 64, "a" * 63 + " ", " " + "a" * 64, "a" * 64 + "\n", ""])
def test_a_stream_row_needs_exactly_64_lowercase_hex_for_sha_and_record(bad):
    ok = dict(status="ARCHIVED-STREAM", db="/d", meta="/m", record=REC, sha256=A)
    assert AG.row_complete(ok)
    assert not AG.row_complete(dict(ok, sha256=bad)) and not AG.row_complete(dict(ok, record=bad))


@pytest.mark.parametrize("bad", ["a" * 63, "a" * 65, "A" * 64, "g" * 64, "a" * 64 + "\n", ""])
def test_a_counted_record_sha_must_be_exactly_64_lowercase_hex(bad):
    rec = lambda sha: dict(path="/w/x/signoff.json", scan_host="h", odb_sha=sha)
    assert AG.counted_shas(dict(signed_records=[rec(A)])) == {"h:/w/x/signoff.json": A}
    assert AG.counted_shas(dict(signed_records=[rec(bad)])) == {}


def test_a_stream_status_naming_no_database_is_refused_even_with_all_fields_set():
    ok = dict(status="ARCHIVED-STREAM", db="/d", meta="/m", record=REC, sha256=A)
    assert AG.row_complete(ok) and not AG.row_complete(dict(ok, status="ARCHIVED-STREAM-NO-DB"))
