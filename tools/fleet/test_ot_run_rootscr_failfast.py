"""ROOTSCR-FAILFAST: a request whose --dir is on a root-fs second scratch root that is below its floor (ROOTSCR_1101) on every
candidate host says so at once ("ot-run: WILL NOT START:", exit 80) instead of waiting for ever.  Mixed reasons, a host that admits,
and OT_RUN_ROOTSCR_WAIT=1 keep the old behaviour."""
import contextlib, io, os, sys
from pathlib import Path
from unittest.mock import Mock, patch

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from test_ot_run_load_hold import load, row

m = load(H / "ot-run")
DIR = "/srv/opentallas-scratch3/claude/lane-x/job"


def rootscr(host, usable=0):
    return (f"second scratch root /srv/opentallas-scratch3 (root fs) has {usable} GB usable < floor 20 GB after keeping 150 GB free "
            "on the root fs (ROOTSCR_1101)")


def refused(usable=0):
    return {**row(500, 10, 128), "disk_refusal": rootscr("h", usable)}


class Waited(Exception):
    pass


def exercise(rows, extra=(), env=None, transient_spill=False):
    run = Mock(return_value=(0, True))
    logs = io.StringIO()
    with patch.object(m, "HOSTS", list(rows)), patch.object(m, "probe", side_effect=lambda h, d, spill_ok=False: (h, rows[h])), \
         patch.object(m, "run", run), patch.object(m.sys, "argv", ["ot-run", "--mem", "24", "--threads", "4", "--dir", DIR, *extra, "--", "true"]), \
         patch.object(m, "HELD_FILE", "/nonexistent/held_hosts"), \
         patch.object(m, "spill_plan", Mock(return_value=(None, "no spill host admits now", False))) if transient_spill else contextlib.nullcontext(), \
         patch.object(m.time, "sleep", side_effect=Waited), patch.dict(os.environ, env or {}, clear=True), \
         contextlib.redirect_stderr(logs), contextlib.redirect_stdout(io.StringIO()):
        try:
            m.main()
        except Waited:
            return dict(waited=True, host=None, status=None, log=logs.getvalue())
        except SystemExit as ex:
            return dict(waited=False, host=run.call_args.args[0] if run.called else None, status=ex.code, log=logs.getvalue())
    return dict(waited=False, host=run.call_args.args[0] if run.called else None, status=0, log=logs.getvalue())


def test_all_hosts_rootscr_refuse_fails_fast_unpinned():
    r = exercise(dict(epyc14=refused(), intel3=refused(3)))
    assert not r["waited"], r
    assert r["status"] == m.ROOTSCR_EXIT == 80, r
    assert "ot-run: WILL NOT START: --dir " + DIR in r["log"], r["log"]
    assert "epyc14, intel3" in r["log"] and "intel3 3 GB" in r["log"] and "< floor 20 GB after the 150 GB root floor" in r["log"]
    assert r["log"].rstrip().splitlines()[-1].startswith("NOT-RUN WILL NOT START")


def test_all_pinned_hosts_rootscr_refuse_fails_fast():
    r = exercise(dict(epyc14=refused(), intel3=refused()), extra=("--hosts", "epyc14"))
    assert not r["waited"] and r["status"] == 80, r
    assert "PIN-WAIT" not in r["log"] and "WILL NOT START" in r["log"]


MEMDISK = {**row(500, 10, 128), "disk_refusal": "scratch disk /srv/opentallas-scratch has 99 GB free < floor 100 GB"}


def test_mixed_reasons_keep_the_old_wait():
    # pinned: the old path is PIN-WAIT; unpinned with a spill that may work later: the REFUSED-SOURCE wait
    r = exercise(dict(epyc14=refused(), intel3=MEMDISK), extra=("--hosts", "epyc14,intel3"))
    assert r["waited"] and r["status"] is None and "PIN-WAIT" in r["log"], r
    assert "WILL NOT START" not in r["log"]
    r = exercise(dict(epyc14=refused(), intel3=MEMDISK), transient_spill=True)
    assert r["waited"] and "WILL NOT START" not in r["log"], r
    r = exercise(dict(epyc14=refused(), intel3={**row(500, 10, 128), "error": "ssh down"}), extra=("--hosts", "epyc14,intel3"))
    assert "WILL NOT START" not in r["log"], r


def test_unpinned_with_a_transient_spill_state_fails_fast_too():
    r = exercise(dict(epyc14=refused(), intel3=refused()), transient_spill=True)
    assert not r["waited"] and r["status"] == 80 and "WILL NOT START" in r["log"], r


def test_a_host_that_admits_runs():
    r = exercise(dict(epyc14=refused(), intel3=row(500, 10, 128)))
    assert r["host"] == "intel3" and r["status"] == 0, r
    assert "WILL NOT START" not in r["log"]


def test_wait_env_keeps_old_wait():
    r = exercise(dict(epyc14=refused(), intel3=refused()), env={"OT_RUN_ROOTSCR_WAIT": "1"}, transient_spill=True)
    assert r["waited"] and r["status"] is None, r
    assert "WILL NOT START" not in r["log"]
    r = exercise(dict(epyc14=refused()), extra=("--hosts", "epyc14"), env={"OT_RUN_ROOTSCR_WAIT": "1"})
    assert r["waited"] and "PIN-WAIT" in r["log"], r


def test_message_names_scratch2_claude_and_exit_is_documented():
    r = exercise(dict(epyc14=refused(), intel3=refused()))
    assert "/srv/opentallas-scratch2/claude/<lane>/" in r["log"] and "another host" in r["log"]
    src = (H / "ot-run").read_text()
    assert src.count("ROOTSCR_EXIT = 80") == 1
    assert "Exit 80 (WILL NOT START, ROOTSCR_1101)" in src
    others = {NOTRUN for NOTRUN in (m.NOTRUN_EXIT, m.REMOTE_RUNNING_EXIT, m.RT_PIN_EXIT, m.ARGV_REFUSE_EXIT)}
    assert m.ROOTSCR_EXIT not in others and m.ROOTSCR_EXIT not in m.UNIT_STATUS_EXIT.values()


def test_helper_needs_at_least_one_rootscr_refusal():
    assert m.rootscr_failfast(["a", "b"], {"a": "no " + DIR, "b": "no " + DIR}, DIR, env={}) is None
    assert m.rootscr_failfast(["a", "b"], {"a": rootscr("a"), "b": "no " + DIR}, DIR, env={}).startswith("ot-run: WILL NOT START:")
    assert m.rootscr_failfast(["a"], {"a": rootscr("a")}, DIR, env={"OT_RUN_ROOTSCR_WAIT": "1"}) is None
