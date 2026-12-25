"""EOL-RIPSET 12-16: the two-net Lef58EolKeepOut rip-set wrapper reproduces the hand picks of the HEAD-DRC-REPAIR runs from REAL marker records
(fixtures/eol_ripset_marks.json: hd_turn_b, hd_st_n3_turn, ot_s81hd_he_epc), skips what is not its class, freezes clocks, and falls back on DRT-0155.
Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_eol_ripset.py"""
import json
import shutil
import pytest
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eol_ripset as E  # noqa: E402

FIX = json.load(open(HERE / "fixtures/eol_ripset_marks.json"))

# the nets the hand picks ripped (nets_*.txt of the runs); every one of them was accepted by the gate
HAND = {
    "hd_turn_b": {"u_ft_t_s1/net5236", "u_ft_t_s1/net8366"},
    "hd_st_n3_turn": {"u_cland_u1_i/u_ring.dch\\[5\\].sd_c\\[184\\]", "u_cland_u1_i/u_ring.dch\\[5\\].u_dsel/g_srep.dr\\[7\\]\\[2\\]",
                      "u_cland_u1_i/u_ring.dch\\[5\\].u_dsel/_015_", "u_cland_u1_i/u_ring.dch\\[7\\].u_dsel/_111_",
                      "u_cland_u1_i/u_ring.dch\\[7\\].u_dsel/g_srep.dr\\[6\\]\\[2\\]", "d1_o[415]", "d1_o[399]"},
    "ot_s81hd_he_epc": {"u_ep.g_rb_safe.u_m.raw\\[0\\]\\[344\\]", "u_ep.g_rb_safe.u_m.raw\\[0\\]\\[345\\]", "u_ep.g_rb_safe.u_m.g_address\\[4\\].address_r\\[0\\]",
                        "u_ep.g_rb_safe.u_m.g_address\\[4\\].address_r\\[1\\]", "u_ep.g_fifo_safe.u_m.raw\\[0\\]\\[153\\]", "u_ep.g_fifo_safe.u_m.raw\\[0\\]\\[156\\]"},
}
HAND_FT = {"hd_turn_b": "M7", "hd_st_n3_turn": "M7", "ot_s81hd_he_epc": "M7"}   # st_n3 ran with no force (kit ceiling M7 + guide M8); M7 is the same wires' own top


def info(marks, top="M6", clock=(), guide="M7"):
    out = {}
    for m in marks:
        for n in E.net_srcs(m):
            out[n] = dict(clock=n in clock, top_wire=top, top_guide=top)
    return dict(nets=out, max_guide=guide)


def test_rip_sets_equal_the_hand_picks():
    for u, marks in FIX.items():
        p = E.plan(marks, info(marks))
        assert set(p["ripped_nets"]) == HAND[u], u
        assert len(p["ripped_nets"]) == len(HAND[u]), u               # no net twice
        assert p["ft"] == HAND_FT[u], u


def test_class_e_artifact_and_same_net_marker_are_not_ripped():
    marks = FIX["ot_s81hd_he_epc"]
    p = E.plan(marks, info(marks))
    e_art = [m for m in marks if m["layer"] == "M3" and len(m["srcs"]) == 2][0]          # a drawn-from-the-side class-E artifact
    assert not set(E.net_srcs(e_art)) & set(p["ripped_nets"])
    same = [m for m in marks if m["layer"] == "M3" and len(m["srcs"]) == 1][0]
    assert not set(E.net_srcs(same)) & set(p["ripped_nets"])
    real_same = [r for r in p["markers"] if r["box"] == [70038, 432882, 70056, 432891]]      # a REAL own-metal-cover marker: reported, never ripped
    assert len(real_same) == 1 and real_same[0]["action"] == "not_this_class"
    assert sorted(r["action"] for r in p["markers"]) == ["not_this_class", "rip", "rip", "rip"]


def test_clock_net_marker_is_skipped_with_reason_unless_allowed():
    marks = FIX["hd_turn_b"][1:]                                      # the M6 pair
    clk = "u_ft_t_s1/net5236"
    p = E.plan(marks, info(marks, clock=(clk,)))
    assert p["ripped_nets"] == [] and p["ft"] == ""
    assert "clock net %s is frozen" % clk in p["skipped"][0]["why"] and "ECO_ALLOW_CLOCK" in p["skipped"][0]["why"]
    p = E.plan(marks, info(marks, clock=(clk,)), allow_clock=True)
    assert set(p["ripped_nets"]) == HAND["hd_turn_b"] and p["fz_skip"] == [clk]


def test_clock_pattern_name_counts_without_the_sigtype():
    marks = json.loads(json.dumps(FIX["hd_turn_b"][1:]))
    marks[0]["srcs"][0] = "net:clknet_leaf_1_clk"
    p = E.plan(marks, info(marks))
    assert p["ripped_nets"] == [] and "clknet_leaf_1_clk" in p["skipped"][0]["why"]


def test_net_missing_from_the_odb_is_skipped_not_ripped_alone():
    marks = FIX["hd_turn_b"][1:]
    ni = info(marks)
    del ni["nets"]["u_ft_t_s1/net8366"]
    p = E.plan(marks, ni)
    assert p["ripped_nets"] == [] and "not found" in p["skipped"][0]["why"]


def test_ceiling_from_the_nets_own_wires_and_default_m7():
    marks = FIX["hd_turn_b"][1:]
    assert E.plan(marks, info(marks, top="M3"))["ft"] == "M7"      # default floor
    assert E.plan(marks, info(marks, top="M8"))["ft"] == "M8"      # the nets' own top layer
    assert E.plan(marks, info(marks, top="M8"), margin=1)["ft"] == "M9"


def test_drt0155_fallback_drops_the_forced_ceiling_and_says_so():
    marks = FIX["hd_turn_b"][1:]
    log = "[ERROR DRT-0155] Guide in net _01749_ uses layer M8 (16) that is outside the allowed routing range [M2 (4), M7 (14)] with via access on [M1 (2)]."
    p = E.plan(marks, info(marks), drt_text=log)
    assert p["ft"] == "" and p["drt0155_fallback"]["guide_layer"] == "M8" and p["drt0155_fallback"]["dropped_force"] == "M7"
    assert any("DRT-0155" in n for n in p["notes"])
    assert E.plan(marks, info(marks), drt_text="[INFO DRT-0199] Number of violations = 0.")["ft"] == "M7"
    below = log.replace("layer M8 (16)", "layer M1 (2)")                 # a guide BELOW the range is not the ceiling's problem
    assert E.plan(marks, info(marks), drt_text=below)["ft"] == "M7"


def test_outputs_are_what_fixfz_reads(tmp_path):
    marks = FIX["hd_st_n3_turn"]
    p = E.plan(marks, info(marks), block=True)
    E.write_outputs(p, tmp_path)
    words = (tmp_path / "nets.txt").read_text().split()
    assert len(words) == 7 and all(w.startswith("{") and w.endswith("}") for w in words)
    assert (tmp_path / "ft.txt").read_text().strip() == "M7"
    rows = [r.split() for f in ("block_M2.tsv", "block_M6.tsv") for r in (tmp_path / f).read_text().splitlines()]
    assert len(rows) == 5 and all(len(r) == 4 and float(r[0]) < float(r[2]) and float(r[1]) < float(r[3]) for r in rows)
    assert not (tmp_path / "block.tsv").exists() and not (tmp_path / "block_layers.txt").exists()   # two layers: no combined list
    assert len((tmp_path / "block_M2.tsv").read_text().split("\n")) == 4 and len((tmp_path / "block_M6.tsv").read_text().split("\n")) == 3
    assert any("span several layers" in n for n in p["notes"])
    m1 = FIX["hd_turn_b"][1:]
    E.write_outputs(E.plan(m1, info(m1), block=True), tmp_path / "one")
    assert (tmp_path / "one/block_layers.txt").read_text().split() == ["M6"] and (tmp_path / "one/block.tsv").exists()
    E.write_outputs(E.plan(m1, info(m1)), tmp_path / "one")
    assert not (tmp_path / "one/block.tsv").exists()                    # the stale obstructions of the previous run are gone
    plan_json = json.loads((tmp_path / "plan.json").read_text())
    assert plan_json["schema"] == "opentallas.eol_ripset.v1" and all("why" in r for r in plan_json["markers"])
    E.write_outputs(E.plan(marks, info(marks)), tmp_path / "noblock")
    assert not (tmp_path / "noblock/block.tsv").exists()


def test_cli_exit_codes_and_env_flag(tmp_path, monkeypatch):
    import pytest
    marks = FIX["hd_turn_b"][1:]
    (tmp_path / "m.json").write_text(json.dumps(FIX["hd_turn_b"]))
    (tmp_path / "n.json").write_text(json.dumps(info(marks, clock=("u_ft_t_s1/net5236",))))
    args = ["plan", str(tmp_path / "m.json"), str(tmp_path / "n.json"), str(tmp_path / "o")]
    for disabled in ("0", "false", "off", "yes", "2", ""):
        monkeypatch.setenv("ECO_ALLOW_CLOCK", disabled)
        assert E.main(args) == 3
    assert E.main(args + ["--allow-clock"]) == 0
    monkeypatch.setenv("ECO_ALLOW_CLOCK", "1")
    assert E.main(args) == 0
    with pytest.raises(FileNotFoundError):
        E.main(args + ["--drt-log", str(tmp_path / "missing.log")])


def test_hierarchical_clock_name_is_a_clock():
    assert E.is_clock("u_x/clknet_leaf_3_clk", {}) and not E.is_clock("u_x/net_clkish", {})


def test_empty_plan_cleans_only_generated_block_lists(tmp_path):
    keep = ["block_floorplan.tsv", "block_M2_notes.tsv", "block_M.tsv"]
    stale = ["block_M2.tsv", "block_M11.tsv", "block.tsv", "block_layers.txt"]
    for name in keep + stale:
        (tmp_path / name).write_text("previous")
    E.write_outputs(E.plan([], {}), tmp_path)
    assert all((tmp_path / name).read_text() == "previous" for name in keep)
    assert all(not (tmp_path / name).exists() for name in stale)


# ---------------------------------------------------------------------------------------------------------------------------------------
# DRC-RECIPE (b) 12-19: same-net / corner classes, per-layer block spots, plan-time DRT-0155 ceiling, per-layer Tcl obstructions
# ---------------------------------------------------------------------------------------------------------------------------------------
ALL = ("two-net", "same-net", "corner")


def mk(rule, layer, nets, box, near=()):
    return dict(rule=rule, layer=layer, srcs=["net:" + n for n in nets], box=list(box), near=list(near))


SAME = mk("Lef58EolKeepOut", "M2", ["sn_a"], [1000, 2000, 1018, 2009])
CORNER = mk("Corner Spacing", "M2", ["cn_a"], [5000, 6000, 5010, 6010])
TWO = mk("Lef58EolKeepOut", "M6", ["tw_a", "tw_b"], [9000, 8000, 9002, 8032])
CLK = mk("Lef58EolKeepOut", "M6", ["clknet_x", "tw_c"], [9500, 8000, 9502, 8032])
M1SP = mk("Metal Spacing", "M1", ["m1_a", "m1_b"], [100, 200, 118, 224])
FIVE = [SAME, CORNER, TWO, CLK, M1SP]


def test_recipe_actions_per_marker_class():
    p = E.plan(FIVE, info(FIVE), classes=ALL)
    assert [r["action"] for r in p["markers"]] == ["rip", "rip", "rip", "skipped", "no_lever"]
    assert p["ripped_nets"] == ["sn_a", "cn_a", "tw_a", "tw_b"]
    assert "clock net clknet_x is frozen" in p["markers"][3]["why"] and "M1" in p["markers"][4]["why"]
    assert not {"m1_a", "m1_b", "clknet_x", "tw_c"} & set(p["ripped_nets"])


def test_default_classes_keep_the_old_behaviour_and_unknown_class_is_refused():
    import pytest
    p = E.plan(FIVE, info(FIVE))
    assert [r["action"] for r in p["markers"]] == ["not_this_class", "rip", "skipped"]          # corner / Metal Spacing markers are not even rows
    assert p["ripped_nets"] == ["tw_a", "tw_b"] and p["block_spots"] == []
    assert "classes" not in p and all(set(r) <= {"index", "layer", "box", "nets", "action", "why", "clock"} for r in p["markers"])
    with pytest.raises(ValueError):
        E.plan(FIVE, info(FIVE), classes=("two-net", "corners"))


def test_corner_spacing_off_m2_and_clock_corner():
    c3 = dict(CORNER, layer="M3")
    assert E.plan([c3], info([c3]), classes=ALL)["markers"][0]["action"] == "no_lever"
    cc = mk("Corner Spacing", "M2", ["clknet_leaf_9"], [5000, 6000, 5010, 6010])
    p = E.plan([cc], info([cc]), classes=ALL)
    assert p["ripped_nets"] == [] and p["markers"][0]["action"] == "skipped"


def test_real_same_net_marker_of_the_fixture_is_a_clock_net_so_skipped_unless_allowed():
    marks = FIX["ot_s81hd_he_epc"]                            # the real own-metal-cover marker sits on clknet_leaf_234_clk_regs
    p = E.plan(marks, info(marks), classes=ALL)
    row = [r for r in p["markers"] if r["box"] == [70038, 432882, 70056, 432891]][0]
    assert row["action"] == "skipped" and "clknet_leaf_234_clk_regs is frozen" in row["why"]
    row = [r for r in E.plan(marks, info(marks), classes=ALL, allow_clock=True)["markers"] if r["box"] == [70038, 432882, 70056, 432891]][0]
    assert row["action"] == "rip" and row["spots"] == [["M3", 70008, 432852, 70086, 432921]]


def test_same_net_spot_is_the_marker_grown_30nm_on_its_layer():
    p = E.plan([SAME], info([SAME]), classes=ALL)
    assert p["markers"][0]["spots"] == [["M2", 970, 1970, 1048, 2039]]
    assert [(l, round(a, 3), round(b, 3), round(c, 3), round(d, 3)) for l, a, b, c, d in p["block_spots"]] == [("M2", 0.970, 1.970, 1.048, 2.039)]


def test_corner_rect_arithmetic_is_exact_per_layer():
    # marker x0 5000 y0 6000: vx = 4986; M2 [vx-80, y0-36, vx+80, y0+34], M3 [vx-27, y0-116, vx+28, y0+104]
    assert E.corner_spots([5000, 6000, 5010, 6010]) == [("M2", 4906, 5964, 5066, 6034), ("M3", 4959, 5884, 5014, 6104)]
    p = E.plan([CORNER], info([CORNER]), classes=ALL)
    assert p["markers"][0]["spots"] == [["M2", 4906, 5964, 5066, 6034], ["M3", 4959, 5884, 5014, 6104]]
    assert [(l, round(a, 3), round(b, 3), round(c, 3), round(d, 3)) for l, a, b, c, d in p["block_spots"]] == [
        ("M2", 4.906, 5.964, 5.066, 6.034), ("M3", 4.959, 5.884, 5.014, 6.104)]


def test_two_net_marker_left_at_the_same_box_by_an_earlier_rip_gets_a_30nm_spot():
    p = E.plan([TWO], info([TWO]), classes=ALL, prev_marks=[dict(TWO)])
    assert p["markers"][0]["spots"] == [["M6", 8970, 7970, 9032, 8062]] and p["markers"][0]["repeat"]
    assert E.plan([TWO], info([TWO]), classes=ALL, prev_marks=[dict(TWO, box=[9000, 8000, 9002, 8033])])["block_spots"] == []   # another box: no spot
    assert E.plan([TWO], info([TWO]), classes=ALL)["block_spots"] == []
    assert E.plan([TWO], info([TWO]), classes=ALL, block=True)["markers"][0]["spots"] == [["M6", 8980, 7980, 9022, 8052]]   # --block keeps its 20 nm


def test_frozen_neighbour_inside_the_spot_joins_the_rip_set():
    near = [dict(box=[1040, 1990, 1060, 2020], kind="wire", owner="nb_frozen"), dict(box=[0, 0, 10, 10], kind="wire", owner="far_away"),
            dict(box=[1040, 1990, 1060, 2020], kind="swire", owner="VSS")]
    m = mk("Lef58EolKeepOut", "M2", ["sn_a"], [1000, 2000, 1018, 2009], near)
    ni = info([m])
    ni["nets"]["nb_frozen"] = dict(clock=False, top_wire="M3", top_guide="M3")
    p = E.plan([m], ni, classes=ALL)
    assert p["ripped_nets"] == ["sn_a", "nb_frozen"] and p["markers"][0]["neighbours_ripped"] == ["nb_frozen"]
    ni["nets"]["nb_frozen"]["clock"] = True
    p = E.plan([m], ni, classes=ALL)
    assert p["ripped_nets"] == ["sn_a"] and any("CLOCK neighbour nb_frozen" in n for n in p["notes"])


def test_per_layer_outputs_and_manifest_and_rerun_cleans_the_manifest(tmp_path):
    p = E.plan([SAME, CORNER], info([SAME, CORNER]), classes=ALL)
    E.write_outputs(p, tmp_path)
    assert (tmp_path / "block_M2.tsv").read_text().splitlines() == ["0.970 1.970 1.048 2.039", "4.906 5.964 5.066 6.034"]
    assert (tmp_path / "block_M3.tsv").read_text().splitlines() == ["4.959 5.884 5.014 6.104"]
    assert (tmp_path / "block_manifest.tsv").read_text() == "M2\tblock_M2.tsv\t2\nM3\tblock_M3.tsv\t1\n"
    assert not (tmp_path / "block.tsv").exists()
    E.write_outputs(E.plan([TWO], info([TWO]), classes=ALL), tmp_path)             # a rerun without spots leaves no old file behind
    assert sorted(f.name for f in tmp_path.glob("block*")) == []


def test_max_guide_above_the_ceiling_is_not_forced_at_plan_time():
    marks = FIX["hd_turn_b"][1:]
    p = E.plan(marks, info(marks, guide="M8"))
    assert p["ft"] == "" and p["force_top_ceiling"] == 7 and any("force is NOT written" in n and "M8" in n for n in p["notes"])
    assert E.plan(marks, info(marks, guide="M7"))["ft"] == "M7"
    assert E.plan(marks, info(marks, top="M8", guide="M8"))["ft"] == "M8"          # the ripped nets' own top: the ceiling reaches the guides
    assert E.plan([], info([], guide="M8"))["ft"] == ""


def test_cli_classes_and_prev_marks(tmp_path):
    (tmp_path / "m.json").write_text(json.dumps(FIVE))
    (tmp_path / "pm.json").write_text(json.dumps([TWO]))
    (tmp_path / "n.json").write_text(json.dumps(info(FIVE)))
    base = ["plan", str(tmp_path / "m.json"), str(tmp_path / "n.json"), str(tmp_path / "o")]
    assert E.main(base + ["--classes", "two-net,same-net,corner", "--prev-marks", str(tmp_path / "pm.json")]) == 0
    plan_json = json.loads((tmp_path / "o/plan.json").read_text())
    assert plan_json["classes"] == ["two-net", "same-net", "corner"] and (tmp_path / "o/block_M3.tsv").exists() and (tmp_path / "o/block_M6.tsv").exists()


# ---- the route Tcl: OT_HEI_BLOCK_DIR obstructions only on their file's layer, none left in the written db -------------------------------
ROUTE = HERE / "post_route_drv" / "hold_eco_internal_route.tcl"
STUB = """
set ::OBS {}
unset -nocomplain ::env(OT_HEI_PG_DIR) ::env(OT_HEI_BLOCK_DIR) ::env(OT_HEI_BLOCK_TSV)
set ::BASE 3
for {set i 0} {$i < $::BASE} {incr i} { lappend ::OBS [list base$i M1 0 0 1 1] }
namespace eval ord { proc get_db_tech {} {return tech} }
proc tech {sub name} {return $name}
proc blk {sub args} {
  if {$sub eq "getDbUnitsPerMicron"} {return 1000}
  if {$sub eq "getObstructions"} {return $::OBS}
}
set blk blk
namespace eval odb {
  proc dbObstruction_create {b layer x0 y0 x1 y1} { set o [list tmp[llength $::OBS] $layer $x0 $y0 $x1 $y1]; lappend ::OBS $o; return $o }
  proc dbObstruction_destroy {o} { set i [lsearch -exact $::OBS $o]; set ::OBS [lreplace $::OBS $i $i] }
}
"""
ADD = "dict for {name net} $selected { grt::add_net_to_route $net }"


def route_fragment(tmp_path, env_lines, files=None):
    """the block creation + the destroy/count part of the route Tcl, run under tclsh with a stub odb"""
    import shutil
    import subprocess
    import pytest
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    d = tmp_path / "blk"
    d.mkdir(exist_ok=True)
    for name, text in (files or {}).items():
        (d / name).write_text(text)
    tcl = ROUTE.read_text()
    a, b = tcl.index("\n", tcl.index('puts "OT_HEI_ROUTE cells')), tcl.index(ADD)
    thaw = "if {$hei_fz} { ot_fz_thaw }\n"
    c = tcl.rindex(thaw) + len(thaw)                           # whole lines from here on: a commented-out destroy loop stays commented
    e = tcl.index("write_db $out/hei_routed.odb", c)
    mid = 'puts "DURING [lsort [lmap o $::OBS {lrange $o 1 end}]]"\n'
    mid += tcl[tcl.index("if {[llength [info commands ot_pgtt_remove]]}"):tcl.index("if {$hei_fz} { ot_fz_after_grt")]
    (tmp_path / "frag.tcl").write_text(STUB + env_lines.replace("@D", str(d)) + tcl[a:b] + mid + tcl[c:e] + 'puts "AFTER [llength $::OBS]"\n')
    return subprocess.run(["tclsh", str(tmp_path / "frag.tcl")], capture_output=True, text=True)


def test_route_tcl_per_layer_files_obstruct_only_their_layer_and_leave_none(tmp_path):
    r = route_fragment(tmp_path, "set ::env(OT_HEI_BLOCK_DIR) @D\n", {"block_M2.tsv": "1.000 2.000 1.160 2.070\n", "block_M3.tsv": "3.0 4.0 3.055 4.220\n5 6 7 8\n",
                                                                        "block_notes.txt": "9 9 9 9\n", "block_M.tsv": "9 9 9 9\n"})
    assert r.returncode == 0, r.stderr
    assert "blocked 1 rect(s) on M2 from block_M2.tsv" in r.stdout and "blocked 2 rect(s) on M3 from block_M3.tsv" in r.stdout
    during = r.stdout.split("DURING ", 1)[1].splitlines()[0]
    assert during.count("M2 1000 2000 1160 2070") == 1 and during.count("M3 3000 4000 3055 4220") == 1 and during.count("M3 5000 6000 7000 8000") == 1
    assert "M2 3000" not in during and "M3 1000" not in during and "M2 5000" not in during and "9000" not in during
    assert "obstructions base 3 written 3 temporary 3" in r.stdout and "AFTER 3" in r.stdout


@pytest.mark.parametrize("drop_base", [False, True])
def test_route_tcl_pg_tracks_and_spots_preserve_base(tmp_path, drop_base):
    # Model PG truth adding one temporary track before GRT and removing it after GRT.
    remove = "odb::dbObstruction_destroy $::track"
    if drop_base:
        remove += "; odb::dbObstruction_destroy [lindex $::OBS 0]"
    files = {
        "pg_track_truth.tcl": (
            "proc ot_pgtt_add {} { set ::track [odb::dbObstruction_create blk M5 10 20 30 40] }\n"
            "proc ot_pgtt_remove {} { " + remove + " }\n"
        ),
        "pg_pair_cap.tcl": "proc ot_pgcap_add {} {}\n",
        "block_M2.tsv": "1 2 3 4\n",
    }
    env = "set ::env(OT_HEI_PG_DIR) @D\nset ::env(OT_HEI_BLOCK_DIR) @D\n"
    r = route_fragment(tmp_path, env, files)
    assert "M5 10 20 30 40" in r.stdout and "M2 1000 2000 3000 4000" in r.stdout
    if drop_base:
        assert r.returncode != 0 and "obstruction count 2 != base 3" in r.stderr
        assert "AFTER" not in r.stdout
    else:
        assert r.returncode == 0 and "obstructions base 3 written 3 temporary 1" in r.stdout


def test_route_tcl_without_block_dir_is_unchanged_and_tsv_still_works(tmp_path):
    r = route_fragment(tmp_path, "")
    assert r.returncode == 0 and "blocked" not in r.stdout and "obstructions base 3 written 3 temporary 0" in r.stdout
    (tmp_path / "spots.tsv").write_text("1 2 3 4\n")
    r = route_fragment(tmp_path, "set ::env(OT_HEI_BLOCK_TSV) %s\n" % (tmp_path / "spots.tsv"))
    assert r.returncode == 0 and "blocked 1 spot rect(s) on M9" in r.stdout and "written 3 temporary 1" in r.stdout


def test_route_tcl_refuses_a_missing_block_dir(tmp_path):
    r = route_fragment(tmp_path, "set ::env(OT_HEI_BLOCK_DIR) %s\n" % (tmp_path / "nope"))
    assert r.returncode != 0 and "is not a directory" in r.stderr


def test_route_tcl_fails_closed_when_a_temporary_obstruction_would_be_written(tmp_path):
    leak = "namespace eval odb { proc dbObstruction_destroy {o} {} }\n"          # the destroy did not remove them
    r = route_fragment(tmp_path, "set ::env(OT_HEI_BLOCK_DIR) @D\n" + leak, {"block_M2.tsv": "1 2 3 4\n"})
    assert r.returncode != 0 and "obstruction count 4 != base 3" in r.stderr and "AFTER" not in r.stdout


def test_metal_spacing_m1_and_m6_are_no_lever_never_ripped_other_layers_are_not_this_class():
    m6 = mk("Metal Spacing", "M6", ["m6_a", "m6_b"], [100, 200, 132, 232])
    m4 = mk("Metal Spacing", "M4", ["m4_a", "m4_b"], [100, 200, 124, 224])
    p = E.plan([m6, m4], info([m6, m4]), classes=ALL)
    assert [(r["layer"], r["action"]) for r in p["markers"]] == [("M6", "no_lever"), ("M4", "not_this_class")]
    assert p["ripped_nets"] == [] and "M6" in p["markers"][0]["why"]


def test_default_path_writes_nothing_new(tmp_path):
    marks = FIX["hd_st_n3_turn"]
    E.write_outputs(E.plan(marks, info(marks), block=True), tmp_path)
    assert not (tmp_path / "block_manifest.tsv").exists()
    assert sorted(f.name for f in tmp_path.iterdir()) == ["block_M2.tsv", "block_M6.tsv", "ft.txt", "fz_skip.txt", "nets.txt", "plan.json"]
    E.write_outputs(E.plan(marks, info(marks), block=True, classes=ALL), tmp_path / "new")
    assert (tmp_path / "new/block_manifest.tsv").exists()


def test_power_marker_skipped_even_with_clock_override():
    # S81 C1x T1 standalone marker 2150 (M4). The other source is a PG wire.
    for name, sig in (("VSS", None), ("core/vdd", None), ("domain_hi", "POWER"), ("return_a", "GROUND")):
        m = mk(E.RULE, "M4", [r"u_bound.u_u_s_1S_u_lp_u_xg.ro_e\[605\]", name],
               [576552, 306132, 576552, 306168])
        ni = info([m])
        if sig:
            ni["nets"][name]["sig_type"] = sig
        for opts in ({}, {"allow_clock": True}, {"allow_clock_leaf": True}):
            p = E.plan([m], ni, classes=ALL, **opts)
            assert not p["ripped_nets"] and not p["fz_skip"]
            assert "supply" in p["skipped"][0]["why"]


def test_supply_neighbour_is_never_added_to_rip_set():
    m = mk(E.RULE, "M2", ["sn_a"], [1000, 2000, 1018, 2009],
           [dict(box=[1040, 1990, 1060, 2020], kind="wire", owner="return_a")])
    ni = info([m])
    ni["nets"]["return_a"] = dict(sig_type="GROUND", top_wire="M4")
    p = E.plan([m], ni, classes=ALL)
    assert p["ripped_nets"] == ["sn_a"]
    assert any("supply neighbour return_a" in s for s in p["notes"])


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh unavailable")
def test_router_refuses_live_rail_before_deleting_any_wire_or_resuming(tmp_path):
    import subprocess

    # Simulate a stale list with an ordinary signal first, then an arbitrary rail name.
    # Any attempt to read a wire is already too late.
    (tmp_path / "cells").write_text("header\n")
    (tmp_path / "libs").touch()
    (tmp_path / "out").mkdir()
    (tmp_path / "selected_nets.txt").write_text("data\nreturn_a\n")
    script = tmp_path / "check.tcl"
    script.write_text(r"""
namespace eval ord {proc get_db_block {} {return block}; proc get_db_tech {} {return tech}}
proc tech {method} {return {}}
proc block {method name} {return $name}
proc data {method} {
  switch -- $method {
    getGuides {return guide}
    getSigType {return SIGNAL}
    getName {return data}
    default {error "early wire access: $method"}
  }
}
proc return_a {method} {
  switch -- $method {
    getGuides {return guide}
    getSigType {return GROUND}
    getName {return return_a}
    default {error "unexpected access: $method"}
  }
}
foreach cmd {read_db set_thread_count set_routing_layers set_global_routing_layer_adjustment} {
  proc $cmd {args} {}
}
foreach key [array names env OT_HEI_*] {unset env($key)}
set env(OT_HEI_CELLS) cells
set env(OT_HEI_LIBS) libs
set env(OT_HEI_OUT) out
set env(OT_HEI_IN) in.odb
set env(OT_HEI_EXTRA_NETS) {data return_a}
if {[lindex $argv 1]} {set env(OT_HEI_GRT_IN) saved.odb}
source [lindex $argv 0]
""")
    route = HERE / "post_route_drv/hold_eco_internal_route.tcl"
    for resume in ("0", "1"):
        p = subprocess.run(["tclsh", str(script), str(route), resume], cwd=tmp_path,
                           capture_output=True, text=True)
        assert p.returncode != 0 and "refusing to reroute supply net return_a" in p.stderr, p.stderr


def test_odb_supply_type_avoids_load_enumeration(monkeypatch):
    from types import SimpleNamespace

    class Rail:
        def getSigType(self):
            return "POWER"

        def getGuides(self):
            return []

        def getITerms(self):
            raise AssertionError("the rail load list must stay unread")

    rail = Rail()
    block = SimpleNamespace(findNet=lambda name: rail, getNets=lambda: [rail])
    chip = SimpleNamespace(getBlock=lambda: block)
    db = SimpleNamespace(getChip=lambda: chip)
    odb = SimpleNamespace(dbDatabase=SimpleNamespace(create=lambda: db), read_db=lambda *_: None)
    monkeypatch.setitem(sys.modules, "odb", odb)
    m = mk(E.RULE, "M2", ["domain_hi"], [1000, 2000, 1018, 2009])
    ni = E.netinfo_from_odb("sample.odb", [m])
    assert ni["nets"]["domain_hi"]["sig_type"] == "POWER"
    assert not E.plan([m], ni, classes=ALL)["ripped_nets"]
