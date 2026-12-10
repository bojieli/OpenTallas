#!/usr/bin/env python3
"""gen_core_kit_kv.apply_die_bays: opt-in die bays on core kits (default off = kit unchanged)"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
TOOL = REPO / "tools/die_plan"
sys.path[:0] = [str(HERE), str(TOOL)]
import gen_core_kit_kv as G

PLAN = {"partition_types": {"kv3_hub_Wi": {"clock": {"die_bays_macro_halo_um": 4.0}}, "kv3_plain": {}}}
CFG = "export DESIGN_NAME = x\nexport POST_PDN_TCL = /work/pg.tcl\n"


def kit(tmp_path):
    (tmp_path / "config.mk").write_text(CFG)
    return tmp_path


def test_default_off_leaves_the_kit_alone(tmp_path):
    k = kit(tmp_path)
    assert G.apply_die_bays(k, PLAN, "kv3_plain", TOOL, env={}) is False
    assert (k / "config.mk").read_text() == CFG and not (k / "die_bays.tcl").exists()


def test_env_switch_adds_the_hooks_chained_after_the_existing_one(tmp_path):
    k = kit(tmp_path)
    assert G.apply_die_bays(k, PLAN, "kv3_plain", TOOL, env={"OT_GEN_DIE_BAYS": "1"}) is True
    cfg = (k / "config.mk").read_text()
    assert "/work/post_pdn_bays_chain.tcl" in cfg and "/work/pg.tcl" not in cfg.split("POST_PDN_TCL")[-1].split("\n")[0]
    assert "source /work/pg.tcl" in (k / "post_pdn_bays_chain.tcl").read_text() and (k / "die_bays.tcl").exists()
    assert "DIE_BAYS_MACRO_HALO_UM" not in cfg


def test_plan_halo_key_switches_it_on_with_the_halo(tmp_path):
    k = kit(tmp_path)
    assert G.apply_die_bays(k, PLAN, "kv3_hub_Wi", TOOL, env={}) is True
    assert "export DIE_BAYS_MACRO_HALO_UM = 4.0" in (k / "config.mk").read_text()


def test_second_call_is_a_no_op(tmp_path):
    k = kit(tmp_path)
    G.apply_die_bays(k, PLAN, "kv3_hub_Wi", TOOL, env={})
    before = (k / "config.mk").read_text()
    G.apply_die_bays(k, PLAN, "kv3_hub_Wi", TOOL, env={})
    assert (k / "config.mk").read_text().count("DIE_BAYS_MACRO_HALO_UM") == 1 and before.count("post_pdn_bays_chain") == 1
