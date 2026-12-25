"""DIE-PADS 12-25 (COORD): detailed route of an S81 die block is refused unless every die pad over the block is blocked in the routed database.
    python3 -m pytest -q tools/die_plan/test_die_pads_block_1225.py"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_flow  # noqa: E402
import die_pads_block as D  # noqa: E402

MAKE = HERE.parents[1] / "physical" / "common_flow" / "grt183_make.sh"
PG = (1000, 2060, 1288, 2260, "pg", None, None)
TAP = (5000, 5000, 5400, 5400, "tap", "clknet", "clk_t1")
FULL = {ly: [PG[:4], (4900, 4900, 5500, 5500)] for ly in D.LAYERS}


def judge(pads, obs, top="M11"):
    layers = D.layers_to(top)
    return D.verdict(pads, D.missing(pads, obs, layers), layers)


def test_the_layers_end_at_the_top_signal_layer():
    assert D.layers_to("M11") == ["M8", "M9", "M10", "M11"]
    assert D.layers_to("M9") == ["M8", "M9"]
    assert D.layers_to("M7") == []
    with pytest.raises(ValueError):
        D.layers_to(None)


def test_layers_missing_from_the_technology():
    assert D.present(["M8", "M9", "M10", "M11"], ["M10", "M11"]) == ["M8", "M9"]
    with pytest.raises(SystemExit):
        D.present(["M8", "M9"], ["M8", "M9"])


def test_all_pads_blocked_passes():
    assert judge([PG, TAP], FULL)[0] == "blocked"


@pytest.mark.parametrize("layer", D.LAYERS)
def test_one_missing_layer_fails(layer):
    state, why = judge([PG, TAP], {k: v for k, v in FULL.items() if k != layer})
    assert state == "not blocked" and layer + " 2 of 2" in why


def test_a_blockage_that_covers_only_part_of_the_pad_fails():
    obs = dict(FULL, M8=[PG[:4], (5000, 5000, 5399, 5400)])
    assert D.missing([PG, TAP], obs, ["M8"]) == {"M8": [TAP]}
    assert judge([PG, TAP], obs)[0] == "not blocked"


def test_a_pad_across_a_bin_border_is_found():
    pad = (D.BIN - 100, 50, D.BIN + 100, 250, "pg", None, None)
    assert D.missing([pad], {"M8": [(0, 0, 3 * D.BIN, 300)]}, ["M8"]) == {"M8": []}


@pytest.mark.parametrize("pads", ([], [PG], [TAP]))
def test_nothing_examined_is_not_a_pass(pads):
    assert judge(pads, FULL)[0] == "not judged"


def test_layers_above_the_top_signal_layer_are_not_asked_for():
    assert judge([PG, TAP], {k: FULL[k] for k in ("M8", "M9")}, top="M9")[0] == "blocked"


def test_crossing_lists_foreign_nets_only():
    shapes = [("sig", "M8", (0, 2100, 9000, 2140)), ("clknet", "M8", (4000, 5100, 6000, 5140)), ("other", "M9", (5100, 0, 5140, 9000)),
              ("edge", "M8", (0, 2260, 9000, 2300))]
    assert [(n, ly, p[4], k) for n, ly, p, k in D.crossing(shapes, [PG, TAP])] == [("sig", "M8", "pg", "overlap"), ("other", "M9", "tap", "overlap")]


def test_crossing_with_a_spacing_lists_wires_that_are_too_close():
    def got(y0, space=40):
        return [k for *_, k in D.crossing([("n", "M8", (0, y0, 9000, y0 + 40))], [PG], space)]
    assert got(2260) == ["spacing"] and got(2299) == ["spacing"] and got(2300) == [] and got(2259) == ["overlap"] and got(2260, 0) == []


def kit(tmp_path, name="s81p_leaf", top="M11", die="s81", files=None):
    k = tmp_path / "kit"
    k.mkdir()
    for f in files if files is not None else D.DIE_FILES if die else ():
        (k / f).write_text(json.dumps(dict(die=die)))
    (k / "config.mk").write_text("export DESIGN_NAME = %s\nexport MAX_ROUTING_LAYER = M7\noverride export MAX_ROUTING_LAYER = %s\n" % (name, top))
    return str(k)


def rec(state):
    return lambda *a: dict(state=state, reason="r")


@pytest.mark.parametrize("state,rc", (("blocked", 0), ("not blocked", 3), ("not judged", 3)))
def test_the_gate_holds_everything_but_blocked(tmp_path, state, rc):
    got, line = D.gate(kit(tmp_path), "x.odb", env={}, runner=rec(state))
    assert got == rc and ("OT_DIE_PADS_HOLD" in line) == bool(rc)


def test_the_gate_uses_the_last_top_layer_of_the_config(tmp_path):
    seen = []
    D.gate(kit(tmp_path, top="M9"), "x.odb", env={}, runner=lambda k, d, t: seen.append(t) or dict(state="blocked", reason=""))
    assert seen == ["M9"]


def test_a_check_that_cannot_run_holds(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENROAD_EXE", shutil.which("false"))
    rc, line = D.gate(kit(tmp_path), str(tmp_path / "none.odb"), env={})
    assert rc == 3 and "no verdict" in line


def test_a_stale_record_is_not_read(tmp_path, monkeypatch):
    k = kit(tmp_path)
    Path(k, "die_pads_check.json").write_text(json.dumps(dict(state="blocked", reason="old run")))
    monkeypatch.setenv("OPENROAD_EXE", shutil.which("true"))
    assert D.gate(k, "x.odb", env={})[0] == 3


def never(*a):
    raise AssertionError("checked")


COLUMN = "col_h9_r1__t1__cl49d7a23e__pv2f96c04f"


@pytest.mark.parametrize("name", ("s81p_leaf", COLUMN, "col_h10_r0_p1__t1", "svc_hi_dsdv_svc_rs__t3"))
@pytest.mark.parametrize("die", ("s81", "phybr"))
def test_every_block_of_the_die_is_checked_whatever_its_name(tmp_path, name, die):
    assert D.gate(kit(tmp_path, name=name, die=die), "x.odb", env={}, runner=rec("not blocked"))[0] == 3


@pytest.mark.parametrize("die", D.OTHER_DIES)
def test_blocks_of_another_die_are_not_held(tmp_path, die):
    rc, line = D.gate(kit(tmp_path, name="kv3_pv", die=die), "x.odb", env={}, runner=never)
    assert rc == 0 and die in line and "not checked" in line


def test_an_s81_block_name_is_checked_even_under_another_die(tmp_path):
    assert D.gate(kit(tmp_path, name="s81p_x", die="s81_head"), "x.odb", env={}, runner=rec("not blocked"))[0] == 3


@pytest.mark.parametrize("name", (COLUMN, "ot_core"))
def test_a_kit_that_names_no_die_is_checked_and_says_so(tmp_path, name):
    k = kit(tmp_path, name=name, die=None)
    rc, line = D.gate(k, "x.odb", env={}, runner=rec("not blocked"))
    assert rc == 3 and "die of this kit unknown" in line
    assert D.gate(k, "x.odb", env={}, runner=rec("blocked"))[0] == 0


def test_one_file_is_enough_and_two_dies_or_a_broken_file_are_unknown(tmp_path):
    k = Path(kit(tmp_path, die="qwen_compute", files=("budget.json",)))
    assert D.kit_die(str(k)) == ("qwen_compute", "budget.json")
    (k / "freeze.json").write_text(json.dumps(dict(die="s81")))
    assert D.kit_die(str(k))[0] is None and D.gate(str(k), "x", env={}, runner=rec("not blocked"))[0] == 3
    (k / "freeze.json").write_text("{")
    assert D.kit_die(str(k))[0] is None


def test_a_core_that_ends_below_m8_is_not_checked(tmp_path):
    assert D.gate(kit(tmp_path, name="ot_core", top="M7", die=None), "x.odb", env={}, runner=never)[0] == 0


def test_the_top_layer_comes_from_the_environment_when_the_config_has_none(tmp_path):
    k = Path(kit(tmp_path, die=None))
    (k / "config.mk").write_text("export DESIGN_NAME = ot_core\n")
    assert D.gate(str(k), "x", env={"MAX_ROUTING_LAYER": "M7"}, runner=never)[0] == 0
    assert D.gate(str(k), "x", env={}, runner=never)[0] == 3


@pytest.mark.parametrize("side", range(4))
def test_every_edge_of_the_pad_is_compared(side):
    b = list(PG[:4])
    b[side] += 1 if side < 2 else -1
    assert D.missing([PG], {"M8": [tuple(b)]}, ["M8"]) == {"M8": [PG]}


def test_a_failed_run_holds_even_with_a_good_record(tmp_path, monkeypatch):
    exe = tmp_path / "openroad"
    exe.write_text("#!/bin/sh\necho '{\"state\": \"blocked\", \"reason\": \"x\"}' > \"$DPB_JSON\"\nexit ${FAKE_RC:-0}\n")
    exe.chmod(0o755)
    monkeypatch.setenv("OPENROAD_EXE", str(exe))
    k = kit(tmp_path)
    assert D.gate(k, "x.odb", env={})[0] == 0
    monkeypatch.setenv("FAKE_RC", "7")
    rc, line = D.gate(k, "x.odb", env={})
    assert rc == 3 and "openroad exit 7" in line


def test_an_acceptance_needs_a_reason(tmp_path):
    k = kit(tmp_path)
    assert D.gate(k, "x", env={D.ACCEPT_ENV: " "}, runner=rec("not blocked"))[0] == 3
    rc, line = D.gate(k, "x", env={D.ACCEPT_ENV: "trial route"}, runner=rec("not blocked"))
    assert rc == 0 and "accepted by" in line and "trial route" in line


def test_the_kit_generator_ships_both_files(tmp_path):
    core_flow.stage_grt183(tmp_path)
    for f in ("die_pads_block.py", "odb_short_scan.py"):
        assert (tmp_path / f).read_bytes() == (HERE / f).read_bytes()


def wrapped(tmp_path, ship=True, runs=1, name="s81p_x", die="s81"):
    """detail_route.tcl after the wrapper ran on a disposable copy of the ORFS scripts"""
    w, sd = tmp_path / "work", tmp_path / "scripts"
    w.mkdir()
    sd.mkdir()
    (w / "config.mk").write_text("export DESIGN_NAME = %s\nexport MAX_ROUTING_LAYER = M9\n" % name)
    if die:
        (w / "freeze.json").write_text(json.dumps(dict(die=die)))
    (sd / "global_route.tcl").write_text("load_design 4_cts.odb 4_cts.sdc\n")
    (sd / "detail_route.tcl").write_text("load_design 5_1_grt.odb 5_1_grt.sdc\n")
    for f in ("die_pads_block.py", "odb_short_scan.py") if ship else ():
        shutil.copyfile(HERE / f, w / f)
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(sd))
    for _ in range(runs):
        p = subprocess.run(["bash", str(MAKE), "true"], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=str(w))
    return w, (sd / "detail_route.tcl").read_text().splitlines(), p.stdout


def test_the_wrapper_puts_the_gate_before_the_design_is_loaded_once(tmp_path):
    w, lines, out = wrapped(tmp_path, runs=2)
    at = [i for i, x in enumerate(lines) if "OT_DIE_PADS gate" in x]
    assert len(at) == 1 and at[0] < lines.index("load_design 5_1_grt.odb 5_1_grt.sdc"), (lines, out)
    text = (w / "die_pads_gate.tcl").read_text()
    assert "$::env(RESULTS_DIR)/5_1_grt.odb" in text and "DESIGN_NAME" not in text and "error" in text


def test_a_kit_without_the_files_says_so(tmp_path):
    w, lines, out = wrapped(tmp_path, ship=False)
    assert not any("OT_DIE_PADS" in x for x in lines) and "OT_DIE_PADS NOT-RUN" in out


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh on this host")
@pytest.mark.parametrize("name,die,code", (("s81p_x", "s81", 1), (COLUMN, "s81", 1), (COLUMN, None, 1), ("kv3_pv", "qwen_kvsys", 0)))
def test_the_tcl_gate_stops_the_route(tmp_path, name, die, code):
    w, _, _ = wrapped(tmp_path, name=name, die=die)
    env = dict(os.environ, DESIGN_NAME=name, RESULTS_DIR=str(tmp_path), OPENROAD_EXE=shutil.which("false"))
    p = subprocess.run(["tclsh", str(w / "die_pads_gate.tcl")], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    assert (p.returncode != 0) == bool(code), p.stdout
    assert ("OT_DIE_PADS_HOLD" in p.stdout) == bool(code)
