"""grt_nonport_hold.tcl must be inert when the GRT run does no incremental repair (stage 1), and keep its FF demand otherwise."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).with_name("grt_nonport_hold.tcl")


def _run(extra):
    sh = shutil.which("tclsh")
    if not sh:
        pytest.skip("no tclsh")
    env = {k: v for k, v in os.environ.items() if k not in ("SKIP_INCREMENTAL_REPAIR", "OT_S1", "OT_VCLK_CORNER", "CORNER")}
    env.update(OT_GRT_NONPORT_HOLD="1", **extra)
    return subprocess.run([sh], input="source %s\nputs REACHED\n" % TCL, env=env, capture_output=True, text=True)


@pytest.mark.parametrize("extra", [{"SKIP_INCREMENTAL_REPAIR": "1"}, {"OT_S1": "1"}])
def test_inert_without_repair(extra):
    r = _run(extra)
    assert "OT_GRT_NONPORT off" in r.stdout and "REACHED" in r.stdout, r.stdout + r.stderr


def test_repair_run_still_checks():
    r = _run({})
    assert "OT_GRT_NONPORT off" not in r.stdout
    assert r.returncode != 0 or "REACHED" not in r.stdout or r.stderr
