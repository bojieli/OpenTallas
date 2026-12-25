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


def test_a_malformed_record_body_is_not_readable_and_never_crashes(lanes):
    rows = [r("a", rec="1", db="1"), r("b", rec="2", db="2"), r("c", rec="3", db="3"), r("d", rec="4", db="4")]
    bodies = {sha("1"): {"corners": [1, 2]}, sha("2"): {"corners": {"tt": {"macro_libs": 5}}}, sha("3"): {"corners": {"tt": None}}, sha("4"): HARD}
    out = line(rows, lanes, bodies)
    assert "UNKNOWN (at least 1) with hard" in out and "2 proven records not readable here" in out and "1 proven records carry no macro data" in out, out

    def boom(rid):
        raise RuntimeError("cache broke")
    assert "1 proven records not readable here" in S.mdrc_hard_unproved_line([r("a", rec="1")], lanes, record_of=boom, proven=lambda x: True)


# ---- the real reader: count_hourly.STATE/tier_record_cache/<record>.json.gz, hash-checked
def put_cache(state, body_bytes, name=None):
    import gzip
    import hashlib
    rid = hashlib.sha256(body_bytes).hexdigest()
    d = state / "tier_record_cache"
    d.mkdir(parents=True, exist_ok=True)
    (d / ((name or rid) + ".json.gz")).write_bytes(gzip.compress(body_bytes))
    return rid


def test_the_real_tier_record_reader(tmp_path, monkeypatch):
    import json
    import count_hourly
    monkeypatch.setattr(count_hourly, "STATE", tmp_path)
    good = json.dumps(HARD).encode()
    rid = put_cache(tmp_path, good)
    assert S._tier_record(rid) == HARD                                          # the right path and name are read
    assert S._tier_record("f" * 64) is None                                     # no such file
    put_cache(tmp_path, good, name="e" * 64)                                    # a body under another record's name: the hash check refuses it
    assert S._tier_record("e" * 64) is None
    arr = put_cache(tmp_path, b"[1, 2]")                                        # valid JSON that is not an object
    assert S._tier_record(arr) is None
    bad = put_cache(tmp_path, b"{not json")                                     # unparsable
    assert S._tier_record(bad) is None
    (tmp_path / "tier_record_cache" / (("d" * 64) + ".json.gz")).write_bytes(b"not gzip")
    assert S._tier_record("d" * 64) is None                                     # a corrupt file: not readable, no exception
    monkeypatch.setattr(count_hourly, "STATE", None)                            # a broken state path raises TypeError, not OSError: still not readable
    assert S._tier_record(rid) is None


def test_the_full_publish_survives_a_malformed_cached_record_and_prints_the_line(tmp_path, monkeypatch):
    import json
    import count_hourly
    import tally_marks
    from test_stage1_tally import CACHE, item, seed_required_ledgers
    monkeypatch.setattr(count_hourly, "STATE", tmp_path / "state")
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    qc = json.loads(json.dumps(CACHE))
    qc["plans"]["pq"] = {"die": "qwen_compute", "plan_types": {"qc_x": None}, "signed_types": {"qc_x": []}, "abutment_credited": {}, "designs": {"qc_x": {"module": "qc_x"}}, "signed_designs": {}}
    cache.write_text(json.dumps(qc))
    rid = put_cache(tmp_path / "state", json.dumps({"corners": [1]}).encode())      # corners as a list: mgd_hard_macros would raise
    monkeypatch.setattr(tally_marks, "drc_state", lambda row: "proven")
    S.write([item("qc_x", die="qwen_compute", odb_sha256="b" * 64, record=rid)], cache, tmp_path, "now")
    text = (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()
    lines = [ln for ln in text.splitlines() if ln.startswith("OF THE PROVEN")]
    assert len(lines) == 1 and "UNKNOWN (at least 0) with hard" in lines[0] and "1 proven records not readable here" in lines[0], text
