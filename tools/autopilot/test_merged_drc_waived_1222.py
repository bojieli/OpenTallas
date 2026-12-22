"""OWNER 12-22 "4. yes." (COORD): merged-DRC WAIVED verdict.  The counter's gate accepts a WAIVED row ONLY when the database is on the COORD-issued allowlist
(lanes/MDRC-WAIVER-ALLOW.tsv); it is never a measured PASS for DRC proven or any other reader; a later FAIL ends it; a hand-typed row alone passes nothing."""
import base64
import gzip
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as CH
import merged_drc_gate as G
import stage1_tally as S
from test_stage1_tally import CACHE, item, seed_required_ledgers

DB = "b" * 64
REC = "c" * 64
DIR = "epyc9:/srv/x/cbf_q00/signoff/"
REF = "OWNER 12-22 4. yes."


def row(odb=DB, rec=REC, verdict="WAIVED", where=DIR, die="QC", el="cbf_q00", detail="OWNER-WAIVER 12-22: NOT a measured merged-layout DRC PASS", date="2026-12-22"):
    return "\t".join([odb, rec, where, die, el, verdict, detail, date]) + "\n"


def allow_line(odb=DB, unit="cbf_q00", ref=REF, by="COORD", rec12=REC[:12], direct="+direct"):
    """direct = the optional 6th column; the default carries the explicit +direct flag (the COUNT-DIRECT test has its own tests below)"""
    return "\t".join([odb, unit, ref, by, rec12] + ([direct] if direct is not None else [])) + "\n"


@pytest.fixture
def lanes(tmp_path):
    d = tmp_path / "lanes"
    d.mkdir()
    return d


def ruled_of(allow):
    """the closed list COORD would write for these allowlist lines: every database they name (a test of the subset rule passes ruled= itself)"""
    return "".join(ln.split("\t")[0] + "\tQC\tOWNER 12-22\n" for ln in (allow or "").splitlines() if ln and not ln.startswith("#"))


def put(lanes, rows="", allow=None, ruled=None):
    (lanes / "MERGED-DRC.tsv").write_text("# odb\trecord\tdir\tdie\telement\tverdict\tdetail\tdate\n" + rows)
    if allow is not None:
        (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text("# odb\tunit\tcoord_ref\tregistered_by\trecord12\n" + allow)
        (lanes / "MDRC-WAIVER-RULED.tsv").write_text("# odb\tdie\tnote\n" + (ruled if ruled is not None else ruled_of(allow)))
    return lanes / "MERGED-DRC.tsv"


def test_a_waived_row_without_an_allowlist_entry_passes_nothing(lanes):
    p = put(lanes, row())
    assert G.load_gate_passed(p) == set() and G.load_waived(p) == set()
    p = put(lanes, row(), allow="")                                                    # an empty list
    assert G.load_gate_passed(p) == set()
    p = put(lanes, row(), allow=allow_line(odb="d" * 64))                              # another database
    assert G.load_gate_passed(p) == set()


def test_with_the_allowlist_the_gate_passes_but_never_as_a_measured_pass(lanes):
    p = put(lanes, row(), allow=allow_line())
    gate = G.load_gate_passed(p)
    assert G.passed((DB, REC), gate) and G.passed((DIR,), gate)
    assert G.load_passed(p) == set() and G.latest_verdicts(G._rows(p)) == {}           # not a PASS for any measuring reader
    assert not G.passed((DB, REC), G.load_passed(p))


@pytest.mark.parametrize("bad", [
    allow_line(ref="owner said so"), allow_line(ref="OWNER 12-22"[:-1]), allow_line(ref=""), allow_line(by=""), allow_line(by="me"), allow_line(rec12="abc"),
    allow_line(rec12="Z" * 12), allow_line(odb="short"), allow_line(unit=""), "just\ttwo\n"])
def test_an_invalid_allowlist_line_allows_nothing(lanes, bad):
    p = put(lanes, row(), allow=bad)
    assert G.load_gate_passed(p) == set(), bad


@pytest.mark.parametrize("rec12", ["c", "cc", "ccccccccccc", "cccccccccccc" + "c"])
def test_the_record_pin_is_exactly_twelve_hex_digits_not_a_short_prefix(lanes, rec12):
    p = put(lanes, row(), allow=allow_line(rec12=rec12))
    assert G.load_gate_passed(p) == set()


def test_an_allowlist_database_must_be_a_full_sha256(lanes):
    p = put(lanes, row(odb="short"), allow=allow_line(odb="short"))
    assert G.load_gate_passed(p) == set() and G.load_waiver_allow(lanes / "MDRC-WAIVER-ALLOW.tsv") == {}


def test_the_gate_set_still_holds_the_measured_passes(lanes):
    p = put(lanes, row(odb="a" * 64, rec="a" * 64, verdict="PASS", where="h:/p/") + row(), allow=allow_line())
    gate = G.load_gate_passed(p)
    assert G.passed(("a" * 64,), gate) and G.passed((DB,), gate) and G.load_passed(p) == {"a" * 64, "h:/p/"}


def test_the_allowlist_pins_the_record(lanes):
    p = put(lanes, row(rec="e" * 64), allow=allow_line())                              # a WAIVED row of ANOTHER record of the same database
    assert G.load_gate_passed(p) == set()
    p = put(lanes, row(), allow=allow_line(rec12=REC[:11] + "0"))
    assert G.load_gate_passed(p) == set()


@pytest.mark.parametrize("later", ["FAIL", "LANDING-FAIL"])
def test_a_later_decisive_row_ends_the_waiver_and_an_earlier_one_does_not(lanes, later):
    p = put(lanes, row() + row(verdict=later), allow=allow_line())
    assert G.load_gate_passed(p) == set()                                              # a later FAIL / landing failure wins
    p = put(lanes, row(verdict="FAIL") + row(), allow=allow_line())
    assert G.passed((DB,), G.load_gate_passed(p))                                      # an earlier FAIL is the thing the owner waived
    p = put(lanes, row() + row(verdict="UNVERIFIABLE") + row(verdict="ERROR"), allow=allow_line())
    assert G.passed((DB,), G.load_gate_passed(p))                                      # rows that decide nothing do not end it


def test_a_later_pass_is_a_pass_and_a_waived_row_after_a_pass_adds_nothing_measured(lanes):
    p = put(lanes, row() + row(verdict="PASS"), allow=allow_line())
    assert G.passed((DB,), G.load_passed(p)) and DB not in G.load_waived(p)            # the PASS is the latest decisive row: measured, no longer waived
    p = put(lanes, row(verdict="PASS") + row(), allow=allow_line())
    assert G.passed((DB,), G.load_passed(p)) and G.passed((DB,), G.load_waived(p))


def test_other_readers_never_see_a_waived_row_as_a_pass(tmp_path):
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    put(coord / "lanes", row(), allow=allow_line())
    import routed_tier as RT
    assert RT.merged_column(coord, REC, DB) is None                                    # the informational column reads decisive rows only
    assert G.latest_verdicts(G._rows(coord / "lanes" / "MERGED-DRC.tsv")) == {}
    put(coord / "lanes", row() + row(verdict="PASS"))
    assert RT.merged_column(coord, REC, DB) == "PASS"


# ---- the counter's gate (count_hourly.index_row_states) end to end
def index_with(tmp_path, monkeypatch, rows, allow):
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    (coord / "lanes" / "MERGED-DRC.tsv").write_text(rows)
    if allow is not None:
        (coord / "lanes" / "MDRC-WAIVER-ALLOW.tsv").write_text(allow)
        (coord / "lanes" / "MDRC-WAIVER-RULED.tsv").write_text(ruled_of(allow))
    monkeypatch.setattr(CH, "COORD", coord)
    monkeypatch.setattr(CH, "STATE", tmp_path)
    record = {"verdict": "SIGNED", "generated": "2026-12-10T00:00:00Z", "checks": {"merged_gds_drc": {"verdict": "NOT RUN"}}}
    raw = json.dumps(record).encode()
    rid = hashlib.sha256(raw).hexdigest()
    line = "\t".join(["qwen_compute", "cbf_q00", "t", rid, "/d", "", "1", DB, "", "/m/x", "ARCHIVED-BOTH", "explorer"])
    index = tmp_path / "i.json"
    index.write_text(json.dumps({"agidock_index_tsv": "\n".join([
        "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc", line]), "agidock_record_blobs": {rid: base64.b64encode(gzip.compress(raw)).decode()}}))
    return index, rid


def test_the_counter_frees_a_waived_record_only_with_the_allowlist(tmp_path, monkeypatch):
    for allow, expect in ((None, "merged-layout DRC pass missing"), ("", "merged-layout DRC pass missing")):
        index, rid = index_with(tmp_path / ("a%s" % bool(allow is None)), monkeypatch, row(rec="x" * 64), allow) if (tmp_path / ("a%s" % bool(allow is None))).mkdir() is None else (None, None)
        got = {r["element"]: w for r, w in CH.index_row_states(index)}
        assert got["cbf_q00"] and expect in got["cbf_q00"], allow
    (tmp_path / "ok").mkdir()
    index, rid = index_with(tmp_path / "ok", monkeypatch, "", None)
    (tmp_path / "ok" / "coord" / "lanes" / "MERGED-DRC.tsv").write_text(row(rec=rid))
    (tmp_path / "ok" / "coord" / "lanes" / "MDRC-WAIVER-ALLOW.tsv").write_text(allow_line(rec12=rid[:12]))
    (tmp_path / "ok" / "coord" / "lanes" / "MDRC-WAIVER-RULED.tsv").write_text(ruled_of(allow_line()))
    assert {r["element"]: w for r, w in CH.index_row_states(index)}["cbf_q00"] is None        # waived + allowlisted: counted
    (tmp_path / "ok" / "coord" / "lanes" / "MERGED-DRC.tsv").write_text(row(rec=rid) + row(rec=rid, verdict="FAIL"))
    assert "merged-layout DRC pass missing" in {r["element"]: w for r, w in CH.index_row_states(index)}["cbf_q00"]


def test_the_autopilot_hold_check_reads_the_gate_set_too():
    src = (Path(__file__).resolve().parent / "autopilot.py").read_text()
    assert "done = MDG.load_gate_passed(str((coord or COORD) / MDG.VERDICTS))" in src
    assert "merged_drc_gate.load_gate_passed(COORD / merged_drc_gate.VERDICTS)" in (Path(__file__).resolve().parent / "count_hourly.py").read_text()


# ---- the publish path with a row of this class (new classes run the full publish path)
def test_the_publish_names_the_waived_units_as_their_own_number_and_drc_proven_does_not_move(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    lanes = tmp_path / "lanes"
    S.write([item("a", odb_sha256=DB, record=REC)], cache, tmp_path, "now")
    base = (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert "MERGED-DRC WAIVED" not in base
    (lanes / "MERGED-DRC.tsv").write_text(row())
    (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text(allow_line())
    (lanes / "MDRC-WAIVER-RULED.tsv").write_text(ruled_of(allow_line()))
    S.write([item("a", odb_sha256=DB, record=REC)], cache, tmp_path, "now2")
    text = (lanes / "PUBLISHED-COUNT.txt").read_text()
    waived = [ln for ln in text.splitlines() if ln.startswith("MERGED-DRC WAIVED")]
    rows = S.tally([item("a", odb_sha256=DB, record=REC)], CACHE)
    signed = [r for r in rows if r.get("signed") == "yes" and r.get("odb_sha256") == DB]
    assert signed
    if True:
        assert len(waived) == 1 and "NOT a measured PASS" in waived[0] and waived[0].split(": ")[-1].startswith("%d (" % len(signed))
    drc = lambda t: [ln for ln in t.splitlines() if "DRC proven" in ln and not ln.startswith("MERGED-DRC WAIVED")]
    assert drc(text) == drc(base)                                                      # the measured DRC-proven numbers are unchanged by the waiver
    (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text("")
    S.write([item("a", odb_sha256=DB, record=REC)], cache, tmp_path, "now3")
    assert "MERGED-DRC WAIVED" not in (lanes / "PUBLISHED-COUNT.txt").read_text()      # without the allowlist: no waived number


def test_mdrc_waived_line_counts_only_counted_signed_rows_of_waived_databases(lanes):
    put(lanes, row(), allow=allow_line())
    rows = [dict(die="QC", stage1="yes", signed="yes", odb_sha256=DB), dict(die="QC", stage1="yes", signed="no", odb_sha256=DB),
            dict(die="QC", stage1="no", signed="yes", odb_sha256=DB), dict(die="QC", stage1="yes", signed="yes", odb_sha256="f" * 64),
            dict(die="HBM", stage1="yes", signed="yes", odb_sha256=DB), dict(die="HEAD", stage1="yes", signed="yes", odb_sha256=DB)]
    line = S.mdrc_waived_line(rows, lanes)
    assert line.startswith("MERGED-DRC WAIVED") and ": 2 (" in line and line.endswith("\n")
    assert S.mdrc_waived_line([], lanes) == ""


# ================= TOOLFIX-PR 12-22 follow-up (REVIEW-634-635)
def put_direct(lanes, text):
    (lanes / "COUNT-DIRECT.tsv").write_text(text)


# ---- (c) QC325: a waiver for a database whose INDEX record has no COUNT-DIRECT row needs the explicit +direct flag
def test_without_a_count_direct_row_or_the_flag_the_waiver_does_not_pass(lanes):
    p = put(lanes, row(), allow=allow_line(direct=None))
    assert G.load_gate_passed(p) == set() and G.load_waived(p) == set() and G.waived_rows(p) == []
    put_direct(lanes, "epyc10\t/srv/x/some_other_unit/signoff.json\n")                      # a COUNT-DIRECT row that names neither the record nor the database
    assert G.load_gate_passed(p) == set()
    for bad in ("direct", "+Direct", "+direct-ok", "yes", ""):
        p = put(lanes, row(), allow=allow_line(direct=bad))
        assert G.load_gate_passed(p) == set(), bad


def test_a_count_direct_row_naming_the_record_or_the_database_frees_it_and_the_flag_alone_does(lanes):
    p = put(lanes, row(), allow=allow_line(direct=None))
    put_direct(lanes, "epyc10\t/srv/x/signoff.json\t%s\n" % REC[:12])
    assert G.passed((DB,), G.load_gate_passed(p))                                          # the record id is named
    put_direct(lanes, "epyc10\t/srv/x/signoff.json\t%s\n" % DB[:12])
    assert G.passed((DB,), G.load_gate_passed(p))                                          # the database id is named
    put_direct(lanes, "# %s\n" % REC[:12])
    assert G.load_gate_passed(p) == set()                                                  # a comment line names nothing
    put_direct(lanes, "")
    p = put(lanes, row(), allow=allow_line())                                              # +direct: COORD accepts it without a row
    assert G.passed((DB,), G.load_gate_passed(p))


def test_the_queue_does_not_ask_for_the_direct_row(lanes):
    """the queue calls waived_in_force without a COUNT-DIRECT set: only the allowlist decides whether a WAIVED row is a verdict there"""
    rows = [r.rstrip("\n").split("\t") for r in [row()]]
    allow = G.parse_waiver_allow(allow_line(direct=None).splitlines())
    assert len(G.waived_in_force(rows, allow)) == 1 and G.waived_in_force(rows, allow, set()) == []
    assert len(G.waived_in_force(rows, allow, {REC[:12]})) == 1


def test_the_counter_gate_refuses_the_qc325_shape_without_a_direct_row(tmp_path, monkeypatch):
    index, rid = index_with(tmp_path, monkeypatch, "", None)
    lanes = tmp_path / "coord" / "lanes"
    (lanes / "MERGED-DRC.tsv").write_text(row(rec=rid))
    (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text(allow_line(rec12=rid[:12], direct=None))
    (lanes / "MDRC-WAIVER-RULED.tsv").write_text(ruled_of(allow_line()))
    assert "merged-layout DRC pass missing" in {r["element"]: w for r, w in CH.index_row_states(index)}["cbf_q00"]
    (lanes / "COUNT-DIRECT.tsv").write_text("epyc10\t/srv/q/signoff.json\t%s\n" % rid[:12])
    assert {r["element"]: w for r, w in CH.index_row_states(index)}["cbf_q00"] is None


# ---- (a) the measurement queue: only a waiver in force is a verdict
def test_the_queue_still_measures_a_database_whose_waived_row_is_not_in_force(tmp_path):
    import merged_drc_queue as Q
    from test_coregds_pack_retry import unit
    u = unit(tmp_path, "cbf_q00", DB)
    u["record"] = REC
    wrow = row().rstrip("\n").split("\t")
    allow = G.parse_waiver_allow(allow_line().splitlines())
    assert Q.pending([u], [wrow]) == [u]                                                   # no allowlist: the typed row decides nothing, measure
    assert Q.pending([u], [wrow], allow={}) == [u]
    assert Q.pending([u], [wrow], allow=G.parse_waiver_allow(allow_line(odb="d" * 64).splitlines())) == [u]     # another database
    assert Q.pending([u], [wrow], allow=G.parse_waiver_allow(allow_line(rec12="e" * 12).splitlines())) == [u]   # another record
    assert Q.pending([u], [wrow], allow=allow) == []                                       # in force: a verdict, not queued
    fail = row(verdict="FAIL").rstrip("\n").split("\t")
    assert Q.pending([u], [wrow, fail], allow=allow) == []                                  # the FAIL is a verdict of its own (as on main)


def test_the_queue_reads_the_hub_allowlist(monkeypatch):
    import merged_drc_queue as Q
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: allow_line())
    assert list(Q.hub_waiver_allow()) == [DB]
    assert "MDRC-WAIVER-ALLOW.tsv" in (Path(__file__).resolve().parent / "merged_drc_queue.py").read_text()


# ---- (d) the ten survivors of the review
def test_an_empty_or_short_record_column_never_passes(lanes):
    for rec in ("", "c" * 11, "c" * 12 + ""[:0]):
        p = put(lanes, row(rec=rec), allow=allow_line())
        if len(rec) == 12:
            assert G.passed((DB,), G.load_gate_passed(p))                                   # exactly the pinned prefix is enough (the pin is a prefix)
        else:
            assert G.load_gate_passed(p) == set(), repr(rec)


def test_the_record_alone_is_an_identity_of_the_waived_row(lanes):
    p = put(lanes, row(), allow=allow_line())
    gate = G.load_gate_passed(p)
    assert G.passed((REC,), gate) and G.passed(("x" * 64, REC), gate) and not G.passed(("x" * 64, "y" * 64), gate)


@pytest.mark.parametrize("odb", ["b" * 63, "b" * 65, "b", "B" * 64, "g" * 64])
def test_the_allowlist_database_is_exactly_64_lowercase_hex(lanes, odb):
    p = put(lanes, row(odb=odb), allow=allow_line(odb=odb))
    assert G.load_gate_passed(p) == set() and G.load_waiver_allow(lanes / "MDRC-WAIVER-ALLOW.tsv") == {}


def test_the_first_valid_allowlist_line_of_a_database_wins(lanes):
    first = allow_line(rec12="e" * 12)
    p = put(lanes, row(), allow=first + allow_line())                                       # the first line pins another record: the later one cannot widen it
    assert G.load_gate_passed(p) == set()
    p = put(lanes, row(rec="e" * 64), allow=first + allow_line())
    assert G.passed((DB,), G.load_gate_passed(p))
    p = put(lanes, row(), allow=allow_line(ref="owner said so") + allow_line())             # an INVALID first line is skipped: the first valid one is used
    assert G.passed((DB,), G.load_gate_passed(p))


def test_allowlist_fields_are_stripped_and_verdict_fields_are_not(lanes):
    p = put(lanes, row(), allow="\t".join([" " + DB, " cbf_q00 ", REF + " ", " COORD", " " + REC[:12] + " ", " +direct "]) + "\n")
    assert G.passed((DB,), G.load_gate_passed(p))                                           # a padded allowlist line is read
    p = put(lanes, row(verdict="WAIVED ") + row(verdict=" WAIVED"), allow=allow_line())
    assert G.load_gate_passed(p) == set()                                                   # a padded verdict is no WAIVED


@pytest.mark.parametrize("ref", ["OWNER 12-22x", "owner 12-22", "Owner 12-22", "OWNER 1-22", "OWNER 12-2", "OWNER12-22"])
def test_the_coord_ref_must_be_the_upper_case_owner_date_form(lanes, ref):
    p = put(lanes, row(), allow=allow_line(ref=ref))
    assert G.load_gate_passed(p) == set(), ref
    assert G.passed((DB,), G.load_gate_passed(put(lanes, row(), allow=allow_line(ref="OWNER 12-22"))))
    assert G.passed((DB,), G.load_gate_passed(put(lanes, row(), allow=allow_line(ref="OWNER 12-22: yes"))))


def test_an_upper_case_record_pin_is_refused(lanes):
    p = put(lanes, row(rec="C" * 64), allow=allow_line(rec12="C" * 12))
    assert G.load_gate_passed(p) == set()
    p = put(lanes, row(), allow=allow_line(rec12=REC[:12].upper()))
    assert G.load_gate_passed(p) == set()


# ---- (e) the publish line keys on the record id too, and splits per die
def test_the_publish_line_keys_on_the_record_id_and_splits_by_die(lanes):
    put(lanes, row(), allow=allow_line())
    rows = [dict(die="QC", stage1="yes", signed="yes", odb_sha256=DB, record=""),
            dict(die="QC", stage1="yes", signed="yes", odb_sha256="f" * 64, record=REC[:12]),         # another database, the waived RECORD (the gate credits it)
            dict(die="KV", stage1="yes", signed="yes", odb_sha256="f" * 64, record=REC),
            dict(die="KV", stage1="yes", signed="yes", odb_sha256="f" * 64, record="d" * 12),        # neither
            dict(die="S81", stage1="yes", signed="yes", odb_sha256="f" * 64, record="c" * 5)]       # a short id matches nothing
    line = S.mdrc_waived_line(rows, lanes)
    assert ": 3 (" in line and "KV 1" in line and "QC 2" in line and "S81" not in line, line
    one = S.mdrc_waived_line(rows[:1] + rows[3:4], lanes)
    assert ": 1 (QC 1)" in one


def test_the_publish_line_follows_the_count_direct_rule(lanes):
    put(lanes, row(), allow=allow_line(direct=None))
    assert S.mdrc_waived_line([dict(die="QC", stage1="yes", signed="yes", odb_sha256=DB, record=REC)], lanes) == ""
    put_direct(lanes, "epyc10\t/srv/signoff.json\t%s\n" % REC[:12])
    assert ": 1 (QC 1)" in S.mdrc_waived_line([dict(die="QC", stage1="yes", signed="yes", odb_sha256=DB, record=REC)], lanes)


# ---- the hub's flat copy: merged_drc_gate.py must stay copyable as one stdlib-only file
def test_merged_drc_gate_is_a_stdlib_only_flat_file():
    import ast
    tree = ast.parse((Path(__file__).resolve().parent / "merged_drc_gate.py").read_text())
    mods = {n.names[0].name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import)} | {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    assert mods <= set(sys.stdlib_module_names), sorted(mods - set(sys.stdlib_module_names))


def test_an_explicit_direct_path_is_the_one_read(lanes, tmp_path):
    p = put(lanes, row(), allow=allow_line(direct=None))
    other = tmp_path / "elsewhere.tsv"
    other.write_text("epyc10\t/srv/signoff.json\t%s\n" % REC[:12])
    assert G.load_gate_passed(p) == set()
    assert G.passed((DB,), G.load_gate_passed(p, direct_path=other)) and G.passed((DB,), G.load_waived(p, direct_path=other)) and len(G.waived_rows(p, direct_path=other)) == 1


def test_the_queue_main_passes_the_hub_allowlist_to_pending():
    """wiring (source text, as the repo's other main() wiring tests): the queue's main builds the todo list with the hub allowlist"""
    assert "pending(units, hub_rows(), reopen=reopened(holds), allow=hub_waiver_allow(), ruled=hub_waiver_ruled())" in (Path(__file__).resolve().parent / "merged_drc_queue.py").read_text()



# ---- R100 (2): the allowlist must be a subset of COORD's closed ruled list
def test_a_waiver_for_a_database_outside_the_ruled_list_passes_nothing(lanes):
    other = "d" * 64
    p = put(lanes, row(), allow=allow_line(), ruled=ruled_of(allow_line(odb=other)))               # the list rules ANOTHER database
    assert G.load_gate_passed(p) == set() and G.load_waived(p) == set() and G.waived_rows(p) == []
    p = put(lanes, row(), allow=allow_line(), ruled="")                                            # an empty list
    assert G.load_gate_passed(p) == set()
    p = put(lanes, row(), allow=allow_line(), ruled=ruled_of(allow_line()))
    assert G.passed((DB,), G.load_gate_passed(p))
    p = put(lanes, row(), allow=allow_line(), ruled=ruled_of(allow_line(odb=other) + allow_line()))   # a longer list that includes it
    assert G.passed((DB,), G.load_gate_passed(p))


def test_a_missing_ruled_file_rules_nothing(lanes):
    p = put(lanes, row(), allow=allow_line())
    (lanes / "MDRC-WAIVER-RULED.tsv").unlink()
    assert G.load_gate_passed(p) == set() and G.load_waiver_ruled(lanes / "MDRC-WAIVER-RULED.tsv") == set()


@pytest.mark.parametrize("line", ["# " + "b" * 64, "bbbb", "B" * 64, "b" * 63, "b" * 65, " " + "b" * 64 + "x", "g" * 64, ""])
def test_only_a_64_lower_hex_first_column_rules_a_database(line):
    assert G.parse_waiver_ruled([line + "\tQC\n"]) == (set() if not line.strip() == "b" * 64 else {"b" * 64})
    assert G.parse_waiver_ruled(["b" * 64 + "\tQC\n", "c" * 64 + "\n", "# x\n"]) == {"b" * 64, "c" * 64}


def test_the_queue_does_not_treat_an_unruled_waiver_as_a_verdict(tmp_path):
    import merged_drc_queue as Q
    from test_coregds_pack_retry import unit
    u = unit(tmp_path, "cbf_q00", DB)
    u["record"] = REC
    wrow = row().rstrip("\n").split("\t")
    allow = G.parse_waiver_allow(allow_line().splitlines())
    assert Q.pending([u], [wrow], allow=allow, ruled={DB}) == []                                   # ruled + allowlisted: a verdict
    assert Q.pending([u], [wrow], allow=allow, ruled=set()) == [u]                                 # not ruled: measured as before
    assert Q.pending([u], [wrow], allow=allow, ruled={"d" * 64}) == [u]
    assert "ruled=hub_waiver_ruled()" in (Path(__file__).resolve().parent / "merged_drc_queue.py").read_text()


def test_the_ruled_file_is_a_registered_count_input_and_ledger():
    import count_inputs
    import hub_coord
    assert "lanes/MDRC-WAIVER-RULED.tsv" in count_inputs.INPUTS and "MDRC-WAIVER-RULED.tsv" in hub_coord.OPTIONAL_LEDGERS


def test_the_ruled_match_is_the_whole_database_id_not_a_prefix_and_an_explicit_ruled_path_is_the_one_read(lanes, tmp_path):
    near = DB[:12] + "d" * 52                                                                      # the same first 12 hex, another database
    p = put(lanes, row(), allow=allow_line(), ruled=ruled_of(allow_line(odb=near)))
    assert G.load_gate_passed(p) == set()
    other = tmp_path / "elsewhere.tsv"
    other.write_text(ruled_of(allow_line()))
    p = put(lanes, row(), allow=allow_line(), ruled="")
    assert G.load_gate_passed(p) == set()
    assert G.passed((DB,), G.load_gate_passed(p, ruled_path=other)) and G.passed((DB,), G.load_waived(p, ruled_path=other)) and len(G.waived_rows(p, ruled_path=other)) == 1



# ---- COUNT-DIRECT THIRD column (REVIEW-637-638 item 6)
@pytest.mark.parametrize("text,names", [
    ("epyc10\t/srv/x/signoff.json\t%s\n" % REC[:12], True),
    ("epyc10\t/srv/x/signoff.json\t%s\n" % REC, True),                                            # a full 64-hex id
    ("epyc10\t/srv/x/signoff.json\tother %s, more\n" % REC[:12], True),                           # several ids in the column
    ("epyc10\t/srv/x/signoff.json\tabc\t%s\n" % REC[:12], False),                                # the id in the FOURTH column
    ("epyc10\t/srv/%s/signoff.json\n" % REC[:12], False),                                          # in the path (the old any-token rule)
    ("epyc10\t/srv/%s/signoff.json\tnothing\n" % REC[:12], False),
    ("%s\t/srv/x/signoff.json\t\n" % REC[:12], False),                                             # in the host column
    ("# epyc10\t/srv/x\t%s\n" % REC[:12], False),                                                  # a comment line
    ("epyc10\t/srv/x/signoff.json\t%s\n" % REC[:11], False),                                       # 11 hex
    ("epyc10\t/srv/x/signoff.json\tx%s\n" % REC[:12], False),                                       # glued to a longer token of other characters
    ("epyc10\t/srv/x/signoff.json\t%sg\n" % REC[:12], False),
    ("epyc10\t/srv/x/signoff.json\t%s\n" % REC[:12].upper(), False),                              # upper case
    ("", False)])
def test_only_the_third_column_of_a_count_direct_row_names_an_id(lanes, text, names):
    put_direct(lanes, text)
    assert (REC[:12] in G.direct_ids(lanes / "COUNT-DIRECT.tsv")) is names, text


def test_a_waiver_without_the_flag_passes_only_through_the_third_column(lanes):
    p = put(lanes, row(), allow=allow_line(direct=None))
    put_direct(lanes, "epyc10\t/srv/%s/signoff.json\n" % REC[:12])
    assert G.load_gate_passed(p) == set()                                                       # the id only in the path: no row names it
    put_direct(lanes, "epyc10\t/srv/x/signoff.json\t%s\n" % DB[:12])
    assert G.passed((DB,), G.load_gate_passed(p))                                               # the database id in the third column
    put_direct(lanes, "epyc10\t/srv/x/signoff.json\n")
    assert G.load_gate_passed(p) == set()


# ---- a 64-hex value anywhere but the FIRST column never rules a database
@pytest.mark.parametrize("line", ["QC\t" + "b" * 64, "note\tx\t" + "b" * 64, "\t" + "b" * 64, "- " + "b" * 64, "x " + "b" * 64 + "\tQC", "QC parent " + "b" * 64])
def test_a_64_hex_outside_the_first_column_cannot_rule_a_database(lanes, line):
    line = line.replace("b" * 64, DB)
    assert G.parse_waiver_ruled([line + "\n"]) == set()
    p = put(lanes, row(), allow=allow_line(), ruled=line + "\n")                                   # the ruled file names DB, but not in column 1
    assert G.load_gate_passed(p) == set() and G.load_waived(p) == set() and G.waived_rows(p) == []


def test_the_db_in_a_later_column_of_the_ruled_file_does_not_rule_it(lanes):
    text = "# odb\tdie\tnote\n" + "e" * 64 + "\tQC\t" + DB + "\n"
    p = put(lanes, row(), allow=allow_line(), ruled="")
    (lanes / "MDRC-WAIVER-RULED.tsv").write_text(text)
    assert G.load_gate_passed(p) == set()
    (lanes / "MDRC-WAIVER-RULED.tsv").write_text(DB + "\tQC\n")
    assert G.passed((DB,), G.load_gate_passed(p))
