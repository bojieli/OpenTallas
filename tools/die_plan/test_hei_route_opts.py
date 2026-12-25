"""ROUTE-OPTS: the ECO route takes -via_in_pin_bottom_layer / -via_in_pin_top_layer / -min_access_points from the unit's own
DETAILED_ROUTE_ARGS (S81-DSDV-LIVE t6: the repair route without them failed DRT-1231, no access point), nothing else.

The resume branch of hold_eco_internal_route.tcl is RUN with tclsh (as test_hei_ckpt_blocks.py does): the model's
ot_eco_detailed_route prints the argument list it was called with, so the command is judged by what it receives."""
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_hei_ckpt_blocks as ck  # noqa: E402
import hold_eco_internal_run as run  # noqa: E402

ROUTE = ck.ROUTE
BASE_ARGS = "-output_drc out/hei_drc.rpt -output_maze out/hei_maze.log -verbose 1"
T6_OPTS = "-via_in_pin_bottom_layer M2 -min_access_points 6"


@pytest.fixture(autouse=True)
def arg_printing_model(monkeypatch):
    monkeypatch.setattr(ck, "MODEL", ck.MODEL.replace('puts "DRT-RAN"', 'puts "DRT-RAN"; puts "DRT-ARGS $args"'))


def drt_args(out):
    return [ln[len("DRT-ARGS "):] for ln in out.splitlines() if ln.startswith("DRT-ARGS ")]


def resume(tmp_path, opts=None, route=None):
    env = {} if opts is None else {"OT_HEI_ROUTE_OPTS": opts}
    return ck.run_resume(tmp_path, route=route, env=env)


def test_no_option_leaves_the_route_command_unchanged(tmp_path):
    rc, out, err, rows = resume(tmp_path)
    assert rc == 0, err
    assert drt_args(out) == [BASE_ARGS]


def test_empty_option_string_leaves_the_route_command_unchanged(tmp_path):
    rc, out, err, rows = resume(tmp_path, "")
    assert rc == 0, err
    assert drt_args(out) == [BASE_ARGS]


def test_t6_options_are_appended_to_the_route_command(tmp_path):
    rc, out, err, rows = resume(tmp_path, T6_OPTS)
    assert rc == 0, err
    assert drt_args(out) == [BASE_ARGS + " " + T6_OPTS]
    assert "OT_HEI_ROUTE route options from DETAILED_ROUTE_ARGS: -via_in_pin_bottom_layer M2 -min_access_points 6" in out


@pytest.mark.parametrize("bad", ["-droute_end_iter 5", "-verbose 9", "-via_in_pin_bottom_layer", "-min_access_points six",
                                 "-via_in_pin_top_layer 6", "-or_seed 3"])
def test_anything_but_the_three_options_is_refused_before_the_route(tmp_path, bad):
    rc, out, err, rows = resume(tmp_path, bad)
    assert rc != 0 and rows is None and "DRT-RAN" not in out and "OT_HEI_ROUTE refusing OT_HEI_ROUTE_OPTS" in err


def test_all_three_route_calls_carry_the_options():
    text = ROUTE.read_text()
    assert text.count("-verbose 1 {*}$hei_ropts\n") == 2          # resume branch and main route
    assert text.count("\npin_access {*}$hei_ropts\n") == 1
    assert text.count("set hei_ropts [ot_hei_route_opts]\n") == 1


def test_mutant_without_the_options_in_the_resume_call_goes_red(tmp_path):
    text = ROUTE.read_text()
    old = "  ot_eco_detailed_route -output_drc $out/hei_drc.rpt -output_maze $out/hei_maze.log -verbose 1 {*}$hei_ropts\n"
    assert text.count(old) == 1
    mut = text.replace(old, old.replace(" {*}$hei_ropts", ""))
    rc, out, err, rows = resume(tmp_path, T6_OPTS, route=mut)
    assert rc == 0 and drt_args(out) == [BASE_ARGS]                # the options are gone: the check above would fail on this


def test_runner_reads_the_unit_config(tmp_path):
    cfg = tmp_path / "config.mk"
    cfg.write_text("export DETAILED_ROUTE_ARGS = -droute_end_iter 24 -verbose 1 -drc_report_iter_step 5 " + T6_OPTS + "\n")
    assert run.route_options_env(cfg) == T6_OPTS
    cfg.write_text("export DETAILED_ROUTE_ARGS = -droute_end_iter 24 -verbose 1 -drc_report_iter_step 5\n")
    assert run.route_options_env(cfg) == ""
    assert run.route_options_env(tmp_path / "missing.mk") == ""


def test_runner_refuses_an_unreadable_config(tmp_path):
    cfg = tmp_path / "config.mk"
    cfg.write_bytes(b"export DETAILED_ROUTE_ARGS = \xff -min_access_points 6\n")
    with pytest.raises(SystemExit) as e:
        run.route_options_env(cfg)
    assert "cannot be read" in str(e.value)
    d = tmp_path / "d"
    d.mkdir()
    with pytest.raises(SystemExit):
        run.route_options_env(d)


def test_runner_hands_the_options_to_the_container_only_when_there_are_some():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    assert src.count('env += ["-e", "OT_HEI_ROUTE_OPTS=" + ropts]') == 1
    assert "    if ropts:\n        env +=" in src
