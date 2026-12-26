"""GRT-REPAIRS 12-25: the setup and hold repair after the global route run once per global route.  The real RUN_KIT lines run in bash on a small kit."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402
import grt_repairs as GR  # noqa: E402

HERE = Path(__file__).resolve().parent
B = "run/results/asap7/dp_x/base/"
TT = "OT_TT_SETUP_KEEP KEEP repaired: reloaded DB improved (wns -207 -> -12)"
RESTORE = "OT_HOLD_AFTER_TT RESTORE before: TT setup fell\\nOT_HOLD_AFTER_TT RESTORE keep script rc 1: 5_1_grt.odb + GRT sidecars unchanged"
KEEP = "OT_HOLD_AFTER_TT KEEP re-repaired: FF hold -5 -> 1"
WHY = "COORD 12-25, die pad blockages added"


def put(p, t, txt):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt.replace("\\n", "\n") + "\n")
    os.utime(p, (t, t))


def kit(tmp, hold=RESTORE, start="route"):
    k = tmp / "kit"
    put(k / "config.mk", 10, "export OT_HOLD_AFTER_TT = 1")
    put(k / "tt_setup_repair.on", 10, "both")
    put(k / "tt_setup_repair.tcl", 10, "#")
    put(k / "hold_after_tt.sh", 10, f"echo HOLD >> {k}/ran.txt; echo '{hold}' > {k}/hold_after_tt.log")
    put(k / "hold_after_tt_keep.py", 10, "#")
    put(k / (B + "4_cts.odb"), 100, "cts")
    put(k / (B + "5_1_grt.odb"), 200, "grt repaired")
    put(k / "5_1_grt_pre_hat.odb", 200, "grt repaired")
    put(k / "tt_setup_measure_grt.log", 210, "m"); put(k / "tt_setup_keep.log", 211, "OT_TT_SETUP_KEEP KEEP cts\\n" + TT); put(k / "hold_after_tt.log", 300, hold)
    if start:
        put(k / "resume.json", 400, json.dumps({"start": start}))
    return k


def runner(k, goal="route", crash=False):
    """the runner's lines from the GRR line to the mark line, with the tool in the kit and openroad / the keep script replaced"""
    L = gen_phys.RUN_KIT.splitlines()
    a = [i for i, l in enumerate(L) if l.startswith("  GRR=;")]
    b = [i for i, l in enumerate(L) if "grt_repairs.py mark /work" in l]
    assert len(a) == 1 and len(b) == 1 and a[0] < b[0]
    t = "\n".join(x.rstrip().rstrip("\\") for x in L[a[0]:b[0] + 1])
    t = t.replace("\\$", "$").replace('\\"', '"').replace("/work", str(k)).replace("$GOAL", goal)
    (k / "bin").mkdir(exist_ok=True)
    (k / "bin/openroad").write_text(f"#!/bin/bash\necho TT >> {k}/ran.txt; [ -n \"$OT_TT_SETUP_MEASURE\" ] || echo 'grt repaired' > $OUT\n")
    if crash:
        (k / "bin/openroad").write_text(f"#!/bin/bash\necho TT >> {k}/ran.txt; exit 139\n")
    (k / "bin/openroad").chmod(0o755)
    (k / "tt_setup_keep.py").write_text(f"print('{TT}')\n")
    (k / "grt_repairs.py").write_text((HERE / "grt_repairs.py").read_text())
    (k / "ran.txt").unlink(missing_ok=True)
    r = subprocess.run(["bash", "-c", f"rc=0; HM=0.05; M=true; OT_S1=\n{t}\necho rc=$rc"], capture_output=True, text=True, timeout=60, env=dict(os.environ, PATH=f"{k}/bin:{os.environ['PATH']}"))
    assert "rc=0" in r.stdout, r.stdout + r.stderr
    return ((k / "ran.txt").read_text().split() if (k / "ran.txt").exists() else []), r.stdout


def test_a_first_global_route_is_repaired_and_recorded_and_its_reuse_is_not_repaired_again(tmp_path):
    k = kit(tmp_path, start=None)
    ran, out = runner(k, "grt")
    assert ran == ["TT", "TT", "HOLD"] and "recorded for 5_1_grt.odb" in out
    put(k / "resume.json", 400, json.dumps({"start": "route"}))
    for goal in ("route", "finish", "route"):
        ran, out = runner(k, goal)
        assert ran == [] and "OT_GRT_REPAIRS SKIP tt_setup_repair + hold_after_tt" in out


def test_another_global_route_is_repaired_again(tmp_path):
    k = kit(tmp_path)
    GR.mark(str(k), 205)
    assert runner(k)[0] == []
    put(k / (B + "5_1_grt.odb"), 500, "another one")
    assert runner(k)[0] == ["TT", "TT", "HOLD"]


@pytest.mark.parametrize("start", ["grt", "place", None])
def test_a_start_that_makes_the_global_route_again_repairs(tmp_path, start):
    k = kit(tmp_path, start=start)
    GR.mark(str(k), 205)
    assert runner(k)[0] == ["TT", "TT", "HOLD"]


def test_a_step_switched_on_later_runs(tmp_path):
    k = kit(tmp_path)
    (k / "config.mk").write_text("export OT_HOLD_AFTER_TT = 0\n")
    assert GR.mark(str(k), 205)["steps"] == ["tt_setup_repair"]
    assert GR.done(str(k))
    (k / "config.mk").write_text("export OT_HOLD_AFTER_TT = 1\n")
    with pytest.raises(ValueError, match="switched on"):
        GR.done(str(k))


@pytest.mark.parametrize("line", ["OT_HOLD_AFTER_TT RESTORE interrupted: x", "OT_HOLD_AFTER_TT RESTORE grt step rc 1 (x): y", "OT_HOLD_AFTER_TT RESTORE measure failed after the step: x",
                                  "OT_HOLD_AFTER_TT RESTORE-FAILED keep script rc 1: x", KEEP + "\\nOT_HOLD_AFTER_TT KEEP: 4_cts.odb copy back failed", "nothing"])
def test_a_step_without_a_decision_leaves_no_record(tmp_path, line):
    k = kit(tmp_path, hold=line)
    ran, out = runner(k)
    assert ran == ["TT", "TT", "HOLD"] and "mark no: the hold repair" in out and not (k / GR.NAME).exists()
    with pytest.raises(ValueError):
        GR.adopt(str(k), WHY)


def test_old_logs_do_not_prove_a_repair(tmp_path):
    k = kit(tmp_path)
    os.utime(k / "tt_setup_keep.log", (150, 150))
    with pytest.raises(ValueError, match="setup repair"):
        GR.mark(str(k), 205)
    os.utime(k / "tt_setup_keep.log", (350, 350))
    with pytest.raises(ValueError, match="before the last setup repair"):
        GR.mark(str(k), 205)


@pytest.mark.parametrize("hold", [RESTORE, KEEP])
def test_adopt_takes_a_kit_from_before_this_record(tmp_path, hold):
    k = kit(tmp_path, hold=hold)
    r = GR.adopt(str(k), WHY)
    assert r["why"] == WHY and not r["changed_after"] and runner(k)[0] == []
    put(k / (B + "5_1_grt.odb"), 900, "with blockages")
    with pytest.raises(ValueError, match="--changed-after"):
        GR.adopt(str(k), WHY)
    r = GR.adopt(str(k), WHY, True)
    assert r["changed_after"] and r["grt_sha256"] == GR.sha(k / (B + "5_1_grt.odb")) and bool(r["repaired_sha256"]) == (hold == RESTORE)
    assert runner(k)[0] == []


@pytest.mark.parametrize("hold", [RESTORE, KEEP])
def test_logs_of_an_earlier_start_are_no_proof(tmp_path, hold):
    """PR-REVIEW #1506: a kit repaired once starts again from the global route and the new setup repair crashes; the old logs are still there"""
    k = kit(tmp_path, hold=hold, start="grt")
    put(k / (B + "5_1_grt.odb"), 500, "a new global route"); put(k / "5_1_grt_pre_hat.odb", 500, "a new global route")
    ran, out = runner(k, crash=True)
    assert "TT" in ran and "HOLD" in ran and "mark no: the setup repair" in out and not (k / GR.NAME).exists()
    for changed in (False, True):
        with pytest.raises(ValueError, match="setup repair did not end"):
            GR.adopt(str(k), WHY, changed)
    ran, out = runner(k)
    assert "recorded for" in out
    with pytest.raises(ValueError, match="--since"):
        GR.mark(str(k), 0)


def test_adopt_refuses_without_proof(tmp_path):
    k = kit(tmp_path)
    for why in ("", "because"):
        with pytest.raises(ValueError, match="--why"):
            GR.adopt(str(k), why)
    with pytest.raises(ValueError, match="not newer"):
        GR.adopt(str(k), WHY, True)
    os.utime(k / (B + "4_cts.odb"), (250, 250))
    with pytest.raises(ValueError, match="earlier one"):
        GR.adopt(str(k), WHY)
    os.utime(k / (B + "4_cts.odb"), (100, 100))
    (k / "5_1_grt_pre_hat.odb").unlink()
    with pytest.raises(ValueError, match="missing"):
        GR.adopt(str(k), WHY)


def test_the_record_is_no_input_of_a_step():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_resume
    assert GR.NAME in kit_resume.SKIP_TOP
