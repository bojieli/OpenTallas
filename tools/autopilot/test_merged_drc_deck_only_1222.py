"""OWNER 12-22 "treat M4/M5 as deck-only, count them" (COUNT-AUDIT spec, OWNER-RULES entry 9d69e56c8245): a merged-DRC FAIL whose rule-count dict holds ONLY M4.S.5 / M5.S.5 (deck line
392, absent from the tech LEF) passes the counter's gate as its own class; every other rule, a missing / unparseable dict, a landing failure, SHORT or an inconsistent total still blocks.
It is never a measured PASS: DRC proven is identical with and without deck-only rows, and the first publish changes no number."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as CH
import merged_drc_gate as G
import stage1_tally as S
from test_merged_drc_waived_1222 import index_with
from test_stage1_tally import CACHE, item, seed_required_ledgers

DB = "b" * 64
REC = "c" * 64
DIR = "epyc9:/srv/x/cbf_q00/signoff/"


def detail(d, total=None, extra=""):
    return "%d new markers at hard cores %r%s" % (sum(d.values()) if total is None else total, d, extra)


def row(d=None, verdict="FAIL", odb=DB, rec=REC, where=DIR, text=None, die="QC", el="cbf_q00"):
    text = text if text is not None else detail(d if d is not None else {"M4.S.5": 154, "M5.S.5": 90})
    return "\t".join([odb, rec, where, die, el, verdict, text, "2026-12-22"]) + "\n"


@pytest.fixture
def lanes(tmp_path):
    d = tmp_path / "lanes"
    d.mkdir()
    return d


def put(lanes, rows):
    (lanes / "MERGED-DRC.tsv").write_text("# odb\trecord\tdir\tdie\telement\tverdict\tdetail\tdate\n" + rows)
    return lanes / "MERGED-DRC.tsv"


# ---- deck_only(detail)
@pytest.mark.parametrize("d", [{"M4.S.5": 154, "M5.S.5": 90}, {"M4.S.5": 1}, {"M5.S.5": 298}])
def test_only_the_two_deck_rules_pass(d):
    assert G.deck_only(detail(d)) is True


@pytest.mark.parametrize("d", [
    {"M4.S.5": 154, "M5.S.5": 90, "V4.S.1-2-3": 1},                                       # one other rule blocks
    {"M4.S.5": 150, "M5.S.5": 270, "V4.S.1-2-3": 2, "SHORT.V4": 1},                      # pv3d0d4d97 shape (423 markers)
    {"M5.S.5": 298, "M4.S.5": 132, "V4.S.1-2-3": 2},                                      # cl911 db 2d73098e017e
    {"M4.S.5": 3, "SHORT.M4": 1}, {"M4.S.6": 3}, {"M4.S.5": 3, "M6.S.5": 1}, {"M5.S.5": 2, "SHORT.M5": 22}])
def test_any_other_rule_blocks(d):
    assert G.deck_only(detail(d)) is False


@pytest.mark.parametrize("text", [
    "", None, "no dict here", "154 new markers", "0 new markers at hard cores {}", "{}", "{'M4.S.5': 0}", "{'M4.S.5': -3}", "{'M4.S.5': 1.5}", "{'M4.S.5': '3'}", "{'M4.S.5': True}",
    "{'M4.S.5': 3", "{'M4.S.5': 3} {'M5.S.5': 4}", "{M4.S.5: 3}",
    "3 new markers at hard cores ['M4.S.5']", "{'M4.S.5': 3} open pin on u0", "{'M4.S.5': 3} landing short", "{'M4.S.5': 3} SHORT markers 4"])
def test_a_missing_or_unparseable_dict_or_a_blocking_text_blocks(text):
    assert G.deck_only(text) is False, text


def test_the_total_must_agree_with_the_dict_when_the_text_gives_one():
    assert G.deck_only("244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}") is True
    assert G.deck_only("423 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}") is False      # 179 markers are not named
    assert G.deck_only("{'M4.S.5': 154, 'M5.S.5': 90}") is True                                      # no total: the dict decides


def test_the_allowlist_is_one_constant_of_exactly_two_rules():
    assert G.DECK_ONLY_RULES == {"M4.S.5", "M5.S.5"}


# ---- the gate
def test_a_deck_only_fail_passes_the_gate_but_is_never_a_measured_pass(lanes):
    p = put(lanes, row())
    gate = G.load_gate_passed(p)
    assert G.passed((DB, REC), gate) and G.passed((DIR,), gate)
    assert G.load_passed(p) == set() and G.load_waived(p) == set()                         # never a PASS / waiver for any measuring reader
    assert G.latest_verdicts(G._rows(p))[DB][5] == "FAIL" and G.load_deck_only(p) == gate


@pytest.mark.parametrize("bad", [
    row({"M4.S.5": 154, "V4.S.1-2-3": 1}), row(text="no dict"), row(verdict="LANDING-FAIL"), row(text=detail({"M4.S.5": 3}, extra=" open pin u_a")), row(text=detail({"M4.S.5": 3}, total=9))])
def test_every_other_fail_still_blocks(lanes, bad):
    assert G.load_gate_passed(put(lanes, bad)) == set()


def test_the_latest_decisive_row_wins(lanes):
    other = row({"M4.S.5": 154, "V4.S.1-2-3": 1})
    assert G.load_gate_passed(put(lanes, row() + other)) == set()                          # a later FAIL with another rule wins
    assert G.load_gate_passed(put(lanes, row() + row(verdict="LANDING-FAIL"))) == set()
    assert G.passed((DB,), G.load_gate_passed(put(lanes, other + row())))                  # a later deck-only row replaces an earlier blocking FAIL
    assert G.passed((DB,), G.load_gate_passed(put(lanes, row() + row(verdict="UNVERIFIABLE") + row(verdict="ERROR"))))     # rows that decide nothing do not end it
    p = put(lanes, row() + row(verdict="PASS"))
    assert G.passed((DB,), G.load_passed(p)) and G.load_deck_only(p) == set()              # a later PASS is a measured PASS, not deck-only


def test_a_pass_row_is_unchanged_and_a_pass_followed_by_a_deck_only_fail_is_no_longer_measured(lanes):
    p = put(lanes, row(verdict="PASS", text="ok"))
    assert G.passed((DB,), G.load_gate_passed(p)) and G.passed((DB,), G.load_passed(p)) and G.load_deck_only(p) == set()
    p = put(lanes, row(verdict="PASS", text="ok") + row())
    assert G.load_passed(p) == set() and G.passed((DB,), G.load_gate_passed(p))


# ---- holds: the hold of a deck-only database ends, the others stay
def test_a_merged_drc_hold_on_a_deck_only_key_is_superseded_and_a_blocking_key_is_not(lanes):
    p = put(lanes, row() + row({"M4.S.5": 3, "V4.S.1-2-3": 1}, odb="d" * 64, rec="e" * 64, where="epyc9:/srv/y/other/signoff/", el="other"))
    sup = G.superseded_holds(p)
    assert G.hold_key(DIR, "QC", "cbf_q00") in sup and G.hold_key("epyc9:/srv/y/other/signoff/", "QC", "other") not in sup


def test_an_index_hold_does_not_hold_a_deck_only_fail(lanes):
    dnc = lanes / "COUNT-DO-NOT-COUNT.tsv"
    dnc.write_text("INDEX:QC/cbf_q00/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC] merged-layout DRC FAIL\t2026-12-22\n")
    p = put(lanes, row(where="-"))                                                         # an export with no host dir: held by INDEX:die/element/
    assert G.index_held(dnc, p) == set()
    p = put(lanes, row({"M4.S.5": 3, "SHORT.M4": 2}, where="-"))
    assert DB in G.index_held(dnc, p)


# ---- the counter's real gate
def test_the_counter_counts_a_deck_only_fail_and_refuses_the_others(tmp_path, monkeypatch):
    index, rid = index_with(tmp_path, monkeypatch, "", None)
    lanes = tmp_path / "coord" / "lanes"
    state = lambda: {r["element"]: w for r, w in CH.index_row_states(index)}["cbf_q00"]
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid))
    assert state() is None                                                                 # deck-only: counted
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid, d={"M4.S.5": 150, "M5.S.5": 270, "V4.S.1-2-3": 2, "SHORT.V4": 1}))
    assert "merged-layout DRC pass missing" in state()                                     # the pv3d0d4d97 shape blocks
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid, text="no counts"))
    assert "merged-layout DRC pass missing" in state()                                     # a row with the dict missing blocks


def test_the_autopilot_hold_check_and_the_counter_read_the_gate_set():
    here = Path(__file__).resolve().parent
    assert "done = MDG.load_gate_passed(str((coord or COORD) / MDG.VERDICTS))" in (here / "autopilot.py").read_text()
    assert "merged_drc_gate.load_gate_passed(COORD / merged_drc_gate.VERDICTS)" in (here / "count_hourly.py").read_text()


# ---- the publish: its own number, nothing else moves
def publish(tmp_path, name):
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", odb_sha256=DB, record=REC)], cache, tmp_path, name)
    return (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()


def numbers(text):
    return [ln for ln in text.splitlines() if not ln.startswith(("run ", "inputs:", "TOOLS", "MERGED-DRC DECK-ONLY"))]


def test_the_publish_has_a_deck_only_class_line_and_every_number_is_identical(tmp_path):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    base = publish(tmp_path, "now")
    assert "DECK-ONLY CLASS" not in base
    (lanes / "MERGED-DRC.tsv").write_text(row())
    text = publish(tmp_path, "now2")
    line = [ln for ln in text.splitlines() if ln.startswith("MERGED-DRC DECK-ONLY CLASS")]
    assert len(line) == 1 and "NOT a measured PASS" in line[0] and "deck-only class 1 (" in line[0]
    drc = lambda t: [ln for ln in t.splitlines() if "DRC proven" in ln and not ln.startswith("MERGED-DRC DECK-ONLY")]
    assert drc(text) == drc(base)                                                          # DRC proven: identical with and without the deck-only row
    assert numbers(text) == numbers(base)                                                  # NOTHING else moves at the first publish
    (lanes / "MERGED-DRC.tsv").write_text(row({"M4.S.5": 3, "SHORT.M4": 1}))
    assert "DECK-ONLY CLASS" not in publish(tmp_path, "now3")                              # a blocking FAIL is not the class


def test_the_deck_only_line_counts_only_counted_signed_rows_and_splits_by_die(lanes):
    put(lanes, row())
    rows = [dict(die="QC", stage1="yes", signed="yes", odb_sha256=DB, record=""), dict(die="QC", stage1="yes", signed="no", odb_sha256=DB),
            dict(die="QC", stage1="no", signed="yes", odb_sha256=DB), dict(die="QC", stage1="yes", signed="yes", odb_sha256="f" * 64),
            dict(die="HBM", stage1="yes", signed="yes", odb_sha256=DB), dict(die="KV", stage1="yes", signed="yes", odb_sha256="f" * 64, record=REC),
            dict(die="S81", stage1="yes", signed="yes", odb_sha256="f" * 64, record="c" * 5)]
    line = S.mdrc_deck_only_line(rows, lanes)
    assert "deck-only class 2 (" in line and "QC 1" in line and "KV 1" in line and "S81" not in line and line.endswith("\n")
    assert S.mdrc_deck_only_line([], lanes) == ""


def test_the_whole_detail_tail_of_the_row_is_read_not_only_its_first_column(lanes):
    base = row().rstrip("\n")
    assert G.passed((DB,), G.load_gate_passed(put(lanes, base + "\ttool 3904d958155\n")))                 # an informative 9th column changes nothing
    assert G.load_gate_passed(put(lanes, base + "\topen pin u_a at M5\n")) == set()                        # blocking text in a LATER column blocks
