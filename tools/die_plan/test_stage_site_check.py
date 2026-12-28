"""STAGE-SITE-CHECK (face_flops.tcl): stage 0 seated at the pin while the plan puts it inside must be found; planned seating, landed slots and slots without sites pass."""
import re, shutil, subprocess
from pathlib import Path

import pytest

SRC = (Path(__file__).resolve().parent / "face_flops.tcl").read_text()
PROC = SRC[SRC.index("proc ff_face_dist"):SRC.index("if {[file exists /work/ft_stations.txt] && !([info exists ::env(OT_STAGE_SITE_CHECK)]")]
GEN = (Path(__file__).resolve().parent / "gen_phys.py").read_text()
TAB = "# slot stations in_face out_face [x y ...]\nft0 3 S N 40 345 40 668 40 991\n"


def run(d, rec, tab=TAB, lim=50):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    (d / "t").write_text(tab); (d / "r").write_text(rec)
    (d / "x.tcl").write_text(PROC + f'\nlassign [ff_stage_site_check {d}/t {d}/r {d}/o {lim} {{0 0 80 1390}}] n r b g\nputs "$n|$r|[llength $b]|$b|$g"\n')
    return subprocess.run(["tclsh", str(d / "x.tcl")], capture_output=True, text=True, check=True).stdout.strip().split("|")


def rows(tag, y, port="ft0", inst="u"):
    return "".join(f"{inst}_{tag}_{b}\t{tag}\t{38 + b}\t{y}\t{port}_i[{b}]\n" for b in range(5))


def test_stage0_at_pin_is_found(tmp_path):
    n, r, bad, txt, long = run(tmp_path, rows("S", 5) + rows("st1", 668) + rows("st2", 991))
    assert (n, r, bad) == ("3", "0", "1") and "ft0 stage 0" in txt and "340.0 um off" in txt
    assert "ft0\t5\t663.0" in long


def test_explicit_stage0_passes(tmp_path):
    out = run(tmp_path, rows("S", 5) + rows("st0_explicit", 345) + rows("st1", 668) + rows("st2", 991))
    assert out[:3] == ["3", "0", "0"] and out[4] == ""


def test_landed_even_plan_passes_and_old_plan_fails(tmp_path):
    rec = rows("S", 5) + rows("lst0", 345) + rows("lst1", 690) + rows("lst2", 1035)     # ring at the pin, k = 3 stations, last at the out pin
    assert run(tmp_path, rec, "ft0 3 S N 40 0 40 345 40 690\n")[2] == "0"
    old = rows("S", 5) + rows("lst0", 668) + rows("lst1", 991) + rows("lst2", 1336)     # legacy sites: station i takes plan stage i + 1
    n, r, bad, txt, long = run(tmp_path, old)
    assert bad == "1" and "ft0 stage 0" in txt and "663.0" in long
    assert "668.0" in run(tmp_path, old.replace(rows("S", 5), ""))[4]      # no ring row in the record: measured from the in face of the die box


def test_wrong_inner_stage_and_missing_sites(tmp_path):
    assert run(tmp_path, rows("st0_explicit", 345) + rows("st1", 760) + rows("st2", 991))[2] == "1"
    assert run(tmp_path, rows("S", 5), "ft0 3 S N\n")[:3] == ["0", "1", "0"]


HOOK = SRC[SRC.index("if {[file exists /work/ft_stations.txt] && !([info exists ::env(OT_STAGE_SITE_CHECK)]"):]


@pytest.mark.parametrize("design,mode,stops", [("dp_street_stn__a__b", "", True), ("dp_slice_station__t8", "", False), ("dp_slice_station__t8", "stop", True), ("dp_street_stn__a__b", "warn", False)])
def test_hook_modes(tmp_path, design, mode, stops):
    """the hook itself runs: streets stop, other blocks warn, both write the list the routing gate reads"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    hook = HOOK[:HOOK.index("\n}\n") + 3].replace("/work/ft_stations.txt", f"{tmp_path}/t")
    (tmp_path / "t").write_text(TAB); (tmp_path / "ot_face_flops.txt").write_text(rows("S", 5) + rows("st1", 668) + rows("st2", 991))
    env = f'set ::env(RESULTS_DIR) {tmp_path}\nset ::env(DESIGN_NAME) {design}\nset ::env(OT_STAGE_SITE_CHECK) {{{mode}}}\n'
    (tmp_path / "x.tcl").write_text(PROC + env + "proc blk {m} {return die}\nproc die {m} {return [dict get {xMin 0 yMin 0 xMax 80000 yMax 1400000} $m]}\nset ff_blk blk; set ff_dbu 1000\n" + hook)
    p = subprocess.run(["tclsh", str(tmp_path / "x.tcl")], capture_output=True, text=True)
    assert (p.returncode != 0) == stops, p.stderr
    assert "OFF-PLAN ft0 stage 0" in p.stdout and "LONG HOP" in p.stdout and (tmp_path / "ot_stage_sites_long.txt").read_text().startswith("ft0\t5\t663.0")


def test_record_is_closed_before_it_is_read():
    assert SRC.index("close $ff_out\n") < SRC.index("proc ff_stage_site_check")


def test_routing_gate(tmp_path):
    """the run_kit.sh line: refuses route / finish while the list has rows, lets grt pass, passes with an empty list"""
    line = next(l for l in GEN.splitlines() if "FAIL_STAGE_SITE" in l)
    assert GEN.index("FAIL_STAGE_SITE") < GEN.index("[ $GOAL != grt ]; then \\$M $GOAL")
    base = tmp_path / "run/results/asap7/d/base"; base.mkdir(parents=True)
    for goal, text, want in (("route", "ft0\t5\t663.0\n", "7"), ("grt", "ft0\t5\t663.0\n", "0"), ("route", "", "0"), ("finish", "ft0\t5\t663.0\n", "7")):
        (base / "ot_stage_sites_long.txt").write_text(text)
        sh = line.replace("\\$", "$").replace('\\"', '"').rstrip("\\").replace("$GOAL", goal).replace("/work", str(tmp_path))
        out = subprocess.run(["bash", "-c", f"rc=0; {sh} echo rc=$rc"], capture_output=True, text=True)
        assert f"rc={want}" in out.stdout, (goal, out)


def test_every_hop_counts_not_only_the_first(tmp_path):
    """single landed station: the ring drives the register at the out pin; single plain station and a gap in the middle or at the end are found too"""
    one = "ft0 1 S N 40 0\n"
    assert "ft0\t5\t1331.0\tft0_i[0]\tpin>lst0" in run(tmp_path, rows("S", 5) + rows("lst0", 1336), one)[4]
    assert "st1>out" not in run(tmp_path, rows("S", 5) + rows("lst0", 1336), one)[4]
    assert "\tpin>out" in run(tmp_path, rows("S", 5), one)[4]
    ok = rows("S", 5) + rows("st0_explicit", 345) + rows("st1", 668)
    assert "900.0" not in run(tmp_path, ok + rows("st2", 1000))[4] and run(tmp_path, ok + rows("st2", 1000))[4] == ""
    assert "st1>st2" in run(tmp_path, ok + rows("st2", 1100))[4]
    assert "st1>out" in run(tmp_path, ok, "ft0 2 S N 40 345 40 668\n")[4]


def turn(face, x, y):
    """frame S (in at y = 0, box 1000 x 1390) turned so that the slot enters at `face`; the box is 1390 x 1000 for W / E"""
    return {"S": (x, y), "N": (x, 1390 - y), "W": (y, x), "E": (1390 - y, x)}[face]


@pytest.mark.parametrize("face,out,box", [("S", "N", "0 0 1000 1390"), ("N", "S", "0 0 1000 1390"), ("W", "E", "0 0 1390 1000"), ("E", "W", "0 0 1390 1000")])
@pytest.mark.parametrize("ring", [True, False])
def test_all_faces_and_sideways_offsets(tmp_path, face, out, box, ring):
    def rec(stages):
        return "".join("u\t%s\t%s\t%s\tft0_i[0]\n" % (t, *turn(face, x, y)) for t, x, y in stages if ring or t != "ring").replace("\tring\t", f"\t{face}\t")
    plan = "ft0 3 %s %s %s\n" % (face, out, " ".join("%s %s" % turn(face, 500, y) for y in (300, 650, 1000)))
    def go(stages):
        if not shutil.which("tclsh"):
            pytest.skip("no tclsh")
        (tmp_path / "t").write_text(plan); (tmp_path / "r").write_text(rec(stages))
        (tmp_path / "x.tcl").write_text(PROC + f'\nlassign [ff_stage_site_check {tmp_path}/t {tmp_path}/r {tmp_path}/o 50 {{{box}}}] n r b g\nputs "[llength $b]|$b|$g"\n')
        return subprocess.run(["tclsh", str(tmp_path / "x.tcl")], capture_output=True, text=True, check=True).stdout.strip().split("|")
    good = [("ring", 500, 0), ("st0_explicit", 500, 300), ("st1", 500, 650), ("st2", 500, 1000)]
    assert go(good) == ["0", "", ""]
    bad = go([("ring", 500, 0), ("st0_explicit", 560, 300), ("st1", 500, 650), ("st2", 500, 1000)])     # 60 um sideways only
    assert bad[0] == "1" and "60.0 um off" in bad[1]
    far = go([("ring", 500, 0), ("st0_explicit", 500, 410), ("st1", 500, 650), ("st2", 500, 1000)])      # 410 um from the in face
    assert "ft0\t1\t410.0\tft0_i[0]\tpin>st0_explicit" in far[2]
    end = go(good[:3] + [("st2", 500, 980)])                                                              # 410 um to the out face
    assert "\t410.0\tft0_i[0]\tst2>out" in end[2]
    if ring:
        side = go([("ring", 380, 0), ("st0_explicit", 500, 300), ("st1", 500, 650), ("st2", 500, 1000)])  # 120 sideways + 300
        assert "\t420.0\tft0_i[0]\tpin>st0_explicit" in side[2]


@pytest.mark.parametrize("rec,refused", [(rows("S", 5) + rows("st1", 300) + rows("st2", 991), False), (rows("S", 5) + rows("lst0", 1336), True)])
def test_only_hops_from_the_pin_refuse_routing(tmp_path, rec, refused):
    """a later hop of 691 um warns; a single landed station (pin > lst0) is refused"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    (tmp_path / "t").write_text("ft0 1 S N 40 0\n" if refused else "ft0 3 S N 40 0 40 300 40 991\n"); (tmp_path / "ot_face_flops.txt").write_text(rec)
    hook = HOOK[:HOOK.index("\n}\n") + 3].replace("/work/ft_stations.txt", f"{tmp_path}/t")
    env = f'set ::env(RESULTS_DIR) {tmp_path}\nset ::env(DESIGN_NAME) x\n'
    (tmp_path / "x.tcl").write_text(PROC + env + "proc blk {m} {return die}\nproc die {m} {return [dict get {xMin 0 yMin 0 xMax 80000 yMax 1390000} $m]}\nset ff_blk blk; set ff_dbu 1000\n" + hook)
    p = subprocess.run(["tclsh", str(tmp_path / "x.tcl")], capture_output=True, text=True, check=True)
    assert "LONG HOP" in p.stdout and ("will be refused" in p.stdout) == refused
    assert bool((tmp_path / "ot_stage_sites_long.txt").read_text()) == refused


def test_settings_reach_the_container():
    line = next(l for l in GEN.splitlines() if "-e OT_S1=" in l)
    for v in ("OT_STAGE_SITE_CHECK", "OT_STAGE_SITE_MAX_UM", "OT_STAGE_HOP_MAX_UM"):
        assert f'-e {v}="${{{v}:-}}"' in line and f"::env({v})" in SRC


def test_plan_check_finds_the_skipped_first_station():
    """regs_um[0] inside the block and no explicit_stage0: the pin-to-station leg is regs_um[1]"""
    import gen_phys
    slot = dict(name="ft0", stations=3, in_face="S", out_face="N", regs_um=[[40, 345], [40, 668], [40, 991]])
    t = dict(outline_um=[80, 1390], ft_slots=[slot])
    got = gen_phys.ft_stage_plan_long(t)
    assert len(got) == 1 and "regs_um[0] 345.0 um" in got[0] and "pin>st1 668.0" in got[0]
    assert gen_phys.ft_stage_plan_long(dict(t, ft_slots=[dict(slot, explicit_stage0=True)])) == []
    good = dict(slot, regs_um=[[40, 0], [40, 340], [40, 690]], out_face="N")
    assert gen_phys.ft_stage_plan_long(dict(outline_um=[80, 1035], ft_slots=[good])) == []
    assert "st2>out 700.0" in gen_phys.ft_stage_plan_long(t | dict(ft_slots=[good]))[0]


def test_plan_check_on_the_c1x_t6_ft0_row():
    """S81 t291b, dsdv_slice_c1x_C__t6 ft0 (in E, out S): red; the ftst1 draft adds a waypoint at the pin and one station: green"""
    import gen_phys
    regs = [[2179.44, 542.16], [1885.68, 542.16], [1587.6, 542.16], [1293.84, 542.16], [995.76, 542.16], [702.0, 542.16], [572.4, 373.68],
            [274.32, 373.68], [62.64, 291.6]]
    slot = dict(name="ft0", stations=9, in_face="E", out_face="S", regs_um=regs)
    t = dict(outline_um=[2479.68, 1684.8], ft_slots=[slot])
    got = gen_phys.ft_stage_plan_long(t)
    assert len(got) == 1 and "regs_um[0] 300.2 um inside face E, pin>st1 594.0 um" in got[0], got
    fixed = dict(slot, stations=10, regs_um=[[2462.4, 544.21]] + regs)
    assert gen_phys.ft_stage_plan_long(dict(t, ft_slots=[fixed])) == []


def test_plan_check_counts_the_sideways_part_of_a_pin_leg():
    """depth 300 um is within reach; with the in window 200 um to the side of the station the leg is 500 um"""
    import gen_phys
    slot = dict(name="ft1", stations=2, in_face="W", out_face="E", regs_um=[[300, 400], [300, 400]])
    assert gen_phys.ft_stage_plan_long(dict(outline_um=[600, 800], ft_slots=[slot])) == []
    got = gen_phys.ft_stage_plan_long(dict(outline_um=[600, 800], ft_slots=[dict(slot, in_window_um=[190, 210])]))
    assert len(got) == 1 and "pin>st1 500.0 um" in got[0]


def test_plan_check_takes_per_bit_sites_over_the_waypoints():
    """a stage with bit_sites_um is placed on its sites: they decide the leg, whatever regs_um says"""
    import gen_phys
    slot = dict(name="ft0", stations=2, width=2, in_face="W", out_face="E", regs_um=[[0, 100], [500, 100]])
    t = dict(outline_um=[700, 200])
    assert gen_phys.ft_stage_plan_long(t | dict(ft_slots=[slot]))
    assert gen_phys.ft_stage_plan_long(t | dict(ft_slots=[dict(slot, bit_sites_um=[[[350, 98], [350, 100], [350, 102]]])])) == []


@pytest.mark.parametrize("tn,refuses", [("dsdv_slice_c1x_C__t6", True), ("street_stn__a__b", True), ("slice_station__t14", False), ("col_h10_r0_p1__t1", False),
                                        ("ot_s81sl_leaf__t3", False)])
def test_plan_check_refuses_only_the_verified_families(tmp_path, capsys, tn, refuses):
    import gen_phys
    (tmp_path / "ft_stage_plan_long.txt").write_text("stale\n")
    gen_phys.ft_stage_plan_gate(tmp_path, tn, ["ft0\tpin>st1 594.0 um"])
    assert (tmp_path / "ft_stage_plan_long.txt").is_file() == refuses
    out = capsys.readouterr().out
    assert tn in out and "ft0 pin>st1 594.0 um" in out and ("refused" in out) == refuses
