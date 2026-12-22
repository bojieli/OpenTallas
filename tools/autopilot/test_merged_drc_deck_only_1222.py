"""OWNER 12-22 "treat M4/M5 as deck-only, count them" (COUNT-AUDIT spec, OWNER-RULES entry 9d69e56c8245): a merged-DRC FAIL made ONLY of M4.S.5 / M5.S.5 (deck line 392, absent from the tech
LEF) AND stating a CLEAN landing result passes the counter's gate as its own class.  The whole row detail is read by one grammar (the one routed_tier.deck_mark_text applies to COLUMN-DECK rows):
every token must be known, the landing statement must be present and clean, anything else blocks.  Never a measured PASS: DRC proven is identical with and without deck-only rows, and the
first publish changes no number."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as CH
import merged_drc_gate as G
import routed_tier as RT
import stage1_tally as S
from test_merged_drc_waived_1222 import index_with
from test_stage1_tally import CACHE, item, seed_required_ledgers

DB = "b" * 64
REC = "c" * 64
DIR = "epyc9:/srv/x/cbf_q00/signoff/"
CLEAN = G.DECK_CLEAN_LANDING


def detail(d, total=None, tail="; " + CLEAN):
    return "%d new markers at hard cores %r%s" % (sum(d.values()) if total is None else total, d, tail)


def row(d=None, verdict="FAIL", odb=DB, rec=REC, where=DIR, text=None, die="QC", el="cbf_q00", tool=None):
    text = text if text is not None else detail(d if d is not None else {"M4.S.5": 154, "M5.S.5": 90})
    cols = [odb, rec, where, die, el, verdict, text, "2026-12-22"] + ([tool] if tool else [])
    return "\t".join(cols) + "\n"


@pytest.fixture
def lanes(tmp_path):
    d = tmp_path / "lanes"
    d.mkdir()
    return d


def put(lanes, rows):
    (lanes / "MERGED-DRC.tsv").write_text("# odb\trecord\tdir\tdie\telement\tverdict\tdetail\tdate\n" + rows)
    return lanes / "MERGED-DRC.tsv"


# ---- deck_only(detail): the whole-text grammar
@pytest.mark.parametrize("d", [{"M4.S.5": 154, "M5.S.5": 90}, {"M4.S.5": 1}, {"M5.S.5": 298}])
def test_only_the_two_deck_rules_with_the_clean_landing_stated_pass(d):
    assert G.deck_only(detail(d)) is True


@pytest.mark.parametrize("d", [
    {"M4.S.5": 154, "M5.S.5": 90, "V4.S.1-2-3": 1}, {"M4.S.5": 150, "M5.S.5": 270, "V4.S.1-2-3": 2, "SHORT.V4": 1},          # pv3d0d4d97 shape
    {"M5.S.5": 298, "M4.S.5": 132, "V4.S.1-2-3": 2},                                                                           # cl911 db 2d73098e017e
    {"M4.S.5": 3, "SHORT.M4": 1}, {"M4.S.6": 3}, {"M4.S.5": 3, "M6.S.5": 1}, {"M5.S.5": 2, "SHORT.M5": 22},
    {"V4.M5.AUX.2": 3}, {"M4.S.5": 3, "V4.M5.AUX.2": 56}])                                                                      # hd_ctl_n: V4.M5.AUX.2 stays blocking
def test_any_other_rule_blocks_even_with_a_clean_landing(d):
    assert G.deck_only(detail(d)) is False


@pytest.mark.parametrize("rule", ["M4.S.50", "M4.S.5x", "XM4.S.5", "M4.S.5 ", " M4.S.5", "m4.s.5", "M4.s.5", "M4.S.", "M4.S", "M4", "M5.S.5.1", "M4.S.5-2", "M4.S.5;", "M45.S.5", "M4.S.15"])
def test_rule_names_are_matched_exactly_not_by_prefix_substring_or_case(rule):
    assert G.deck_only("3 new markers at hard cores {'%s': 3}; %s" % (rule, CLEAN)) is False


# the 12-15 tool writes the landing result into EVERY FAIL row: a row WITHOUT it never ruled an open pin out (13 of 15 had hidden landing opens)
def test_a_row_without_a_landing_statement_blocks():
    assert G.deck_only("244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}") is False
    assert G.deck_only("244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}; landing check: not run") is False
    assert G.deck_only(detail({"M4.S.5": 3}, tail="")) is False


@pytest.mark.parametrize("landing", [
    "landing check: 1 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal",
    "landing check: 0 parent shapes on a macro pin of another net; 1 macro pins whose net never reaches the real pin metal",
    "landing check: 12 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal",
    "landing check: 0 foreign shapes; 0 opens", "landing check: 0 parent shapes on a macro pin of another net", "landing check: clean",
    CLEAN + "; " + CLEAN, CLEAN + "; 2 parent shapes on a macro pin of another net"])
def test_a_landing_statement_that_is_not_exactly_the_clean_one_blocks(landing):
    assert G.deck_only("3 new markers at hard cores {'M4.S.5': 3}; " + landing) is False


@pytest.mark.parametrize("tail", [
    "; also 1 open macro pin", "; opens: 3", "; 2 opens", "; open pin u_a", "; landing opens 1", "; 1 landing open", "; also 3 shorts", "; floating net n1", "; 5 shapes",
    "; M6.S.1: 4", "; V4.S.1-2-3 2", "; SHORT.M4", "; antenna 2", "; lvs mismatch", "; unrecognised wording here", "; error", "; crashed", "; not run", "; marker 3", "; pins 4"])
def test_unknown_wording_after_the_clean_landing_blocks(tail):
    assert G.deck_only(detail({"M4.S.5": 3}) + tail) is False, tail


@pytest.mark.parametrize("text", [
    "", None, "no dict here", "154 new markers", "0 new markers at hard cores {}", "{}", "{'M4.S.5': 0}", "{'M4.S.5': -3}", "{'M4.S.5': 1.5}", "{'M4.S.5': '3'}", "{'M4.S.5': True}",
    "{'M4.S.5': 3", "{'M4.S.5': 3} {'M5.S.5': 4}", "{M4.S.5: 3}", "3 new markers at hard cores ['M4.S.5']", "3 new markers at hard cores {'M4.S.5': {'x': 3}}",
    "3 new markers at hard cores {'M4.S.5': 3, 'M4.S.5': 3}", "3 new markers at hard cores {'M4.S.5': 3,}", "3 new markers at hard cores {'M4.S.5':3}",
    "3 new markers at hard cores {\"M4.S.5\": 3}", "3 new markers at hard cores {'M4.S.5': 3}; {'V4.S.1': 1}"])
def test_a_missing_or_malformed_dict_blocks(text):
    t = (text or "") + ("; " + CLEAN if text else "")
    assert G.deck_only(t) is False, text


def test_the_total_must_agree_with_the_dict():
    assert G.deck_only(detail({"M4.S.5": 154, "M5.S.5": 90})) is True
    assert G.deck_only(detail({"M4.S.5": 154, "M5.S.5": 90}, total=423)) is False
    assert G.deck_only("{'M4.S.5': 154, 'M5.S.5': 90}; " + CLEAN) is False                       # no "N new markers at hard cores" form: not the tool's row


@pytest.mark.parametrize("prov", ["", " 2026-12-22", " merged_drc_record.py --landing-check on epyc9", " (shared 27-master cache) col_x1 FLEET-OPS-R5 12-15", " retry 2026-12-22T10:00:00"])
def test_known_provenance_words_and_dates_around_the_statement_are_fine(prov):
    assert G.deck_only(detail({"M4.S.5": 3}) + prov) is True
    assert G.deck_only(prov.strip() + " " + detail({"M4.S.5": 3})) is True


def test_the_allowlist_is_one_constant_of_exactly_two_rules():
    assert G.DECK_ONLY_RULES == {"M4.S.5", "M5.S.5"}


CORPUS = [detail({"M4.S.5": 154, "M5.S.5": 90}), detail({"M4.S.5": 4}), detail({"M4.S.5": 4, "M5.S.5": 1}, total=6), detail({"M4.S.5": 3, "V4.S.1-2-3": 1}),
          "244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}", detail({"M4.S.5": 3}) + "; also 1 open macro pin", detail({"M4.S.5": 3}) + " 2026-12-22 epyc9",
          detail({"M4.S.5": 3}, tail="; landing check: 1 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal"), "garbage", ""]


@pytest.mark.parametrize("text", CORPUS)
def test_the_gate_grammar_agrees_with_routed_tiers_column_deck_grammar(text):
    """the flat copy of the grammar answers like routed_tier.deck_mark_text (spacing-only + clean landing + known tokens), restricted to the two deck rules"""
    got = RT.deck_markers(text)
    only = bool(got) and all(k in G.DECK_ONLY_RULES for k in got[1])
    assert G.deck_only(text) is (only and RT.deck_mark_text(text) != ""), text


# ---- the gate
def test_a_deck_only_fail_passes_the_gate_but_is_never_a_measured_pass(lanes):
    p = put(lanes, row())
    gate = G.load_gate_passed(p)
    assert G.passed((DB, REC), gate) and G.passed((DIR,), gate)
    assert G.load_passed(p) == set() and G.load_waived(p) == set()
    assert G.latest_verdicts(G._rows(p))[DB][5] == "FAIL" and G.load_deck_only(p) == gate


@pytest.mark.parametrize("bad", [
    row({"M4.S.5": 154, "V4.S.1-2-3": 1}), row(text="no dict"), row(verdict="LANDING-FAIL"), row(text=detail({"M4.S.5": 3}) + "; also 1 open macro pin"), row(text=detail({"M4.S.5": 3}, total=9)),
    row(text="244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}")])
def test_every_other_fail_still_blocks(lanes, bad):
    assert G.load_gate_passed(put(lanes, bad)) == set()


def test_the_latest_decisive_row_wins(lanes):
    other = row({"M4.S.5": 154, "V4.S.1-2-3": 1})
    assert G.load_gate_passed(put(lanes, row() + other)) == set()
    assert G.load_gate_passed(put(lanes, row() + row(verdict="LANDING-FAIL"))) == set()
    assert G.passed((DB,), G.load_gate_passed(put(lanes, row() + row(verdict="UNVERIFIABLE") + row(verdict="ERROR"))))
    p = put(lanes, row() + row(verdict="PASS", text="ok"))
    assert G.passed((DB,), G.load_passed(p)) and G.load_deck_only(p) == set()


def test_a_pass_row_is_unchanged_and_a_pass_followed_by_a_deck_only_fail_is_no_longer_measured(lanes):
    p = put(lanes, row(verdict="PASS", text="ok"))
    assert G.passed((DB,), G.load_gate_passed(p)) and G.passed((DB,), G.load_passed(p)) and G.load_deck_only(p) == set()
    p = put(lanes, row(verdict="PASS", text="ok") + row())
    assert G.load_passed(p) == set() and G.passed((DB,), G.load_gate_passed(p))


# ---- R100 (3): a later NARROWER deck verdict must not free an earlier FULL-deck fail
BLOCK = {"M4.S.5": 154, "V4.S.1-2-3": 1}


def test_a_later_deck_only_row_by_another_tool_does_not_free_an_earlier_blocking_fail(lanes):
    full = row(BLOCK, tool="3904d958155")
    narrow = row(tool="aaaaaaaaaaaa")                                                          # a different tool / deck version: a narrower scope may not judge the same deck
    assert G.load_gate_passed(put(lanes, full + narrow)) == set()
    assert G.load_gate_passed(put(lanes, full + row())) == set()                               # a later row that names no tool cannot be compared: blocked
    assert G.load_gate_passed(put(lanes, row(BLOCK) + row(tool="aaaaaaaaaaaa"))) == set()      # the earlier failure names no tool: blocked
    assert G.passed((DB,), G.load_gate_passed(put(lanes, full + row(tool="3904d958155"))))      # the SAME deck scope: the later verdict frees it, as before
    assert G.load_deck_only(put(lanes, full + narrow)) == set()
    assert G.passed((DB,), G.load_gate_passed(put(lanes, row(tool="aaaaaaaaaaaa") + row(tool="bbbbbbbbbbbb"))))      # earlier DECK-ONLY rows never block a later one


def test_a_landing_fail_before_a_deck_only_row_needs_the_same_scope_too(lanes):
    p = put(lanes, row(verdict="LANDING-FAIL", text="short at pin", tool="t1") + row(tool="t2"))
    assert G.load_gate_passed(p) == set()
    assert G.passed((DB,), G.load_gate_passed(put(lanes, row(verdict="LANDING-FAIL", text="short at pin", tool="t1") + row(tool="t1"))))


def test_another_databases_earlier_rows_are_not_this_ones(lanes):
    p = put(lanes, row(BLOCK, odb="d" * 64, tool="t1") + row(tool="t2"))
    assert G.passed((DB,), G.load_gate_passed(p)) and not G.passed(("d" * 64,), G.load_gate_passed(p))


def test_the_hold_paths_use_the_same_scope_rule(lanes):
    where = "epyc9:/srv/y/other/signoff/"
    p = put(lanes, row(BLOCK, where=where, tool="t1") + row(where=where, tool="t2"))
    assert G.hold_key(where, "QC", "cbf_q00") not in G.superseded_holds(p)
    p = put(lanes, row(BLOCK, where=where, tool="t1") + row(where=where, tool="t1"))
    assert G.hold_key(where, "QC", "cbf_q00") in G.superseded_holds(p)
    dnc = lanes / "COUNT-DO-NOT-COUNT.tsv"
    dnc.write_text("INDEX:QC/cbf_q00/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC] merged-layout DRC FAIL\t2026-12-22\n")
    assert DB in G.index_held(dnc, put(lanes, row(BLOCK, where="-", tool="t1") + row(where="-", tool="t2")))
    assert G.index_held(dnc, put(lanes, row(BLOCK, where="-", tool="t1") + row(where="-", tool="t1"))) == set()


# ---- holds
def test_a_merged_drc_hold_on_a_deck_only_key_is_superseded_and_a_blocking_key_is_not(lanes):
    p = put(lanes, row() + row({"M4.S.5": 3, "V4.S.1-2-3": 1}, odb="d" * 64, rec="e" * 64, where="epyc9:/srv/y/other/signoff/", el="other"))
    sup = G.superseded_holds(p)
    assert G.hold_key(DIR, "QC", "cbf_q00") in sup and G.hold_key("epyc9:/srv/y/other/signoff/", "QC", "other") not in sup


def test_an_index_hold_does_not_hold_a_deck_only_fail(lanes):
    dnc = lanes / "COUNT-DO-NOT-COUNT.tsv"
    dnc.write_text("INDEX:QC/cbf_q00/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC] merged-layout DRC FAIL\t2026-12-22\n")
    assert G.index_held(dnc, put(lanes, row(where="-"))) == set()
    assert DB in G.index_held(dnc, put(lanes, row({"M4.S.5": 3, "SHORT.M4": 2}, where="-")))
    assert DB in G.index_held(dnc, put(lanes, row(where="-", text="244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}")))       # no landing statement: still held


# ---- the counter's real gate
def test_the_counter_counts_a_deck_only_fail_and_refuses_the_others(tmp_path, monkeypatch):
    index, rid = index_with(tmp_path, monkeypatch, "", None)
    lanes = tmp_path / "coord" / "lanes"
    state = lambda: {r["element"]: w for r, w in CH.index_row_states(index)}["cbf_q00"]
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid))
    assert state() is None
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid, d={"M4.S.5": 150, "M5.S.5": 270, "V4.S.1-2-3": 2, "SHORT.V4": 1}))
    assert "merged-layout DRC pass missing" in state()
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid, text="no counts"))
    assert "merged-layout DRC pass missing" in state()
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid, text="244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}"))                # no landing statement
    assert "merged-layout DRC pass missing" in state()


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
    assert drc(text) == drc(base)
    assert numbers(text) == numbers(base)
    (lanes / "MERGED-DRC.tsv").write_text(row({"M4.S.5": 3, "SHORT.M4": 1}))
    assert "DECK-ONLY CLASS" not in publish(tmp_path, "now3")
    (lanes / "MERGED-DRC.tsv").write_text(row(text="244 new markers at hard cores {'M4.S.5': 154, 'M5.S.5': 90}"))
    assert "DECK-ONLY CLASS" not in publish(tmp_path, "now4")                                     # no landing statement: not the class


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
    assert G.passed((DB,), G.load_gate_passed(put(lanes, base + "\t3904d958155\n")))                    # the 9th column is the tool sha: provenance, not text
    assert G.load_gate_passed(put(lanes, base + "\t3904d958155\topen pin u_a at M5\n")) == set()        # a column beyond it is read


def test_two_rows_that_name_no_tool_cannot_be_compared_and_the_earlier_failure_stands(lanes):
    assert G.load_gate_passed(put(lanes, row(BLOCK) + row())) == set()


@pytest.mark.parametrize("d,total", [({"M4.S.5": 0}, 0), ({"M4.S.5": 0, "M5.S.5": 3}, 3), ({"M4.S.5": 3, "M5.S.5": 0}, 3)])
def test_a_zero_count_blocks_even_when_the_total_agrees(d, total):
    assert G.deck_only(detail(d, total=total)) is False


# ---- ledger column 10 as the queue really writes it (rows copied verbatim from the hub ledger, fixtures/merged_drc_real_rows_1222.tsv)
REAL = [ln.rstrip("\n").split("\t") for ln in (Path(__file__).resolve().parent / "fixtures" / "merged_drc_real_rows_1222.tsv").read_text().splitlines() if not ln.startswith("#")]
REAL_FREE, REAL_BLOCK = REAL[:2], REAL[2:]


def real_put(lanes, rows):
    return put(lanes, "".join("\t".join(f) + "\n" for f in rows))


def test_the_real_rows_carry_the_queues_exact_mark_in_column_10():
    assert all(len(f) == 10 and f[9].startswith("exact=") and ";" in f[9] for f in REAL)
    import re
    import merged_drc_queue as Q
    assert Q.exact_mark.__doc__.startswith("ledger column 10") and all(re.fullmatch(G._EXACT_MARK.pattern, f[9]) for f in REAL)


@pytest.mark.parametrize("f", REAL_FREE, ids=lambda f: f[4])
def test_a_real_deck_only_row_with_the_exact_mark_is_freed(lanes, f):
    p = real_put(lanes, [f])
    assert G.passed((f[0], f[1]), G.load_gate_passed(p)) and G.load_deck_only(p) == G.load_gate_passed(p)
    assert G.load_passed(p) == set() and G.latest_verdicts(G._rows(p))[f[0]][5] == "FAIL"           # still a FAIL, never a measured PASS


@pytest.mark.parametrize("f", REAL_BLOCK, ids=lambda f: f[4])
def test_the_real_blocking_rows_stay_blocked(lanes, f):
    assert G.load_gate_passed(real_put(lanes, [f])) == set()


@pytest.mark.parametrize("tamper", [";open pin u_a at M5", ";reason=1 open macro pin", ";reason=wrong deck", " open pin", ";m=zz:zz",
                                    ";x=" + "g" * 64 + ":-"])
def test_anything_in_column_10_beyond_the_exact_mark_still_blocks(lanes, tamper):
    f = list(REAL_FREE[0])
    f[9] += tamper
    assert G.load_gate_passed(real_put(lanes, [f])) == set(), tamper
    g = list(REAL_FREE[0])
    g[9] = "free text from a hand: " + g[9]
    assert G.load_gate_passed(real_put(lanes, [g])) == set()
    g[9] = "exact=maybe;x=-:-"                                                                       # not a value the queue writes
    assert G.load_gate_passed(real_put(lanes, [g])) == set()


def test_a_reason_in_the_exact_mark_is_judged_as_text_not_dropped(lanes):
    f = list(REAL_FREE[0])
    f[9] += ";reason=in-kit verdict core_sha256 (file kind not recognised)"
    assert G.load_gate_passed(real_put(lanes, [f])) == set()
    f[9] = f[9].split(";reason=")[0] + ";reason=2026-12-15"
    assert G.passed((f[0],), G.load_gate_passed(real_put(lanes, [f])))


def test_a_column_beyond_10_is_read(lanes):
    assert G.load_gate_passed(real_put(lanes, [REAL_FREE[0] + ["open pin u_a at M5"]])) == set()


def test_the_publish_counts_a_real_exact_marked_deck_only_row(tmp_path):
    f = REAL_FREE[1]
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "MERGED-DRC.tsv").write_text("".join("\t".join(x) + "\n" for x in [f]))
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", odb_sha256=f[0], record=f[1])], cache, tmp_path, "real")
    text = (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()
    line = [ln for ln in text.splitlines() if ln.startswith("MERGED-DRC DECK-ONLY CLASS")]
    assert len(line) == 1 and "deck-only class 1 (" in line[0]
    (tmp_path / "lanes" / "MERGED-DRC.tsv").write_text("".join("\t".join(x) + "\n" for x in [REAL_BLOCK[1]]))
    S.write([item("a", odb_sha256=REAL_BLOCK[1][0], record=REAL_BLOCK[1][1])], cache, tmp_path, "real2")
    assert "DECK-ONLY CLASS" not in (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()
