"""TOOLFIX-K 12-21 (R98 Y98): the rtx pull sends the receipt that makes the hub write the AGIdock INDEX row BEFORE the bulk copy; the bulk copy is resumable, bounded, and a unit whose bulk
is unfinished stays pending on the hub (bulk_pending) until a later pass finishes it.  Real rtx_pull / pull_unit / copy_bulk over the local ssh shim of the #600 pull tests."""
import hashlib
import json
import os
import stat
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
from test_auto_export_kit_binding_pull_1221 import pull, sha  # noqa: E402,F401


def inbox(home):
    f = Path(home) / ".local/state/ot-auto-export/rtx_done.jsonl"
    return [json.loads(x) for x in f.read_text().splitlines()] if f.exists() else []


# ---- the receipt goes out before the bulk copy
def test_the_receipt_is_on_the_hub_before_the_bulk_copy_starts(tmp_path, monkeypatch):
    seen = []

    def hook(home, rtx):
        seen.append((inbox(home), "u1" in (rtx / "INDEX.tsv").read_text()))
    r = pull(tmp_path, monkeypatch, bulk_hook=hook)
    assert seen and seen[0][1] is True                                                   # the rtx INDEX row is written at the first bulk call
    first = seen[0][0]
    assert len(first) == 1 and first[0]["ok"] and "6_final.odb" in first[0]["bulk_left"]   # the receipt was already SENT, naming the bulk to come
    assert r["odb_ok"] and r["receipts"][-1].get("bulk_done") is True


def test_a_failing_bulk_never_withdraws_the_receipt_and_reports_what_is_left(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, copy_bulk_stub=lambda *a, **k: "stalled 600 s (6_final.odb kept at 5 bytes)")
    assert r["row"] and r["receipts"][0]["ok"] and "bulk_left" in r["receipts"][0]
    last = r["receipts"][-1]
    assert last["ok"] and "6_final.odb" in last["bulk_left"] and "bulk_done" not in last and "bulk_lost" not in last
    assert any("FAILED (record kept, row counted)" in s for s in r["said"])


def test_a_bulk_that_raises_is_still_a_sent_receipt(tmp_path, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("tar died")
    r = pull(tmp_path, monkeypatch, copy_bulk_stub=boom)
    assert r["row"] and len(r["receipts"]) >= 1 and r["receipts"][0]["ok"]


def test_a_hub_that_cannot_take_the_receipt_keeps_it_queued_and_the_bulk_goes_on(tmp_path, monkeypatch):
    sent = []
    monkeypatch.setattr(AE, "send_receipts", lambda hub, reports: sent.append(len(reports)))      # the hub is down: send_receipts leaves the list as it is
    r = pull(tmp_path, monkeypatch)
    assert max(sent) >= 1 and r["row"] and r["odb_ok"]                                          # the receipt waited in the list, the copy did not wait for the hub


# ---- a unit the hub still lists with bulk_pending is resumed, not skipped
def test_a_pending_bulk_of_an_already_indexed_unit_is_resumed_and_reported_done(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb", "6_final.def"]))
    assert r["odb_ok"] and {"6_final.odb", "6_final.def"} <= set(r["have"])
    assert r["receipts"][-1]["bulk_done"] is True and len(r["receipts"]) == 1                      # no second INDEX row, one receipt
    assert any("resumes: 2 file(s) pending" in s for s in r["said"])


def test_without_bulk_pending_an_indexed_unit_is_skipped_as_before(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, pre_indexed=True)
    assert not r["odb_ok"] and r["receipts"][0].get("note") == "already in rtx INDEX" and r["calls"] == []


def test_a_pending_bulk_whose_source_is_gone_is_reported_lost(tmp_path, monkeypatch):
    def gone(kit, base, sod):
        (base / "6_final.odb").unlink()
        (base / "6_final.def").unlink()
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]), after_hash=gone)
    last = r["receipts"][-1]
    assert last["ok"] and last["bulk_lost"] == ["6_final.odb"] and "bulk_done" not in last and any("LOST" in s for s in r["said"])


def test_a_partial_pass_reports_what_is_left_for_the_next_pass(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "RTX_BULK_BUDGET_S", -1.0)                                             # a pass with no budget left: the files stay for the next one
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]))
    assert r["receipts"][-1]["bulk_left"] == ["6_final.odb"] and not r["odb_ok"]


# ---- copy_bulk: resumable and bounded (real ssh shim, real files)
@pytest.fixture
def shim(tmp_path, monkeypatch):
    log = tmp_path / "shim.log"
    s = tmp_path / "ssh.sh"
    s.write_text('#!/bin/sh\nshift\nprintf "%s\\n" "$1" >> ' + str(log) + '\nexec sh -c "$1"\n')
    s.chmod(s.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setattr(AE, "SSH", [str(s)])
    return log


def src_file(tmp_path, size=3_000_000):
    d = tmp_path / "src"
    d.mkdir(exist_ok=True)
    f = d / "6_final.odb"
    f.write_bytes(os.urandom(size))
    dest = tmp_path / "dest"
    dest.mkdir(exist_ok=True)
    return d, f, dest, sha(f)


def test_a_part_resumes_where_it_stopped_and_only_the_rest_is_streamed(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path)
    (dest / "6_final.odb.rtxpart").write_bytes(f.read_bytes()[:1_000_000])                       # a pass that was cut after 1 MB
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == ""
    assert (dest / "6_final.odb").read_bytes() == f.read_bytes() and not (dest / "6_final.odb.rtxpart").exists()
    assert "tail -c +1000001 " in shim.read_text()                                                  # the source was asked for the rest only


def test_a_bad_part_is_dropped_and_the_next_try_starts_clean(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path)
    (dest / "6_final.odb.rtxpart").write_bytes(b"garbage" * 1000)
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), tries=1, shas={"6_final.odb": h})
    assert "sha mismatch" in err and not (dest / "6_final.odb.rtxpart").exists() and not (dest / "6_final.odb").exists()
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == "" and sha(dest / "6_final.odb") == h


def test_a_complete_file_is_not_streamed_again(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 200_000)
    (dest / "6_final.odb").write_bytes(f.read_bytes())
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == "" and not shim.exists()


def test_a_truncated_file_of_an_old_tar_stream_is_replaced(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 400_000)
    (dest / "6_final.odb").write_bytes(f.read_bytes()[:1000])
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == "" and sha(dest / "6_final.odb") == h


def test_the_unit_budget_stops_the_copy_and_keeps_the_part(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 400_000)
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}, budget_s=-1)
    assert err.startswith("budget") and not (dest / "6_final.odb").exists()


def test_a_silent_stream_is_killed_after_the_stall_timeout(tmp_path, shim, monkeypatch):
    d = tmp_path / "src"
    d.mkdir()
    os.mkfifo(d / "6_final.odb")                                                                   # a source that never writes
    dest = tmp_path / "dest"
    dest.mkdir()
    monkeypatch.setattr(AE, "RTX_BULK_STALL_S", 1.0)
    t0 = time.time()
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": "0" * 64}, budget_s=20)      # a small budget: without the stall rule the test ends red in 20 s, not hangs
    assert err.startswith("stalled") and time.time() - t0 < 15
    import subprocess as sp_
    assert sp_.run(["pgrep", "-f", str(d / "6_final.odb")], capture_output=True, text=True).stdout.strip() == ""        # no orphan tail behind the killed ssh


def test_a_file_without_a_known_sha_a_kit_binding_file_is_copied_as_it_is(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 1000)
    (d / "config.mk").write_text("edited since the hash\n")
    assert AE.copy_bulk("h", str(d), ["config.mk"], str(dest), shas={}) == "" and (dest / "config.mk").read_text() == "edited since the hash\n"


# ---- the hub side: receipts keep a unit pending until its bulk is done
def unit_done(**kw):
    return dict(state="done", die="d", unit="u1", odb_sha="a" * 64, files=[["/k", "6_final.odb"]], shas={"6_final.odb": "b" * 64}, host="h", **kw)


def test_a_receipt_with_bulk_left_keeps_the_unit_pending_and_counts_the_pass():
    u = unit_done()
    AE.apply_bulk_receipt(u, dict(ok=True, bulk_left=["6_final.odb"]), count=False)          # the receipt that made the row
    assert u["bulk_pending"] == ["6_final.odb"] and u.get("bulk_tries", 0) == 0
    AE.apply_bulk_receipt(u, dict(ok=True, bulk_left=["6_final.odb"]))
    assert u["bulk_pending"] == ["6_final.odb"] and u["bulk_tries"] == 1


def test_bulk_done_and_bulk_lost_clear_the_pending_state_and_old_receipts_change_nothing():
    u = unit_done(bulk_pending=["6_final.odb"])
    AE.apply_bulk_receipt(u, dict(ok=True, record_row=False))
    assert u["bulk_pending"] == ["6_final.odb"]                                              # a receipt of an older pull
    AE.apply_bulk_receipt(u, dict(ok=True, bulk_done=True))
    assert "bulk_pending" not in u
    u = unit_done(bulk_pending=["6_final.odb"])
    AE.apply_bulk_receipt(u, dict(ok=True, bulk_lost=["6_final.odb"]))
    assert "bulk_pending" not in u and u["bulk_lost"] == ["6_final.odb"]


def test_the_hub_gives_the_bulk_up_after_the_try_limit(monkeypatch):
    monkeypatch.setattr(AE, "say", lambda *a: None)
    u = unit_done()
    for _ in range(AE.RTX_BULK_TRIES):
        AE.apply_bulk_receipt(u, dict(ok=True, bulk_left=["6_final.odb"]))
    assert "bulk_pending" not in u and u["bulk_lost"] == ["6_final.odb"]


def test_a_done_unit_with_bulk_pending_stays_in_pending_rtx_json(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    AE.save_ledger({"units": {"a": unit_done(bulk_pending=["6_final.odb"]), "b": unit_done()}})
    pend = json.loads((tmp_path / "pending_rtx.json").read_text())
    assert [p["key"] for p in pend] == ["a"] and pend[0]["bulk_pending"] == ["6_final.odb"] and pend[0]["mode"] == "host"


def test_finish_turns_the_first_receipt_into_a_done_unit_that_stays_pending_for_its_bulk(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    monkeypatch.setattr(AE, "say", lambda *a: None)
    monkeypatch.setattr(AE, "append_agi_index", lambda *a, **k: True)
    monkeypatch.setattr(AE, "index_row", lambda u: "row")
    u = unit_done()
    u.update(state="meta", record="r" * 64)
    L = {"units": {"k1": u}}
    (tmp_path / "rtx_done.jsonl").write_text(json.dumps(dict(key="k1", ok=True, bulk_left=["6_final.odb"])) + "\n")
    try:
        AE.finish(L, set())
    except Exception:                                   # the post-processing after the ledger (spool cleanup, post lines) needs hosts: only the ledger change matters here
        pass
    assert L["units"]["k1"]["state"] == "done" and L["units"]["k1"]["bulk_pending"] == ["6_final.odb"]
    assert json.loads((tmp_path / "pending_rtx.json").read_text())[0]["key"] == "k1"


def run_finish(tmp_path, monkeypatch, L, *receipts):
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    monkeypatch.setattr(AE, "say", lambda *a: None)
    monkeypatch.setattr(AE, "append_agi_index", lambda *a, **k: True)
    monkeypatch.setattr(AE, "index_row", lambda u: "row")
    (tmp_path / "rtx_done.jsonl").write_text("".join(json.dumps(x) + "\n" for x in receipts))
    try:
        AE.finish(L, set())
    except Exception:                                   # the post-processing after the ledger (spool cleanup, post lines) needs hosts: only the ledger change matters here
        pass


def test_the_first_receipt_does_not_count_as_a_failed_pass(tmp_path, monkeypatch):
    u = unit_done()
    u.update(state="meta", record="r" * 64)
    L = {"units": {"k1": u}}
    run_finish(tmp_path, monkeypatch, L, dict(key="k1", ok=True, bulk_left=["6_final.odb"]))
    assert L["units"]["k1"]["bulk_pending"] == ["6_final.odb"] and L["units"]["k1"].get("bulk_tries", 0) == 0


def test_finish_applies_the_bulk_receipts_of_an_already_done_unit(tmp_path, monkeypatch):
    L = {"units": {"k1": unit_done(bulk_pending=["6_final.odb"])}}
    run_finish(tmp_path, monkeypatch, L, dict(key="k1", ok=True, bulk_left=["6_final.odb"]))
    assert L["units"]["k1"]["bulk_pending"] == ["6_final.odb"] and L["units"]["k1"]["bulk_tries"] == 1          # a failed pass counts
    (tmp_path / "rtx_done.jsonl.inflight").unlink(missing_ok=True)
    run_finish(tmp_path, monkeypatch, L, dict(key="k1", ok=True, bulk_done=True))
    assert "bulk_pending" not in L["units"]["k1"]
    assert not json.loads((tmp_path / "pending_rtx.json").read_text())                                      # the unit left pending_rtx.json
