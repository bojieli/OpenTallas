"""COORD 12-22 (COUNT-AUDIT): report line 'of the proven: N with hard macros without merged-layout DRC on the counted database'.  It changes no count and no rule."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage1_tally as S

HARD = {"corners": {"tt": {"macro_libs": ["sta_cland_w1081_e_s18_tt.lib"]}}}
CLEAN = {"corners": {"tt": {"macro_libs": []}}}
GENERATED_ONLY = {"corners": {"tt": {"macro_libs": ["ot_sram_1r1w_64x512_m1_tt.lib"]}}}
BLIND = {"name": "x"}


def sha(c):
    return c * 64


def r(unit, die="QC", db="a", rec="b", stage1="yes", signed="yes"):
    return dict(die=die, unit=unit, stage1=stage1, signed=signed, odb_sha256=sha(db), record=sha(rec))


def verdict(db, rec, v="PASS"):
    return "\t".join([sha(db), sha(rec), "h:/d/", "QC", "u", v, "x", "2026-12-22"]) + "\n"


@pytest.fixture
def lanes(tmp_path):
    d = tmp_path / "lanes"
    d.mkdir()
    (d / "MERGED-DRC.tsv").write_text("# odb\trecord\tdir\tdie\telement\tverdict\tdetail\tdate\n")
    return d


def line(rows, lanes, bodies, proven=lambda r: True):
    return S.mdrc_hard_unproved_line(rows, lanes, record_of=lambda rid: bodies.get(rid), proven=proven)


def test_hard_macros_without_pass_are_counted_and_clean_ones_are_not(lanes):
    rows = [r("hard_a", rec="1", db="1"), r("hard_h", die="HEAD", rec="2", db="2"), r("clean", rec="3", db="3"), r("gen", rec="4", db="4")]
    bodies = {sha("1"): HARD, sha("2"): HARD, sha("3"): CLEAN, sha("4"): GENERATED_ONLY}
    out = line(rows, lanes, bodies)
    assert "OF THE PROVEN (4)" in out and ": 2 with hard macros without merged-layout DRC on the counted database (HEAD 1, QC 1)" in out
    assert "0 proven records carry no macro data" in out and "0 proven records not readable" in out and out.endswith("\n")


def test_a_pass_or_waiver_on_exactly_the_counted_database_and_record_removes_the_unit(lanes):
    rows = [r("h", rec="1", db="1")]
    bodies = {sha("1"): HARD}
    assert ": 1 with hard" in line(rows, lanes, bodies)
    (lanes / "MERGED-DRC.tsv").write_text((lanes / "MERGED-DRC.tsv").read_text() + verdict("1", "1"))
    assert ": 0 with hard" in line(rows, lanes, bodies)
    # a PASS on ANOTHER database of the same unit does not help (the counted one is what counts)
    (lanes / "MERGED-DRC.tsv").write_text("# x\n" + verdict("9", "9"))
    assert ": 1 with hard" in line(rows, lanes, bodies)
    # a later FAIL of the counted database ends the pass
    (lanes / "MERGED-DRC.tsv").write_text("# x\n" + verdict("1", "1") + verdict("1", "1", "FAIL"))
    assert ": 1 with hard" in line(rows, lanes, bodies)


def test_blind_and_unreadable_records_are_their_own_numbers_not_clean(lanes):
    rows = [r("blind", rec="1", db="1"), r("gone", rec="2", db="2"), r("norec", rec="", db="3")]
    rows[2]["record"] = ""
    out = line(rows, lanes, {sha("1"): BLIND})
    assert "1 proven records carry no macro data" in out and "2 proven records not readable here" in out
    assert "UNKNOWN (at least 0) with hard" in out and ": 0 with hard" not in out         # an unreadable record makes the number unknown, never 0


def test_an_unreadable_cache_never_prints_zero(lanes):
    rows = [r("h", rec="1", db="1"), r("x", rec="2", db="2")]
    out = line(rows, lanes, {sha("1"): HARD})
    assert "UNKNOWN (at least 1) with hard" in out and "1 proven records not readable here" in out


def test_instance_masters_evidence_settles_a_blind_or_unreadable_record_only_for_the_exact_pair(lanes):
    rows = [r("blind", rec="1", db="1"), r("gone", rec="2", db="2")]
    ev = lanes / "evidence" / "MDRC-MASTERS"
    ev.mkdir(parents=True)
    (ev / "CHECKED.tsv").write_text("# odb\trecord\tunit\tresult\n" + "\t".join([sha("1"), sha("1"), "blind", "none"]) + "\n" + "\t".join([sha("2"), sha("9"), "gone", "none"]) + "\n")
    out = line(rows, lanes, {sha("1"): BLIND})
    assert "1 checked by instance masters" in out and "1 proven records carry" not in out and "1 proven records not readable here" in out     # second pair names another record: no credit
    (ev / "CHECKED.tsv").write_text("\t".join([sha("1"), sha("1"), "blind", "hard: ot_x"]) + "\n")                                          # only 'none' is honoured
    assert "0 checked by instance masters" in line(rows[:1], lanes, {sha("1"): BLIND})


def test_only_proven_signed_counted_head_qc_rows_are_looked_at(lanes):
    rows = [r("a", rec="1"), r("unsigned", rec="1", signed="no"), r("notcounted", rec="1", stage1="no"), r("kv", die="KV", rec="1"), r("notproven", rec="1")]
    out = line(rows, lanes, {sha("1"): HARD}, proven=lambda x: x["unit"] != "notproven")
    assert "OF THE PROVEN (1)" in out and ": 1 with hard" in out
    assert line([], lanes, {}) == ""


def test_the_line_is_in_the_published_text_and_changes_no_count(lanes):
    src = Path(S.__file__).read_text()
    assert "mdrc_deck_only_line(rows, lanes) + mdrc_hard_unproved_line(rows, lanes) + per_day_lines(lanes)" in src
    # report only: the function takes rows and returns text; it must not write the rows
    rows = [r("h", rec="1", db="1")]
    before = [dict(x) for x in rows]
    line(rows, lanes, {sha("1"): HARD})
    assert rows == before
