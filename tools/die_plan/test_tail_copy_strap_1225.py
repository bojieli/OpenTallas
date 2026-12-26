"""TAIL-COPY-STRAP 12-25 (KV-PV): the tail copies of a strap_pads ring start at the ring's memory, not at the centre of the pins they
feed.  kv3_pv_v3 ring i_vport_ES_0_out_v_lo_p: 2,056 um from the memory to the old start point with only the output register between."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402
import test_tail_copy_anchor as T  # noqa: E402

FF, LK = "DFFHQNx1_ASAP7_75t_R", "DLLx1_ASAP7_75t_R"
MEM_LEF = T._XC_LEF.replace("core_m", "mem_m").replace("PIN a\n    DIRECTION INPUT", "PIN rd\n    DIRECTION OUTPUT").replace("END a\n", "END rd\n")
CORE_X, MEM_X = 200, 2700


def netlist(mem="mem_m u_mem (.rd(rd), .clk(clk));", rep=False):
    """memory -> [buffer] -> q_r -> copy c (4 stages, a latch between each two) -> core 1, copy d (2 stages, no latch) -> core 2; and an
    ordinary copy e of 2 stages behind its trunk -> core 2's twin"""
    v = ["module t(input wire clk, output wire y);",
         "  wire rd, rdb, o, s0, s1, s2, s3, l1, l2, l3, e0, e1, a0, t0, g0, g1;",
         f"  {mem}",
         "  BUFx2_ASAP7_75t_R u_rb (.A(rd), .Y(rdb));" if rep else "  assign rdb = rd;",
         rf"  {FF} \u_bound.u_ring_s0.q_r[0]$_DFF_P_  (.CLK(clk), .D({'rdb' if rep else 'rd'}), .QN(o));"]
    d = "o"
    for j in range(4):
        if j:
            v.append(rf"  {LK} \u_bound.u_fl_pd4_strap_x_0_c_4_sg{j}.q$_DLATCH_N_  (.CLK(clk), .D({d}), .Q(l{j}));")
            d = f"l{j}"
        v.append(rf"  {FF} \u_bound.u_pd4_strap_x_0_c_4_sg{j}.q$_DFF_P_  (.CLK(clk), .D({d}), .QN(s{j}));")
        d = f"s{j}"
    v += ["  core_m u_core (.a(s3), .clk(clk));",
          rf"  {FF} \u_bound.u_pd2_strap_x_0_d_2.r[0]$_DFF_P_  (.CLK(clk), .D(o), .QN(e0));",
          rf"  {FF} \u_bound.u_pd2_strap_x_0_d_2.q$_DFF_P_  (.CLK(clk), .D(e0), .QN(e1));",
          "  core_m u_core2 (.a(e1), .clk(clk));",
          rf"  {FF} src (.CLK(clk), .D(1'b0), .QN(a0));",
          rf"  {FF} \u_bound.u_pd3_y_t_5.q$_DFF_P_  (.CLK(clk), .D(a0), .QN(t0));",
          rf"  {FF} \u_bound.u_pd2_y_e_5.r[0]$_DFF_P_  (.CLK(clk), .D(t0), .QN(g0));",
          rf"  {FF} \u_bound.u_pd2_y_e_5.q$_DFF_P_  (.CLK(clk), .D(g0), .QN(g1));",
          "  core_m u_core3 (.a(g1), .clk(clk));", "  assign y = 1'b0;", "endmodule"]
    return "\n".join(v).replace("  assign rdb = rd;\n", "") + "\n"


ROWS = [("u_pd4_strap_x_0_c_4", "4", "o/4", "c1", "strap"), ("u_pd2_strap_x_0_d_2", "2", "o/2", "c2", "strap"), ("u_pd2_y_e_5", "2", "t0/2", "c3")]
STAGES = [r"u_bound.u_ring_s0.q_r[0]$_DFF_P_"] + [f"u_bound.u_pd4_strap_x_0_c_4_sg{j}.q$_DFF_P_" for j in range(4)]
QR = STAGES[0]


def run(d, net=None, rows=ROWS, src=None, pre="", sited=3, rtl=None):
    if not shutil.which("docker"):
        pytest.skip("no docker")
    d.mkdir(exist_ok=True)
    (d / "t.v").write_text(net or netlist())
    (d / "core_m.lef").write_text(T._XC_LEF)
    (d / "mem_m.lef").write_text(MEM_LEF)
    t = T._XC_TCL.replace("read_lef /work/core_m.lef", "read_lef /work/core_m.lef\nread_lef /work/mem_m.lef")
    i, j = t.index("  if {$n eq \"u_core\"}"), t.index("  } else { $i setLocation")
    place = "".join(f'  {"if" if k == 0 else "} elseif"} {{$n eq "{n}"}} {{ $i setLocation [expr {{{x}*$u}}] [expr {{{y}*$u}}]; $i setPlacementStatus FIRM\n'
                    for k, (n, x, y) in enumerate((("u_mem", MEM_X, 300), ("u_core", CORE_X, 200), ("u_core2", 900, 200), ("u_core3", 1500, 400))))
    t = t[:i] + place + t[j:]
    t = t.replace("source /work/tail_copy_anchor.tcl", pre + "\nsource /work/tail_copy_anchor.tcl")
    (d / "t.tcl").write_text(t)
    (d / "tail_copies.tsv").write_text("# copy\tK\tgroup\tcore\n" + "".join("\t".join(r) + "\n" for r in rows))
    (d / "tail_copy_anchor.tcl").write_text(src or T.SRC)
    if rtl:
        (d / "rtl").mkdir()
        (d / "rtl" / "ts_bound.sv").write_text(rtl)
    d.chmod(0o777)
    cmd = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /work/t.tcl; chmod -R a+rwX /work"
    r = subprocess.run(["docker", "run", "--rm", "--memory=4g", "--memory-swap=4g", "-v", f"{d}:/work", "openroad/orfs:asap7lock", "bash", "-lc", cmd],
                       capture_output=True, text=True, timeout=600)
    if r.returncode and "Unable to find image" in r.stderr:
        pytest.skip("image missing")
    if sited is None:
        return r.stdout + r.stderr
    pos = {m.group(1): (float(m.group(2)), float(m.group(3)), m.group(4)) for m in re.finditer(r"POS (\S+) ([0-9.]+) ([0-9.]+) (\S+)", r.stdout)}
    assert pos and f"OT_TAIL_SITE copies {sited} of 3 sited" in r.stdout, r.stdout[-3000:] + r.stderr[-1500:]
    return pos, r.stdout, (d / "ot_face_flops.txt").read_text().replace("\\", "")


def steps(pos, names=STAGES):
    """step lengths from the memory pin through the register and the stages"""
    p = [(MEM_X, 350)] + [pos[n][:2] for n in names]
    return [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(p, p[1:])]


def test_strap_copies_cover_the_way_from_the_memory(tmp_path):
    pos, log, ff = run(tmp_path / "n")
    s = steps(pos)
    way = (MEM_X - CORE_X) + 100
    assert s[0] <= 5 and all(abs(x - way / 4) <= 30 for x in s[1:]), s          # register at the memory, 4 equal steps to the pin
    lk = [pos[f"u_bound.u_fl_pd4_strap_x_0_c_4_sg{j}.q$_DLATCH_N_"][0] for j in (1, 2, 3)]
    xs = [pos[n][0] for n in STAGES[1:]]
    assert all(abs(k - (a + b) / 2) <= 30 for k, a, b in zip(lk, xs, xs[1:])), (lk, xs)         # latches stay mid-hop
    d = steps(pos, [QR, "u_bound.u_pd2_strap_x_0_d_2.r[0]$_DFF_P_", "u_bound.u_pd2_strap_x_0_d_2.q$_DFF_P_"])
    assert abs(d[1] - d[2]) <= 30 and abs(sum(d[1:]) - (MEM_X - 900 + 100)) <= 40, d             # the second core has its own route
    assert pos[QR][2] == "FIRM" and QR in ff                                                       # released for DPL like every other cell
    assert "OT_TAIL_SITE STRAP 2 copies start at their ring memory (1 output registers set beside it), 0 without a memory" in log


def test_red_control_todays_start_leaves_one_long_step(tmp_path):
    src = T.SRC.replace('if {$kind eq "strap"}', "if {0}")
    assert src != T.SRC
    pos, _, _ = run(tmp_path / "o", src=src)
    assert max(steps(pos)) > 405


def test_other_copies_keep_their_exact_places(tmp_path):
    new, _, _ = run(tmp_path / "a")
    old, _, _ = run(tmp_path / "b", src=T.SRC.replace('if {$kind eq "strap"}', "if {0}"))
    mine = [n for n in new if "_y_" in n]
    assert len(mine) == 3 and all(new[n] == old[n] for n in mine)
    plain = [r[:4] for r in ROWS]                                        # nothing marked: the whole placement is the old one
    p, log, _ = run(tmp_path / "c", rows=plain)
    assert p == old and "STRAP" not in log


def test_a_buffer_between_memory_and_register_and_a_fixed_register(tmp_path):
    pos, _, _ = run(tmp_path / "b", net=netlist(rep=True))
    s = steps(pos)
    assert s[0] <= 5 and max(s[1:]) <= 700, s
    assert abs(pos["u_rb"][0] - pos[QR][0]) <= 5
    # an earlier hook has set the register: it stays, the route starts there
    fix = 'foreach i [$blk getInsts] { if {[string match "*q_r*" [$i getName]]} { $i setLocation [expr {2000*$u}] [expr {351*$u}]; $i setPlacementStatus FIRM } }'
    pos, log, _ = run(tmp_path / "f", pre=fix)
    s = steps(pos)
    assert abs(pos[QR][0] - 2000) <= 1 and max(s[1:]) - min(s[1:]) <= 60 and s[1] < 560, s
    assert "(0 output registers set beside it)" in log


def test_no_memory_behind_the_register_keeps_todays_place_and_says_so(tmp_path):
    net = netlist(mem=f"{FF} u_mem (.CLK(clk), .D(1'b0), .QN(rd));")
    pos, log, _ = run(tmp_path / "m", net=net)
    old, _, _ = run(tmp_path / "o", net=net, src=T.SRC.replace('if {$kind eq "strap"}', "if {0}"))
    assert pos == old and "2 without a memory" in log


BOUND = """module ts_bound(input clk);
    // kit_dly_lockup, as bound: ot_dp_dly_keep #(.W(1), .D(11)) u_pd11_strap_x_0_p0_11 (.clk(clk), .d(r8b_strap_x_o[0]), .q(pd11_strap_x_0_p0_11));  // landing pad tail copy for core pvg0_p0: strap_pads trail
    ot_dp_dly_keep #(.W(1), .D(3)) u_pd3_y_0_p0_29 (.clk(clk), .d(pd26_y_t[0]), .q(pd3_y_0_p0_29));  // landing pad tail copy for core pvg0_p0: as-built relative timing
endmodule
"""


def test_the_kit_marks_strap_copies_only(tmp_path):
    kd = T._kit(tmp_path, BOUND)
    assert G.tail_copy_place(kd) == 2
    assert (kd / "tail_copies.tsv").read_text() == ("# copy\tK\tgroup (d source/K)\tcore\n"
                                                    "u_pd11_strap_x_0_p0_11\t11\tr8b_strap_x_o[0]/11\tpvg0_p0\tstrap\n"
                                                    "u_pd3_y_0_p0_29\t3\tpd26_y_t[0]/3\tpvg0_p0\n")


def test_bind_writes_the_words_the_kit_looks_for():
    assert "landing pad tail copy for core {tag}: strap_pads trail" in (HERE / "bind.py").read_text()


REGION = """
set rg [odb::dbRegion_create $blk ot_region_tails]
odb::dbBox_create $rg [expr {90*$u}] [expr {390*$u}] [expr {140*$u}] [expr {440*$u}]
set gr [odb::dbGroup_create $rg ot_region_tails_grp]
foreach i [$blk getInsts] { if {[string match "*pd4_strap*" [$i getName]]} { $gr addInst $i } }
"""


def test_copies_of_a_placement_region_stay_movable(tmp_path):
    """the plan's region owns them: not moved, not FIRM; the other copy of the ring is sited as before"""
    pos, log, ff = run(tmp_path / "r", pre=REGION, sited=2)
    mine = {n: p for n, p in pos.items() if "pd4_strap" in n}
    assert len(mine) == 7 and all(abs(p[0] - 100) < 1 and p[2] == "PLACED" for p in mine.values()), mine
    assert not [n for n in mine if n in ff] and "OT_TAIL_SITE REGION 1 copies left to their placement region" in log
    assert pos["u_bound.u_pd2_strap_x_0_d_2.q$_DFF_P_"][2] == "FIRM"
    # red control: without the rule the hook fixes them outside the box
    pos, _, _ = run(tmp_path / "o", src=T.SRC.replace("if {$inreg} {", "if {0} {"), pre=REGION)
    mine = [p for n, p in pos.items() if "pd4_strap" in n]
    assert all(p[2] == "FIRM" for p in mine) and max(p[0] for p in mine) > 140


def test_a_table_of_an_older_generator_stops(tmp_path):
    """RTL with strap copies and a table without the mark = an old gen_phys.py beside this hook: stop, no silent old place"""
    plain = [r[:4] for r in ROWS]
    log = run(tmp_path / "old", rows=plain, rtl=BOUND, sited=None)
    assert "OT_TAIL_SITE FAIL: the kit RTL has strap_pads trail copies" in log and "OT_TAIL_SITE copies" not in log
    run(tmp_path / "new", rtl=BOUND)                                                      # marked: goes on
    run(tmp_path / "none", rows=plain, rtl=BOUND.replace("strap_pads trail", "as-built"))   # no strap copy in the RTL: goes on


def region_of(*pats):
    """a region that holds only the cells matching one of the patterns"""
    return REGION.replace('[string match "*pd4_strap*" [$i getName]]', " || ".join(f'[string match "{p}" [$i getName]]' for p in pats))


def test_a_region_with_only_the_ring_register_leaves_it_to_the_region(tmp_path):
    """the copies are sited as ever, the register stays movable where it was"""
    pos, log, ff = run(tmp_path / "q", pre=region_of("*q_r*"))
    assert abs(pos[QR][0] - 100) < 1 and pos[QR][2] == "PLACED" and QR not in ff, pos[QR]
    assert "(0 output registers set beside it)" in log and "REGION" not in log
    assert all(pos[n][2] == "FIRM" for n in STAGES[1:])


def test_one_stage_in_a_region_keeps_the_whole_copy_movable(tmp_path):
    pos, log, ff = run(tmp_path / "s", pre=region_of("*pd4_strap*sg3*"), sited=2)
    mine = {n: p for n, p in pos.items() if "pd4_strap" in n}
    assert len(mine) == 7 and all(p[2] == "PLACED" and abs(p[0] - 100) < 1 for p in mine.values()), mine
    assert "OT_TAIL_SITE REGION 1 copies left" in log and not [n for n in mine if n in ff]


def test_the_ring_register_goes_to_its_memory_when_every_copy_is_in_a_region(tmp_path):
    """KV-PV v3: all tails in regions, the register is no stage of them"""
    pos, log, ff = run(tmp_path / "a", pre=region_of("*pd4_strap*", "*pd2_strap*"), sited=1)
    assert steps(pos, [QR])[0] <= 5 and pos[QR][2] == "FIRM" and QR in ff, pos[QR]
    assert "STRAP 0 copies start at their ring memory (1 output registers set beside it), 0 without a memory" in log and "REGION 2 copies" in log
    assert all(p[2] == "PLACED" for n, p in pos.items() if "_strap_" in n)
    # a region of its own keeps it: nothing of the ring is moved
    pos, log, ff = run(tmp_path / "b", pre=region_of("*pd4_strap*", "*pd2_strap*", "*q_r*"), sited=1)
    assert abs(pos[QR][0] - 100) < 1 and pos[QR][2] == "PLACED" and QR not in ff
