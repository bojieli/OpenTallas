import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_opts  # noqa: E402

T6 = "export DETAILED_ROUTE_ARGS = -droute_end_iter 24 -verbose 1 -drc_report_iter_step 5 -via_in_pin_bottom_layer M2 -min_access_points 6\n"
IQ = "export DETAILED_ROUTE_ARGS = -droute_end_iter 24 -verbose 1 -drc_report_iter_step 5\n"


def test_t6_line_gives_exactly_the_two_whitelisted_options():
    assert route_opts.route_options("export X = 1\n" + T6) == ["-via_in_pin_bottom_layer", "M2", "-min_access_points", "6"]


def test_iq_line_gives_nothing():
    assert route_opts.route_options(IQ) == []


def test_end_iteration_and_report_options_are_never_taken_over():
    toks = route_opts.route_options(T6)
    for bad in ("-droute_end_iter", "-verbose", "-drc_report_iter_step", "24", "5"):
        assert bad not in toks


def test_unknown_option_is_ignored_with_its_value():
    cfg = "export DETAILED_ROUTE_ARGS = -or_seed 7 -min_access_points 4 -remote_host x -via_in_pin_top_layer M6\n"
    assert route_opts.route_options(cfg) == ["-min_access_points", "4", "-via_in_pin_top_layer", "M6"]


def test_no_assignment_and_missing_config_give_nothing(tmp_path):
    assert route_opts.route_options("export MAX_ROUTING_LAYER = M7\n") == []
    assert route_opts.options_for_config(tmp_path / "nope.mk") == []
    r = subprocess.run([sys.executable, "-I", str(HERE / "route_opts.py"), str(tmp_path / "nope.mk")], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout == ""


def test_last_assignment_wins_and_plus_equals_appends():
    cfg = "export DETAILED_ROUTE_ARGS = -min_access_points 2\nexport DETAILED_ROUTE_ARGS += -via_in_pin_bottom_layer M2\nexport DETAILED_ROUTE_ARGS ?= -min_access_points 9\n"
    assert route_opts.route_options(cfg) == ["-min_access_points", "2", "-via_in_pin_bottom_layer", "M2"]
    assert route_opts.route_options(cfg + "export DETAILED_ROUTE_ARGS = -verbose 1\n") == []


def test_commented_out_line_does_not_count():
    assert route_opts.route_options("# export DETAILED_ROUTE_ARGS = -min_access_points 6\n") == []


@pytest.mark.parametrize("bad", ["-min_access_points", "-min_access_points six", "-via_in_pin_bottom_layer $(LAYER)", "-via_in_pin_top_layer 6"])
def test_a_whitelisted_option_without_a_usable_value_is_refused(bad):
    with pytest.raises(ValueError):
        route_opts.route_options("export DETAILED_ROUTE_ARGS = -verbose 1 %s\n" % bad)


def test_unreadable_config_is_refused_with_exit_2(tmp_path):
    cfg = tmp_path / "config.mk"
    cfg.write_bytes(b"export DETAILED_ROUTE_ARGS = \xff\xfe -min_access_points 6\n")     # given but unreadable as text
    r = subprocess.run([sys.executable, "-I", str(HERE / "route_opts.py"), str(cfg)], capture_output=True, text=True)
    assert r.returncode == 2 and r.stdout == "" and "route_opts" in r.stderr
    d = tmp_path / "dir.mk"
    d.mkdir()                                                                                 # a directory is not a readable config
    r = subprocess.run([sys.executable, "-I", str(HERE / "route_opts.py"), str(d)], capture_output=True, text=True)
    assert r.returncode == 2 and r.stdout == ""


def test_cli_prints_the_option_string_for_a_real_line(tmp_path):
    cfg = tmp_path / "config.mk"
    cfg.write_text(T6)
    r = subprocess.run([sys.executable, "-I", str(HERE / "route_opts.py"), str(cfg)], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout == "-via_in_pin_bottom_layer M2 -min_access_points 6\n"
    cfg.write_text(IQ)
    r = subprocess.run([sys.executable, "-I", str(HERE / "route_opts.py"), str(cfg)], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout == ""
