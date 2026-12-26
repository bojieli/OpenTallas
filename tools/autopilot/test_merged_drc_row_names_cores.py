"""MDRC-CORE 12-24 (COORD): the writer of new MERGED-DRC rows never writes a PASS that names no core / no core sha, unless the record proves 'no hard macro' from the parent DEF sha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402

U = dict(odb_sha="11" * 32, record="22" * 32, where="epyc7:/x/signoff", die="qwen_compute", element="par")
JUDGED = "33" * 32
DEF = "44" * 32


def rec(verdict="PASS", static=None, def_sha=DEF, why="0 new markers at hard cores"):
    return dict(verdict=verdict, why=why, static=static if static is not None else {},
                mgd=dict(parent_def_sha256=def_sha, tool_sha256="ab" * 32,       # the pin cut lookup ran and found nothing: without it the row waits
                         pin_cut_places=dict(counts={"place clean": 0, "marker here": 0, "NOT LOOKED AT": 0}, table_sha256="ee" * 32)))


def test_a_pass_that_names_its_judged_core_is_written_as_pass_and_parses_back():
    row = Q.row_of(U, rec(static={"a": dict(core_odb_sha256=JUDGED)}), "2026-12-24")
    assert row[5] == "PASS" and "PASS REFUSED" not in row[6]
    assert row[9] == "exact=unknown;a=-:" + JUDGED                      # column 10 itself names the judged core (no dependency on the reader of #1093)


def test_a_pass_judged_by_the_judged_odb_field_counts_too_and_column_10_carries_it():
    row = Q.row_of(U, rec(static={"a": dict(judged_odb_sha256=JUDGED)}), "d")
    assert row[5] == "PASS" and row[9].endswith("a=-:" + JUDGED), row[9]        # PASS and column 10 agree (PR-REVIEW: exact_mark wrote -:- for this field)


def test_a_pass_with_no_core_and_no_def_proof_is_refused_as_an_error_row():
    for r in (rec(why="no macro instances", def_sha=None), rec(why="0 new markers at hard cores"), rec(why="no macro instances", def_sha="xyz")):
        row = Q.row_of(U, r, "d")
        assert row[5] == "ERROR" and row[6].startswith("PASS REFUSED") and "no core" in row[6], row


def test_a_pass_that_names_a_core_without_a_judged_sha_is_refused():
    row = Q.row_of(U, rec(static={"a": dict(core_odb_sha256=JUDGED), "b": dict(view_src_odb_sha256="55" * 32)}), "d")
    assert row[5] == "ERROR" and "judged without a database sha: b" in row[6]


def test_no_hard_macro_is_accepted_only_with_the_def_sha_and_the_statement_and_carries_it_in_the_row():
    row = Q.row_of(U, rec(why="no macro instances"), "d")
    assert row[5] == "PASS" and Q.NO_HARD_MACRO_MARK + DEF in row[6]


def test_na_verdict_is_judged_like_a_pass():
    assert Q.row_of(U, rec(verdict="NA", why="x"), "d")[5] == "ERROR"
    assert Q.row_of(U, rec(verdict="NA", why="no macro instances"), "d")[5] == "PASS"


def test_other_verdicts_are_untouched():
    for v in ("FAIL", "LANDING-FAIL", "UNVERIFIABLE"):
        row = Q.row_of(U, rec(verdict=v, why="boom"), "d")
        assert row[5] == v and "PASS REFUSED" not in row[6]
    assert Q.row_of(U, rec(verdict="STATIC"), "d")[5] == "ERROR"
