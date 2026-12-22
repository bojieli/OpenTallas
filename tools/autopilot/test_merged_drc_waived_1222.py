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


def allow_line(odb=DB, unit="cbf_q00", ref=REF, by="COORD", rec12=REC[:12]):
    return "\t".join([odb, unit, ref, by, rec12]) + "\n"


@pytest.fixture
def lanes(tmp_path):
    d = tmp_path / "lanes"
    d.mkdir()
    return d


def put(lanes, rows="", allow=None):
    (lanes / "MERGED-DRC.tsv").write_text("# odb\trecord\tdir\tdie\telement\tverdict\tdetail\tdate\n" + rows)
    if allow is not None:
        (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text("# odb\tunit\tcoord_ref\tregistered_by\trecord12\n" + allow)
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
