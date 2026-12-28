"""ECO PLACE GATE (TOOLFIX 12-25): nk_t4 placed 38 hold-pad cells off the rows (DPL-0004, 344 overlaps) and the flow went on to route.
tools/die_plan/eco_place_gate.tcl::ot_eco_place_gate must stop it (exit 1, 'ECO PLACE GATE FAIL') before detailed_route.

1. EXECUTED in `openroad -no_init -exit` on a tiny db built here (3 inverters, 37 rows, VDD/VSS global connect): legal + PG-connected new cell -> OK;
   off-row / overlap / outside-the-core cell -> FAIL, non-zero exit; a new cell with unconnected power/ground -> FAIL naming it.
   Skips (named reason) without an openroad binary or the asap7 platform dir (OT_PDK_ASAP7 or ~/.local/opentallas-pdk-asap7-platform/asap7).
2. every wired script sources the gate and calls it BEFORE its first route command; the loader snippet is executed (found -> OK, missing -> FAIL).
"""
import os, re, shutil, subprocess, tempfile
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / "tools/die_plan/eco_place_gate.tcl"
PDK = Path(os.environ.get("OT_PDK_ASAP7", os.path.expanduser("~/.local/opentallas-pdk-asap7-platform/asap7")))
T = "physical/die_plan/s81/cores/holdeco_1030/"
WIRED = [T + p for p in ("dsfd_rstg/holdeco_eco_tail.tcl", "ot_s81c_attn_hcore/eco1_tail.tcl", "ot_s81c_attn_hcore/eco2_tail.tcl", "ot_s81sl_ve_m/eco1_tail.tcl",
                         "ot_s81sl_vq/eco1_tail.tcl", "ot_s81sl_vq/eco2_tail.tcl", "ot_s81sl_vq/eco3_tail.tcl")] + [
    "physical/die_plan/qwen_compute/cores/legacy/hold_1s.tcl", "tools/closure_loop/hold_eco.tcl"]
# NOT wired, with the reason: their sha256 is bound in committed records (git grep of the sha256 over the tree), or a bound generator reads them
LEFT_OUT = {
    "physical/s81_ph_views/gather/root_selective_patch.tcl": "sha bound in 7 records; read by tools/s81_root_selective_patch.py (sha bound in 3635 records)",
    "physical/s81_ph_views/capture/startup_pin_patch.tcl": "sha bound in a record; read by tools/s81_capture_startup_patch.py (sha bound in 3634 records)",
    "physical/hbm_result_relay_hold_20261007/patch.tcl": "read into a generated patch.tcl by tools/hbm_result_relay_hold_patch.py (sha bound in 3634 records)",
    "physical/hbm_accel_die_views/common/post_route_hold_eco.tcl": "sha bound in physical.json of hcp/tile_xl/view_hm10-pd55",
    "physical/hbm_w2_rb_station_20261006/ff_eco/hold_eco.tcl": "sha bound in 934 records",
    "physical/s81_pq_return_delay/frozen/hold_eco.tcl": "read into explicit_eco.tcl by tools/s81/prepare_pq_return_delay_eco.py (sha bound in 3106 records)",
}
ROUTE = re.compile(r"(^|[;{\[ \t])(detailed_route|global_route\s+-(?!start_incremental))")
VERILOG = """module top(input a, output y);
wire n1, n2;
INVx1_ASAP7_75t_R u0(.A(a), .Y(n1));
INVx1_ASAP7_75t_R u1(.A(n1), .Y(n2));
INVx1_ASAP7_75t_R u2(.A(n2), .Y(y));
endmodule
"""
need_or = pytest.mark.skipif(shutil.which("openroad") is None or not (PDK / "lef").is_dir(), reason="no openroad binary or no asap7 platform dir (OT_PDK_ASAP7)")


RULES = {"both": "add_global_connection -net VDD -pin_pattern {^VDD$} -power\nadd_global_connection -net VSS -pin_pattern {^VSS$} -ground",
         "vss_only": "add_global_connection -net VSS -pin_pattern {^VSS$} -ground", "none": ""}


def run_or(body, env=None, rules="both"):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "t.v").write_text(VERILOG)
        (d / "t.tcl").write_text(f"""
read_lef {PDK}/lef/asap7_tech_1x_201209.lef
read_lef {PDK}/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_liberty [lindex [glob {PDK}/lib/NLDM/*INVBUF_RVT_TT*] 0]
read_verilog {d}/t.v
link_design top
initialize_floorplan -die_area {{0 0 10 10}} -core_area {{0 0 10 10}} -site asap7sc7p5t
set blk [ord::get_db_block]
set vdd [odb::dbNet_create $blk VDD]; $vdd setSigType POWER; $vdd setSpecial
set vss [odb::dbNet_create $blk VSS]; $vss setSigType GROUND; $vss setSpecial
{RULES[rules]}
set k 0
foreach i [$blk getInsts] {{ $i setLocation [expr {{54*(40+$k*10)}}] 0; $i setPlacementStatus PLACED; incr k }}
global_connect   ;# the INPUT db is connected; the NEW cells below are not (the gate must do it, as the flow's later global_connect would)
set existing [lmap i [$blk getInsts] {{$i getName}}]
source {GATE}
{body}
""")
        e = {k: v for k, v in os.environ.items()}
        e.update(env or {})
        r = subprocess.run(["openroad", "-no_init", "-exit", str(d / "t.tcl")], capture_output=True, text=True, env=e, timeout=180)
    return r.returncode, r.stdout + r.stderr


NEWCELL = """set m [[ord::get_db] findMaster BUFx2_ASAP7_75t_R]
set ni [odb::dbInst_create $blk $m nb0]; $ni setLocation 4320 0; $ni setPlacementStatus PLACED
%s
"""


@need_or
def test_legal_placement_and_pg_connected_new_cell_passes():
    rc, out = run_or(NEWCELL % "" + "ot_eco_place_gate $existing t_legal\nputs RAN_ON")
    assert rc == 0 and "ECO PLACE GATE OK (t_legal) new 1" in out and "RAN_ON" in out, out


@need_or
@pytest.mark.parametrize("what,move", [("off-row (site misaligned)", "$i setLocation 2754 135"), ("overlap", "$i setLocation 2160 0"),
                                       ("outside the core rows", "$i setLocation 2754 60000")])
def test_illegal_placement_fails_without_running_on(what, move):
    rc, out = run_or("set i [$blk findInst u1]\n" + move + "\not_eco_place_gate $existing t_bad\nputs RAN_ON")
    assert rc != 0 and "ECO PLACE GATE FAIL (t_bad) check_placement" in out and "RAN_ON" not in out, (what, rc, out)


@need_or
def test_new_cell_pg_is_connected_by_the_gate_from_declared_rules():
    """insert_buffer-like new cell, NO global_connect by the test: the gate applies the declared rules itself and passes"""
    rc, out = run_or(NEWCELL % "" + "puts BEFORE_VDD_[expr {[[$ni findITerm VDD] getNet] eq \"NULL\"}]\not_eco_place_gate $existing t_pg\n"
                     "puts AFTER_VDD_[[[$ni findITerm VDD] getNet] getName]")
    assert rc == 0 and "BEFORE_VDD_1" in out and "AFTER_VDD_VDD" in out and "ECO PLACE GATE OK (t_pg)" in out, out


@need_or
def test_red_control_a_rule_missing_for_a_pg_pin_fails_and_names_it():
    rc, out = run_or(NEWCELL % "" + "ot_eco_place_gate $existing t_pg\nputs RAN_ON", rules="vss_only")
    assert rc != 0 and "ECO PLACE GATE FAIL (t_pg)" in out and "nb0/VDD(BUFx2_ASAP7_75t_R) unconnected" in out and "nb0/VSS" not in out and "RAN_ON" not in out, out


@need_or
def test_no_declared_rule_skips_pg_check_with_a_note():
    rc, out = run_or(NEWCELL % "" + "ot_eco_place_gate $existing t_norule\nputs RAN_ON", rules="none")
    assert rc == 0 and "declares no add_global_connection rule" in out and "ECO PLACE GATE OK (t_norule)" in out and "RAN_ON" in out, out


@need_or
def test_pg_pin_on_a_signal_net_when_the_rule_cannot_fix_it_fails():
    # VDD rule absent, VDD pin deliberately wired to signal net n1: refused, named "on n1"
    rc, out = run_or(NEWCELL % "[$ni findITerm VDD] connect [$blk findNet n1]" + "ot_eco_place_gate $existing t_pg2\nputs RAN_ON", rules="vss_only")
    assert rc != 0 and "nb0/VDD(BUFx2_ASAP7_75t_R) on n1" in out and "RAN_ON" not in out, out


@need_or
def test_without_existing_list_only_placement_is_checked():
    rc, out = run_or("ot_eco_place_gate {} t_noex")
    assert rc == 0 and "power/ground check of new cells skipped" in out and "ECO PLACE GATE OK (t_noex)" in out, out


# Files outside this PR (the wired scripts, mk_hold_qc.sh, helper_overlay.py, the LEFT_OUT scripts ...) may be absent from a PARTIAL checkout.
# KNOWN = every repo path this file reads; they are committed on main.
KNOWN = set(WIRED) | set(LEFT_OUT) | {
    "physical/die_plan/qwen_compute/cores/legacy/mk_hold_qc.sh", "physical/die_plan/qwen_compute/cores/legacy/run_hold.sh", "tools/closure_loop/helper_overlay.py",
    "tools/closure_loop/hold_eco.sh", "physical/hbm_accel_die_views/common/hold_eco.sh", "physical/hbm_accel_die_views/common/view_hold_eco.sh",
    "tools/die_plan/eco_place_gate.tcl"}


def read_repo_file(rel, root=ROOT, known=None):
    """text of a repo file: (1) the working-tree file; (2) else `git show HEAD:<rel>` of the repo at `root`; (3) else, ONLY when git itself is
    unavailable there and `rel` is in the committed list `known`, skip THAT test with a named reason.  A file git says does not exist, or a path
    nobody committed, FAILS."""
    known = KNOWN if known is None else known
    p = Path(root) / rel
    if p.is_file():
        return p.read_text()
    try:
        g = subprocess.run(["git", "-C", str(root), "show", "HEAD:" + rel], capture_output=True, text=True)
        usable = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "HEAD"], capture_output=True, text=True).returncode == 0
    except OSError:
        g, usable = None, False
    if g is not None and g.returncode == 0:
        return g.stdout
    if usable:
        raise AssertionError("%s is neither in the working tree nor in git HEAD: the file is really missing" % rel)
    if rel in known:
        pytest.skip("%s is committed on main but absent from this partial checkout, and git is unavailable here" % rel)
    raise AssertionError("%s is absent and is not a committed path this test knows" % rel)


def _text(f):
    return read_repo_file(f)


@pytest.mark.parametrize("f", WIRED)
def test_wired_script_gates_before_route(f):
    lines = _text(f).splitlines()
    call = [i for i, l in enumerate(lines) if l.startswith("ot_eco_place_gate ")]
    assert len(call) == 1, f
    assert any("source $g" in l for l in lines[:call[0]]) and any("ECO PLACE GATE FAIL eco_place_gate.tcl not found" in l for l in lines[:call[0]])
    route = [i for i, l in enumerate(lines) if ROUTE.search(l) and not l.lstrip().startswith("#") and i > call[0] - 1 and i != call[0]]
    assert route and call[0] < route[0]
    # no route command (other than the incremental GRT start) before the gate
    before = [i for i, l in enumerate(lines[:call[0]]) if re.search(r"(^|[;{\[ \t])detailed_route\s", l) and not l.lstrip().startswith("#") and "puts" not in l and "error" not in l]
    assert not before, (f, before)
    assert lines[call[0]].startswith("ot_eco_place_gate [dict keys $loc0] {") or (
        lines[call[0]].startswith("ot_eco_place_gate $ot_gate_existing {") and any(l.startswith("set ot_gate_existing [lmap ") for l in lines[:call[0]]))


def _loader(f):
    lines = _text(f).splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("# ECO PLACE GATE"))
    j = next(k for k, l in enumerate(lines) if l.startswith("ot_eco_place_gate "))
    return "\n".join(lines[i:j])


def test_loader_is_the_same_text_in_every_wired_script():
    assert len({_loader(f) for f in WIRED}) == 1


def _run_script(path, env=None):
    e = {k: v for k, v in os.environ.items() if k not in ("OT_ECO_GATE_TCL",)}
    e.update(env or {})
    r = subprocess.run(["openroad", "-no_init", "-exit", str(path)], capture_output=True, text=True, env=e, timeout=60, cwd=str(path.parent))
    return r.returncode, r.stdout + r.stderr


def _stage(tmp, rel, layout):
    """write the loader of script `rel` to tmp/<rel> (so [info script] is that path) and place the gate according to layout"""
    script = Path(tmp) / rel
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(_loader(rel) + '\nputs "LOADED_[llength [info procs ot_eco_place_gate]]"\n')
    if layout == "repo":      # the repo layout: tools/die_plan/eco_place_gate.tcl at some ancestor
        (Path(tmp) / "tools/die_plan").mkdir(parents=True)
        shutil.copy(GATE, Path(tmp) / "tools/die_plan/eco_place_gate.tcl")
    elif layout == "beside":  # a staged job dir (mk_hold_qc.sh $O, closure_loop cl/): the gate next to the script
        shutil.copy(GATE, script.parent / "eco_place_gate.tcl")
    return script


@need_or
@pytest.mark.parametrize("f", WIRED)
@pytest.mark.parametrize("layout", ["repo", "beside"])
def test_loader_finds_the_gate_for_each_wired_script(f, layout):
    with tempfile.TemporaryDirectory() as d:
        rc, out = _run_script(_stage(d, f, layout))
    assert rc == 0 and "LOADED_1" in out, (f, layout, out)


@need_or
@pytest.mark.parametrize("f", WIRED)
def test_loader_fails_closed_without_the_gate_for_each_wired_script(f):
    with tempfile.TemporaryDirectory() as d:
        rc, out = _run_script(_stage(d, f, "none"))
    assert rc != 0 and "ECO PLACE GATE FAIL eco_place_gate.tcl not found" in out and "LOADED_" not in out, (f, out)


@need_or
def test_loader_honours_OT_ECO_GATE_TCL():
    with tempfile.TemporaryDirectory() as d:
        rc, out = _run_script(_stage(d, WIRED[0], "none"), {"OT_ECO_GATE_TCL": str(GATE)})
    assert rc == 0 and "LOADED_1" in out, out


# ---- copiers: everything that stages / reads a gated script brings the gate along
def test_helper_overlay_ships_the_gate_next_to_hold_eco_tcl():
    src = _text("tools/closure_loop/helper_overlay.py")
    m = re.search(r"^HELPERS = \((.*?)\n\n", src, re.S | re.M)
    helpers = re.findall(r'"([^"]+)"', m.group(1))
    assert "hold_eco.tcl" in helpers and "../die_plan/eco_place_gate.tcl" in helpers
    assert (ROOT / "tools/closure_loop" / "../die_plan/eco_place_gate.tcl").resolve() == GATE.resolve()
    names = [Path(h).name for h in helpers]
    assert len(names) == len(set(names))      # the overlay refuses duplicate transport basenames


@pytest.mark.skipif(shutil.which("rsync") is None, reason="no rsync")
def test_mk_hold_qc_stages_the_gate_next_to_hold_1s():
    mk = ROOT / "physical/die_plan/qwen_compute/cores/legacy/mk_hold_qc.sh"
    need = [mk, mk.parent / "hold_1s.tcl"] + [ROOT / "tools/die_plan" / n for n in ("clk_freeze.tcl", "clk_dump_db.tcl", "clk_geom_diff.py", "clk_freeze_check.sh", "clk_geom_cover.py")]
    missing = [str(x.relative_to(ROOT)) for x in need if not x.is_file()]
    if missing:   # the script is RUN here, so it must be in the working tree
        pytest.skip("partial checkout: %s absent from the working tree (committed on main); mk_hold_qc.sh cannot be executed" % missing)
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        k = d / "kit"; base = k / "run/results/asap7/nick/base"
        base.mkdir(parents=True); (k / "run/objects/asap7/nick/base").mkdir(parents=True)
        for n in ("6_final.odb", "6_final.spef", "1_2_yosys.v", "1_synth.v", "clock_period.txt", "route.guide"):
            (base / n).write_text("x\n")
        (k / "config.mk").write_text("export X = 1\n"); (k / "constraint.sdc").write_text("\n"); (k / "signoff.py").write_text("\n")
        o = d / "out"
        r = subprocess.run(["bash", str(mk), str(k), str(o)], capture_output=True, text=True, cwd=str(d), timeout=60)
        assert r.returncode == 0, r.stdout + r.stderr
        assert (o / "eco_place_gate.tcl").read_bytes() == GATE.read_bytes() and (o / "hold_1s.tcl").exists()
        # the staged hold_1s.tcl really loads the staged gate: replace its body by its loader and run it in place
        loader_only = o / "probe_hold_1s.tcl"
        loader_only.write_text(_loader("physical/die_plan/qwen_compute/cores/legacy/hold_1s.tcl") + '\nputs "LOADED_[llength [info procs ot_eco_place_gate]]"\n')
        rc, out = _run_script(loader_only)
        assert rc == 0 and "LOADED_1" in out, out


def test_every_reader_of_a_gated_script_is_handled():
    """each repo file that copies or reads a gated script is either wired to bring the gate, or the script it reads is left out (hash-bound)"""
    readers = {"physical/die_plan/qwen_compute/cores/legacy/mk_hold_qc.sh": "eco_place_gate.tcl",    # cp loop
               "tools/closure_loop/helper_overlay.py": "../die_plan/eco_place_gate.tcl",             # ship_helpers
               "physical/die_plan/qwen_compute/cores/legacy/run_hold.sh": None,                       # mounts the staged dir as /work
               "tools/closure_loop/hold_eco.sh": None,                                                # mounts the shipped cl/ dir as /cl
               "physical/hbm_accel_die_views/common/hold_eco.sh": None, "physical/hbm_accel_die_views/common/view_hold_eco.sh": None}
    for f, needle in readers.items():
        if needle:
            assert needle in _text(f), f
    for f in LEFT_OUT:
        assert "ot_eco_place_gate" not in _text(f), f


# ---- read_repo_file: the three cases (present / git-only / really missing) and the two no-git cases
def _git_repo(d, files, remove=()):
    d = Path(d)
    subprocess.run(["git", "init", "-q", str(d)], check=True)
    for rel, txt in files.items():
        (d / rel).parent.mkdir(parents=True, exist_ok=True); (d / rel).write_text(txt)
    subprocess.run(["git", "-C", str(d), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x"], check=True)
    for rel in remove:
        (d / rel).unlink()
    return d


def test_read_repo_file_present_in_the_working_tree():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "a.tcl").write_text("WT")
        assert read_repo_file("a.tcl", root=d, known=set()) == "WT"


def test_read_repo_file_git_only_is_read_via_git():
    with tempfile.TemporaryDirectory() as d:
        d = _git_repo(d, {"p/b.tcl": "FROM_GIT"}, remove=["p/b.tcl"])
        assert read_repo_file("p/b.tcl", root=d, known=set()) == "FROM_GIT"


def test_read_repo_file_really_missing_fails():
    with tempfile.TemporaryDirectory() as d:
        d = _git_repo(d, {"p/b.tcl": "x"})
        with pytest.raises(AssertionError, match="really missing"):
            read_repo_file("p/gone.tcl", root=d, known={"p/gone.tcl"})   # git works and does not have it: FAIL even if the test 'knows' the name


def test_read_repo_file_no_git_known_path_skips_with_named_reason_unknown_path_fails():
    with tempfile.TemporaryDirectory() as d:    # a plain dir, not a git repo
        old = os.environ.get("GIT_CEILING_DIRECTORIES"); os.environ["GIT_CEILING_DIRECTORIES"] = str(Path(d).parent)
        try:
            with pytest.raises(BaseException) as ei:
                read_repo_file("physical/x.tcl", root=d, known={"physical/x.tcl"})
            assert type(ei.value).__name__ == "Skipped" and "absent from this partial checkout" in str(ei.value) and "physical/x.tcl" in str(ei.value)
            with pytest.raises(BaseException) as ej:
                read_repo_file("physical/other.tcl", root=d, known={"physical/x.tcl"})
            assert type(ej.value).__name__ == "AssertionError" and "not a committed path" in str(ej.value)   # a FAIL, not a skip
        finally:
            if old is None: os.environ.pop("GIT_CEILING_DIRECTORIES")
            else: os.environ["GIT_CEILING_DIRECTORIES"] = old


# ---- FIXED ROUTE CAP (DRC-FIX 12-25): executed in openroad with a stand-in for the router itself
WIRE = """
set blk [ord::get_db_block]; set lay [[ord::get_db_tech] findLayer M2]
proc wire {net type x} {
  set w [odb::dbWire_create $net]; set e [odb::dbWireEncoder]; $e begin $w
  $e newPath $::lay $type; $e addPoint 1000 $x; $e addPoint 2000 $x; $e end
}
wire [$blk findNet n1] %s 1008
proc ot_epg_router {args} { puts "ROUTER $args"; %s; return 7 }
"""


@need_or
@pytest.mark.parametrize("args,want", [("-output_drc r -droute_end_iter 40 -verbose 1", "ROUTER -droute_end_iter 22 -output_drc r -verbose 1"),
                                       ("-output_drc r", "ROUTER -droute_end_iter 22 -output_drc r"), ("-droute_end_iter 9", "ROUTER -droute_end_iter 9")])
def test_fixed_wires_end_the_route_before_iteration_23(args, want):
    rc, out = run_or(WIRE % ("FIXED", "") + "puts RC_[detailed_route " + args + "]")
    assert rc == 0 and want + "\n" in out and "RC_7" in out and "FIXED ROUTE CAP: 1 FIXED-wired nets" in out, out


@need_or
def test_without_fixed_wires_the_call_is_unchanged():
    rc, out = run_or(WIRE % ("ROUTED", "") + "detailed_route -output_drc r -droute_end_iter 40")
    assert rc == 0 and "ROUTER -output_drc r -droute_end_iter 40\n" in out and "FIXED ROUTE CAP" not in out, out


@need_or
def test_diagnosis_switch_leaves_the_call_unchanged():
    rc, out = run_or("set ::env(OT_DRT_FIXED_NEARDRC) 1\n" + WIRE % ("FIXED", "") + "detailed_route -droute_end_iter 40")
    assert rc == 0 and "ROUTER -droute_end_iter 40\n" in out and "FIXED ROUTE CAP" not in out, out


@need_or
@pytest.mark.parametrize("change", ["odb::dbWire_destroy [[$::blk findNet n1] getWire]", "odb::dbWire_destroy [[$::blk findNet n1] getWire]; wire [$::blk findNet n1] FIXED 1044"])
def test_a_fixed_wire_that_changed_stops(change):
    rc, out = run_or(WIRE % ("FIXED", change) + "detailed_route -droute_end_iter 40\nputs RAN_ON")
    assert rc != 0 and "FIXED ROUTE CAP FAIL: 1 FIXED-wired nets changed" in out and "n1" in out and "RAN_ON" not in out, out


@need_or
def test_sourcing_twice_wraps_once():
    rc, out = run_or("source {%s}\n" % GATE + WIRE % ("FIXED", "") + "detailed_route -droute_end_iter 40")
    assert rc == 0 and out.count("ROUTER ") == 1, out


@need_or
def test_the_wrapper_keeps_the_real_router_behind_it():
    """no stand-in here: the original command must still be reachable (an unknown argument reaches its own argument check)"""
    rc, out = run_or("puts KEPT_[llength [info commands ::ot_epg_router]]\ncatch {detailed_route -no_such_key 1} m\nputs MSG_$m")
    assert rc == 0 and "KEPT_1" in out and "no_such_key" in out and "invalid command" not in out, out
