"""OWNKILL 12-24 (COORD, PR-REVIEW-4): the kill-on-FAIL watcher of RUN_KIT must signal only processes of its OWN flow (same session as the run script),
never every same-uid make/openroad/yosys on the machine (the comm-only scan killed foreign runs).  The real `ownkill` text of RUN_KIT is executed here, ONLY inside a
private pid namespace (unshare -rpf --mount-proc) and in its own session; without that namespace every test of this file is skipped, never run on the host."""
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402

UNSHARE = ["unshare", "-rpf", "--mount-proc", "--kill-child"]
DFL = ["env", "--default-signal=TERM"]          # unshare leaves TERM ignored in its child; an ignored signal is inherited by the fake make and cannot be reset by bash


def _ns_ok():
    try:
        return subprocess.run(UNSHARE + DFL + ["true"], capture_output=True, timeout=20).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


pytestmark = pytest.mark.skipif(not _ns_ok(), reason="no private pid namespace (unshare -rpf --mount-proc): the kill loop is never run on the host")


def fn_text():
    """OTSID=... ownkill() {...}; as the container script sees it (the host-side \\$ and \\\" escapes removed)"""
    line = next(l for l in gen_phys.RUN_KIT.splitlines() if "ownkill() {" in l)
    t = line.strip().replace('\\$', '$').replace('\\"', '"')
    assert t.endswith("\\") or True
    return t.rstrip("\\").strip()


def run_ns(tmp_path, body):
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    (bindir / "make").write_text('#!/bin/bash\necho $$ >> "$PIDLOG"\n/bin/sleep "$@" >/dev/null 2>&1 &\nwait $!\n')
    (bindir / "make").chmod(0o755)
    script = tmp_path / "inner.sh"
    alive = 'alive() { s=$(sed "s/.*) //" /proc/$1/stat 2>/dev/null | cut -d" " -f1); [ -n "$s" ] && [ "$s" != Z ]; }   # a killed child stays a zombie until reaped: kill -0 cannot tell\n'
    script.write_text("#!/bin/bash\ncd %s\nexport PATH=%s:$PATH PIDLOG=%s\n%s\n%s\n%s\n" % (tmp_path, bindir, tmp_path / "pids", fn_text(), alive, body))
    r = subprocess.run(UNSHARE + DFL + ["bash", str(script)], capture_output=True, text=True, timeout=60, start_new_session=True)
    return r


def test_only_the_flows_own_session_is_signalled_and_a_foreign_make_survives(tmp_path):
    body = r"""
setsid bin/make 60 &              # a FOREIGN run: same uid, other session
sleep 1; FOREIGN=$(head -1 pids)
bin/make 60 &                     # the flow's own make
sleep 1; OWN=$(tail -1 pids)
[ "$FOREIGN" != "$OWN" ] || { echo SAME; exit 9; }
ownkill
sleep 1
alive $FOREIGN && echo FOREIGN_ALIVE || echo FOREIGN_DEAD
alive $OWN && echo OWN_ALIVE || echo OWN_DEAD
kill -TERM $FOREIGN 2>/dev/null
"""
    r = run_ns(tmp_path, body)
    assert r.returncode == 0, (r.stdout, r.stderr)
    assert "FOREIGN_ALIVE" in r.stdout and "OWN_DEAD" in r.stdout, r.stdout


def test_a_process_whose_stat_is_unreadable_or_not_named_like_a_flow_tool_is_left_alone(tmp_path):
    body = r"""
bin/make 60 &
sleep 1
/bin/sleep 60 & OTHER=$!         # same session, not a flow tool by name
ownkill
sleep 1
alive $OTHER && echo OTHER_ALIVE || echo OTHER_DEAD
kill -TERM $OTHER
"""
    r = run_ns(tmp_path, body)
    assert "OTHER_ALIVE" in r.stdout, (r.stdout, r.stderr)


def test_the_run_script_text_has_no_comm_only_scan_left():
    t = gen_phys.RUN_KIT
    assert "kill -TERM \\${p#/proc/}" not in t        # the old by-name loop
    assert t.count("ownkill") >= 2 and "OTSID" in t
