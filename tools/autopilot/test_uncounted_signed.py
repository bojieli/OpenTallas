"""FABLE-FLOW-0000 F7: signed-but-uncounted rows alert after 2 h, naming the missing gate."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uncounted_signed as US  # noqa: E402

REVOKED = ("# header\n"
           "head\thd_turn_a\tsha256:c7\tmeasured real-parent FAIL\t2026-11-03 23:2x PST\n"
           "s81\tslice_station__t52\tsha256:69\tPENDING-LEC: signed 11-21 by the R-MINIMAL chain, routed LEC never run\t2026-11-21 PST\n")
CACHE = {"plans": {"qwen_compute/plan_of_record/p.json": {"die": "qwen_compute", "pending_archive_types": {
    "sle_hc0__cl92": ["epyc7:/srv/x/signoff/signoff.json SIGNED-NO-TAG"],
    "slw_hc3__clccfc3e6b__pvcca9ff41": ["epyc2:/srv/x/signoff_eco_1795305239091771775/signoff.json src eb1e flow f"]}}}}


def test_revoked_pending_rows_name_the_gate():
    rows = US.rows_from_revoked(REVOKED)
    assert [(r["name"], r["gate"]) for r in rows] == [("slice_station__t52", "LEC")]       # a real revocation is not "pending"
    assert rows[0]["t"] == time.mktime(time.strptime("2026-11-21 00:00", "%Y-%m-%d %H:%M"))


def test_cache_pending_archive_rows():
    rows = {r["name"]: r for r in US.rows_from_cache(CACHE)}
    assert rows["sle_hc0__cl92"]["gate"].startswith("flow tag")
    assert rows["slw_hc3__clccfc3e6b__pvcca9ff41"]["gate"].startswith("archive key")
    assert abs(rows["slw_hc3__clccfc3e6b__pvcca9ff41"]["t"] - 1795305239.09) < 1


def test_spool_set_aside_skips_canaries(tmp_path):
    (tmp_path / "a.json").write_text(json.dumps({"die": "qwen_kvsys", "name": "hub_x"}))
    (tmp_path / "a.json.reason").write_text(json.dumps({"reason": "rtx-pro export error: no space"}))
    (tmp_path / "b.json").write_text("{}")
    (tmp_path / "b.json.reason").write_text(json.dumps({"reason": "canary / test run, not a sign-off of record: /x"}))
    rows = US.rows_from_spool(tmp_path)
    assert [(r["die"], r["name"], r["gate"]) for r in rows] == [("qwen_kvsys", "hub_x", "export")]


def test_credited_replacement_and_done_export_are_not_alerted(tmp_path):
    rev = REVOKED + "qwen_compute\tsle_st_b_v2__cl14\tsha256:bf\tPENDING-LEC: never run\t2026-11-21 PST\n"
    cache = {"credited": [{"die": "qwen_compute", "name": "sle_st_b_v2__cl14", "ruling": "replaces revoked c7ce"}]}
    assert [r["name"] for r in US.rows_from_revoked(rev)] == ["slice_station__t52", "sle_st_b_v2__cl14"]
    assert [r["name"] for r in US.rows_from_revoked(rev, US.credited_names(cache))] == ["slice_station__t52"]
    (tmp_path / "a.json").write_text(json.dumps({"die": "qwen_kvsys", "name": "dp_kv3_hroot", "record": "935f"}))
    (tmp_path / "a.json.reason").write_text(json.dumps({"reason": "exported, rtx-pro has not verified it (spool age 2.2 h): /x"}))
    (tmp_path / "b.json").write_text(json.dumps({"die": "qwen_kvsys", "name": "hub_x", "record": "77aa"}))
    (tmp_path / "b.json.reason").write_text(json.dumps({"reason": "rtx-pro export error: no space"}))
    ledger = {"units": {"h:/a.odb": {"record": "935f", "state": "done"}, "h:/b.odb": {"record": "77aa", "state": "meta"}}}
    assert [r["name"] for r in US.rows_from_spool(tmp_path)] == ["dp_kv3_hroot", "hub_x"]
    assert [r["name"] for r in US.rows_from_spool(tmp_path, US.done_records(ledger))] == ["hub_x"]


def test_judge_alerts_once_after_two_hours_and_rearms():
    st = {}
    rows = [dict(die="s81", name="t52", gate="LEC", evidence="e", t=None)]
    due, new = US.judge(rows, st, 1000.0)
    assert due == [] and new == []                                   # first sight, no time named: clock starts now
    due, new = US.judge(rows, st, 1000.0 + 2.1 * 3600)
    assert [d["name"] for d in due] == ["t52"] and len(new) == 1 and due[0]["age_h"] == 2.1
    due, new = US.judge(rows, st, 1000.0 + 3 * 3600)
    assert len(due) == 1 and new == []                                # alerted once
    US.judge([], st, 1000.0 + 4 * 3600)                               # counted: state cleared
    assert st["alerted"] == {} and st["seen"] == {}
    due, new = US.judge([dict(rows[0], t=0.5)], st, 1000.0 + 5 * 3600)   # a named old time counts at once
    assert len(new) == 1


def test_render():
    out = US.render([dict(die="s81", name="t52", gate="LEC", age_h=20.7, evidence="PENDING-LEC")], 0)
    assert "| s81 | t52 | LEC | 20.7 h |" in out


def test_prescreen_drops_rejudged_not_signed_and_lec_not_eq_keeps_unreadable():
    import json as _j
    import uncounted_signed as u
    ev = "SIGNED-NO-TAG /srv/opentallas-scratch2/claude/x/kit/signoff/signoff.json"
    row = {"evidence": ev}
    assert u.prescreen(row, read=lambda p: _j.dumps({"verdict": "LOCAL_PASS_NEEDS_PARENT"}))[0] is False
    assert u.prescreen(row, read=lambda p: _j.dumps({"verdict": "SIGNED", "lec": "NOT-EQ"}))[0] is False
    assert u.prescreen(row, read=lambda p: _j.dumps({"verdict": "SIGNED", "lec": "EQ"}))[0] is True
    assert u.prescreen(row, read=lambda p: (_ for _ in ()).throw(OSError("no")))[0] is True
    assert u.prescreen({"evidence": "no path here"})[0] is True


def test_retired_strap_evidence_alias_row_is_flagged():
    cache = {"plans": {"h/p": {"die": "s81_head", "plan_types": ["hd_lep0N_w", "hd_mesh"], "signed_types": {"hd_mesh": ["x"]}}},
             "retired_records": [{"name": "dp_hd_lep0N_w", "retired_type": "hd_lep0N_w", "generated": "2026-12-01T00:30:20-08:00",
                                  "retired": "STRAP-EVIDENCE no count_strap_evidence.json read for kit epyc13:/k"},
                                 {"name": "dp_hd_mesh", "retired": "STRAP-EVIDENCE x"}]}
    rows = US.rows_from_retired(cache)
    assert [(r["die"], r["name"], r["gate"][:5]) for r in rows] == [("s81_head", "hd_lep0N_w", "strap")] and rows[0]["t"]
    alias = US.alias_map("s81_head\thd_lep0N_w_part\thd_lep0N_w\tnote\n")
    cache["retired_records"][0].pop("retired_type"); cache["retired_records"][0]["name"] = "hd_lep0N_w_part"
    assert len(US.rows_from_retired(cache, alias)) == 1


def test_failed_merged_drc_is_not_shown_as_pending():
    import uncounted_signed as us
    rows = [dict(die="s81", name="col_x", gate="merged-GDS DRC", evidence="retired record col_x: MERGED-DRC-PENDING", t=None),
            dict(die="s81", name="col_y", gate="merged-GDS DRC", evidence="e", t=None)]
    md = "o\trec1234567890\tp\ts81\tcol_x\tFAIL\t1741 new markers\t2026-12-03\n" \
         "o\tr2\tp\ts81\tcol_y\tFAIL\tm\t2026-12-03\no\tr3\tp\ts81\tcol_y\tPASS\t\t2026-12-04\n"
    us.mark_merged_fail(rows, md)
    assert rows[0]["gate"].startswith("merged-GDS DRC FAILED") and "1741" in rows[0]["evidence"]
    assert rows[1]["gate"] == "merged-GDS DRC"
