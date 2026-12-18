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
