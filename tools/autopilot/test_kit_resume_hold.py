"""RESUME-HOLD 12-25 (KV-BRIDGE-PC): a restart keeps the global route although the kit's own pre-GRT hold repair rewrote 4_cts.odb after the plan recorded it."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402
from test_kit_resume_auto import T0, kit, put  # noqa: E402

PLAN = T0 + 1000
LOG = "OT_PREGRT_FF_HOLD legalize kit-diamond overlaps 0\nOT_PREGRT_FF_HOLD after wns 18.7 endpoints 0 hold_cells 10174\n"


def repaired(tmp_path, log=LOG, t_log=PLAN + 300, t_db=PLAN + 301, grt=True):
    """first start: plan 'grt' recorded with the CTS database; then the run repairs hold (new 4_cts.odb) and, with grt, finishes the global route"""
    k = kit(tmp_path / "k", "cts")
    assert KR.auto_write(str(k), "route")["start"] == "grt"
    j = json.loads((k / "resume.json").read_text())
    j["applied"] = PLAN
    put(k / "resume.json", PLAN, json.dumps(j))
    base = k / "run/results/asap7/dp_x/base"
    if log is not None:
        put(k / "pregrt_ff_hold.log", t_log, log)
    put(base / "4_cts.odb", t_db, "cts with hold buffers")
    if grt:
        for n in KR.STEP_OUT["grt"]:
            put(base / n, PLAN + 4000)
        for n in KR.STEP_LOGS["grt"]:
            put(k / "run/logs/asap7/dp_x/base" / n, PLAN + 4000, "all good\n")
    return k


def test_the_finished_global_route_is_kept(tmp_path, capsys):
    k = repaired(tmp_path)
    r = KR.auto_write(str(k), "route")
    assert r["start"] == "route" and r["reused_steps"][-2:] == ["cts", "grt"]
    assert "own pre-GRT hold repair" in capsys.readouterr().err
    assert KR.auto_write(str(k), "route")["start"] == "route"          # the new plan carries the new content


def test_stopped_before_the_global_route_starts_at_grt(tmp_path):
    assert KR.auto_write(str(repaired(tmp_path, grt=False)), "route")["start"] == "grt"


@pytest.mark.parametrize("case", ["edited later", "log older than plan", "no log", "fallback", "error", "not finished", "database before log"])
def test_any_other_change_repeats_cts(tmp_path, case):
    k = repaired(tmp_path, **{"edited later": {"t_db": PLAN + 300 + KR.HOLD_WRITE_S + 5}, "log older than plan": {"t_log": PLAN - 50, "t_db": PLAN - 49}, "no log": {"log": None},
                              "fallback": {"log": LOG + "OT_PREGRT_FF_HOLD FALLBACK setup\n"}, "error": {"log": LOG + "[ERROR ODB-0001] disk full\n"},
                              "not finished": {"log": LOG.splitlines(True)[0]}, "database before log": {"t_db": PLAN + 290}}[case])
    assert KR.auto_write(str(k), "route")["start"] == "cts"


def test_a_changed_constraint_file_is_not_the_repair(tmp_path):
    k = repaired(tmp_path)
    put(k / "run/results/asap7/dp_x/base/4_cts.sdc", PLAN + 301, "other constraints")
    assert KR.auto_write(str(k), "route")["start"] == "cts"


def test_a_copy_without_file_times_proves_nothing(tmp_path):
    k = repaired(tmp_path)
    for f in ("resume.json", "pregrt_ff_hold.log", "run/results/asap7/dp_x/base/4_cts.odb"):
        os.utime(k / f, (PLAN + 9000, PLAN + 9000))
    for n in KR.STEP_OUT["grt"]:
        os.utime(k / "run/results/asap7/dp_x/base" / n, (PLAN + 9001, PLAN + 9001))
    assert KR.auto_write(str(k), "route")["start"] == "cts"
