"""FALSE-DISCARD 12-17, review round 2: a variable whose (unchanged) value mentions a changed variable is judged by its own stage; the old-value / one-sided free-form
checks; a glob that names a stage1_fast output; the stale-kit advisory for kit_resume.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402
from test_kit_resume_auto import put, T0  # noqa: E402
from test_kit_resume_config_vars import base_kit, cfg  # noqa: E402


def flip(k, a="OT_GRT_ABORT = 1", b="OT_GRT_ABORT = 0"):
    cfg(k, (k / "config.mk").read_text().replace(a, b))
    return KR.auto_write(str(k), "route")


def test_a_place_variable_that_reads_the_changed_knob_discards_place_and_cts(tmp_path):
    for i, ref in enumerate(("$(OT_GRT_ABORT)", "${OT_GRT_ABORT}", "OT_GRT_ABORT")):
        k = base_kit(tmp_path / ("a%d" % i), "export OT_GRT_ABORT = 1\nexport PLACE_DENSITY = %s\n" % ref)
        r = flip(k)
        assert r is None or r["reused_steps"][-1] in ("synth", "floorplan"), ref
    k = base_kit(tmp_path / "b", "export OT_GRT_ABORT = 1\nexport CTS_ARGS = ${OT_GRT_ABORT}\n")
    r = flip(k)
    assert r is None or r["reused_steps"][-1] != "cts"
    k = base_kit(tmp_path / "d", "export OT_GRT_ABORT = 1\nexport PLACE_DENSITY = $(GLOBAL_ROUTE_ARGS)\nexport GLOBAL_ROUTE_ARGS = $(OT_GRT_ABORT)\n")      # through a grt variable
    r = flip(k)
    assert r is None or r["reused_steps"][-1] != "cts"


def test_a_later_reader_or_a_longer_name_keeps_the_checkpoint(tmp_path):
    k = base_kit(tmp_path / "c", "export OT_GRT_ABORT = 1\nexport GLOBAL_ROUTE_ARGS = $(OT_GRT_ABORT)\n")      # a grt variable reading it: still after cts
    assert flip(k)["start"] == "grt"
    k = base_kit(tmp_path / "e", "export OT_GRT_ABORT = 1\nexport PLACE_DENSITY = $(OT_GRT_ABORT_ITER)\n")      # a longer name is not a mention
    assert flip(k)["start"] == "grt"


def test_old_value_with_make_syntax_and_one_sided_free_form_lines_discard(tmp_path):
    k = base_kit(tmp_path / "a", "export OT_GRT_ABORT = $(shell echo 1)\n")
    assert flip(k, "$(shell echo 1)", "0") is None                   # the OLD value is not plain
    k2 = base_kit(tmp_path / "b", "ifeq ($(X),1)\nendif\n")
    cfg(k2, (k2 / "config.mk").read_text().replace("ifeq ($(X),1)\nendif\n", "") + "export OT_GRT_ABORT = 0\n")
    assert KR.auto_write(str(k2), "route") is None                   # a free-form line only in the OLD config
    k3 = base_kit(tmp_path / "c")
    cfg(k3, (k3 / "config.mk").read_text() + "ifeq ($(X),1)\nendif\nexport OT_GRT_ABORT = 0\n")
    assert KR.auto_write(str(k3), "route") is None                   # only in the NEW config


def test_a_glob_that_names_a_stage1_fast_file_makes_it_an_input(tmp_path):
    k = base_kit(tmp_path, "export OT_X = /work/stage1_fast.*\n")
    assert KR.drop_fast_stamps(str(k), ["config.mk", "stage1_fast.on"]) == ["config.mk", "stage1_fast.on"]
    assert KR.drop_fast_stamps(str(k), ["config.mk", "abstract_exact.py.s1deferred"]) == ["config.mk"]
    k2 = base_kit(tmp_path / "n")
    assert KR.drop_fast_stamps(str(k2), ["config.mk", "stage1_fast.on"]) == ["config.mk"]


def test_glob_in_tcl_bracket_paren_and_quote_forms_names_the_stamp(tmp_path):
    forms = ("foreach f [glob /work/stage1_fast.*] {source $f}", "x (/work/stage1_fast.*)", 'x "/work/stage1_fast.*"', "x {/work/stage1_fast.*}", "[glob stage1_fast.?n]")
    for i, form in enumerate(forms):
        k = base_kit(tmp_path / str(i))
        put(k / "cts_post.tcl", T0, "# cts hook\n" + form + "\n")
        assert KR.auto_write(str(k), "route")
        put(k / "stage1_fast.on", T0 + 900, "edited after cts\n")
        r = KR.auto_write(str(k), "route")
        assert r is None or r["start"] != "grt", form                 # a hook reads the stamp: an input, not bookkeeping
        assert KR.drop_fast_stamps(str(k), ["cts_post.tcl", "stage1_fast.on"]) == ["cts_post.tcl", "stage1_fast.on"], form
    k = base_kit(tmp_path / "plain")
    put(k / "stage1_fast.on", T0 + 900, "x\n")
    assert KR.auto_write(str(k), "route")["start"] == "grt"


def test_the_variable_cap_is_400_and_exactly_400_variables_are_still_checked(tmp_path, capsys):
    assert KR.CONFIG_VARS_CAP == 400
    # the kit has 2 variables, the edit adds GLOBAL_ROUTE_ARGS: n filler variables make 3 + n in all
    k = base_kit(tmp_path / "at", "".join("export V_%d = 1\n" % i for i in range(KR.CONFIG_VARS_CAP - 3)))
    capsys.readouterr()
    cfg(k, (k / "config.mk").read_text() + "export GLOBAL_ROUTE_ARGS = -verbose\n")      # a later-stage variable: kept below / at the cap
    assert KR.auto_write(str(k), "route")["start"] == "grt"
    assert "KW_RESUME_CONFIG_CAP" not in capsys.readouterr().err
    k = base_kit(tmp_path / "over", "".join("export V_%d = 1\n" % i for i in range(KR.CONFIG_VARS_CAP - 2)))
    capsys.readouterr()
    cfg(k, (k / "config.mk").read_text() + "export GLOBAL_ROUTE_ARGS = -verbose\n")      # one more: over the cap, loud, discarded
    assert KR.auto_write(str(k), "route") is None
    assert "KW_RESUME_CONFIG_CAP" in capsys.readouterr().err


def test_globs_that_cannot_name_the_stamp_keep_the_checkpoint(tmp_path):
    for i, form in enumerate(("foreach f [glob /work/fixes/*] {source $f}", "foreach f [glob /work/*] {puts $f}", "set l [lsort [glob -nocomplain /work/rpt/*]]",
                              "foreach f [glob /work/*.tcl] {source $f}", "foreach f [glob /work/clock_*.tcl] {source $f}", "if {[file exists /work/x?]} {puts 1}",
                              "glob /work/fixes/stage1_fast.*", "glob /work/rpt/*.on")):
        k = base_kit(tmp_path / str(i))
        put(k / "cts_post.tcl", T0, "# cts hook\n" + form + "\n")
        assert KR.auto_write(str(k), "route")
        put(k / "stage1_fast.on", T0 + 900, "written after the run\n")
        assert KR.auto_write(str(k), "route")["start"] == "grt", form
    # a literal stem or tail that matches the name counts; the as-written form matters for a bracket expression at the end
    for i, form in enumerate(("glob /work/stage1_fast.*", "glob /work/*.on", "glob stage1_fast.o[n]", "glob ./stage1_fast.?n")):
        k = base_kit(tmp_path / ("p%d" % i))
        put(k / "cts_post.tcl", T0, "# cts hook\n" + form + "\n")
        assert KR.drop_fast_stamps(str(k), ["cts_post.tcl", "stage1_fast.on"]) == ["cts_post.tcl", "stage1_fast.on"], form
    assert KR._glob_forms("/work/*") == [] and KR._glob_forms("/work/??") == []
    assert KR._glob_forms("/work/stage1_fast.o[n]") == ["stage1_fast.o[n]", "stage1_fast.o[n"]
