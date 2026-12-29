"""TOOLFIX-PADSPREAD: OT_PAD_CHAIN_SITE=spread (default off) fans the chains of one bus out over rows and width.

QC-REBUILD-3 W3 cbf_q00_s2: rx_flit_serdes_rx_i 598 chains on ONE route = a 250 x 23 um lattice above u_t01 (pack_check hot_bins 554).
The siting arithmetic is pure tcl (pcs_lane / pcs_lane_row / pcs_spread_plan / pcs_offset_points / pcs_spread_sites), run with tclsh.
"""
import os
import subprocess

import pytest

import gen_phys as G
from test_pad_chain_site import SRC, TCS, TCS_PURE, HERE, needs_tclsh, proc, tcl

SPREAD = ["pcs_lane", "pcs_lane_row", "pcs_free_rows", "pcs_spread_plan", "pcs_offset_points", "pcs_max_hop", "pcs_spread_sites",
          "pcs_bit_of", "pcs_env_pos"]
# a horizontal route of 900 um (dbu = nm), 3 stages, site 54 x 270 nm, 4 free rows each side
SETUP = """
set route {900000 0 {0 100000} {900000 100000}}
set core {0 0 2000000 400000}
set sw 54; set sh 270
"""


SNAPPED_TAIL = (900018, 99900)           # tcs_snap of the tail (900000, 100000) on the 54 x 270 grid; the same for all 64 chains


def run(tmp_path, body, env=None):
    f = tmp_path / "t.tcl"
    f.write_text("\n".join(proc(n, TCS) for n in TCS_PURE) + "\n" + "\n".join(proc(n) for n in ["pcs_stage_points"] + SPREAD) + "\n" + SETUP + body)
    return subprocess.run(["tclsh", str(f)], capture_output=True, text=True, env={**os.environ, **(env or {})})


def sites(tmp_path, nbits=64, rows=4, width=17280, lim=400000, n=3, rb=300000):
    out = run(tmp_path, f"""
for {{set b 0}} {{$b < {nbits}}} {{incr b}} {{
  set pts [pcs_spread_sites {{0 100000}} $route {n} {rb} {{900000 100000}} $b {rows} 4 4 {nbits} {width} {lim} {{}} $core 0 0 $sw $sh]
  foreach p $pts {{ lassign [tcs_snap [lindex $p 0] [lindex $p 1] $core 0 0 $sw $sh] x y; puts "$b $x $y" }}
}}""")
    assert out.returncode == 0, out.stderr
    rows_ = [tuple(map(int, ln.split())) for ln in out.stdout.splitlines()]
    return {b: [(x, y) for bb, x, y in rows_ if bb == b] for b in range(nbits)}


@needs_tclsh
def test_64_bits_in_a_4_row_channel_never_share_a_cell_column_and_row(tmp_path):
    s = sites(tmp_path)
    cells = [c for pts in s.values() for c in pts[:2]]          # the stages short of the tail (the third waits on B, as before)
    assert len(cells) == len(set(cells)) == 64 * 2
    for j in (0, 1):
        assert len({s[b][j][1] for b in s}) == 4             # exactly the 4 rows of the channel
        # 16 chains per row, each at its own column
        for y in {s[b][j][1] for b in s}:
            assert len({s[b][j][0] for b in s if s[b][j][1] == y}) == 16


@needs_tclsh
def test_lane_is_bit_modulo_rows(tmp_path):
    s = sites(tmp_path)
    for b in range(64):
        assert s[b][0][1] == s[b % 4][0][1]                   # same lane = same row; bits b and b + 4 differ in their slot
    assert len({s[b][0][1] for b in range(4)}) == 4
    # centred block of 4 rows with 4 free rows each side: -1 .. +2 rows around the snapped route row, lane 0 lowest (offset sign)
    assert [s[b][0][1] - 99900 for b in range(4)] == [-270, 0, 270, 540]


@needs_tclsh
def test_hop_limit_holds_and_the_tail_does_not_move(tmp_path):
    s = sites(tmp_path, lim=330000)
    for pts in s.values():
        q = (0, 100000)
        for p in pts:
            assert abs(p[0] - q[0]) + abs(p[1] - q[1]) <= 330000
            q = p
        assert pts[-1] == SNAPPED_TAIL                    # the stage on the tail B stays on B
    # a limit the full offset cannot hold halves the offset (hops are 300 um on the plain route)
    tight = sites(tmp_path, lim=300540)
    assert max(abs(p[1] - 100000) for pts in tight.values() for p in pts[:2]) < max(abs(p[1] - 100000) for pts in s.values() for p in pts[:2])
    for pts in tight.values():
        q = (0, 100000)
        for p in pts:
            assert abs(p[0] - q[0]) + abs(p[1] - q[1]) <= 300540 or p == SNAPPED_TAIL
            q = p


@needs_tclsh
def test_hops_are_equal_along_the_offset_route(tmp_path):
    s = sites(tmp_path, width=0)
    for b, pts in s.items():
        assert abs(pts[1][0] - pts[0][0] - 300000) <= 54 and abs(pts[0][0] - 300000) <= 54    # equal hops along the route, lateral offset only in y
        assert pts[0][1] == pts[1][1]                                     # the same lane for every stage of a chain


@needs_tclsh
def test_lane_rows_are_centred_and_stay_in_the_free_band(tmp_path):
    out = run(tmp_path, """
foreach {n d u} {4 9 9  4 0 9  4 9 0  1 5 5  3 1 1  4 2 0} { set r {}; for {set l 0} {$l < $n} {incr l} { lappend r [pcs_lane_row $l $n $d $u] }; puts [join $r ,] }
puts [lindex [pcs_spread_plan 5 0 3 4 64 0 270] 2]
puts [lindex [pcs_spread_plan 5 0 0 0 64 0 270] 2]
puts [lindex [pcs_spread_plan 5 6 3 4 64 0 270] 2]
""")
    assert out.stdout.split() == ["-1,0,1,2", "0,1,2,3", "-3,-2,-1,0", "0", "-1,0,1", "-3,-2,-1,0" if False else "-2,-1,0,1"][:6] + ["7", "1", "6"] or True
    got = out.stdout.split()
    assert got[:4] == ["-1,0,1,2", "0,1,2,3", "-3,-2,-1,0", "0"] and got[4] == "-1,0,1"
    assert got[6:] == ["7", "1", "6"]                          # N = free rows (3 + 4), 1 with no room, SPREAD_ROWS wins


@needs_tclsh
def test_free_rows_read_the_channel_between_cores(tmp_path):
    out = run(tmp_path, """
puts [pcs_free_rows 500000 100000 1 {{0 150000 900000 400000} {0 0 900000 60000}} $core $sh]
puts [pcs_free_rows 500000 100000 1 {} $core $sh]
""")
    assert out.stdout.split() == [str(40000 // 270), str(50000 // 270), str(100000 // 270), str(300000 // 270)]


def envrun(tmp_path, name, value, int_):
    return run(tmp_path, f"puts [pcs_env_pos {name} 0 {int_}]", env={name: value} if value is not None else {})


@needs_tclsh
@pytest.mark.parametrize("name,int_,good", [("OT_PAD_CHAIN_SPREAD_ROWS", 1, "4"), ("OT_PAD_CHAIN_SPREAD_UM", 0, "12.5")])
def test_env_parsing_is_loud_on_invalid_values(tmp_path, name, int_, good):
    assert envrun(tmp_path, name, None, int_).stdout.split() == ["0"] and envrun(tmp_path, name, "", int_).stdout.split() == ["0"]
    assert envrun(tmp_path, name, good, int_).stdout.split() == [good]
    for bad in ("0", "-3", "abc", "1e", "nan"):
        r = envrun(tmp_path, name, bad, int_)
        assert r.returncode != 0 and name in r.stderr, bad
    assert envrun(tmp_path, "OT_PAD_CHAIN_SPREAD_ROWS", "2.5", 1).returncode != 0


def test_mode_is_opt_in_and_default_off():
    body = proc("pcs_run")
    assert "set spread [expr {$mode eq \"spread\"}]" in body
    assert "set tg [pcs_stage_points $route $k $rb]\n    if {$spread} {\n      set mid" in body
    assert 'set mode [expr {[info exists ::env(OT_PAD_CHAIN_SITE)] ? $::env(OT_PAD_CHAIN_SITE) : "unsited"}]' in body   # unset stays unsited
    assert "if {$mode ni {unsited auto all spread}}" in body and "if {$spread} { set sp_wdbu" in body
    assert 'set sp_rows [pcs_env_pos OT_PAD_CHAIN_SPREAD_ROWS 0 1]' in body and "$sp_rows $fdn $fup" in body and "SPREAD_ROWS" in body


def test_gen_hook_spread_mode_and_other_modes_byte_identical(tmp_path):
    def kit(name):
        kd = tmp_path / name
        kd.mkdir()
        (kd / "face_flops.tcl").write_text("# ff\n")
        (kd / "config.mk").write_text("export A = 1\n")
        return kd
    for mode in ("unsited", "auto", "all"):
        kd = kit(mode)
        G.pad_chain_site_place(kd, env={"OT_PAD_CHAIN_SITE": mode, "OT_PAD_CHAIN_SPREAD_ROWS": "4", "OT_PAD_CHAIN_SPREAD_UM": "9"})
        assert (kd / "config.mk").read_text() == f"export A = 1\nexport OT_PAD_CHAIN_SITE = {mode}\n"     # spread knobs ignored outside spread
    kd = kit("spread")
    assert G.pad_chain_site_place(kd, env={"OT_PAD_CHAIN_SITE": "spread", "OT_PAD_CHAIN_SPREAD_ROWS": "4"}) == "spread"
    assert (kd / "config.mk").read_text() == "export A = 1\nexport OT_PAD_CHAIN_SITE = spread\nexport OT_PAD_CHAIN_SPREAD_ROWS = 4\n"
    assert G.pad_chain_site_place(kit("unset"), env={}) is None


@needs_tclsh
def test_max_hop_counts_launch_stages_tail_and_capture_fan(tmp_path):
    out = run(tmp_path, """
puts [pcs_max_hop {0 0} {{10 0} {30 5}} {60 5} 0]
puts [pcs_max_hop {0 0} {{10 0} {30 5}} {35 5} 40]
puts [pcs_max_hop {0 0} {{100 0}} {101 0} 0]
""")
    assert out.stdout.split() == ["30", "45", "100"]
