"""M1/V1 route hook: the kit check warns before the date, refuses after it, and accepts each way of sourcing the rules."""
from pathlib import Path

import gen_phys
import kit_contract as KC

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
