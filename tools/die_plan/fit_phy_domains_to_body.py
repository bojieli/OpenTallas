#!/usr/bin/env python3
"""S81-LINKCLK 12-02: plan event that fits each die.pg.domains[] VDDPHY domain to its PHY body (phy_macro_binding on the
placed u_prx/u_ptx) + 63.64 um guard, instead of the old PHY slot, so core logic/SRAMs inside the old slot get core supply:
rect_um / bumps.rect_um shrink (the OLD bump lattice sites are kept, same positions and parity), core_strip_um = partition
minus rect, and the old bump sites inside the freed band become core VDD/VSS bumps (core_band_bumps; die_trial.band_core_bumps).
Only die.pg.domains changes; every block PHY region (gen_phys.phy_pg_domains) stays identical (no block view moves).
usage: fit_phy_domains_to_body.py PLAN_IN OPS_OUT [PLAN_OUT]   -> plan_ops.v1 + one JSON report line per domain"""
import sys,json,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import schema, gen_phys, die_io
GUARD=63.64
raw=json.load(open(sys.argv[1])); P=schema.Plan(raw)
io={w['name']:w for w in P.die['io']}
def sub(a,b):  # a minus b, rect list
    if not(a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]): return [a]
    out=[]
    if a[1]<b[1]: out.append([a[0],a[1],a[2],b[1]])
    if b[3]<a[3]: out.append([a[0],b[3],a[2],a[3]])
    y0,y1=max(a[1],b[1]),min(a[3],b[3])
    if a[0]<b[0]: out.append([a[0],y0,b[0],y1])
    if b[2]<a[2]: out.append([b[2],y0,a[2],y1])
    return [[round(v,4) for v in r] for r in out]
ops=[];rep=[]
for i,d in enumerate(P.die['pg']['domains']):
    part=io[d['io'][0]]['part']; tn=P.parts[part]['type']
    bind=d.get('phy_macro_binding') or dict(inst='u_phy',module='ot_pdie_serdes',part=part,physical_parts=['u_bound.u_core.u_ptx','u_bound.u_core.u_prx'])
    if 'phy_macro_binding' not in d: ops.append(dict(op='add',path=f'/die/pg/domains/{i}/phy_macro_binding',value=bind))
    dd=dict(d,phy_macro_binding=bind); body=die_io.bound_phy_macro(P,dd)['rect_um']
    pr=P.rect(part); old=d['rect_um']
    new=[body[0]-GUARD,body[1]-GUARD,body[2]+GUARD,body[3]+GUARD]
    req=list(d.get('esd_um') or [])+list(d['bumps'].get('exclude_um') or [])
    bb=d.get('phy_macro_um') if d.get('phy_macro_um') else None
    for r in req: new=[min(new[0],r[0]),min(new[1],r[1]),max(new[2],r[2]),max(new[3],r[3])]
    new=[max(new[0],old[0],pr[0]),max(new[1],old[1],pr[1]),min(new[2],old[2],pr[2]),min(new[3],old[3],pr[3])]
    new=[round(v,4) for v in new]
    # keep the OLD bump lattice sites (identical positions and parity): bump rect = tight box of the retained sites (+p/2)
    ob=d['bumps']['rect_um']; pitch=d['bumps']['pitch_um']
    nxs,nys=int((ob[2]-ob[0])//pitch),int((ob[3]-ob[1])//pitch)
    sx=(ob[0]+ob[2]-(nxs-1)*pitch)/2; sy=(ob[1]+ob[3]-(nys-1)*pitch)/2
    ii=[i for i in range(nxs) if new[0]+pitch/2<=sx+i*pitch<=new[2]-pitch/2]
    jj=[j for j in range(nys) if new[1]+pitch/2<=sy+j*pitch<=new[3]-pitch/2]
    if (ii[0]+jj[0])%2: ii=ii[1:]
    n_i,n_j=len(ii),len(jj)
    bump=[sx+ii[0]*pitch-pitch/2-0.005, sy+jj[0]*pitch-pitch/2-0.005, sx+ii[-1]*pitch+pitch/2+0.005, sy+jj[-1]*pitch+pitch/2+0.005]
    bump=[round(v,4) for v in bump]
    nd=copy.deepcopy(d); nd['phy_macro_binding']=bind
    ex=d['bumps'].get('exclude_um') or []
    def _in(a,b): return a[0]>=b[0]-0.01 and a[1]>=b[1]-0.01 and a[2]<=b[2]+0.01 and a[3]<=b[3]+0.01
    def _ov(a,b): return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
    keep_ex=[[round(max(e[0],bump[0]),4),round(max(e[1],bump[1]),4),round(min(e[2],bump[2]),4),round(min(e[3],bump[3]),4)] for e in ex if _ov(e,bump)]   # clipped to the fitted bump rect; the rest is in core_band_bumps.exclude_um
    if keep_ex: nd['bumps']['exclude_um']=keep_ex
    else: nd['bumps'].pop('exclude_um',None)
    if ex!=keep_ex: ops.append(dict(op='replace' if keep_ex else 'remove',path=f'/die/pg/domains/{i}/bumps/exclude_um',**({'old':ex,'value':keep_ex} if keep_ex else {})))
    nd['rect_um']=new; nd['bumps']['rect_um']=bump
    nd['phy_macro_um']=[round(v,4) for v in body]
    nd['core_strip_um']=sub(pr,new)
    # core bumps on the old lattice inside the freed band (old bump rect minus new rect)
    first='VDD' if d['nets'][0]!='VSS' else 'VSS'
    bands=[r for r in sub(ob,new) if r[2]>r[0] and r[3]>r[1]]
    if bands:
        nd['core_band_bumps']=dict(origin_um=[round(sx,3),round(sy,3)],counts=[nxs,nys],pitch_um=pitch,first_net=first,rects_um=[[round(v,4) for v in r] for r in bands])
        if d['bumps'].get('exclude_um'): nd['core_band_bumps']['exclude_um']=d['bumps']['exclude_um']
        ops.append(dict(op='add',path=f'/die/pg/domains/{i}/core_band_bumps',value=nd['core_band_bumps']))
    for k in ('rect_um','core_strip_um'): ops.append(dict(op='replace',path=f'/die/pg/domains/{i}/{k}',old=d[k],value=nd[k]))
    ops.append(dict(op='replace',path=f'/die/pg/domains/{i}/bumps/rect_um',old=d['bumps']['rect_um'],value=bump))
    if nd.get('phy_macro_um')!=d.get('phy_macro_um'): ops.append(dict(op='replace',path=f'/die/pg/domains/{i}/phy_macro_um',old=d['phy_macro_um'],value=nd['phy_macro_um']))
    ar=lambda r:(r[2]-r[0])*(r[3]-r[1])/1e6
    rep.append(dict(domain=d['name'],type=tn,old_rect_mm2=round(ar(old),3),new_rect_mm2=round(ar(new),3),old_bump_mm2=round(ar(d['bumps']['rect_um']),3),new_bump_mm2=round(ar(bump),3),body=[round(v,1) for v in body],overshoot_um=round(max(body[1]-old[1],old[3]-body[3],0),1)))
    raw['die']['pg']['domains'][i]=nd
json.dump(dict(schema='plan_ops.v1',lane='S81-LINKCLK',row='s81-phy-domain-fit',ops=ops),open(sys.argv[2],'w'),indent=1)
if len(sys.argv)>3: json.dump(raw,open(sys.argv[3],'w'))
for r in rep: print(json.dumps(r))

class R:
    e=[];w=[]
    def err(self,k,m): R.e.append(m)
    def warn(self,k,m): R.w.append(m)
P2=schema.Plan(raw); r=die_io.check_pg_domains(P2,R())
print('CHECK',r,'errors',len(R.e),'warns',len(R.w))
for m in R.e[:10]: print('ERR',m[:300])
for m in R.w[:6]: print('WARN',m[:200])
