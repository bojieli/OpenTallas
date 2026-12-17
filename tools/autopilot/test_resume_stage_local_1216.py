"""GRT-FLOW-FIX 12-16: (1) stage1_resume consults kit_resume.VAR_STAGE for a routing-layer change: --from place accepts MAX_ROUTING_LAYER, --from grt refuses and names
--from place; (2) the stage-local GRT knobs (OT_GRT_ABORT*, OT_GRT_RESID_*) appended to config.mk after CTS do not invalidate the earlier stages in
kit_resume.auto_plan (before: "inputs newer than synth ... config.mk, no content baseline" = full re-run); any other config.mk edit still does.
Kits are the real shape of test_kit_resume_auto.kit(): config.mk + hooks + stage results, with the gen-time .kw_inputs.json record.
    python3 -m pytest -q tools/autopilot/test_resume_stage_local_1216.py"""
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402
import stage1_resume as S1  # noqa: E402
from test_kit_resume_auto import T0, kit, put  # noqa: E402


def gen_kit(tmp, upto="cts", record=True):
    k = kit(tmp, upto)
    if record:
        KR.write_inputs(str(k))
    return k


def append(k, line, t=T0 + 900):
    p = Path(k) / "config.mk"
    p.write_text(p.read_text() + line)
    os.utime(p, (t, t))


# ---- (1) layer change through stage1_resume
def test_layer_change_resumes_from_place_and_names_place_from_grt():
    ok, bad = S1.check_sets(["MAX_ROUTING_LAYER=M11"], "place")
    assert ok == [("MAX_ROUTING_LAYER", "M11", "place")] and not bad
    ok, bad = S1.check_sets(["MAX_ROUTING_LAYER=M11", "MIN_ROUTING_LAYER=M2"], "grt")
    assert not ok and len(bad) == 2 and all("--from place" in b and "first affects place" in b for b in bad), bad
    assert "first affects synth" not in " ".join(bad)


def test_single_source_of_truth_is_kit_resume():
    assert S1.var_stage("MAX_ROUTING_LAYER") == KR.VAR_STAGE["MAX_ROUTING_LAYER"] == "place"


@pytest.mark.parametrize("key", KR.STAGE_LOCAL_GRT)
def test_stage_local_knobs_resume_from_grt_and_are_read_at_grt(key):
    assert KR.RUNNER_VARS[key] == "grt" and S1.var_stage(key) == "grt"
    ok, bad = S1.check_sets([key + "=0"], "grt")
    assert ok and not bad
    ok, bad = S1.check_sets([key + "=0"], "route")
    assert bad and "--from grt" in bad[0]


# ---- (2) auto_plan with a plain config.mk append
@pytest.mark.parametrize("line", ["export OT_GRT_ABORT = 0\n", "override export OT_GRT_ABORT_FALL_PCT = 25   # looser\n", "export OT_GRT_ABORT := 0\n", "export OT_GRT_ABORT = -1\n", "export OT_GRT_RESID_MAX = 999\nexport OT_GRT_ABORT_ITER_OVF = 50000\n"])
def test_a_stage_local_append_keeps_the_stages_before_grt(tmp_path, line):
    k = gen_kit(tmp_path)
    append(k, line)
    why = {}
    r = KR.auto_plan(str(k), "route", why_out=why)
    assert r and r["start"] == "grt" and r["reused_steps"] == ["synth", "floorplan", "place", "cts"], (r, why)


def test_before_the_fix_shape_is_a_full_rerun_for_any_other_variable(tmp_path):
    k = gen_kit(tmp_path)
    append(k, "export PLACE_DENSITY = 0.55\n")
    why = {}
    assert KR.auto_plan(str(k), "route", why_out=why) is None and "config.mk" in why["why"], why


def test_a_stage_local_line_together_with_another_variable_is_still_invalidating(tmp_path):
    k = gen_kit(tmp_path)
    append(k, "export OT_GRT_ABORT = 0\nexport PLACE_DENSITY = 0.55\n")
    assert KR.auto_plan(str(k), "route") is None


def test_a_knob_whose_name_only_starts_like_a_stage_local_one_is_not_allowed(tmp_path):
    k = gen_kit(tmp_path)
    append(k, "export OT_GRT_ABORTX = 0\n")
    assert KR.auto_plan(str(k), "route") is None
    k2 = gen_kit(tmp_path / "b")
    append(k2, "export OT_GRT_NET_LAYERS = 1\n")           # a GRT knob but not on the list: not proved stage-local here
    assert KR.auto_plan(str(k2), "route") is None


def test_no_content_baseline_keeps_the_conservative_refusal(tmp_path):
    k = gen_kit(tmp_path, record=False)                     # no .kw_inputs.json, no .kit_resume_inputs.json: nothing proves the rest of config.mk is unchanged
    append(k, "export OT_GRT_ABORT = 0\n")
    assert KR.auto_plan(str(k), "route") is None


def test_an_edit_of_the_rest_of_the_file_hidden_behind_a_stage_local_line_is_refused(tmp_path):
    k = gen_kit(tmp_path)
    p = Path(k) / "config.mk"
    p.write_text("export PLACE_DENSITY = 0.4\n" + p.read_text() + "export OT_GRT_ABORT = 0\n")
    os.utime(p, (T0 + 900, T0 + 900))
    assert KR.auto_plan(str(k), "route") is None


def test_a_config_edited_after_grt_completed_still_restarts_at_grt(tmp_path):
    k = gen_kit(tmp_path, "grt")
    append(k, "export OT_GRT_ABORT = 0\n", t=T0 + 5000)
    r = KR.auto_plan(str(k), "route")
    assert r and r["start"] == "grt" and r["reused_steps"] == ["synth", "floorplan", "place", "cts"], r


@pytest.mark.parametrize("line", [
    "export OT_GRT_ABORT := $(eval export MAX_ROUTING_LAYER = M11)0\n",       # sets the layer at parse time
    "export OT_GRT_ABORT = $(shell touch /tmp/x)0\n",                          # runs in every make invocation, synth included
    "export OT_GRT_ABORT = `touch /tmp/x`\n",
    "export OT_GRT_ABORT = 0; export MAX_ROUTING_LAYER = M11\n",
    "export OT_GRT_ABORT = 0 $(eval X=1)\n",
    "export OT_GRT_ABORT = 0 \\\nexport MAX_ROUTING_LAYER = M11\n",          # continuation
    "export OT_GRT_ABORT = 0x1\n",
    "export OT_GRT_ABORT =\n",
])
def test_a_knob_line_with_anything_but_a_plain_integer_value_is_refused(tmp_path, line):
    k = gen_kit(tmp_path)
    append(k, line)
    assert KR.auto_plan(str(k), "route") is None, line


def test_the_retired_ot_grt_stop_is_not_stage_local():
    assert "OT_GRT_STOP" not in KR.STAGE_LOCAL_GRT and "OT_GRT_STOP" not in KR.RUNNER_VARS


def _sha(text):
    import hashlib
    return hashlib.sha256(text.encode()).hexdigest()


def _only_stage_local(tmp_path, old, new, name):
    k = tmp_path / name
    k.mkdir()
    (k / "config.mk").write_text(new)
    return KR.config_only_stage_local(str(k), {"config.mk": _sha(old)})


def test_a_knob_appended_after_a_backslash_ending_line_is_its_continuation_and_is_refused(tmp_path):
    knob = "export OT_GRT_ABORT = 0\n"
    old = "export PLACE_DENSITY = 0.4 \\\n"                         # the baseline ends in a backslash: the append is the next line of PLACE_DENSITY for make
    assert not _only_stage_local(tmp_path, old, old + knob, "cont")
    assert not _only_stage_local(tmp_path, "A = 1\nB = 2 \\\n", "A = 1\nB = 2 \\\n" + knob + "C = 3\n", "mid")
    assert _only_stage_local(tmp_path, "A = 1\n", "A = 1\n" + knob, "plain_still_ok")
    k = gen_kit(tmp_path / "kit")
    p = Path(k) / "config.mk"
    p.write_text(p.read_text() + "export PLACE_DENSITY = 0.4 \\\n")
    KR.write_inputs(str(k))                                          # the gen record now has the trailing-backslash file
    append(k, knob)
    assert KR.auto_plan(str(k), "route") is None


def test_baseline_files_with_and_without_a_final_newline_or_a_trailing_blank_line(tmp_path):
    knob = "export OT_GRT_ABORT = 0\n"
    assert _only_stage_local(tmp_path, "A = 1", "A = 1\n" + knob, "nonl")                  # baseline had no final newline: the append added one
    assert _only_stage_local(tmp_path, "A = 1\n", "A = 1\n" + knob, "plain")
    assert _only_stage_local(tmp_path, "A = 1\n", "A = 1\n\n" + knob, "blank_before")       # the append put a blank line before the knob
    assert _only_stage_local(tmp_path, "A = 1\n\n", "A = 1\n\n" + knob, "trailing_blank")
    assert not _only_stage_local(tmp_path, "A = 1\n", "A = 2\n" + knob, "changed")


def test_the_knob_must_start_its_line(tmp_path):
    # `Y = bexport OT_GRT_ABORT = 0` is a different VALUE of Y; stripping from the middle of the line would hide it
    assert not _only_stage_local(tmp_path, "export Y = b\n", "export Y = bexport OT_GRT_ABORT = 0\n", "mid")
    assert not _only_stage_local(tmp_path, "export Y = b\n", "export Y = b export OT_GRT_ABORT = 0\n", "mid2")


def test_the_content_baseline_of_an_earlier_plan_also_proves_the_rest_unchanged(tmp_path):
    k = gen_kit(tmp_path, record=False)
    assert KR.auto_plan(str(k), "route")["start"] == "grt"       # a first, unedited plan writes the content baseline (.kit_resume_inputs.json)
    assert (Path(k) / KR.INPUT_SHA_FILE).exists()
    append(k, "export OT_GRT_ABORT = 0\n")
    r = KR.auto_plan(str(k), "route")
    assert r and r["start"] == "grt", r
