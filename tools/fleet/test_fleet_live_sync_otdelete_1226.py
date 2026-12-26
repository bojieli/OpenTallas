"""TOOLFIX 12-26: an ot-delete process whose arguments hold "ot-run" (ot-run.job.json paths) must not mark its targets live."""
import subprocess
import sys
import time

import fleet_live_sync as F

ROOT = "/srv/opentallas-scratch2/claude/ZZT-DEL-%s"


def export(argvs):
    procs = [subprocess.Popen(a) for a in argvs]
    try:
        for p in procs:                                   # every stand-in visible in /proc before the export reads it
            for _ in range(100):
                try:
                    if b"ZZT-DEL-" in open("/proc/%d/cmdline" % p.pid, "rb").read():
                        break
                except OSError:
                    pass
                time.sleep(0.05)
        return subprocess.run([sys.executable, "-I", "-"], input=F.EXPORT_PY, capture_output=True, text=True, timeout=300).stdout
    finally:
        for p in procs:
            p.kill()
            p.wait()


def test_delete_processes_are_not_live_and_real_clients_still_are(tmp_path):
    for name in ("ot-delete", "ot-run", "ot-run-follow"):
        (tmp_path / name).write_text("import time; time.sleep(120)\n")
    py = [sys.executable, "-I"]
    named = ["bash", "-c", 'exec -a "$0" %s -c "import time; time.sleep(120)" "$@"' % sys.executable]     # argv[0] = the given name
    out = export([
        py + [str(tmp_path / "ot-delete"), ROOT % "py" + "/ot-run.job.json"],
        named + ["ot-delete", ROOT % "argv0" + "/ot-run.job.json"],
        ["bash", "-c", "sleep 120; true", "x", "ot-delete " + ROOT % "shell" + "/ot-run.job.json"],
        ["sh", "-c", "ot-delete %s/ot-run.job.json; sleep 120" % (ROOT % "sh")],
        py + [str(tmp_path / "ot-run"), "--dir", ROOT % "client"],
        named + ["ot-run", "--dir", ROOT % "client0"],
        py + [str(tmp_path / "ot-run-follow"), ROOT % "follow"],
        ["sh", "-c", "ot-delete /tmp/x; sleep 120; ot-run --dir %s" % (ROOT % "both")],
    ])
    for gone in ("py", "argv0", "shell", "sh"):
        assert ROOT % gone not in out, gone
    for live in ("client", "client0", "follow", "both"):
        assert ROOT % live in out, live
