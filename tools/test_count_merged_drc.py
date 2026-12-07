import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def row_state(tmp_path, listing, row):
    """why the unified counter (index_row_states) does not count this one INDEX row, or None"""
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
    (tmp_path / "lanes").mkdir(exist_ok=True)
    idx = tmp_path / "i.json"
    idx.write_text(json.dumps(dict(listing, agidock_index_tsv=head + "\n" + "\t".join(row))))
    C = load("count_hourly")
    C.COORD, C.STATE, C.HOME = tmp_path, tmp_path, tmp_path
    C.revoked_odb_shas = lambda coord: set()
    C.index_record_counts = lambda listing, row: True
    if (tmp_path / "pass").exists():
        C.merged_drc_gate.load_passed = lambda path: {"odsha", "odbA"}
    return [why for _, why in C.index_row_states(idx)][0]


MISSING = "merged-layout DRC pass missing (latest verdict of this database)"


def rec(generated, lib="ot_nhb_zh"):
    return {"generated": generated, "verdict": "SIGNED", "corners": {"tt": {"macro_libs": ["/k/%s_tt.lib" % lib]}}}


def test_current_plan_record_waits_for_a_pass():
    P = load("release_tree_plan")
    r = dict(path="/k/signoff/signoff.json", scan_host="h", mgd_need="abc")
    kept, gone = P.split_mgd([r, dict(path="/o/signoff.json", scan_host="h")], set())
    assert len(kept) == 1 and gone[0]["retired"].startswith("MERGED-DRC-PENDING")
    assert P.split_mgd([r], {"abc"})[0] and P.split_mgd([r], {"h:/k/signoff/"})[0]
    assert "def mgd_needed" in P.SCAN_PY
    compile(P.SCAN_PY, "scan", "exec")


def test_any_plan_row_waits_for_a_pass(tmp_path):
    f = ["s81", "x", "t", "", "/db", "/rtx", "1", "odsha", "p", "/m/signoff.json", "ARCHIVED-BOTH", ""]
    new = {"agidock_signoffs": {"/m/signoff.json": rec("2026-12-01T00:00:00")}}
    assert row_state(tmp_path, new, f) == MISSING
    assert row_state(tmp_path, {"agidock_signoffs": {"/m/signoff.json": rec("2026-11-01T00:00:00")}}, f) is None
    (tmp_path / "pass").write_text("")
    assert row_state(tmp_path, new, f) is None


def test_any_plan_uses_utc_for_merged_drc_cutoff(tmp_path):
    row = ["s81", "x", "t", "", "/db", "/rtx", "1", "odsha", "p", "/m/signoff.json", "ARCHIVED-BOTH", ""]
    before = {"agidock_signoffs": {"/m/signoff.json": rec("2026-11-30T01:29:59-08:00")}}
    after = {"agidock_signoffs": {"/m/signoff.json": rec("2026-11-30T01:53:03-08:00")}}
    assert row_state(tmp_path, before, row) is None
    assert row_state(tmp_path, after, row) == MISSING
    (tmp_path / "pass").write_text("")
    assert row_state(tmp_path, after, row) is None


def test_failed_database_is_held_in_every_directory(tmp_path):
    P = load("release_tree_plan")
    G = load("merged_drc_gate")
    v = tmp_path / "MERGED-DRC.tsv"
    v.write_text("bad\trec\t-\ts81_head\tx\tFAIL\t585 markers\t2026-11-30\n")
    failed = G.load_failed(v)
    recs = [dict(path="/a/signoff/signoff.json", scan_host="h", odb_sha="bad"), dict(path="/b/signoff.json", scan_host="h", odb_sha="good"),
            dict(path="/c/signoff.json", scan_host="h")]
    kept, gone = P.split_mgd(recs, set(), failed)
    assert [r["path"] for r in kept] == ["/b/signoff.json", "/c/signoff.json"] and gone[0]["retired"].startswith("KNOWN-DEFECT")


def test_stored_records_carry_the_merged_drc_need():
    S = load("signed_store")
    new, old = rec("2026-12-01T00:30:20-08:00"), rec("2026-11-29T00:00:00")
    entry = lambda r: dict(id="sha", generated=r["generated"], signoff_json=S.blob(r))
    assert S.stored_mgd_need(entry(new)) == "sha"
    assert S.stored_mgd_need(entry(old)) is None
    assert S.stored_mgd_need(entry(rec("2026-12-01T00:00:00", "ot_sram_1r1w_32x64_m1"))) is None


def test_a_pass_of_the_database_covers_its_later_records():
    P = load("release_tree_plan")
    r = dict(path="/c/signoff_final/signoff.json", scan_host="h", mgd_need="newrec", odb_sha="odb1")
    assert P.split_mgd([r], {"odb1"})[0] and not P.split_mgd([r], {"odb2"})[0]
