"""HERMETIC_CONF_1114 (ADMIT-TUNE-1): the ot-heavy / ot-heavy-reconcile / ot-run tests must not read the host's live /etc/ot-heavy.conf
(retuned fleet-wide 11-14: SIMPLE_ADMIT, floors, load gate off) -- 8 test files failed on the hub.  ot-heavy and ot-heavy-reconcile read
$OT_HEAVY_CONF when set; point it at an empty file for the whole pytest session (tests that need a conf set their own env / temp file)."""
import atexit
import os
import tempfile

_f = tempfile.NamedTemporaryFile("w", prefix="ot-heavy-test-", suffix=".conf", delete=False)
_f.close()
os.environ["OT_HEAVY_CONF"] = _f.name


def _drop_conf(path=_f.name):
    """COORD 12-22: every pytest session left one /tmp/ot-heavy-test-*.conf behind (397 on epyc10); the session is over, so is the file"""
    try:
        os.unlink(path)
    except OSError:
        pass


atexit.register(_drop_conf)

# GATEOFF_1114: ot-run production default for OT_RUN_LOAD_GATE_FACTOR is now 0 (gate off fleet-wide); the load-gate tests exercise the 1.25 rule
os.environ.setdefault("OT_RUN_LOAD_GATE_FACTOR", "1.25")

# ROOTOWNED_1114: spill extraction runs under sudo -n tar in production; the spill tests put a fake tar first on PATH, which sudo would bypass
os.environ.setdefault("OT_SPILL_NO_SUDO", "1")

# FLOW-FLEET-R2 P1 11-22: spill_run asks the destination's ot-heavy-reconcile --gate before copying (admit first); the spill tests run their "ssh" locally, where that would
# read this host's live admission.  Off for the session; test_ot_run_ticket.py turns it on for its own cases.
os.environ.setdefault("OT_RUN_ADMIT_FIRST", "0")
os.environ.setdefault("OT_RUN_TICKETS", os.path.join(tempfile.gettempdir(), "ot-run-test-tickets.json"))

# SCOPE-ENV-1124 (COORD green-main): a suite run INSIDE an ot-run / ot-heavy job (merge gates, ot-run test jobs) inherits that job's scope
# markers.  The ot-heavy tests then ran their fake jobs as crit (OT_HEAVY_CPU=crit skips the load cap), as an admitted child
# (OT_HEAVY_PARENT_UNIT) or with the job's thread count, and 5 tests failed there while passing direct.  Drop the markers for the session;
# a test that needs one sets it itself.
for _k in ("OT_HEAVY_CPU", "OT_HEAVY_DIRECT", "OT_HEAVY_DISK_GB", "OT_HEAVY_MEM_GB", "OT_HEAVY_PARENT_UNIT", "OT_HEAVY_PRIO",
           "OT_HEAVY_SHORT_SLOTS", "OT_HEAVY_TAG", "OT_HEAVY_THREADS", "OT_HEAVY_UNIT", "OT_HEAVY_WAIT_SINCE", "OT_VL_JCAP_N",
           "OT_VL_JCAP_WHY", "OT_RUN_CRIT", "OT_TOOLSTALE_RT"):
    os.environ.pop(_k, None)

# FLEET-OPS 11-25: the delete guard keeps probe / private-kit dirs written in the last 12 h; the guard tests build fresh dirs and expect the other rules to decide (test_ot_delete_guard_probe.py sets its own)
os.environ.setdefault("OT_PROBE_HOLD_S", "0")

# P-FORK-SERIAL 11-28: ot-tree-fork takes a per-host destfork lock and has a 150 GB / 10 percent disk guard; the fork tests run with a private
# lock dir and no guard (test_ot_tree_fork_serial.py sets its own values).
os.environ.setdefault("OT_TREE_COPY_LOCK_DIR", os.path.join(tempfile.gettempdir(), "ot-tree-copy-test-%d" % os.getpid()))
os.environ.setdefault("OT_TREE_FORK_GUARD_GB", "0")
os.environ.setdefault("OT_TREE_FORK_GUARD_PCT", "0")

# GUARD-RUNNING-ONLY 12-06: the pre-12-06 guard rule tests exercise the legacy rule set (OT_GUARD_LEGACY=1); test_guard_running_only.py clears it
os.environ.setdefault("OT_GUARD_LEGACY", "1")

# DISK-EPYC10 12-16: ot_sweep holds the kit of an ot-run unit that died in the last 4 h, read from THIS host's live ot-status records; the sweep tests
# build their own trees and expect the other rules to decide (test_ot_sweep_manifest_hold_1216.py sets its own dir and window)
os.environ.setdefault("OT_SWEEP_DEAD_UNIT_HOLD_S", "0")

# DELETE-SAFETY 12-06: ot-push-main runs the suite below /srv (.push-tmp), where the delete tools write the real per-delete liveness log; keep test deletes out of it
os.environ.setdefault("OT_LIVENESS_LOG", os.path.join(tempfile.gettempdir(), "ot-liveness-test-%d.jsonl" % os.getpid()))


import sys as _sys
import time as _time

import pytest as _pytest


@_pytest.fixture(autouse=True)
def _hermetic_counted_db_lists(monkeypatch, tmp_path):
    """ARCHIVED-BYTES 12-16: refuse() runs the counted-db rule in legacy mode too (the session default above), and that rule reads this host's live
    counted_dbs.txt / archived_dbs.txt and writes its live alerts.log and odb sha cache.  Every guard test gets its own: an EMPTY counted list (no
    counted database: the other rules decide), no archived list, alerts + cache under tmp.  Tests of the rule set their own paths over these."""
    G = _sys.modules.get("ot_delete_guard")
    if G is None:
        return
    d = tmp_path / "_guard_state"
    d.mkdir()
    (d / "counted_dbs.txt").write_text("# built %d enabled 1\n" % _time.time())
    monkeypatch.setattr(G, "COUNTED_LIST", str(d / "counted_dbs.txt"))
    monkeypatch.setattr(G, "ARCHIVED_LIST", str(d / "archived_dbs.txt"))
    monkeypatch.setattr(G, "GUARD_ALERTS", str(d / "alerts.log"))
    monkeypatch.setattr(G, "ODB_SHA_CACHE", str(d / "odb_sha_cache.json"))

# KEEP-DBS 12-25: the guard compares every target with COUNT's keep list below the user's home and refuses without one.  The tests of the other rules get a valid list
# that holds none of their files; test_keep_dbs_1225.py makes its own.  Set on the module, because the tool itself has no switch.
import sys as _sys  # noqa: E402
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import keep_dbs as _keep_dbs  # noqa: E402
_kd = tempfile.TemporaryDirectory(prefix="ot-keep-dbs-test-")
_keep_dbs.LOCAL, _keep_dbs.SEEN, _keep_dbs.CACHE = (os.path.join(_kd.name, n) for n in ("list", "seen", "cache"))
_keep_dbs.MAX_AGE_S = 7 * 86400
with open(_keep_dbs.LOCAL, "w") as _f2:
    _f2.write(_keep_dbs.HEAD % (__import__("time").time(), 1) + "\nkeep\t%s\t-\ttest\n# end\n" % ("0" * 64))
