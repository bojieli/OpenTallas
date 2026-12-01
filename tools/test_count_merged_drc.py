import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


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


def test_any_plan_row_waits_for_a_pass():
    C = load("count_hourly")
    f = ["s81", "x", "t", "", "/db", "/rtx", "1", "odsha", "p", "/m/signoff.json", "ARCHIVED-BOTH", ""]
    new = {"agidock_signoffs": {"/m/signoff.json": rec("2026-12-01T00:00:00")}}
    assert C.merged_drc_pending(new, f, set())
    assert not C.merged_drc_pending(new, f, {"odsha"})
    assert not C.merged_drc_pending({"agidock_signoffs": {"/m/signoff.json": rec("2026-11-01T00:00:00")}}, f, set())
    assert not C.merged_drc_pending({}, f, set())


def test_any_plan_uses_utc_for_merged_drc_cutoff():
    C = load("count_hourly")
    row = ["s81", "x", "t", "", "/db", "/rtx", "1", "odsha", "p", "/m/signoff.json", "ARCHIVED-BOTH", ""]
    before = {"agidock_signoffs": {"/m/signoff.json": rec("2026-11-30T01:29:59-08:00")}}
    after = {"agidock_signoffs": {"/m/signoff.json": rec("2026-11-30T01:53:03-08:00")}}
    assert not C.merged_drc_pending(before, row, set())
    assert C.merged_drc_pending(after, row, set())
    assert not C.merged_drc_pending(after, row, {"odsha"})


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
