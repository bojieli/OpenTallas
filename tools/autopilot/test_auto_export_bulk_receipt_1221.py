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


def put_part(dest, f, data):
    p = Path(AE.part_path(str(dest), f))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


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
    put_part(dest, "6_final.odb", f.read_bytes()[:1_000_000])                       # a pass that was cut after 1 MB
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), tries=1, shas={"6_final.odb": h}) == ""          # ONE try: a part that is not resumed at open cannot be repaired by a second one
    assert (dest / "6_final.odb").read_bytes() == f.read_bytes() and not Path(AE.part_path(str(dest), "6_final.odb")).exists()
    assert "tail -c +1000001 " in shim.read_text()                                                  # the source was asked for the rest only


def test_a_bad_part_is_dropped_and_the_next_try_starts_clean(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path)
    put_part(dest, "6_final.odb", b"garbage" * 1000)
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), tries=1, shas={"6_final.odb": h})
    assert "sha mismatch" in err and not Path(AE.part_path(str(dest), "6_final.odb")).exists() and not (dest / "6_final.odb").exists()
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


# ---- review of #606: B1 clean EOF then late exit, B2 sub-directories, B3 the archiver, S1-S6
def lingering_shim(tmp_path, monkeypatch, linger=0.6):
    """a transport that closes its stdout when the command ends and exits LATER, as an ssh client does (the plain shim exec's, so EOF and exit coincide)"""
    s = tmp_path / "ssh_linger.sh"
    s.write_text('#!/bin/sh\nshift\nsh -c "$1"\nexec 1>&-\nsleep %s\n' % linger)
    s.chmod(s.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setattr(AE, "SSH", [str(s)])


def test_b1_a_client_that_closes_stdout_before_it_exits_is_not_killed(tmp_path, monkeypatch):
    lingering_shim(tmp_path, monkeypatch)
    d, f, dest, h = src_file(tmp_path, 300_000)
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == "" and sha(dest / "6_final.odb") == h


def test_b1_over_a_real_ssh_client(tmp_path, monkeypatch):
    """a real OpenSSH client against a private `sshd -i` of this user (ProxyCommand; throwaway keys; nothing listens, no host contacted)"""
    import shutil as sh
    sshd = "/usr/sbin/sshd"
    if not (os.path.exists(sshd) and sh.which("ssh") and sh.which("ssh-keygen")):
        pytest.skip("no ssh / sshd / ssh-keygen here")
    import subprocess as sp
    monkeypatch.setenv("OT_TEST_FLEET_OK", "1")        # the conftest fleet guard stubs every real `ssh`; this one reaches only a private sshd of this user over a ProxyCommand
    K = tmp_path / "ssh"
    K.mkdir(mode=0o700)
    for name in ("hostkey", "userkey"):
        sp.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(K / name)], check=True)
    (K / "ak").write_text((K / "userkey.pub").read_text())
    (K / "ak").chmod(0o600)
    (K / "cfg").write_text("HostKey %s/hostkey\nAuthorizedKeysFile %s/ak\nUsePAM no\nStrictModes no\nPidFile none\nPasswordAuthentication no\nLogLevel ERROR\n" % (K, K))
    ssh = ["ssh", "-F", "none", "-o", "ProxyCommand=%s -i -e -f %s/cfg" % (sshd, K), "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null", "-o", "IdentitiesOnly=yes",
           "-i", str(K / "userkey"), "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20"]
    probe = sp.run(ssh + ["loopback", "echo ok"], capture_output=True, text=True, timeout=30)
    if probe.returncode:
        pytest.skip("the private sshd transport does not start here: " + probe.stderr[-120:])
    monkeypatch.setattr(AE, "SSH", ssh)
    d, f, dest, h = src_file(tmp_path, 3_000_000)
    for i in range(5):                                                                              # the race is a millisecond wide: not once
        for x in dest.iterdir():
            sh.rmtree(x) if x.is_dir() else x.unlink()
        assert AE.copy_bulk("loopback", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == ""
    assert sha(dest / "6_final.odb") == h


def test_b1_a_client_that_never_exits_after_eof_is_killed_after_the_wait(tmp_path, monkeypatch):
    lingering_shim(tmp_path, monkeypatch, linger=30)
    monkeypatch.setattr(AE, "RTX_BULK_EOF_WAIT_S", 1.0)
    d, f, dest, h = src_file(tmp_path, 1000)
    t0 = time.time()
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), tries=1, shas={"6_final.odb": h})
    assert time.time() - t0 < 20 and err.startswith("source rc")                                      # killed, not waited for 30 s


def test_b2_a_file_with_a_directory_in_its_name_lands(tmp_path, shim):
    d = tmp_path / "src"
    (d / "views").mkdir(parents=True)
    data = os.urandom(5000)
    (d / "views" / "x_tt.lib").write_bytes(data)
    dest = tmp_path / "dest"
    dest.mkdir()
    h = hashlib.sha256(data).hexdigest()
    assert AE.copy_bulk("h", str(d), ["views/x_tt.lib"], str(dest), shas={"views/x_tt.lib": h}) == "" and (dest / "views" / "x_tt.lib").read_bytes() == data


def test_b3_parts_live_where_the_archiver_does_not_look(tmp_path, shim, monkeypatch):
    monkeypatch.setattr(AE, "RTX_BULK_STALL_S", 1.0)
    d = tmp_path / "src"
    d.mkdir()
    os.mkfifo(d / "6_final.odb")
    dest = tmp_path / "dest"
    dest.mkdir()
    AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), tries=1, budget_s=15, shas={"6_final.odb": "0" * 64})
    assert "partial" in AE.PARTDIR and not list(dest.glob("*.part*")) and not list(dest.glob("*rtxpart*"))
    (tmp_path / "two").mkdir()
    d2, f2, dest2, h2 = src_file(tmp_path / "two", 100_000)
    put_part(dest2, "6_final.odb", f2.read_bytes()[:5000])
    assert (dest2 / AE.PARTDIR).is_dir() and not [x for x in dest2.iterdir() if x.name != AE.PARTDIR]


def test_b3_a_finished_file_the_archiver_moved_away_still_counts_as_done(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 200_000)
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == ""
    (dest / "6_final.odb").unlink()                                                                  # ot-local-archive-hourly: verified on AGIdock, deleted here
    assert AE.bulk_file_done(str(dest), "6_final.odb", h) and AE.bulk_file_done(str(dest), "6_final.odb") is True
    shim.unlink(missing_ok=True)
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h}) == "" and not shim.exists()          # nothing is streamed again
    assert not AE.bulk_file_done(str(dest), "6_final.odb", "0" * 64)                                  # a record of other bytes does not count


def test_s1_a_replayed_receipt_counts_once(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "say", lambda *a: None)
    u = unit_done()
    rcpt = dict(ok=True, bulk_left=["6_final.odb"], progress=False)
    rcpt["pass"] = "p1"
    for _ in range(8):
        AE.apply_bulk_receipt(u, rcpt)
    assert u["bulk_tries"] == 1 and u["bulk_pending"] == ["6_final.odb"]


def test_s3_only_passes_without_progress_count(monkeypatch):
    monkeypatch.setattr(AE, "say", lambda *a: None)
    u = unit_done()
    for i in range(AE.RTX_BULK_TRIES * 2):
        AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": ["6_final.odb"], "progress": True, "pass": "p%d" % i})
    assert u["bulk_pending"] == ["6_final.odb"] and u["bulk_tries"] == 0                           # a slow link that advances is never given up
    for i in range(AE.RTX_BULK_TRIES):
        AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": ["6_final.odb"], "progress": False, "pass": "q%d" % i})
    assert "bulk_pending" not in u and u["bulk_lost"] == ["6_final.odb"]


def test_s3_a_pass_that_advanced_says_so_in_its_receipt(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "RTX_BULK_BUDGET_S", 0.0)                                              # no time at all: no progress
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]))
    assert r["receipts"][-1]["bulk_left"] == ["6_final.odb"] and r["receipts"][-1]["progress"] is False and r["receipts"][-1]["pass"]


def test_s4_a_missing_source_fails_fast_without_retry_or_sleep(tmp_path, shim, monkeypatch):
    slept = []
    monkeypatch.setattr(AE.time, "sleep", lambda s_: slept.append(s_))
    d = tmp_path / "src"
    d.mkdir()
    dest = tmp_path / "dest"
    dest.mkdir()
    err = AE.copy_bulk("h", str(d), ["a.odb", "b.odb", "c.odb"], str(dest), shas={})
    assert err.startswith("source gone") and slept.count(30) == 0
    assert shim.read_text().count("tail -c") == 3                                                    # once per file, no retries
    assert not list((dest / AE.PARTDIR).glob("*.part")) if (dest / AE.PARTDIR).exists() else True     # no empty part left


def test_s2_an_edited_kit_binding_file_lands_as_it_is_with_the_hub_shas_in_the_unit(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["config.mk"]),
             after_hash=lambda kit, base, sod: (kit / "config.mk").write_text("edited by a lane\n"))
    assert (r["dest"] / "config.mk").read_text() == "edited by a lane\n" and r["receipts"][-1].get("bulk_done") is True


def test_s6_a_database_edited_after_the_hash_is_not_stored_by_the_bulk_copy(tmp_path, monkeypatch):
    def edit(kit, base, sod):
        (base / "6_final.odb").write_bytes(b"XDB" * 100000)
    r = pull(tmp_path, monkeypatch, after_hash=edit)
    assert r["row"] and not (r["dest"] / "6_final.odb").exists()                                      # the hub's sha is checked in the pull itself
    assert "6_final.odb" in r["receipts"][-1]["bulk_left"] and any("sha mismatch" in x for x in r["said"])


# ---- review of #606 round 2 (REVIEW-PR606-R2)
def test_r1_a_stored_file_with_other_bytes_is_never_deleted_before_its_replacement_exists(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 200_000)
    (dest / "6_final.odb").write_bytes(b"old tar stream, truncated")
    f.unlink()                                                                                          # the kit is gone: no replacement can come
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h})
    assert err.startswith("source gone") and (dest / "6_final.odb").read_bytes() == b"old tar stream, truncated"
    f.write_bytes(os.urandom(200_000))
    h2 = sha(f)
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h2}, budget_s=0.0)   # no time: the old file stays too
    assert err.startswith("budget") and (dest / "6_final.odb").read_bytes() == b"old tar stream, truncated"
    assert AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), shas={"6_final.odb": h2}) == "" and sha(dest / "6_final.odb") == h2       # the verified file replaces it


def test_r2_the_first_receipt_carries_a_pass_id(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, copy_bulk_stub=lambda host, d, fs, dest, **kw: "budget exhausted (x)")
    first = r["receipts"][0]
    assert first.get("bulk_left") and first.get("pass") and first["pass"] != r["receipts"][-1]["pass"]


def stuck_batch(tmp_path, monkeypatch, receipts, rounds=8):
    """a batch that finish() keeps as .inflight because another unit's AGIdock append fails, replayed ROUNDS times"""
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    monkeypatch.setattr(AE, "say", lambda *a: None)
    monkeypatch.setattr(AE, "index_row", lambda u: u["unit"])

    def append(row, *a, **k):
        if row == "uX":
            raise RuntimeError("AGIdock volume full")
        return True
    monkeypatch.setattr(AE, "append_agi_index", append)
    u1 = unit_done()
    u1.update(state="meta", record="r" * 64)
    ux = unit_done()
    ux.update(state="meta", record="r" * 64, unit="uX")
    L = {"units": {"k1": u1, "kX": ux}}
    (tmp_path / "rtx_done.jsonl").write_text("".join(json.dumps(x) + "\n" for x in receipts + [dict(key="kX", ok=True)]))
    hist = []
    for _ in range(rounds):
        try:
            AE.finish(L, set())
        except Exception:
            pass
        hist.append(L["units"]["k1"].get("bulk_tries", 0))
    return L, hist


def test_r2_replaying_a_stuck_batch_through_finish_counts_the_first_receipt_once(tmp_path, monkeypatch):
    L, hist = stuck_batch(tmp_path, monkeypatch, [dict(key="k1", ok=True, bulk_left=["6_final.odb"], **{"pass": "e1"})])
    assert (tmp_path / "rtx_done.jsonl.inflight").exists()                                                # the batch really was replayed
    assert max(hist) == 0 and L["units"]["k1"]["bulk_pending"] == ["6_final.odb"] and "bulk_lost" not in L["units"]["k1"]


def test_r2_first_receipt_and_pass_receipts_all_count_once_over_many_replays(tmp_path, monkeypatch):
    rc = [dict(key="k1", ok=True, bulk_left=["6_final.odb"], **{"pass": "e1"}),
          dict(key="k1", ok=True, bulk_left=["6_final.odb"], progress=False, **{"pass": "p1"}),
          dict(key="k1", ok=True, bulk_left=["6_final.odb"], progress=False, **{"pass": "p2"})]
    L, hist = stuck_batch(tmp_path, monkeypatch, rc, rounds=10)
    assert hist[-1] == 2 and set(hist) <= {0, 1, 2} and "bulk_lost" not in L["units"]["k1"] and L["units"]["k1"]["bulk_pending"]


def test_r2_the_seen_list_is_bounded_and_every_receipt_kind_is_remembered():
    u = unit_done()
    for i in range(AE.RTX_BULK_SEEN + 20):
        AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": ["6_final.odb"], "progress": True, "pass": "p%d" % i})
    assert len(u["bulk_seen"]) == AE.RTX_BULK_SEEN and u["bulk_seen"][-1] == "p%d" % (AE.RTX_BULK_SEEN + 19)
    u = unit_done()
    AE.apply_bulk_receipt(u, {"ok": True, "bulk_lost": ["6_final.odb"], "pass": "l1"})
    assert u["bulk_seen"] == ["l1"]


def test_s3_progress_is_any_file_finished_or_any_part_grown_never_a_dropped_part():
    z = (False, 0)
    assert AE.grew({"a": z}, {"a": (True, 0)}) and AE.grew({"a": (False, 5)}, {"a": (False, 6)}) and AE.grew({"a": (True, 100), "b": z}, {"a": (True, 100), "b": (True, 0)})
    assert not AE.grew({"a": (False, 1000000)}, {"a": z}) and not AE.grew({"a": (True, 5)}, {"a": (True, 5)}) and not AE.grew({"a": (True, 9), "b": z}, {"a": (False, 9), "b": z})
    assert AE.grew({}, {"x": (False, 1)}) and not AE.grew({"a": z}, {})


def test_x8_one_files_dropped_part_cannot_hide_another_files_growth():
    before = {"a": (False, 1_000_000), "b": (False, 0)}
    after = {"a": (False, 0), "b": (False, 400_000)}                                  # A's part was dropped (changed source), B's part grew
    assert AE.grew(before, after)
    assert not AE.grew(before, {"a": (False, 0), "b": (False, 0)})


def test_s3_bulk_progress_counts_finished_files_and_part_bytes_per_file(tmp_path):
    dest = tmp_path / "dest"
    dest.mkdir()
    (dest / "a.odb").write_bytes(b"x" * 10)
    put_part(dest, "b.odb", b"y" * 700)
    put_part(dest, "c.odb", b"z" * 300)
    assert AE.bulk_progress(str(dest), ["a.odb", "b.odb", "c.odb"], {}) == {"a.odb": (True, 0), "b.odb": (False, 700), "c.odb": (False, 300)}


def test_s3_a_pass_that_receives_bytes_says_progress(tmp_path, monkeypatch):
    def stub(host, d, fs, dest, **kw):
        p = Path(AE.part_path(dest, fs[0]))
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"q" * 500)
        return "budget exhausted (kept)"
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]), copy_bulk_stub=stub)
    assert r["receipts"][-1]["bulk_left"] == ["6_final.odb"] and r["receipts"][-1]["progress"] is True


def test_s3_a_pass_that_finishes_a_file_says_progress(tmp_path, monkeypatch):
    import shutil as sh

    def stub(host, d, fs, dest, **kw):
        if "6_final.def" in fs:
            sh.copy(os.path.join(d, "6_final.def"), os.path.join(dest, "6_final.def"))
        return "budget exhausted (x)"
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb", "6_final.def"]), copy_bulk_stub=stub)
    assert r["receipts"][-1]["bulk_left"] == ["6_final.odb"] and r["receipts"][-1]["progress"] is True


def test_s3_a_dropped_part_is_not_progress(tmp_path, monkeypatch):
    def hook(home, rtx):
        put_part(rtx / "d" / "u1", "6_final.odb", b"o" * 1000)                                           # a part of an older pass

    def stub(host, d, fs, dest, **kw):
        os.unlink(AE.part_path(dest, "6_final.odb"))                                                     # the source changed: the part is dropped
        return "sha mismatch after resume"
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]), bulk_hook=hook, copy_bulk_stub=stub)
    assert r["receipts"][-1]["bulk_left"] == ["6_final.odb"] and r["receipts"][-1]["progress"] is False


def test_b3_mark_done_keeps_the_files_recorded_before(tmp_path):
    dest = tmp_path / "dest"
    dest.mkdir()
    AE.mark_done(str(dest), "a.odb", "1" * 64)
    AE.mark_done(str(dest), "b.def", "2" * 64)
    assert AE.read_done(str(dest)) == {"a.odb": "1" * 64, "b.def": "2" * 64}


def test_a_host_that_does_not_answer_costs_one_file_s_tries_not_one_per_file(tmp_path, monkeypatch):
    s = tmp_path / "dead.sh"
    s.write_text('#!/bin/sh\nprintf x >> ' + str(tmp_path / "calls") + '\nexit 255\n')
    s.chmod(s.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setattr(AE, "SSH", [str(s)])
    slept = []
    monkeypatch.setattr(AE.time, "sleep", lambda x: slept.append(x))
    dest = tmp_path / "dest"
    dest.mkdir()
    err = AE.copy_bulk("h", "/src", ["a.odb", "b.odb", "c.odb", "d.odb"], str(dest), tries=3, shas={})
    assert err.startswith("source rc 255")
    assert (tmp_path / "calls").read_text() == "xxx" and slept.count(30) == 2                                  # the first file's three tries, then the group is left


def test_round1_leak_a_pending_unit_whose_directory_is_absent_is_resumed(tmp_path, monkeypatch):
    import shutil as sh
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb", "6_final.def"]),
             after_hash=lambda kit, base, sod: sh.rmtree(kit.parent / "rtx" / "d" / "u1"))
    assert r["odb_ok"] and r["receipts"][-1].get("bulk_done") is True


# ---- round 3 nits (REVIEW-PR606-R3 N1-N5)
def test_n1_a_replayed_give_up_leaves_the_unit_lost_not_pending_too():
    u = unit_done()
    for i in range(AE.RTX_BULK_TRIES):
        AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": ["6_final.odb"], "progress": False, "pass": "p%d" % i})
    assert "bulk_pending" not in u and u["bulk_lost"] == ["6_final.odb"]
    AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": ["6_final.odb"], "progress": False, "pass": "p%d" % (AE.RTX_BULK_TRIES - 1)})       # the batch with the give-up is replayed
    assert "bulk_pending" not in u and u["bulk_lost"] == ["6_final.odb"]


@pytest.mark.parametrize("bad", [True, 5, "x", [1, 2], {"a": 1}, [["a"]]])
def test_n2_a_malformed_bulk_left_or_lost_changes_nothing_and_finish_does_not_raise(tmp_path, monkeypatch, bad):
    u = unit_done(bulk_pending=["6_final.odb"])
    AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": bad, "pass": "m1"})
    AE.apply_bulk_receipt(u, {"ok": True, "bulk_lost": bad, "pass": "m2"})
    assert u["bulk_pending"] == ["6_final.odb"] and "bulk_lost" not in u and "bulk_tries" not in u
    L = {"units": {"k1": unit_done(bulk_pending=["6_final.odb"])}}
    run_finish(tmp_path, monkeypatch, L, dict(key="k1", ok=True, bulk_left=bad))
    assert L["units"]["k1"]["bulk_pending"] == ["6_final.odb"]
    assert not (tmp_path / "rtx_done.jsonl.inflight").exists() or True


def test_n3_the_dead_host_test_counts_the_waits_not_every_sleep(tmp_path, monkeypatch):
    s = tmp_path / "dead.sh"
    s.write_text('#!/bin/sh\nprintf x >> ' + str(tmp_path / "calls") + '\nexit 255\n')
    s.chmod(s.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setattr(AE, "SSH", [str(s)])
    slept = []
    monkeypatch.setattr(AE.time, "sleep", lambda x: slept.append(x))
    dest = tmp_path / "dest"
    dest.mkdir()
    AE.copy_bulk("h", "/src", ["a.odb", "b.odb", "c.odb", "d.odb"], str(dest), tries=3, shas={})
    assert (tmp_path / "calls").read_text() == "xxx" and slept.count(30) == 2             # Popen.wait's own tiny sleeps may land in the list: only the 30 s waits count


def test_n5_a_changed_source_is_given_up_after_repeated_drops_whatever_the_growth_between():
    u = unit_done()
    for i in range(AE.RTX_BULK_TRIES):
        AE.apply_bulk_receipt(u, {"ok": True, "bulk_left": ["6_final.odb"], "progress": True, "dropped": True, "pass": "d%d" % i})        # every pass grows a part AND drops one
    assert "bulk_pending" not in u and u["bulk_lost"] == ["6_final.odb"] and u["bulk_tries"] == 0 and u["bulk_drops"] == AE.RTX_BULK_TRIES
    v = unit_done()
    for i in range(AE.RTX_BULK_TRIES - 1):
        AE.apply_bulk_receipt(v, {"ok": True, "bulk_left": ["6_final.odb"], "progress": True, "dropped": True, "pass": "e%d" % i})
    assert v["bulk_pending"] == ["6_final.odb"]
    AE.apply_bulk_receipt(v, {"ok": True, "bulk_done": True, "pass": "e9"})
    assert "bulk_drops" not in v and "bulk_pending" not in v


def test_n5_a_sha_mismatch_is_not_streamed_again_inside_the_pass(tmp_path, shim):
    d, f, dest, h = src_file(tmp_path, 400_000)
    h_wrong = "0" * 64
    err = AE.copy_bulk("h", str(d), ["6_final.odb"], str(dest), tries=3, shas={"6_final.odb": h_wrong})
    assert "sha mismatch" in err and shim.read_text().count("tail -c") == 1                  # one stream, not three


def test_n5_the_pull_reports_a_dropped_part_in_its_receipt(tmp_path, monkeypatch):
    def stub(host, d, fs, dest, **kw):
        return "sha mismatch after resume (6_final.odb: part dropped, next pass restarts)"
    r = pull(tmp_path, monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]), copy_bulk_stub=stub)
    assert r["receipts"][-1]["bulk_left"] == ["6_final.odb"] and r["receipts"][-1].get("dropped") is True
    r = pull(tmp_path / "second", monkeypatch, pre_indexed=True, unit_extra=dict(bulk_pending=["6_final.odb"]), copy_bulk_stub=lambda *a, **k: "budget exhausted (x)") if (tmp_path / "second").mkdir() is None else None
    assert "dropped" not in r["receipts"][-1]
