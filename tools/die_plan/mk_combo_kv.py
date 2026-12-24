#!/usr/bin/env python3
"""mk_combo_kv.py KIT CLOCK_DIR OUT : combined die GRT script = die_trial signal kit (abstracts, M4-M7) + die clock tree
(die_trial ctree, M8-M9) in ONE global_route, then the routed clock arrivals OUT/arr_<CORNER>.txt.

Tool copy of the lane script (LAND-KV-1 mk_combo_kv.py, a variant of FALLBACK-HEAD mk_combo_dcm; the QC die gate
chains qcgate.sh / qcreg*.sh run it).  HOLD-TAP-1 11-13 (RULEBOOK-1113 R-CLOCK-6 g): the arrival readout is
die_trial.clock_edge_readout = BOTH source edges, polarity-resolved (T / F rows per tap, N / M rows per clock cell,
header "# OT_EDGES v1").  The lane script wrote rise rows only and read arrival_max_rise at every cell output, which in
an inv / inv2 tree is the source FALLING edge on every odd-parity cell.  With no fall arrivals the count-aligned planner
cannot pick the fall edge: QC s28 had 276 of 637 START edges and 72 crossings failing; with both edges 0 and 0 and no
DEPTH-16 ring.
Env: OT_DIE_PLAN_TOOLS (shared tool directory, default sibling), CORNER (TT), ADJ (M4-M6 adjustment, required), ADJ7 (0), SIGL (M4-M7); OT_COMBO_RISE_ONLY=1 writes the old
rise-only rows (A/B runs only).
"""
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS", str(Path(__file__).resolve().parent)))

import die_sta
import tap_terminals as TT

PERIOD_PS = str(die_sta.PERIOD_PS)
ARR_PATH = "/out/arr_$::env(CORNER).txt"
RISE_ONLY = ("set fh [open /out/arr_$::env(CORNER).txt w]\n"
             "foreach p [get_ports t_*] { puts $fh \"T [get_full_name $p] [expr {833.333 - [get_property $p slack_max_rise]}] "
             "[get_property $p slack_min_rise] [get_property $p slew_max_rise]\" }\n"
             "foreach i [get_cells ck_*] { set q [get_pins [get_full_name $i]/Y]; puts $fh \"N [string range [get_full_name $i] 3 end] "
             "[get_property $q arrival_max_rise] [get_property $q arrival_min_rise]\" }\n"
             "close $fh")


def readout_tcl(ctree_v, rise_only=None):
    """Tcl lines that write the routed clock arrivals.  Default: both source edges, polarity-resolved, of the clock tree
    netlist text ctree_v (instances get the ck_ prefix in the combined design; printed names drop it)."""
    if rise_only is None:
        rise_only = os.environ.get("OT_COMBO_RISE_ONLY") == "1"
    if rise_only:
        return RISE_ONLY.replace("833.333", PERIOD_PS)
    import die_trial
    return "\n".join(die_trial.clock_edge_readout(ctree_v, ARR_PATH, period=PERIOD_PS, cells="ck_*", tap_slew=True, prefix="ck_"))


def demote_provisional(kit, grt_tcl, ports, body):
    """Die ports the kit lists as provisional (landing_infra START boundary: die_trial gives them no pin geometry until the
    real START provider is imported) stop GRT with GRT-0042.  Those without a place_pin become internal wires: the die
    route excludes the missing boundary leg and the names are reported.  Every other port is left as is."""
    f = Path(kit) / 'grt' / 'landing_boundary_ports.txt'
    if not f.exists():
        return ports, body, []
    placed = set(re.findall(r'place_pin\s+-pin_name\s+\{?([^\s{}]+)', grt_tcl))
    drop = [p for p in ports if p in set(f.read_text().split()) and p not in placed]
    gone = set(drop)

    def decl(m):
        return f'{m.group(1)}wire {m.group(3)};' if m.group(3) in gone else m.group(0)
    body = re.sub(r'(?m)^(\s*)(input|output)\s+(\w+)\s*;', decl, body)
    return [p for p in ports if p not in gone], body, drop


def main(argv=None):
    argv = sys.argv if argv is None else argv
    K,C,O=argv[1:4]   # kit dir, clock dir (ctree.v, ctree_ck89.tcl), out dir
    os.makedirs(O,exist_ok=True)
    rv=open(K+'/grt/route.v').read(); cv=open(C+'/ctree.v').read()
    mh=re.match(r'\s*module\s+(\w+)\s*\(([^)]*)\);',rv); rports=[p.strip() for p in mh.group(2).split(',') if p.strip()]
    rbody=rv[mh.end():rv.rindex('endmodule')]
    mc=re.search(r'module\s+ctree\s*\(([^)]*)\);',cv,re.S); cports=[p.strip() for p in mc.group(1).split(',') if p.strip()]
    cbody=cv[mc.end():cv.rindex('endmodule')]
    assert not set(rports)&set(cports)
    P=set(cports)
    def f(n): return n if n in P else 'ck_'+n
    out=[]
    for line in cbody.split('\n'):
        s=line.strip()
        if not s or s.startswith(('input','output')): continue
        m=re.match(r'wire\s+(\w+)\s*;',s)
        if m: out.append(f'  wire {f(m.group(1))};'); continue
        m=re.match(r'(\w+)\s+(\w+)\s*\((.*)\);',s)
        if m:
            conns=re.sub(r'\.(\w+)\((\w+)\)',lambda q:f'.{q.group(1)}({f(q.group(2))})',m.group(3))
            out.append(f'  {m.group(1)} ck_{m.group(2)} ({conns});'); continue
        m=re.match(r'assign\s+(\w+)\s*=\s*(\w+)\s*;',s)
        if m: out.append(f'  assign {f(m.group(1))} = {f(m.group(2))};'); continue
        raise SystemExit('unparsed: '+s)
    decl=[l for l in cv[mc.end():].split('\n') if l.strip().startswith(('input','output'))]
    t=open(K+'/grt/grt.tcl').read()
    rports,rbody,unrouted=demote_provisional(K,t,rports,rbody)
    anc = os.environ.get("OT_START_CLK_ANCHORS")      # start_clk_anchor.py OUT: NOT-REAL route-only sinks of the START stage clock taps
    anc_tcl = []
    if anc:
        av = Path(anc, "start_clk_anchors.v").read_text()
        names = re.findall(r"^\s*\S+\s+(st_\w+)\s+\(\.clk\((t_st_\w+__clk)\)\);$", av, re.M)
        if len(names) != len([l for l in av.split("\n") if l.strip()]) or not names:
            raise SystemExit("OT_START_CLK_ANCHORS: unparsed line in start_clk_anchors.v")
        taken = set(re.findall(r"\b\w+\b", rbody))
        if clash := sorted(n for n, _ in names if n in taken):
            raise SystemExit(f"OT_START_CLK_ANCHORS: instance name already in the route netlist: {clash[:3]}")
        if missing := sorted(t for _, t in names if t not in P):
            raise SystemExit(f"OT_START_CLK_ANCHORS: tap port not in the die clock tree: {missing[:3]}")
        rbody += av                    # BEFORE the tap join: tap_terminals.apply then joins t_st_<id>__clk to st_<id>.clk by name like any other tap
        anc_tcl = [l for l in Path(anc, "start_clk_anchors.tcl").read_text().split("\n") if l.startswith("place_inst")]
        if len(anc_tcl) != len(names):
            raise SystemExit("OT_START_CLK_ANCHORS: place_inst count differs from the instance count")
        Path(O, "start_clk_anchor.lef").write_text(Path(anc, "start_clk_anchor.lef").read_text())
        print("OT_START_CLK_ANCHORS NOT-REAL route-only sinks:", len(names))
    sgl = os.environ.get("OT_START_GL")            # start_gl.py OUT: REAL START cells (instead of the NOT-REAL anchors); the two are exclusive
    sgl_tcl, sgl_mods = [], ""
    if sgl:
        if anc:
            raise SystemExit("OT_START_GL and OT_START_CLK_ANCHORS are exclusive: real cells replace the anchors")
        gv = Path(sgl, "start_gl.v").read_text()
        cut = gv.index("// ---- modules\n")
        gbody, sgl_mods = gv[:cut], gv[cut:]
        taken = set(re.findall(r"\b\w+\b", rbody))
        if clash := sorted(n for n in set(re.findall(r"\b(?:u_st_\w+|u_rrly_\w+|u_negq_\w+)\b", gbody)) if n in taken):
            raise SystemExit(f"OT_START_GL: instance name already in the route netlist: {clash[:3]}")
        miss = sorted(set(re.findall(r"\bt_st_\w+__clk\b", gbody)) - P)
        if miss:
            raise SystemExit(f"OT_START_GL: tap port not in the die clock tree: {miss[:3]}")
        rbody += gbody
        sgl_tcl = [l for l in Path(sgl, "start_gl.tcl").read_text().split("\n") if l.startswith("place_inst")]
        if not sgl_tcl:
            raise SystemExit("OT_START_GL: no place_inst line")
        print("OT_START_GL REAL START cells:", len(sgl_tcl))
    rbody=TT.apply(K,rbody,cports,O)     # the instance clk_tN terminals join their die tap nets (shared with dieclock_route_step.combo)
    v=f"module die_combo ({', '.join(rports+cports)});\n"+'\n'.join(decl)+'\n'+rbody+'\n'.join(out)+'\nendmodule\n'+sgl_mods
    open(O+'/combo.v','w').write(v)
    Path(O+'/provisional_ports.txt').write_text(''.join(n+'\n' for n in unrouted))
    if unrouted: print('OT_PROVISIONAL_PORTS_NOT_ROUTED',len(unrouted),'(no pin geometry in the kit; see provisional_ports.txt)')
    ct=open(C+'/ctree_ck89.tcl').read()
    pins=[l for l in ct.split('\n') if l.startswith('place_pin')]
    pins=TT.keep_pins(pins)
    insts=[re.sub(r'-name (\S+)',r'-name ck_\1',l) for l in ct.split('\n') if l.startswith('place_inst')]
    pre=t.split('source /work/grt/obs.tcl')[0]
    pre=pre.replace('read_verilog /work/grt/route.v','read_verilog /out/combo.v').replace(re.search(r'link_design \S+',pre).group(0),'link_design die_combo')
    corner=os.environ.get('CORNER','TT'); ADJ=os.environ['ADJ']
    READOUT=readout_tcl(cv)
    tail=f"""source /work/grt/obs.tcl
{chr(10).join(pins)}
{chr(10).join(insts)}
{chr(10).join(anc_tcl)}
{chr(10).join(sgl_tcl)}
puts "OT_T clockplaced [expr {{[clock seconds]-$t0}}]"
foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] {{ read_liberty $f }}
create_clock -name dck -period {PERIOD_PS} [get_ports root]
set_routing_layers -signal {os.environ.get('SIGL','M4-M7')} -clock M8-M9
set_global_routing_layer_adjustment M4 {ADJ}
set_global_routing_layer_adjustment M5 {ADJ}
set_global_routing_layer_adjustment M6 {ADJ}
set_global_routing_layer_adjustment M7 {os.environ.get('ADJ7','0')}
set_global_routing_layer_adjustment M8 0.4
set_global_routing_layer_adjustment M9 0.4
if {{[catch {{global_route -congestion_iterations 50 -critical_nets_percentage 0 -allow_congestion -verbose -congestion_report_file /out/congestion_$::env(CORNER).rpt}} e]}} {{ puts "OT_GRT_ERROR $e" }}
puts "OT_T grt [expr {{[clock seconds]-$t0}}]"
write_guides /out/route_$::env(CORNER).guide
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
delete_clock [get_clocks dck]
estimate_parasitics -global_routing
create_clock -name vclk -period {PERIOD_PS}
set_driving_cell -lib_cell BUFx24_ASAP7_75t_R -pin Y [get_ports root]
set_input_delay 0 -clock vclk [get_ports root]
set_load 3.0 [get_ports t_*]
set_output_delay 0 -clock vclk [get_ports t_*]
{READOUT}
report_check_types -max_slew -max_capacitance -violators
puts OT_DONE
"""
    # liberty must be read before link: move read_liberty up
    tail=tail.replace("foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] { read_liberty $f }\n","")
    pre=pre.replace('read_verilog /out/combo.v',"foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] { read_liberty $f }\nread_verilog /out/combo.v")
    pre=pre.replace('/work/grt/tracks.tcl','/work/grt/tracks.tcl')
    if anc: pre=pre.replace('read_verilog /out/combo.v','read_lef /out/start_clk_anchor.lef\nread_verilog /out/combo.v')
    open(O+'/combo.tcl','w').write(pre+tail)
    print('ports',len(rports),len(cports),'ck insts',len(insts),'pins',len(pins))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
