"""R86 P19: the placer's PRINTED density is compared with the requested OT_PLACE_DENSITY (the config line alone can be right while a fence/region hook sets its own).
    python3 -m pytest -q tools/autopilot/test_placer_density.py"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import placer_density as P  # noqa: E402

# the real lines of a kit's 3_3_place_gp.log (KV-PV-REBUILD c5_v2e_o11c, density 0.5)
GOOD = ("global_placement -density 0.5 -pad_left 0 -pad_right 0 -routability_driven -timing_driven -keep_resize_below_overflow 0.25\n"
        "OT_GPL_SPARSE global_placement -density 0.5 -pad_left 0 -pad_right 0 -timing_driven\n"
        "[INFO GPL-0035] Pin density area adjust:      -427.296 um^2\n"
        "[INFO GPL-0023] Placement target density:       0.5000\n"
        "[INFO GPL-0110] Timing-driven: new target density: 0.5039856\n"
        "[INFO GPL-1004] Minimum Feasible Density        0.0100 (cell_area / free_area)\n")


def kit(tmp_path, env_density=None, cfg_density="0.35", log=GOOD, with_log=True):
    k = tmp_path / "kit"
    (k / "run/logs/asap7/dp_u/base").mkdir(parents=True)
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\n" + ("export PLACE_DENSITY = %s\n" % cfg_density if cfg_density else ""))
    if env_density is not None:
        (k / "kit_env_provenance.json").write_text(json.dumps({"source": "private-spec", "env": {"OT_PLACE_DENSITY": env_density}}))
    if with_log:
        (k / "run/logs/asap7/dp_u/base/3_3_place_gp.log").write_text(log)
    return k


def test_the_real_log_lines_are_read():
    cmds, targets = P.printed(GOOD)
    assert cmds == ["0.5", "0.5"] and targets == ["0.5"]                    # GPL-0035 / GPL-0110 / GPL-1004 are not the target


def test_a_placer_that_printed_the_requested_density_passes(tmp_path):
    k = kit(tmp_path, env_density="0.50", cfg_density="0.5")
    v, line = P.check(k)
    assert v == "PASS" and "requested 0.5 (kit_env_provenance.json env OT_PLACE_DENSITY)" in line and "2 command line(s) and 1 target line(s)" in line
    assert P.main([str(k)]) == 0


def test_a_fence_that_sets_its_own_density_fails_although_the_config_line_is_right(tmp_path):
    """the P19 case: config.mk says 0.35 (and the knob is recorded as consumed), the placer ran at 0.5"""
    k = kit(tmp_path, env_density="0.35", cfg_density="0.35")
    v, line = P.check(k)
    assert v == "FAIL" and "requested 0.35" in line and "placer printed 0.5" in line and "the knob changed nothing" in line
    assert P.main([str(k)]) == P.FAIL_RC


def test_one_wrong_command_line_among_right_ones_fails(tmp_path):
    log = GOOD.replace("OT_GPL_SPARSE global_placement -density 0.5", "OT_GPL_SPARSE global_placement -density 0.4").replace("0.5000", "0.3500")
    k = kit(tmp_path, env_density="0.35", log=log)
    v, line = P.check(k)
    assert v == "FAIL" and "0.4, 0.5" in line                                # the 0.5 command line and the 0.4 one are both off; 0.35 target is right


def test_a_wrong_printed_target_fails_even_when_every_command_line_is_right(tmp_path):
    log = "global_placement -density 0.35 -pad_left 0\n[INFO GPL-0023] Placement target density:       0.5000\n"
    v, line = P.check(kit(tmp_path, env_density="0.35", log=log))
    assert v == "FAIL" and "GPL-0023 target 0.5" in line


def test_no_log_or_a_log_without_a_density_is_not_measured_never_a_pass(tmp_path):
    k = kit(tmp_path, env_density="0.35", with_log=False)
    assert P.check(k)[0] == "NOT-MEASURED" and P.main([str(k)]) == 0
    k2 = kit(tmp_path / "b", env_density="0.35", log="[INFO GPL-0035] Pin density area adjust: 1 um^2\n")
    v, line = P.check(k2)
    assert v == "NOT-MEASURED" and "prints no -density command line and no GPL-0023 line" in line


def test_the_config_line_is_the_request_when_there_is_no_provenance_record(tmp_path):
    k = kit(tmp_path, cfg_density="0.5")
    assert P.check(k)[0] == "PASS"
    k2 = kit(tmp_path / "b", cfg_density="0.3")
    v, line = P.check(k2)
    assert v == "FAIL" and "config.mk PLACE_DENSITY" in line


def test_a_kit_that_requests_nothing_has_nothing_to_check(tmp_path):
    k = kit(tmp_path, cfg_density=None)
    assert P.check(k)[0] == "NOTHING-REQUESTED" and P.main([str(k)]) == 0


@pytest.mark.parametrize("raw,want", [("0.30", "0.3"), ("0.350", "0.35"), ("0.5", "0.5")])
def test_values_are_compared_as_numbers_not_strings(tmp_path, raw, want):
    log = "global_placement -density %s -pad_left 0\n[INFO GPL-0023] Placement target density:       %s0000\n" % (want, want)
    k = kit(tmp_path, env_density=raw, log=log)
    assert P.check(k)[0] == "PASS"
