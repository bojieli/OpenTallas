"""Use the D1 pin map for a physical-only distributed-clock implementation."""
from pathlib import Path
import os
import re

D=Path("/dev/shm/CODEX-C")
A=D/"hier_parent"
B=D/"hier_bound"
B.mkdir(exist_ok=True)
for n in ["macros","rtl"]:
    (B/n).mkdir(exist_ok=True)
    for s in (A/n).glob("*"):
        if not (B/n/s.name).exists(): os.link(s,B/n/s.name)
for n in ["make_tracks.tcl","pdn.tcl","macro_place.tcl","setRC_rcx.tcl","adder_map_dontuse.v"]:
    if not (B/n).exists(): os.link(A/n,B/n)
def src(name):
    return Path(__file__).parent/name
canonical=(A/"d1_canonical_from_plan.tcl").read_text()
overlay=(D/"controls/strap_sites.tcl").read_text()
(B/"io.tcl").write_text(canonical+"\n"+overlay)
clocks=re.findall(r"^place_pin -pin_name (clk_[ct][0-9]+) ",canonical,re.M)
assert len(clocks)==88
netmap="""set blk [ord::get_db_block]
foreach name {%s} {
    if {[$blk findBTerm $name] ne "NULL"} { continue }
    set net [odb::dbNet_create $blk $name]
    $net setSigType CLOCK
    set bt [odb::dbBTerm_create $net $name]
    $bt setIoType INPUT
    $bt setSigType CLOCK
}
""" % " ".join(clocks)
(B/"clock_ports.tcl").write_text(netmap)
p=B/"core_taps.txt"
original=B/"core_taps_refloor.txt"
if not original.exists():
    original.write_text(p.read_text())
s=original.read_text()
def rename(m):
    h,e=map(int,m.groups())
    return ("u_a." if h==2 else "u_c.")+f"u_head{h}_e{e}" if e%2==0 else ("u_b." if h==2 else "u_d.")+f"u_e{e}"
s=re.sub(r"u_bound\.u_head([23])_e([0-7])", rename,s)
s=s.replace("u_bound.u_cland_ft6_i","u_west.u_cland_ft6_i").replace("u_bound.u_cland_i_ectl_Q_N_tN","u_west.u_cl")
assert "u_bound" not in s
p.write_text(s)
base=(A/"config.mk").read_text().replace("codex_hier_parent","codex_hier_bound")
base+="""
export PRE_CTS_TCL = /work/clock_taps.tcl
export OT_CORE_TAPS = /work/core_taps.txt
export OT_TAP_MAX_SINKS = 1200
export OT_TAP_REASSIGN_UM = 400
export OT_TAP_TARGET_PS = 250
export OT_TAP_PAIR_AFFINITY = 1
export OT_TAP_PAIR_RADIUS_UM = 200
export OT_TAP_PAIR_GROUP = 64
export OT_TAP_PAIR_MERGE = 128
export OT_TAP_PAIR_UM = 60
export OT_TAP_PAIR_DEPTH = 2
export OT_TAP_PAIR_MACRO = 1
export OT_TAP_SPAN_UM = 300
export OT_TAP_RESET_AFFINITY = 1
export OT_TAP_RESET_SPLIT = 1
export OT_TAP_CAP_CASCADE = 1
"""
(B/"config.mk").write_text(base)
