import re,sys,os
# LAND-KV-1 variant of FALLBACK-HEAD mk_combo_dcm (KV kit signal adjustments M4-M6 ADJ / M7 ADJ7, -critical_nets_percentage 0 per KV-GRT-STALL)
# DIE-FT: combined die GRT = die_trial signal kit (abstracts, M4-M7) + die clock tree (die_trial ctree, M8-M9) in ONE global_route
K,C,O=sys.argv[1:4]   # kit dir, clock dir (ctree.v, ctree_ck89.tcl), out dir
os.makedirs(O,exist_ok=True)
from pathlib import Path
import subprocess

rv=open(K+'/grt/route.v').read(); cv=open(C+'/ctree.v').read()
mh=re.match(r'\s*module\s+(\w+)\s*\(([^)]*)\);',rv); rports=[p.strip() for p in mh.group(2).split(',') if p.strip()]
rbody=rv[mh.end():rv.rindex('endmodule')]
mc=re.search(r'module\s+ctree\s*\(([^)]*)\);',cv,re.S); cports=[p.strip() for p in mc.group(1).split(',') if p.strip()]
cbody=cv[mc.end():cv.rindex('endmodule')]
assert not set(rports)&set(cports)
# TAP_TERMINALS=connect (default): the instance clk_tN terminal goes on its tap net (tap_terminals.py); =stub keeps the old floating die pin only.
# TAP_STUBS=0 drops the place_pin stub of connected taps (the real terminal is the target); default 1 keeps them (ports stay for the arrival readout).
TAPMODE=os.environ.get('TAP_TERMINALS','connect')
assert TAPMODE in ('connect','stub'), TAPMODE
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tap_terminals as _TT
if TAPMODE=='connect':
    _mods=set(re.findall(r'^\s*(\w+)\s+\\?\S+\s*\(',rbody,re.M)); _vp={}
    for _m in _mods:
        _f=Path(K+'/abstracts/'+_m+'.lef')
        if _f.exists(): _vp[_m]=_TT.lef_pins(str(_f))
    rbody,_taprep=_TT.connect(rbody,cports,view_pins=_vp or None,allow_missing=os.environ.get('TAP_ALLOW_MISSING')=='1')
    import json as _json; _json.dump(_taprep,open(O+'/tap_connect.json','w'),indent=1)
    print('TAP_CONNECT',_json.dumps({k:v for k,v in _taprep.items() if not isinstance(v,list)}))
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
v=f"module die_combo ({', '.join(rports+cports)});\n"+'\n'.join(decl)+'\n'+rbody+'\n'.join(out)+'\nendmodule\n'
open(O+'/combo.v','w').write(v)
t=open(K+'/grt/grt.tcl').read()
ct=open(C+'/ctree_ck89.tcl').read()
pins=[l for l in ct.split('\n') if l.startswith('place_pin')]
if TAPMODE=='connect' and os.environ.get('TAP_STUBS','1')=='0': pins=[l for l in pins if not _TT.TAP.match(l.split()[2])]
insts=[re.sub(r'-name (\S+)',r'-name ck_\1',l) for l in ct.split('\n') if l.startswith('place_inst')]
pre=t.split('source /work/grt/obs.tcl')[0]
pre=pre.replace('read_verilog /work/grt/route.v','read_verilog /out/combo.v').replace(re.search(r'link_design \S+',pre).group(0),'link_design die_combo')
corner=os.environ.get('CORNER','TT'); ADJ=os.environ['ADJ']
# Use the shared polarity-aware source-rise/source-fall arrival writer.  Keep
# this lane helper aligned with die_trial clock-only and combo proof readers.
from pathlib import Path
_tools = os.environ.get("OT_DIE_PLAN_TOOLS", "/srv/opentallas-scratch2/claude/wt/qc-clkgate-1/tools/die_plan")
sys.path.insert(0, _tools)
import die_trial as _die_trial
edge_readout = _die_trial.clock_edge_readout(
    cv, "/out/arr_$::env(CORNER).txt", period="833.0",
    cells="ck_*", tap_slew=True, prefix="ck_")
tail=f"""source /work/grt/obs.tcl
{chr(10).join(pins)}
{chr(10).join(insts)}
puts "OT_T clockplaced [expr {{[clock seconds]-$t0}}]"
foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] {{ read_liberty $f }}
create_clock -name dck -period 833.0 [get_ports root]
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
create_clock -name vclk -period 833.0
set_driving_cell -lib_cell BUFx24_ASAP7_75t_R -pin Y [get_ports root]
set_input_delay 0 -clock vclk [get_ports root]
set_load 3.0 [get_ports t_*]
set_output_delay 0 -clock vclk [get_ports t_*]
{chr(10).join(edge_readout)}
report_check_types -max_slew -max_capacitance -violators
puts OT_DONE
"""
# liberty must be read before link: move read_liberty up
tail=tail.replace("foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] { read_liberty $f }\n","")
pre=pre.replace('read_verilog /out/combo.v',"foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] { read_liberty $f }\nread_verilog /out/combo.v")
pre=pre.replace('/work/grt/tracks.tcl','/work/grt/tracks.tcl')
open(O+'/combo.tcl','w').write(pre+tail)
print('ports',len(rports),len(cports),'ck insts',len(insts),'pins',len(pins))
