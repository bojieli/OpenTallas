"""FALSE-DISCARD 12-17 (S81-DSDV-PREFLOOR, epyc14 c1x_t3.m11ex): a good CTS checkpoint was discarded (1) after OT_GRT_ABORT = 0 was re-added to config.mk (a knob already in the
recorded config with another value / any later-stage variable is not the 'knob lines absent from the baseline' case of config_only_stage_local), and (2) on stage1_fast.on, the
flag stage1_fast.py writes after the stages ran.  A config change counts against step s only when it touches a variable first read at s or earlier; the files stage1_fast.py
writes are bookkeeping."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402
from test_kit_resume_auto import kit, put, T0  # noqa: E402


def cfg(k, text, t=T0 + 900):
    put(k / "config.mk", t, text)


def base_kit(tmp_path, extra=""):
    k = kit(tmp_path, "cts")
    if extra:
        put(k / "config.mk", T0, (k / "config.mk").read_text() + extra)
    assert KR.auto_write(str(k), "route")["start"] == "grt"        # first evaluation records the content baseline and the config variables
    return k


def test_grt_knob_with_a_changed_value_keeps_the_cts_checkpoint(tmp_path):
    k = base_kit(tmp_path, "export OT_GRT_ABORT = 1\n")            # knob already in the baseline: config_only_stage_local does not cover 1 -> 0
    cfg(k, (k / "config.mk").read_text().replace("OT_GRT_ABORT = 1", "OT_GRT_ABORT = 0"))
    r = KR.auto_write(str(k), "route")
    assert r and r["start"] == "grt" and r["reused_steps"] == ["synth", "floorplan", "place", "cts"]


def test_later_stage_variable_of_any_kind_keeps_earlier_stages(tmp_path):
    k = base_kit(tmp_path)
    cfg(k, (k / "config.mk").read_text() + "export GLOBAL_ROUTE_ARGS = -verbose\nexport OT_GRT_ABORT = 0\n")      # GLOBAL_ROUTE_ARGS is first read at grt
    r = KR.auto_write(str(k), "route")
    assert r and r["start"] == "grt" and r["reused_steps"][-1] == "cts"


def test_a_knob_of_an_earlier_stage_still_discards(tmp_path):
    k = base_kit(tmp_path / "a")
    cfg(k, (k / "config.mk").read_text() + "export PLACE_DENSITY = 0.5\n")              # read at place: place and cts no longer match
    r = KR.auto_write(str(k), "route")
    assert r and r["start"] == "place" and r["reused_steps"] == ["synth", "floorplan"]
    k2 = base_kit(tmp_path / "b")
    cfg(k2, (k2 / "config.mk").read_text() + "export CORE_UTILIZATION = 40\n")          # floorplan
    assert KR.auto_write(str(k2), "route") is None                                     # nothing past synth is reusable
    k3 = base_kit(tmp_path / "c")
    cfg(k3, (k3 / "config.mk").read_text() + "export OT_SOME_UNKNOWN_KNOB = 1\n")       # read by nobody we know: conservative, synth
    assert KR.auto_write(str(k3), "route") is None
    k4 = base_kit(tmp_path / "d")
    cfg(k4, (k4 / "config.mk").read_text() + "ifeq ($(X),1)\n")                         # a free-form line
    assert KR.auto_write(str(k4), "route") is None


def test_mixed_change_is_judged_by_its_earliest_variable(tmp_path):
    k = base_kit(tmp_path)
    cfg(k, (k / "config.mk").read_text() + "export OT_GRT_ABORT = 0\nexport CTS_CLUSTER_SIZE = 20\n")
    r = KR.auto_write(str(k), "route")
    assert r and r["start"] == "cts" and r["reused_steps"] == ["synth", "floorplan", "place"]


def test_no_snapshot_is_strict_and_a_comment_only_change_is_strict(tmp_path):
    k = base_kit(tmp_path / "a", "export OT_GRT_ABORT = 1\n")
    (k / KR.RESUME_FILE).unlink()
    base = KR._load_baseline(str(k))
    base.pop(KR.CONFIG_VARS_KEY)                                     # a baseline written before the snapshot existed
    (k / KR.INPUT_SHA_FILE).write_text(__import__("json").dumps(base))
    cfg(k, (k / "config.mk").read_text().replace("OT_GRT_ABORT = 1", "OT_GRT_ABORT = 0"))
    assert KR.auto_write(str(k), "route") is None
    k2 = base_kit(tmp_path / "b")
    cfg(k2, (k2 / "config.mk").read_text() + "# a comment\n")
    assert KR.auto_write(str(k2), "route") is None


def test_files_written_by_stage1_fast_are_not_inputs(tmp_path):
    k = base_kit(tmp_path)
    put(k / "stage1_fast.on", T0 + 900, "stage1_fast.py now\n")
    put(k / "abstract_exact.py.s1deferred", T0 + 900, "# deferred\n")
    r = KR.auto_write(str(k), "route")
    assert r and r["start"] == "grt" and r["reused_steps"][-1] == "cts"
    assert KR.is_stamp("stage1_fast.on") and KR.is_stamp("abstract_exact.py.s1deferred") and not KR.is_stamp("sub/stage1_fast.on")


def test_any_other_new_file_still_discards(tmp_path):
    k = base_kit(tmp_path)
    put(k / "new_hook.tcl", T0 + 900, "# unknown reader\n")
    assert KR.auto_write(str(k), "route") is None


def test_a_snapshot_that_is_not_the_recorded_content_is_not_used(tmp_path):
    import json
    k = base_kit(tmp_path)
    (k / KR.RESUME_FILE).unlink()
    base = KR._load_baseline(str(k))
    base["config.mk"] = "0" * 64                                     # the recorded sha moved on, the snapshot is of other content
    (k / KR.INPUT_SHA_FILE).write_text(json.dumps(base))
    cfg(k, (k / "config.mk").read_text() + "export OT_GRT_ABORT = 0\n")
    assert KR.auto_write(str(k), "route") is None
