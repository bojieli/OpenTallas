"""Prepare the compositional parent diagnostic floorplan, using the real leaf LEF and Liberty views."""
import json
import re
from pathlib import Path
import os

D=Path("/dev/shm/CODEX-C")
K=D/"hier_parent"
src=D/"west_composite_b"
for n in ["pdn.tcl","make_tracks.tcl","adder_map_dontuse.v","setRC_rcx.tcl"]:
    if not (K/n).exists():
        os.link(src/n,K/n)
defs = """export DESIGN_NAME = kv3_hgi_part
export DESIGN_NICKNAME = codex_hier_parent
export PLATFORM = asap7
export VERILOG_FILES = $(sort $(wildcard /work/rtl/*.sv))
export VERILOG_DEFINES = -DSYNTHESIS
export SDC_FILE = /work/constraint.sdc
export DIE_AREA = 0 0 1494.72 1520.64
export CORE_AREA = 4.32 4.32 1490.40 1516.32
export IO_CONSTRAINTS = /work/io.tcl
export PDN_TCL = /work/pdn.tcl
export MAKE_TRACKS = /work/make_tracks.tcl
export MIN_ROUTING_LAYER = M2
export MAX_ROUTING_LAYER = M7
export PLACE_DENSITY = 0.55
export CORNER = TC
export CORNERS = tc bc
export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) $(sort $(wildcard /work/macros/*_tt.lib))
export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) $(sort $(wildcard /work/macros/*_ff.lib))
export ADDITIONAL_LEFS = $(sort $(wildcard /work/macros/*.lef))
export ADDITIONAL_LIBS = $(sort $(wildcard /work/macros/*_tt.lib))
export MACRO_PLACEMENT_TCL = /work/macro_place.tcl
export MACRO_PLACE_HALO = 1 1
export SET_RC_TCL = /work/setRC_rcx.tcl
export LAYER_PARASITICS_FILE = /work/setRC_rcx.tcl
export ADDER_MAP_FILE = /work/adder_map_dontuse.v
export SYNTH_HIERARCHICAL = 0
export SYNTH_REPEATABLE_BUILD = 1
export REMOVE_ABC_BUFFERS = 1
export TNS_END_PERCENT = 100
export HOLD_SLACK_MARGIN = 5
export SETUP_SLACK_MARGIN = 0
export CTS_ARGS = -sink_clustering_enable -repair_clock_nets -delay_buffer_derate 0.5
"""
(K/"config.mk").write_text(defs)
(K/"constraint.sdc").write_text("""create_clock -name clk -period 833 [get_ports clk]
foreach p [get_ports {clk_t* fclk_in_*}] { create_clock -name [get_full_name $p] -period 833 $p }
set_clock_uncertainty -hold 25 [all_clocks]
set_load 2 [all_outputs]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin Y [all_inputs -no_clocks]
""")
m="set blk [ord::get_db_block]\nset dbu [$blk getDbUnitsPerMicron]\n"
m+="""proc fix {scope cell orient x y} {
    global blk dbu
    set hits {}
    foreach i [$blk getInsts] {
        set name [$i getName]
        if {[regexp [format {(^|[./])%s[./]%s$} $scope $cell] $name]} {lappend hits $i}
    }
    if {[llength $hits] != 1} {error "Expected one $scope/$cell instance, got $hits"}
    set i [lindex $hits 0]
    $i setOrient $orient
    $i setLocation 0 0
    set b [$i getBBox]
    $i setLocation [expr {round($x*$dbu)-[$b xMin]}] [expr {round($y*$dbu)-[$b yMin]}]
    $i setPlacementStatus FIRM
    puts "HIER_PLACED [$i getName] [[$i getMaster] getName] $orient $x $y"
}
"""
for letter,off,kit in [("a",112.32,"west_broadcast/kit"),("b",432.0,"west_broadcast/kit_o"),("c",751.68,"west_broadcast/kit_ec"),("d",1071.36,"west_broadcast/kit_o"),("west",0,"west_composite_b")]:
    sites=re.findall(r'puts "hard child (\w+) -> .*? (\w+) at ([\d.]+) ([\d.]+)"', (D/kit/"macro_place.tcl").read_text())
    assert len(sites)==(2 if letter=="west" else 4)
    for name,orient,x,y in sites:
        m+=f"fix u_{letter} {name} {orient} {off+float(x):.4f} {y}\n"
(K/"macro_place.tcl").write_text(m)
header=(K/"rtl/kv3_hgi_part.sv").read_text().split("\n);",1)[0]
ports={}
for width, name in re.findall(r'(?:input|output)\s+wire\s+(?:\[(\d+):0\]\s+)?(\w+)',header):
    ports[name] = int(width)+1 if width else 1
pins={}
for bus,bit,ln,x,y,face in json.loads((K/"d1_data.json").read_text()):
    if bus not in ports: continue
    name=f"{bus}[{bit}]"
    dx,dy=({"E":(-.096,0),"W":(.096,0),"S":(0,.096),"N":(0,-.096)})[face]
    lw={"M4":.024,"M6":.032,"M3":.018,"M5":.032,"M7":.032}[ln]
    size=(.192,lw) if face in "EW" else (lw,.192)
    pins[name]=f"place_pin -pin_name {{{name}}} -layer {ln} -location {{{x+dx:.4f} {y+dy:.4f}}} -pin_size {{{size[0]:.4f} {size[1]:.4f}}}"
d1_count=len(pins)
for line in (K/"r5f_io.tcl").read_text().splitlines():
    a=re.match(r'place_pin -pin_name\s+\{?([^}\s]+)',line)
    if a and a[1].split("[")[0] in ports and a[1] not in pins:
        pins[a[1]]=line
old_count=len(pins)-d1_count
extra=[]
for name, width in ports.items():
    for i in range(width):
        n=f"{name}[{i}]" if width>1 else name
        if n in pins or (width==1 and n+"[0]" in pins): continue
        extra.append(n)
        x=250.016+len(extra)*.640
        pins[n]=f"place_pin -pin_name {{{n}}} -layer M7 -location {{{x:.4f} 1480.0000}} -pin_size {{0.0320 0.4320}}"
(K/"io.tcl").write_text("\n".join(pins.values())+"\n")
print(len(ports),"port groups",len(pins),"physical signal pins;",d1_count,"D1 data,",old_count,"R5f-only,",len(extra),"assigned controls",extra)
