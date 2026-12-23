"""GRT-FLOW-FIX 12-16: (1) stage1_resume consults kit_resume.VAR_STAGE for a routing-layer change: --from place accepts MAX_ROUTING_LAYER, --from grt refuses and names
--from place; (2) the stage-local GRT knobs (OT_GRT_ABORT*, OT_GRT_RESID_*) appended to config.mk after CTS do not invalidate the earlier stages in
kit_resume.auto_plan (before: "inputs newer than synth ... config.mk, no content baseline" = full re-run); any other config.mk edit still does.
Kits are the real shape of test_kit_resume_auto.kit(): config.mk + hooks + stage results, with the gen-time .kw_inputs.json record.
    python3 -m pytest -q tools/autopilot/test_resume_stage_local_1216.py"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402
HERE_KR = Path(KR.__file__)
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


# ---- 12-17 follow-ups: CRLF, a knob comment ending in a backslash, comment lines above a knob, a stale baseline
KNOB = "export OT_GRT_ABORT = 0\n"


def test_crlf_backslash_continuation_is_refused_and_a_crlf_file_is_otherwise_accepted(tmp_path):
    assert not _only_stage_local(tmp_path, "export PLACE_DENSITY = 0.4 \\\r\n", "export PLACE_DENSITY = 0.4 \\\r\n" + KNOB.replace("\n", "\r\n"), "crlf_cont")
    assert not _only_stage_local(tmp_path, "export PLACE_DENSITY = 0.4 \\\r\n", "export PLACE_DENSITY = 0.4 \\\r\n# note\r\n" + KNOB.replace("\n", "\r\n"), "crlf_cont_comment")
    assert _only_stage_local(tmp_path, "A = 1\r\nB = 2\r\n", "A = 1\r\nB = 2\r\n" + KNOB.replace("\n", "\r\n"), "crlf_ok")


def test_a_knob_whose_own_comment_ends_in_a_backslash_is_not_stripped(tmp_path):
    assert not _only_stage_local(tmp_path, "A = 1\n", "A = 1\nexport OT_GRT_ABORT = 0 # arm \\\nexport MAX_ROUTING_LAYER = M11\n", "bs_comment")
    assert not _only_stage_local(tmp_path, "A = 1\n", "A = 1\nexport OT_GRT_ABORT = 0 # arm \\\r\nexport MAX_ROUTING_LAYER = M11\r\n", "bs_comment_crlf")
    assert _only_stage_local(tmp_path, "A = 1\n", "A = 1\nexport OT_GRT_ABORT = 0   # arm, no backslash\n", "comment_ok")
    # inserted before an existing line: make joins that line to the comment, so the baseline line B is swallowed although stripping the knob gives the baseline back
    assert not _only_stage_local(tmp_path, "A = 1\nB = 2\n", "A = 1\nexport OT_GRT_ABORT = 0 # arm \\\nB = 2\n", "swallows_next")
    assert not _only_stage_local(tmp_path, "A = 1\r\nB = 2\r\n", "A = 1\r\nexport OT_GRT_ABORT = 0 # arm \\\r\nB = 2\r\n", "swallows_next_crlf")


def test_comment_and_blank_lines_directly_above_a_knob_are_stripped_with_it(tmp_path):
    assert _only_stage_local(tmp_path, "A = 1\n", "A = 1\n# ARM-SETTING aborts off\n" + KNOB, "above")
    assert _only_stage_local(tmp_path, "A = 1\n", "A = 1\n\n# ARM-SETTING\n# second line\n\n" + KNOB, "above_many")
    assert _only_stage_local(tmp_path, "A = 1\n# kit note\n", "A = 1\n# kit note\n# ARM-SETTING\n" + KNOB, "baseline_comment_kept")
    assert not _only_stage_local(tmp_path, "A = 1\n", "A = 1\n# ARM-SETTING \\\n" + KNOB, "comment_with_backslash_above")
    assert not _only_stage_local(tmp_path, "A = 1\n", "A = 2\n# ARM-SETTING\n" + KNOB, "other_edit")
    assert not _only_stage_local(tmp_path, "A = 1\n", "A = 1\n# ARM-SETTING\nexport OT_GRT_ABORT = 0\nB = 3\n", "edit_after")


def edit_before_synth(k, text):
    """the owning lane edits config.mk after gen with an OLD mtime (before synth ran): the gen-time record is stale"""
    p = Path(k) / "config.mk"
    p.write_text(text)
    os.utime(p, (T0, T0))


@pytest.mark.parametrize("append_text", ["# ARM-SETTING aborts off\nexport OT_GRT_ABORT = 0\n", "export OT_GRT_ABORT = 0  # ARM-SETTING aborts off\n"])
def test_a_config_edited_before_synth_with_an_old_mtime_still_resumes_at_grt(tmp_path, append_text):
    k = gen_kit(tmp_path)                                   # .kw_inputs.json = the gen-time sha
    edit_before_synth(k, (Path(k) / "config.mk").read_text() + "export PLACE_DENSITY = 0.35\n")
    assert KR.auto_plan(str(k), "route")["start"] == "grt"  # a plan before the append records the content baseline as it is now
    append(k, append_text)
    r = KR.auto_plan(str(k), "route")
    assert r and r["start"] == "grt" and r["reused_steps"] == ["synth", "floorplan", "place", "cts"], r


def test_the_stale_entry_is_replaced_but_only_for_an_input_not_newer_than_its_own_step(tmp_path):
    k = gen_kit(tmp_path)
    KR.auto_plan(str(k), "route")
    gen_sha = json.loads((Path(k) / KR.INPUT_SHA_FILE).read_text())["config.mk"]
    edit_before_synth(k, (Path(k) / "config.mk").read_text() + "export PLACE_DENSITY = 0.35\n")
    KR.auto_plan(str(k), "route")
    assert json.loads((Path(k) / KR.INPUT_SHA_FILE).read_text())["config.mk"] != gen_sha          # refreshed: the mtime is older than the end of synth
    # an edit AFTER synth is not recorded as unchanged content: it must keep invalidating
    k2 = gen_kit(tmp_path / "b")
    KR.auto_plan(str(k2), "route")
    old = json.loads((Path(k2) / KR.INPUT_SHA_FILE).read_text())["config.mk"]
    append(k2, "export PLACE_DENSITY = 0.35\n", t=T0 + 250)
    assert KR.auto_plan(str(k2), "route") is None
    assert json.loads((Path(k2) / KR.INPUT_SHA_FILE).read_text())["config.mk"] == old


def test_the_refusal_names_the_rebaseline_step_and_the_cli_records_without_planning(tmp_path):
    k = gen_kit(tmp_path)
    edit_before_synth(k, (Path(k) / "config.mk").read_text() + "export PLACE_DENSITY = 0.35\n")
    (Path(k) / KR.INPUT_SHA_FILE).write_text(json.dumps({"config.mk": "0" * 64}))              # a stale baseline that the refresh did not get to correct
    append(k, KNOB)
    why = {}
    assert KR.auto_plan(str(k), "route", why_out=why) is None
    assert "kit_resume.py rebaseline KIT" in why["why"] and "BEFORE appending knob lines" in why["why"], why      # the refusal names the sanctioned re-baseline step
    r = subprocess.run([sys.executable, "-I", str(HERE_KR), "rebaseline", str(k)], capture_output=True, text=True)
    assert r.returncode == 0 and "KW_REBASELINE" in r.stderr and not (Path(k) / "resume.json").exists(), (r.stdout, r.stderr)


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


def test_a_knob_inside_a_define_or_conditional_block_is_refused_but_one_after_it_is_not(tmp_path):
    knob = "export OT_GRT_ABORT = 0\n"
    d_old = "define MACRO\nbody\nendef\nA = 1\n"
    assert not _only_stage_local(tmp_path, d_old, "define MACRO\nbody\n" + knob + "endef\nA = 1\n", "in_define")
    assert _only_stage_local(tmp_path, d_old, d_old + knob, "after_define")
    i_old = "ifeq ($(X),1)\nA = 1\nendif\nB = 2\n"
    assert not _only_stage_local(tmp_path, i_old, "ifeq ($(X),1)\nA = 1\n" + knob + "endif\nB = 2\n", "in_ifeq")
    assert _only_stage_local(tmp_path, i_old, i_old + knob, "after_ifeq")
    for kw in ("ifneq ($(X),1)", "ifdef X", "ifndef X", "override define M", "export define M"):
        old = kw + "\nA = 1\n" + ("endef\n" if "define" in kw else "endif\n")
        assert not _only_stage_local(tmp_path, old, kw + "\n" + knob + "A = 1\n" + ("endef\n" if "define" in kw else "endif\n"), "in_" + kw.split()[0] + str(len(kw)))
    # unbalanced file: a knob appended at the end is inside the still open block
    assert not _only_stage_local(tmp_path, "ifeq ($(X),1)\nA = 1\n", "ifeq ($(X),1)\nA = 1\n" + knob, "open_block")
    # nested: closed inner, open outer
    assert not _only_stage_local(tmp_path, "ifdef A\nifdef B\nX = 1\nendif\n", "ifdef A\nifdef B\nX = 1\nendif\n" + knob, "nested")
    # a comment that looks like a block opener is not one
    assert _only_stage_local(tmp_path, "# ifeq (a,b)\nA = 1\n", "# ifeq (a,b)\nA = 1\n" + knob, "comment_opener")


# ---- TOOLFIX 12-23: routing variables must not void the placement checkpoint
@pytest.mark.parametrize("key", ["PRE_GLOBAL_ROUTE_TCL", "POST_GLOBAL_ROUTE_TCL", "SKIP_INCREMENTAL_REPAIR"])
def test_global_route_variables_resume_from_grt_not_synth(key):
    assert KR.VAR_STAGE[key] == "grt" and S1.var_stage(key) == "grt"
    ok, bad = S1.check_sets([key + "=1"], "grt")
    assert ok and not bad
    ok, bad = S1.check_sets([key + "=1"], "place")                      # resuming earlier than the first reader is fine too
    assert ok and not bad
