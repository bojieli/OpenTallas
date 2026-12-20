"""S81-COL-LANE 12-13 PAD-KEEPOUT: pad_keepout.tcl pad / halo counts (Tcl proc run against a fake odb in tclsh; the 94134-pad
unit itself needs OpenROAD and is not reproduced here; test_pad_keepout_route.py routes a fixture in real OpenROAD) and the gen_phys
wiring (plan key pad_keepout decides for any type; key absent = on for S81 leaves only; S81-LEAF-OVF 12-17)."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as G
import schema as S

HERE = Path(__file__).resolve().parent
TCL = HERE / "pad_keepout.tcl"

FAKE = r"""
namespace eval ord {}
namespace eval odb {}
set ::made {}
proc mk {name props} { set ::props($name) $props; proc $name {m} "dict get \$::props($name) \$m" }
proc box {name l x0 y0 x1 y1} { mk $name [dict create getTechLayer $l xMin $x0 yMin $y0 xMax $x1 yMax $y1 isVia 0] }
mk L7 [dict create getName M7]
mk L8 [dict create getName M8]
mk L9 [dict create getName M9]
mk TECH [dict create findLayer_M8 L8]
proc TECH {m args} { return [expr {$args eq "M8" ? "L8" : "L9"}] }
mk DB {getTech TECH}
proc ord::get_db_block {} { return BLK }
proc ord::get_db {} { return DB }
proc odb::dbObstruction_create {blk lay x0 y0 x1 y1} { lappend ::made [list obs [$lay getName] $x0 $y0 $x1 $y1]; return OBS[llength $::made] }
proc odb::dbIntProperty_create {o name v} { lappend ::props_made [list $o $name $v] }
proc odb::dbIntProperty_find {o name} { foreach r $::props_made { if {[lindex $r 0] eq $o && [lindex $r 1] eq $name} { return PROP } }; return NULL }
proc odb::dbBlockage_create {blk x0 y0 x1 y1} { lappend ::made [list blk $x0 $y0 $x1 $y1] }
mk DIE {xMin 0 yMin 0 xMax 100000 yMax 100000}
box W1 L7 10000 0 10400 100000
mk SW1 {getWires W1}
mk PG1 {getSigType POWER getSWires SW1}
mk SIG {getSigType SIGNAL getSWires {}}
box TB1 L7 50000 50000 50200 50200
mk BP1 {getBoxes TB1}
mk BT1 {getName clk_t0 getBPins BP1}
box TB2 L7 60000 60000 60200 60200
mk BP2 {getBoxes TB2}
mk BT2 {getName rst_n_t1 getBPins BP2}
box TB3 L7 100 100 300 300
mk BP3 {getBoxes TB3}
mk BT3 {getName clk_t2 getBPins BP3}
box TB4 L7 70000 70000 70200 70200
mk BP4 {getBoxes TB4}
mk BT4 {getName data_o getBPins BP4}
box TB5 L7 80000 80000 80200 80200
mk BP5 {getBoxes TB5}
mk BT5 {getName strap_clk getBPins BP5}
mk BLK [dict create getDefUnits 1000 getDieArea DIE getNets [list PG1 SIG] getBTerms [list BT1 BT2 BT3 BT4 BT5] getObstructions {}]
source $env(PAD_TCL)
puts "KEEP [ot_pad_keepout]"
puts "HALO [ot_pad_halo]"
puts "OBS [llength [lsearch -all -glob $::made obs*]] BLK [llength [lsearch -all -glob $::made blk*]]"
puts "M8 [llength [lsearch -all -glob $::made {obs M8 *}]] M9 [llength [lsearch -all -glob $::made {obs M9 *}]]"
puts "FIRSTBLK [lindex [lsearch -inline -glob $::made blk*] 0]"
puts "BLK1 [lsearch -inline -glob $::made blk*]"
puts "MARKED [llength [lsearch -all -index 1 $::props_made OT_PAD_KEEPOUT]] [lsort -unique [lmap r $::props_made {lrange $r 1 2}]]"
puts "BLOCKMARK [lsearch -all -inline -index 0 $::props_made BLK]"
"""


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh missing")
def test_pad_list_obstruction_and_halo_counts_on_a_fake_database(tmp_path):
    f = tmp_path / "fake.tcl"
    f.write_text(FAKE)
    r = subprocess.run(["tclsh", str(f)], env={"PAD_TCL": str(TCL), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr + r.stdout
    out = r.stdout
    # 21 PG sites (y = 2.16 + 4.32 k um, none inside 4.411 um of an edge) + 2 tap pads (clk_t0, rst_n_t1; clk_t2 is within 1 um of the
    # die corner, data_o is no clock / reset, strap_clk is skipped)
    assert "OT_PAD_KEEPOUT pads=23 pg=21 tap=2 obstructions=46" in out
    assert "KEEP 46" in out
    assert "OT_PAD_HALO tap pads=2 halo_dbu=500" in out and "HALO 2" in out
    assert "OBS 46 BLK 2" in out and "M8 23 M9 23" in out
    assert "MARKED 46 {OT_PAD_KEEPOUT 1} {OT_PAD_KEEPOUT_ROUTE 1}" in out   # every keepout carries the property the removal keys on
    assert "BLOCKMARK {BLK OT_PAD_KEEPOUT_ROUTE 1}" in out                # and the block remembers it was routed with the keepout (F5)
    assert "OT_PAD_KEEPOUT_REMOVE removed=0 pad_matched=0 kept=0" in out


def test_tcl_proc_contract():
    t = TCL.read_text()
    for proc in ("ot_pad_list", "ot_pad_keepout", "ot_pad_keepout_remove", "ot_pad_halo"):
        assert "proc %s " % proc in t
    assert "OT_PAD_HALO_UM" in t and "foreach L {M8 M9}" in t


def kit(tmp_path, gpl="/work/face_flops.tcl", grt="/work/hold_repair_pre.tcl", extra=""):
    kd = tmp_path / "kit"
    kd.mkdir()
    lines = ["export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl", "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl"]
    if gpl != "/work/face_flops.tcl":
        lines.append("override export PRE_GLOBAL_PLACE_TCL = %s" % gpl)
    if grt != "/work/hold_repair_pre.tcl":
        lines.append("override export PRE_GLOBAL_ROUTE_TCL = %s" % grt)
    (kd / "config.mk").write_text("\n".join(lines) + "\n" + extra)
    return kd


LEAF = "ot_s81sl_leaf__t15"
KV_LEAF = "ot_s81sl_kv_leaf__t4"
COL = "col_h9_r0_p5__t1__pv5c8f2166"


RULE = [  # (tn, t, wanted with the shipped default OFF, wanted after the follow-up PAD_KEEPOUT_LEAF_DEFAULT = True)
    (LEAF, {}, False, True), (KV_LEAF, {}, False, True), (LEAF + "__pv5c8f2166", {}, False, True),   # S81 leaves, key absent
    (LEAF, {"pad_keepout": True}, True, True), (KV_LEAF, {"pad_keepout": True}, True, True),         # leaves opt in with the key
    (LEAF, {"pad_keepout": False}, False, False), (KV_LEAF, {"pad_keepout": False}, False, False),    # an explicit false wins
    (COL, {}, False, False), (COL, {"pad_keepout": True}, True, True), (COL, {"pad_keepout": False}, False, False),   # columns unchanged
    ("hd_serdes_n", {}, False, False), ("slice_kv_x", {}, False, False), ("svc_lo_dsdv_svc_rs__t1", {}, False, False),  # other types
    ("s81sl_leaf__t15", {}, False, False), ("xot_s81sl_leaf__t15", {}, False, False), ("ot_s81sl_leafy__t1", {}, False, False),
    ("hd_serdes_n", {"pad_keepout": True}, True, True), (None, {}, False, False)]                       # an explicit true wins for any type


@pytest.mark.parametrize("tn,t,off,on", RULE)
def test_keepout_wanted_rule(monkeypatch, tn, t, off, on):
    assert G.PAD_KEEPOUT_LEAF_DEFAULT is False                     # review B3: shipped default OFF
    assert G.pad_keepout_wanted(tn, t) is off
    monkeypatch.setattr(G, "PAD_KEEPOUT_LEAF_DEFAULT", True)       # the one-line follow-up: S81 leaves only
    assert G.pad_keepout_wanted(tn, t) is on


def test_column_type_with_the_key_gets_the_chained_hooks(tmp_path):
    kd = kit(tmp_path, grt="/work/grt_pre_nonport.tcl")      # the LAST assignment is the one chained
    before = (kd / "config.mk").read_text()
    rows = G.install_pad_keepout(kd, COL, {"pad_keepout": True})
    assert rows == [("PRE_GLOBAL_PLACE_TCL", "pad_gpl_pre.tcl", "/work/face_flops.tcl"),
                    ("PRE_GLOBAL_ROUTE_TCL", "pad_grt_pre.tcl", "/work/grt_pre_nonport.tcl"),
                    ("POST_DETAIL_ROUTE_TCL", "pad_drt_post.tcl", None)]
    assert (kd / "pad_keepout.tcl").read_bytes() == TCL.read_bytes()
    assert (kd / "pad_gpl_pre.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_halo", "source /work/face_flops.tcl"]
    assert (kd / "pad_grt_pre.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout",
                                                                      "source /work/grt_pre_nonport.tcl"]
    # no POST_DETAIL_ROUTE_TCL in the kit: the removal runs alone (never a refusal)
    assert (kd / "pad_drt_post.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout_remove"]
    mk = (kd / "config.mk").read_text()
    assert mk.startswith(before)
    assert mk[len(before):].splitlines()[-3:] == ["override export PRE_GLOBAL_PLACE_TCL = /work/pad_gpl_pre.tcl",
                                                   "override export PRE_GLOBAL_ROUTE_TCL = /work/pad_grt_pre.tcl",
                                                   "override export POST_DETAIL_ROUTE_TCL = /work/pad_drt_post.tcl"]


def test_the_post_route_removal_chains_the_kits_last_post_detail_route_hook(tmp_path):
    kd = kit(tmp_path, extra="export POST_DETAIL_ROUTE_TCL = /work/post_drt_chain.tcl\n"
                             "export POST_DETAIL_ROUTE_TCL = /work/ot_post_drt_prehook.tcl\n")
    rows = G.install_pad_keepout(kd, LEAF, {"pad_keepout": True})
    assert rows[-1] == ("POST_DETAIL_ROUTE_TCL", "pad_drt_post.tcl", "/work/ot_post_drt_prehook.tcl")
    # the kit's own hook first (keepouts still in place), then the removal; nothing after it, so ORFS writes the db next
    assert (kd / "pad_drt_post.tcl").read_text().splitlines()[1:] == ["source /work/ot_post_drt_prehook.tcl", "source /work/pad_keepout.tcl",
                                                                       "ot_pad_keepout_remove"]
    assert (kd / "config.mk").read_text().splitlines()[-1] == "override export POST_DETAIL_ROUTE_TCL = /work/pad_drt_post.tcl"


@pytest.mark.parametrize("tn,t", [(COL, {}), (COL, {"pad_keepout": False}), (LEAF, {"pad_keepout": False}),
                                  ("hd_serdes_n", {}), ("slice_kv_x", {})])
def test_other_types_and_absent_key_leave_the_kit_byte_identical(tmp_path, tn, t):
    kd = kit(tmp_path)
    before = sorted((p.name, p.read_bytes()) for p in kd.iterdir())
    assert G.install_pad_keepout(kd, tn, t) == []
    assert sorted((p.name, p.read_bytes()) for p in kd.iterdir()) == before


@pytest.mark.parametrize("chain", [["source /work/m9stack.tcl", "puts base"],                       # m9apply's prepend on the base
                                   ["source /work/inner.tcl"]])                                      # ... one file down the chain
def test_m9apply_before_install_lays_the_keepout_again_after_m9stack(tmp_path, chain):
    """F4: the reverse order (m9apply already prepended m9stack.tcl to the base chain): the wrapper calls ot_pad_keepout again after
    the base, because m9stack destroys every M8 / M9 obstruction (measured: test_pad_keepout_route.py f4)."""
    kd = kit(tmp_path, grt="/work/grt_pre_nonport.tcl")
    (kd / "grt_pre_nonport.tcl").write_text("\n".join(chain) + "\n")
    (kd / "inner.tcl").write_text("source /work/m9stack.tcl\n")
    G.install_pad_keepout(kd, COL, {"pad_keepout": True})
    grt = (kd / "pad_grt_pre.tcl").read_text().splitlines()
    assert [x for x in grt if not x.startswith("#")] == ["source /work/pad_keepout.tcl", "ot_pad_keepout", "source /work/grt_pre_nonport.tcl",
                                                          "ot_pad_keepout"]
    assert G._hook_sources(kd, "/work/grt_pre_nonport.tcl", G.M9STACK)
    # PRE_GLOBAL_PLACE is never re-run: m9stack is a GRT hook
    assert (kd / "pad_gpl_pre.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_halo", "source /work/face_flops.tcl"]


def test_without_m9stack_in_the_chain_the_wrapper_is_unchanged(tmp_path):
    kd = kit(tmp_path, grt="/work/grt_pre_nonport.tcl")
    (kd / "grt_pre_nonport.tcl").write_text("source /work/hold_repair_pre.tcl\n")
    (kd / "hold_repair_pre.tcl").write_text("source /work/grt_pre_nonport.tcl\nputs loop\n")     # a cycle ends, never recurses forever
    G.install_pad_keepout(kd, COL, {"pad_keepout": True})
    assert (kd / "pad_grt_pre.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout",
                                                                      "source /work/grt_pre_nonport.tcl"]


def test_reverse_order_cannot_come_from_the_generator():
    """F4: write_type_kit writes config.mk afresh and copies / writes every PRE_GLOBAL_ROUTE chain file before install_pad_keepout, so an
    m9apply prepend from an earlier run of the same kit dir cannot be in the chain the generator wraps; m9apply.py itself only ever runs
    on a generated kit.  Pinned on the source: the call order in write_type_kit and m9apply never calling install_pad_keepout."""
    src = (HERE / "gen_phys.py").read_text()
    body = src[src.index("def write_type_kit("):src.index("def prepare_signed_parent_source(")]
    i = body.index("install_pad_keepout(kd, tn, t)")
    assert body.index('(kd / "config.mk").write_text("\\n".join(cfg) + "\\n")') < i
    assert body.index('shutil.copyfile(Path(__file__).with_name("hold_repair_pre.tcl"), kd / "hold_repair_pre.tcl")') < i
    assert "install_pad_keepout" not in (HERE / "m9apply.py").read_text() and "gen_phys" not in (HERE / "m9apply.py").read_text()


def test_a_kit_without_the_pre_hooks_to_chain_is_refused(tmp_path):
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\n")
    with pytest.raises(SystemExit):
        G.install_pad_keepout(kd, "col_x", {"pad_keepout": True})


def _gen(tmp_path, tn, t_extra, monkeypatch=None, noop=False):
    """a real write_type_kit run of the s81_pair example plan, its type fa renamed tn (plus the plan type keys t_extra)"""
    from test_g2 import PAIR
    d = json.loads(json.dumps(PAIR).replace('"fa"', '"%s"' % tn))
    d["partition_types"][tn].update(t_extra)
    if noop:
        monkeypatch.setattr(G, "install_pad_keepout", lambda *a, **k: [])
    return Path(G.write_type_kit(S.Plan(d), tn, tmp_path / "out", [], root=tmp_path))


def _tree(kd):
    return {str(p.relative_to(kd)): p.read_bytes() for p in sorted(kd.rglob("*")) if p.is_file()}


def test_generated_leaf_kit_carries_the_three_chained_overrides(tmp_path):
    """T4: a leaf kit from the real generator, plan key pad_keepout true: PRE_GLOBAL_PLACE / PRE_GLOBAL_ROUTE / POST_DETAIL_ROUTE all go through the
    pad wrappers, each wrapper sources the hook the kit had, pad_keepout.tcl is in the kit; then the generator's last step, the
    SIGNOFF-INTEG prehook wrap, puts the router-database save in front of the removal wrapper."""
    import route_prehook
    kd = _gen(tmp_path, LEAF, {"pad_keepout": True})
    mk = (kd / "config.mk").read_text().splitlines()
    last = {v: G._last_hook(mk, v) for v in ("PRE_GLOBAL_PLACE_TCL", "PRE_GLOBAL_ROUTE_TCL", "POST_DETAIL_ROUTE_TCL")}
    assert last == {"PRE_GLOBAL_PLACE_TCL": "/work/pad_gpl_pre.tcl", "PRE_GLOBAL_ROUTE_TCL": "/work/pad_grt_pre.tcl",
                    "POST_DETAIL_ROUTE_TCL": "/work/pad_drt_post.tcl"}
    assert (kd / "pad_keepout.tcl").read_bytes() == TCL.read_bytes()
    gpl = (kd / "pad_gpl_pre.tcl").read_text().splitlines()
    grt = (kd / "pad_grt_pre.tcl").read_text().splitlines()
    assert gpl[1:] == ["source /work/pad_keepout.tcl", "ot_pad_halo", "source /work/face_flops.tcl"]
    assert grt[1:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout", "source /work/grt_pre_nonport.tcl"]
    for w in (gpl, grt):                        # the base each wrapper sources is a file of the kit
        assert (kd / w[3].split("/work/")[1]).is_file()
    assert (kd / "pad_drt_post.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout_remove"]
    info = route_prehook.wrap(kd)
    assert info == {"status": "wrapped", "original": "/work/pad_drt_post.tcl"}
    assert (kd / route_prehook.NAME).read_text().splitlines()[-1] == "source /work/pad_drt_post.tcl"


def test_generated_leaf_kit_then_m9apply_runs_m9stack_before_the_keepout(tmp_path):
    """T4 + review B2: m9apply.py (the M9 leaf recipe, run on a generated kit) prepends `source /work/m9stack.tcl` to the kit's LAST
    PRE_GLOBAL_ROUTE file, which is now pad_grt_pre.tcl.  m9stack destroys every M8 / M9 obstruction and lays its own PG (+ tap) pads;
    the keepout runs AFTER it, so it survives the destroy-all (measured in a real route: test_pad_keepout_route.py b2)."""
    import route_prehook
    kd = _gen(tmp_path, LEAF, {"pad_keepout": True})
    route_prehook.wrap(kd)
    pdn = (kd / "pdn.tcl").read_text()
    if "-layer {M7}" not in pdn:                 # the s81_pair example has no M7 die stripe; a leaf kit's pdn.tcl has one
        (kd / "pdn.tcl").write_text(pdn + "\nadd_pdn_stripe -grid top -layer {M7} -width {0.288} -spacing {9.712} -pitch {20.0} -offset {10.0}\n")
    # LAYER-DEFAULT 12-17 (#146): a generated kit is a stack13 kit by default and m9apply skips it (stack13 already obstructs the pads at
    # PDN, stack13.keepout_tcl); the m9stack order below is that of a kit made before it (stack13_kit.json absent)
    if (kd / "stack13_kit.json").exists():
        r = subprocess.run(["python3", str(HERE / "m9apply.py"), str(kd)], capture_output=True, text=True)
        assert r.returncode == 0 and "m9apply SKIP" in r.stdout and not (kd / "m9stack.tcl").exists(), r.stdout + r.stderr
        (kd / "stack13_kit.json").unlink()
    r = subprocess.run(["python3", str(HERE / "m9apply.py"), str(kd)], capture_output=True, text=True)
    assert r.returncode == 0 and "m9stack applied" in r.stdout, r.stdout + r.stderr
    grt = (kd / "pad_grt_pre.tcl").read_text().splitlines()
    assert grt[0] == "source /work/m9stack.tcl"
    assert grt[2:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout", "source /work/grt_pre_nonport.tcl"]
    assert "source /work/m9stack.tcl" not in (kd / "grt_pre_nonport.tcl").read_text()
    m9 = (kd / "m9stack.tcl").read_text()
    assert "odb::dbObstruction_destroy" in m9 and "S81B_TAPPADS" in m9


@pytest.mark.parametrize("tn,t_extra", [("fa", {}), ("col_h9_r0_p5__t1", {}), (LEAF, {}), (LEAF, {"pad_keepout": False})])
def test_generated_kit_without_the_keepout_is_byte_identical(tmp_path, monkeypatch, tn, t_extra):
    """T4: key absent on a non-leaf type, and an explicit false on a leaf: the generated kit is byte for byte the kit generated with
    install_pad_keepout switched off."""
    real = _tree(_gen(tmp_path / "real", tn, t_extra))
    off = _tree(_gen(tmp_path / "off", tn, t_extra, monkeypatch, noop=True))
    assert len(real) > 50 and "config.mk" in real                       # a whole kit was compared, not an empty dir
    assert "pad_keepout.tcl" not in real and "pad_drt_post.tcl" not in real
    assert real.keys() == off.keys() and real == off


def test_schema_key_and_generator_call_site():
    props = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]
    assert props["pad_keepout"] == {"type": "boolean"}
    on_disk = json.loads((HERE / "die_plan.schema.json").read_text())
    assert on_disk == json.loads(json.dumps(S.SCHEMA))
    src = (HERE / "gen_phys.py").read_text()
    assert src.count("install_pad_keepout(kd, tn, t)") == 1
    assert src.index("install_pad_keepout(kd, tn, t)") < src.index("write_partition_freeze(P, tn, kd, planned_pins")


def test_hold_eco_reads_override_export_hooks(tmp_path):
    """F5 / N1: hold_eco.sh finds the route's PRE_GLOBAL_ROUTE / POST_DETAIL_ROUTE hooks to decide its face-pin keepout and macro-edge
    guard; a kit's chained hooks are `override export` lines (pad_grt_pre.tcl, grt_pre_nonport.tcl, ...).  Every hook scan in the
    script runs here, as written, on a config with both forms."""
    sh = (HERE.parent / "closure_loop" / "hold_eco.sh").read_text()
    scans = re.findall(r"\$\(sed -n '([^']*PRE_GLOBAL_ROUTE_TCL[^']*)' \"\$RCFG\"\)", sh)
    assert len(scans) == 2
    cfg = tmp_path / "config.mk"
    cfg.write_text("export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl\noverride export PRE_GLOBAL_ROUTE_TCL = /work/pad_grt_pre.tcl\n"
                   "override export POST_DETAIL_ROUTE_TCL = /work/pad_drt_post.tcl\nexport POST_DETAIL_ROUTE_TCL := /work/x.tcl\n"
                   "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\n#override export PRE_GLOBAL_ROUTE_TCL = /work/no.tcl\n")
    for expr in scans:
        r = subprocess.run(["sed", "-n", expr, str(cfg)], capture_output=True, text=True)
        assert r.stdout.split() == ["/work/hold_repair_pre.tcl", "/work/pad_grt_pre.tcl", "/work/pad_drt_post.tcl", "/work/x.tcl"], expr


@pytest.mark.parametrize("path,begin,end", [
    ("closure_loop/hold_eco.tcl", "ot_pad_eco_begin hold_eco", "ot_pad_eco_end hold_eco"),
    ("physloop/actions/eco_reroute.tcl", "ot_pad_eco_begin eco_reroute", "ot_pad_eco_end eco_reroute"),
    ("die_plan/eco2/eco2_session.tcl", "ot_eco2_pad begin", "ot_eco2_pad end"),
    ("die_plan/post_route_drv/eco_drt_guard.tcl", "ot_edg_pad begin", "ot_edg_pad end"),
    ("die_plan/post_route_drv/hold_eco_internal_route.tcl", "ot_edg_pad begin", "ot_eco_detailed_route")])
def test_eco_reroute_paths_bracket_their_router_with_the_pad_keepout(path, begin, end):
    """F5: each standalone re-route session on a routed db lays the pad keepout before its first global_route / detailed_route and
    removes it before its first write_db after that (the real ECO is routed in test_pad_keepout_route.py f5 for eco_reroute.tcl)."""
    src = (HERE.parent / path).read_text()
    i, j = src.index(begin), src.index(end, src.index(begin) + len(begin))
    router = [m.start() for m in re.finditer(r"^\s*(global_route|detailed_route|uplevel 1 \[list detailed_route)", src, re.M)]
    assert router and any(i < r for r in router)
    if "eco_drt_guard" in path:
        assert i < src.index("uplevel 1 [list detailed_route") < j
    writes = [m.start() for m in re.finditer(r"^\s*write_db ", src, re.M) if m.start() > i]
    assert not writes or j < writes[0] or path.endswith("hold_eco_internal_route.tcl")   # hei_grt.odb: the documented intermediate


# ---- review-168 N2: the staging glue that brings pad_keepout.tcl into each ECO session (mutants M16-M20 of PR-REVIEW-168) ----------------

def test_m16_hold_eco_sh_forwards_ot_pad_eco_into_the_session(tmp_path):
    """hold_eco.sh: OT_PAD_ECO set by the caller reaches hold_eco.tcl as `-e OT_PAD_ECO=...` in PK_ENV, which every orun passes to docker;
    unset, nothing is added.  The script's own line is run here as written."""
    sh = (HERE.parent / "closure_loop" / "hold_eco.sh").read_text()
    line = [ln for ln in sh.splitlines() if "OT_PAD_ECO" in ln and "PK_ENV" in ln and not ln.lstrip().startswith("#")]
    assert len(line) == 1, line
    assert sh.index(line[0]) < sh.index('"${PK_ENV[@]}"')            # forwarded before the docker runs that pass PK_ENV
    prog = "set -eu; PK_ENV=(-e OT_ECO_PK=0)\n%s\nprintf '%%s\\n' \"${PK_ENV[@]}\"\n" % line[0]
    for val, want in (("0", ["-e", "OT_ECO_PK=0", "-e", "OT_PAD_ECO=0"]), ("1", ["-e", "OT_ECO_PK=0", "-e", "OT_PAD_ECO=1"]),
                      (None, ["-e", "OT_ECO_PK=0"])):
        env = {"PATH": "/usr/bin:/bin"} if val is None else {"PATH": "/usr/bin:/bin", "OT_PAD_ECO": val}
        r = subprocess.run(["bash", "-c", prog], capture_output=True, text=True, env=env)
        assert r.returncode == 0 and r.stdout.split() == want, (val, r.stdout, r.stderr)


def _copy_tuple(src, member):
    """the literal tuple of a `for f in (...)` statement that names MEMBER"""
    import ast
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.For) and isinstance(node.iter, ast.Tuple):
            vals = [getattr(e, "value", None) for e in node.iter.elts]
            if member in vals:
                return vals
    return None


def test_m17_eco2_py_copies_pad_keepout_tcl_into_the_session_tools():
    """eco2.py stages the session's tool dir from a literal file list; pad_keepout.tcl must be in it, at a path that exists, so
    eco2_session.tcl finds it beside itself (its loader's third candidate)"""
    eco2 = HERE / "eco2"
    vals = _copy_tuple((eco2 / "eco2.py").read_text(), "eco2_session.tcl")
    assert vals is not None and "../pad_keepout.tcl" in vals, vals
    assert (eco2 / "../pad_keepout.tcl").resolve() == TCL
    assert "[file join [file dirname [info script]] pad_keepout.tcl]" in (eco2 / "eco2_session.tcl").read_text()


def test_m18_eco2_run_sh_copies_pad_keepout_tcl_into_the_session_tools(tmp_path):
    """eco2_run.sh: its own copy line, run as written, puts the tree's pad_keepout.tcl (byte-equal) into TOOLS"""
    sh = (HERE / "eco2" / "eco2_run.sh").read_text()
    line = [ln for ln in sh.splitlines() if "pad_keepout.tcl" in ln and "cp " in ln and not ln.lstrip().startswith("#")]
    assert len(line) == 1, line
    tools = tmp_path / "tools"
    tools.mkdir()
    r = subprocess.run(["bash", "-c", "set -eu; HERE=%s; TOOLS=%s\n%s\n" % (HERE / "eco2", tools, line[0])], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (tools / "pad_keepout.tcl").read_bytes() == TCL.read_bytes()


def test_m20_capskew_route_step_mounts_pad_keepout_and_names_it():
    """capskew_eco_run.py: the docker run of capskew_eco_route.tcl mounts the tree's tools/die_plan read-only at /padko and names
    /padko/pad_keepout.tcl in OT_PAD_KEEPOUT_TCL, the first candidate of eco_drt_guard.tcl's loader"""
    src = (HERE / "capskew_eco_run.py").read_text()
    call = src[src.rindex("HR.run(", 0, src.index('"/ro/capskew_eco_route.tcl"')):src.index('"/ro/capskew_eco_route.tcl"')]
    assert '"-v", "%s:/padko:ro" % (rt / "tools/die_plan")' in call, call
    assert '"-e", "OT_PAD_KEEPOUT_TCL=/padko/pad_keepout.tcl"' in call, call
    guard = (HERE / "post_route_drv" / "eco_drt_guard.tcl").read_text()
    assert "$::env(OT_PAD_KEEPOUT_TCL)" in guard and (HERE / "pad_keepout.tcl").is_file()


NOFILE_SESSIONS = ("closure_loop/hold_eco.tcl", "die_plan/eco2/eco2_session.tcl", "die_plan/post_route_drv/eco_drt_guard.tcl",
                   "physloop/actions/eco_reroute.tcl")


def _nofile_proc(src):
    i = src.index("proc ot_pad_eco_nofile {step tag} {")
    j = src.index("proc ot_pad_eco_file_ok {} {")                 # review-177 M1: the version gate, the same text in every session
    return src[i:src.index("\n}\n", i) + 3] + src[j:src.index("\n}\n", j) + 3]


def test_m1_every_session_accepts_pad_keepout_tcl_only_at_version_2():
    """review-177 M1: each session's loader skips an older pad_keepout.tcl (no ::ot_pad_keepout_version >= 2) and every begin / end
    decision goes through ot_pad_eco_file_ok, never through the mere presence of a proc name"""
    assert "set ::ot_pad_keepout_version 2" in TCL.read_text()
    assert "ot_pad_keepout_version" not in (HERE / "fixtures" / "pad_keepout" / "pad_keepout_pr168.tcl").read_text()
    for p in NOFILE_SESSIONS:
        src = (HERE.parent / p).read_text()
        assert "unset -nocomplain ::ot_pad_keepout_version; source $c" in src, p
        assert "$::ot_pad_keepout_version >= 2} break" in src, p
        assert "[info procs ot_pad_eco_begin]]} {" not in src and "[info procs ot_pad_eco_end]]} {" not in src, p
        assert "info procs ot_pad_eco_$step" not in src, p


def test_n3_the_fail_closed_fallback_is_one_proc_in_every_session():
    """review-168 N3: the no-pad_keepout.tcl fallback (refuse a block that wants the keepout, drop tagged leftovers by property under
    OT_PAD_ECO=0) is the SAME proc text in all four sessions; eco_drt_guard's and eco_reroute's copies are routed for real
    (test_pad_keepout_route.py n3), so the hold_eco / eco2 copies are pinned to them here, and each session calls it at begin and end."""
    procs = {p: _nofile_proc((HERE.parent / p).read_text()) for p in NOFILE_SESSIONS}
    assert len(set(procs.values())) == 1, {p: len(v) for p, v in procs.items()}
    body = next(iter(procs.values()))
    assert 'error "OT_PAD_ECO REFUSED' in body and "odb::dbObstruction_destroy $o" in body and 'eq "begin"' in body
    for p in NOFILE_SESSIONS:
        src = (HERE.parent / p).read_text()
        assert re.search(r"ot_pad_eco_nofile (begin|\$step)", src) and re.search(r"ot_pad_eco_nofile (end|\$step)", src), p
