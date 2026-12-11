"""S81-SVC-PLANROWS 12-11: dsdv_svc_sx_hrow has a canonical legacy-core recipe, so its kit takes the PLAN row outline
(138.24 x 164.16 um) and pin table, never the old ref_tile floorplan.json 'spec outline' (216 x 216) that made the
scheduler report 'OUTLINE MISMATCH 216x216, plan 138.24x164.16' (no recipe -> private recipes_x.json -> NO-KIT)."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_core_kit_legacy as G

MOD = "dsdv_svc_sx_hrow"
REC = json.loads((HERE / "recipes.json").read_text())[MOD]


def test_recipe_points_at_the_closed_tile_spec_and_plan_variant():
    spec = json.loads((G.REPO / REC["ref_tile"] / "spec.json").read_text())
    assert spec["top"] == MOD and REC["io_hold"] == "sender_min"
    assert REC["defines"] == ["OT_SVC_H8"]                      # the svc rs types' verilog_defines select the H8 role ROM
    for f in spec["sources"] + REC["includes"]:
        assert (G.REPO / f).is_file(), f
    # every role ROM include the H8 branch of the top reads is carried (flat copy into the kit rtl/)
    src = (G.REPO / "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_sx_hrow.sv").read_text()
    h8 = src[src.index("`ifdef OT_SVC_H8"):]
    names = set(re.findall(r'`include "(dsdv_svc_sx_roles_h8\.svh)"', h8))
    assert names <= {Path(f).name for f in REC["includes"]}


def test_kit_outline_is_the_plan_row_not_the_ref_tile_floorplan():
    plan = json.loads((G.S81 / "die_plan.json").read_text())
    _t, hc = G.plan_core(plan, MOD)
    assert hc["outline_um"] == [138.24, 164.16]
    lef = (G.REPO / hc["lef"]).read_text()
    m = re.search(r"SIZE ([\d.]+) BY ([\d.]+)", lef)
    assert [float(m.group(1)), float(m.group(2))] == hc["outline_um"]
    fp = json.loads((G.REPO / REC["ref_tile"] / "floorplan.json").read_text())
    assert fp["die"][2:] == [216.0, 216.0]                      # the stale figure the scheduler quoted
    assert "floorplan.json" not in Path(G.__file__).read_text()  # the generator never reads it: DIE_AREA = plan outline


def test_main_rtl_has_no_fault_self_loop_so_the_recipe_carries_no_patch():
    # face_guard RAW FAIL self_loops 1 was the S-face fault pin flop feeding its own D (FACE-SELFLOOP, d4c611d033a):
    # the sticky state lives in an internal flop in the tree RTL, so the recipe needs no rtl_patch (an older tree takes the
    # r15 kit-local patch through a private recipe).
    assert "rtl_patches" not in REC
    src = (G.REPO / "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_sx_hrow.sv").read_text()
    assert "fault <= fault_s | chk" in src and "if (chk) fault <= 1'b1" not in src
