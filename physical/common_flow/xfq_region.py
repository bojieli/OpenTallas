#!/usr/bin/env python3
"""xfq_region.py KIT TYPE BOXES.json [--check]   (IQ-LEPW-KV512 12-25, asked for by S81-SLICE; for all 16 centre slices)
Gives the ring router's 1,380 leaf input registers (u_xg.u_r.xf_q, 276 per leaf lane) one small region per lane inside the router box, during global placement only.
Kit-local: no plan change, no new register, no fixed seat.  The place of each lane weighs both hops: last station -> xf_q, and xf_q -> logic (distance to the box middle + 200 um).
A lane whose bits pass one more register before xf_q gets the region for that register instead (found from the netlist, not from names).
Call it AFTER router_box2.py --pre (same BOXES.json) and BEFORE SYNTHESIS (it changes config.mk; later, the restart check keeps no step); it chains itself behind router_box_pre.tcl.
A lane box is taken only where the registers fit under the router box density cap (oxq_fits in xfq_core.tcl); "OT_XFQ STOP no free place" = no such box.
Placement log must show: 5 x 'OT_XFQ REGION', later 'OT_XFQ released 5'.  STOP in the log = a name is missing, not 1,380 registers, or a source is not placed.
Measure after placement: openroad -exit xfq_report.tcl with ODB (and KIT = kit folder, for xfq_modes.txt) set (prints both hops per lane, longest per bit)."""
import json,os,re,sys
a=[x for x in sys.argv[1:] if x[:2]!='--']; chk='--check' in sys.argv; stop=lambda *m:(print('XFQ_REGION STOP',*m),sys.exit(1))
if len(a)!=3: print(__doc__); sys.exit(2)
K,T,B=a; b=json.load(open(B)).get(T); cf=os.path.join(K,'config.mk')
if not b or len(b)!=4: stop('no box for',T)
if not os.path.isfile(cf): stop('no',cf)
c=open(cf).read()
def last(v):
    z=re.findall(r'^\s*(?:override\s+)?export\s+%s\s*[:?]?=\s*(\S+)\s*$'%v,c,re.M)
    if not z: stop('config.mk sets no',v)
    return z[-1]
p,d=last('PRE_GLOBAL_PLACE_TCL'),last('PRE_DETAIL_PLACE_TCL'); bb=' '.join('%.3f'%float(v) for v in b)
if chk:
    if not(p.endswith('/xfq_pre.tcl') and d.endswith('/xfq_dpl.tcl')): stop('not applied, or something was chained behind it:',p,d)
    if '{%s}'%bb not in open(os.path.join(K,'xfq_pre.tcl')).read(): stop('another box is applied than',bb)
    print('XFQ_REGION READY',T,'box',bb); sys.exit(0)
if 'xfq_pre.tcl' in c: stop('already applied')
if not p.endswith('/router_box_pre.tcl'): stop('apply router_box2.py --pre first; PRE_GLOBAL_PLACE_TCL is',p)
if '{%s}'%bb not in open(os.path.join(K,'router_box_pre.tcl')).read(): stop('router_box_pre.tcl has another box than',bb)
for r,_,fs in os.walk(os.path.join(K,'run','results')):
    if any(re.match(r'3_(3|4|5|place)',q) and q.endswith('.odb') and os.path.getsize(os.path.join(r,q)) for q in fs): stop('placement already there',r)
def wr(n,t):
    q=os.path.join(K,n); open(q+'.new','w').write(t); os.replace(q+'.new',q)
up='if {[info level] > 0} { uplevel #0 [list source [info script]]; return }\n'
wr('xfq_core.tcl',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'xfq_core.tcl')).read())
wr('xfq_pre.tcl','# xfq_region.py: the kit\'s PRE_GLOBAL_PLACE_TCL, then one region per leaf lane for xf_q\n'+up+'source %s\nsource /work/xfq_core.tcl\nset ::oxq_box {%s}\noxq_collect; oxq_warn; oxq_place; oxq_regions; oxq_note_modes\n'%(p,bb))
wr('xfq_dpl.tcl','# xfq_region.py: lane regions out before detail place, then the kit\'s PRE_DETAIL_PLACE_TCL\n'+up+'source /work/xfq_core.tcl\noxq_release\nsource %s\n'%d)
wr('config.mk',c.rstrip('\n')+'\n# xfq_region.py 12-25 (IQ-LEPW-KV512)\noverride export PRE_GLOBAL_PLACE_TCL = /work/xfq_pre.tcl\noverride export PRE_DETAIL_PLACE_TCL = /work/xfq_dpl.tcl\n')
print('XFQ_REGION APPLIED',T,'box',bb,'| chained',p,d)
