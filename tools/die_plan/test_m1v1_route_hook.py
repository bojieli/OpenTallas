"""M1/V1 route hook: the kit check warns before the date, refuses after it, and accepts each way of sourcing the rules."""
import json
from pathlib import Path

import pytest

import gen_phys
import kit_contract as KC
import m1v1_wire

AFTER = KC.M1V1_REFUSE_AT + 1


def kit(tmp_path, config, post="puts grt_post\n"):
    (tmp_path / "config.mk").write_text(config)
    (tmp_path / "grt_post.tcl").write_text(post)
    return tmp_path


CFG = "export DESIGN_NAME = x\nexport POST_GLOBAL_ROUTE_TCL = /work/grt_post.tcl\n"


def test_missing_hook_warns_then_refuses(tmp_path):
    kd = kit(tmp_path, CFG)
    assert KC.m1v1_route_hook(kd, now=0)[0] == []
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]
    assert "m1v1_route_hook" in KC.TOOL_FAIL_CHECKS and "m1v1_route_hook" in KC.CHECKS


def test_commented_source_does_not_count(tmp_path):
    kd = kit(tmp_path, CFG, "# source /work/m1v1_route_rules.tcl\n")
    (kd / "m1v1_route_rules.tcl").write_text("# M1V1-RULES\n")
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]


def test_generator_install_passes_and_is_idempotent(tmp_path):
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    gen_phys.m1v1_route_install(kd)
    assert (kd / "grt_post.tcl").read_text().count("source /work/m1v1_route_rules.tcl") == 1
    assert KC.m1v1_route_hook(kd, now=AFTER) == ([], dict(applies=True))


def test_pre_detail_route_form_passes(tmp_path):
    kd = kit(tmp_path, "export PRE_DETAIL_ROUTE_TCL = /work/m1v1_route_rules.tcl\n")
    (kd / "m1v1_route_rules.tcl").write_text((Path(__file__).with_name("m1v1_route_rules.tcl")).read_text())
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_routed_kit_is_not_judged(tmp_path):
    kd = kit(tmp_path, CFG)
    done = kd / "run/results/asap7/x/base"
    done.mkdir(parents=True)
    (done / "5_2_route.odb").write_bytes(b"")
    assert KC.m1v1_route_hook(kd, now=AFTER) == ([], dict(applies=False))


def resumed(kd, log=""):
    for sub, name, text in (("results", "5_1_grt.odb", ""), ("logs", "5_1_grt.log", log)):
        d = kd / "run" / sub / "asap7/x/base"
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(text)


def test_resume_from_grt_needs_the_pre_detail_form(tmp_path):
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    resumed(kd)
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]
    m1v1_wire.install(kd)
    assert "export PRE_DETAIL_ROUTE_TCL = /work/m1v1_route_rules.tcl" in (kd / "config.mk").read_text()
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_grt_that_ran_the_hook_counts(tmp_path):
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    resumed(kd, "M1V1-RULES V1 spacing 27\n")
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_wire_uses_an_existing_pre_detail_hook_on_a_resumed_kit(tmp_path):
    kd = kit(tmp_path, CFG + "export PRE_DETAIL_ROUTE_TCL = /work/pre.tcl\n")
    (kd / "pre.tcl").write_text("puts pre\n")
    resumed(kd)
    before = (kd / "config.mk").read_text()
    m1v1_wire.install(kd)
    assert (kd / "config.mk").read_text() == before
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_fallback_needs_a_drt1231_log_and_passes_the_check(tmp_path):
    kd = kit(tmp_path, CFG)
    (kd / "bad.log").write_text("nothing\n")
    with pytest.raises(SystemExit):
        m1v1_wire.fallback(kd, kd / "bad.log", 20, 27)
    (kd / "drt.log").write_text("[ERROR DRT-1231] Pin x/CLK does not have access point\n")
    with pytest.raises(SystemExit):
        m1v1_wire.fallback(kd, kd / "drt.log", 25, 27)
    m1v1_wire.fallback(kd, kd / "drt.log", 20, 27)
    assert (kd / "m1v1_route_rules.tcl").read_text().startswith("set ::m1v1_nm {M1 20 V1 27}\n")
    assert json.loads((kd / "m1v1_fallback.json").read_text())["reason"] == "DRT-1231"
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []
