from collections import Counter,defaultdict
from pathlib import Path
import json
import re
import odb
import statistics
root=Path('/work')
rows=[]; weights=Counter(); axes=Counter(); density=Counter()
for line in (root/'congestion-5.rpt').open():
    if line.startswith('violation type:'): axis=line.split()[-2]
    elif 'srcs:' in line: nets=[n[4:] for n in line.split() if n.startswith('net:')]
    elif 'comment:' in line: cap,demand,over=map(int,re.findall(r':(\d+)', line))
    elif 'bbox =' in line:
        x0,y0,x1,y1=map(float,re.findall(r'[\d.]+',line)); x=(x0+x1)/2;y=(y0+y1)/2
        if 350<=x<500 and 650<=y<700:
            rows.append((x,y,axis,cap,demand,over)); weights.update(nets); axes[axis]+=over
            density[f'{int(x//10)*10},{int(y//10)*10},{axis[0]}']+=over
db=odb.dbDatabase.create();odb.read_db(db,str(root/'seed.odb'))
b=db.getChip().getBlock(); scale=b.getDbUnitsPerMicron()
def rect(bb): return tuple(round(f/scale,3) for f in (bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()))
def center(bb): return ((bb[0]+bb[2])/2,(bb[1]+bb[3])/2)
def term_info(t):
    i=t.getInst();m=i.getMaster();bb=rect(i.getBBox())
    loc=t.getAvgXY()
    x,y=(loc[-2]/scale,loc[-1]/scale) if loc[0] else center(bb)
    return (i.getName(),m.getName(),t.getMTerm().getName(),str(t.getMTerm().getIoType()),str(i.getPlacementStatus()),round(x,3),round(y,3))
def net_info(n):
    return [term_info(it) for it in n.getITerms()]
def kind(s):
    for kw in ('u_pdram','u_bin_i_astk','u_ist','u_pd','u_fl_pd','u_pvg','u_pv_u_g','u_bout_o_pvw','u_cland'):
        if kw in s:return kw
    return 'other'
hist=Counter(); status=Counter(); dirs=Counter(); netw=Counter(); track=[]; miss=0
for name,count in weights.items():
    n=b.findNet(name) or b.findNet(name.replace('\\',''))
    if not n: miss+=1;continue
    ts=net_info(n)
    blocks=[t for t in ts if not re.search(r'_ASAP7_|__',t[1]) and ('kv3_pv_pair' in t[1] or 'ot_qwen' in t[1] or 'sram' in t[1])]
    if blocks: netw[','.join(sorted({t[1] for t in blocks}))]+=count
    else: netw['std_only']+=count
    for inst,master,mt,io,s,x,y in ts:
        if 350<=x<500 and 650<=y<700:
            hist[(kind(inst),master.split('_ASAP7')[0],io,s)]+=count; status[s]+=count
    track.append((name,count,ts))
ram=[]
for i in b.getInsts():
    if 'u_pdram' not in i.getName() or not i.getMaster().isBlock():continue
    inn=[];out=[]; seen=set(); layer=Counter()
    for it in i.getITerms():
        mt=it.getMTerm();sig=str(mt.getSigType()); n=it.getNet()
        for pin in mt.getMPins():
            for g in pin.getGeometry():
                layer[(sig,g.getTechLayer().getName())]+=1
        if not n or sig in ('POWER','GROUND','CLOCK'):continue
        if mt.getName() in ('clk','CLK'):continue
        pa=term_info(it)
        dest=inn if str(mt.getIoType())=='INPUT' else out
        for t in n.getITerms():
            if t.getInst().getId()==i.getId():continue
            q=term_info(t)
            if str(mt.getIoType())=='INPUT' and q[3]!='OUTPUT':continue
            dest.append([n.getName(),mt.getName(),pa[5],pa[6],*q])
    ram.append({'inst':i.getName(),'bbox':rect(i.getBBox()),'orient':str(i.getOrient()),'pins_by_layer':[(list(k),v) for k,v in layer.items()],'input_drivers':inn,'output_loads':out})
(root/'ram.json').write_text(json.dumps(ram))
(root/'central_nets.json').write_text(json.dumps(track))
s=dict(marker_excess=sum(axes.values()),axes=axes,edges=len(rows),net_count=len(track),unmatched=miss,endpoint_weights=status,nets_by_macro_weight=netw,hot10um=density.most_common(32),endpoint_types=[(list(k),v) for k,v in hist.most_common(35)],ram=[])
for r in ram:
    x,y=center(r['bbox'])
    rr={k:r[k] for k in ('inst','bbox','orient','pins_by_layer')}
    for k in ('input_drivers','output_loads'):
        d=r[k]; rr[k]=[len(d), [round(statistics.median(q[-2] for q in d),3),round(statistics.median(q[-1] for q in d),3)]] if d else [0,None]
    s['ram'].append(rr)
(root/'summary.json').write_text(json.dumps(s,indent=2)+'\n')
print('CENTRAL',sum(axes.values()),dict(axes),len(track),miss,netw,flush=True)
