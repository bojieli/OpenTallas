"""CTS-MARKER 12-24 (COORD): run_kit.sh writes /work/4_cts.stage ("stage=<1|2> odb_mtime=<mtime of 4_cts.odb>") only when ITS cts step wrote (or rewrote) 4_cts.odb; a step that left an
existing 4_cts.odb alone (resume) never stamps its own stage on it.  The real RUN_KIT lines run in bash on a temp kit with a fake `M` (no tool, no signal, no process scan)."""
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402

RK = gen_phys.RUN_KIT.splitlines()


def lines():
    i = next(k for k, l in enumerate(RK) if l.lstrip().startswith("CB=") and "4_cts.odb" in l)
    j = next(k for k in range(i, i + 4) if "4_cts.stage" in RK[k])
    return RK[i:j + 1]


def run(tmp_path, s1, make_odb, pre_existing=None):
    w = tmp_path / "work"
    d = w / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    if pre_existing:
        (d / "4_cts.odb").write_text("old")
        import os
        os.utime(d / "4_cts.odb", (1000, 1000))
    body = "\\n".join(lines())            # keep the line ends of the script text
    text = "\n".join(lines()).replace("/work", str(w))
    text = text.replace("\\$", "$").replace('\\"', '"').rstrip("\\")
    # the fake step: M cts writes the odb (or not) after a pause that makes the mtime differ
    script = ("M() { %s; }\nrc=0\nOT_S1=%s\n" % ('sleep 1.1; echo new > %s/4_cts.odb' % d if make_odb else "true", s1)
              + text.replace("$M cts", "M cts").replace("\n    ", "\n") + "\n")
    # drop the SKIP_... argument expression: M ignores its arguments
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=60, cwd=tmp_path)
    return r, w / "4_cts.stage", d / "4_cts.odb"


def test_a_stage_1_cts_writes_a_stage_1_marker_with_the_odb_mtime(tmp_path):
    r, mk, odb = run(tmp_path, "1", True)
    assert r.returncode == 0, (r.stdout, r.stderr)
    assert mk.read_text().split() == ["stage=1", "odb_mtime=%d" % int(odb.stat().st_mtime)]


def test_a_stage_2_cts_writes_a_stage_2_marker(tmp_path):
    r, mk, odb = run(tmp_path, "", True)
    assert mk.read_text().split() == ["stage=2", "odb_mtime=%d" % int(odb.stat().st_mtime)]


def test_a_cts_step_that_left_the_existing_odb_alone_writes_no_marker(tmp_path):
    r, mk, odb = run(tmp_path, "", False, pre_existing=True)
    assert not mk.exists() and int(odb.stat().st_mtime) == 1000
