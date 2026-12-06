from openroad import Design, Tech
from collections import defaultdict
from pathlib import Path

tech = Tech()
design = Design(tech)
design.evalTclString('read_db /seed/run/results/asap7/dp_kv3_pv_v7/base/5_1_grt.odb')
block = design.getBlock()
prefix = 'u_bound.u_cland_i_pvw__u_ctl_req_t/'
rows = defaultdict(list)
for row in block.getRows():
    r = row.getBBox()
    if 1484400 <= r.yMin() <= 1503500:
        rows[r.yMin()].append((r.xMin(), r.xMax(), row.getSpacing()))
groups = defaultdict(list)
other = defaultdict(list)
for inst in block.getInsts():
    r = inst.getBBox()
    if r.yMin()>1503500 or r.yMax()<1484400 or r.xMin()>406000 or r.xMax()<294000:
        continue
    if inst.getName().startswith(prefix) and str(inst.getPlacementStatus())=='FIRM' and 318000 <= r.xMin() < 382850 and r.yMin() in rows:
        groups[r.yMin()].append((r.xMin(), r.xMax()-r.xMin(), inst))
    else:
        for y in rows:
            if r.yMin()<=y<r.yMax():
                other[y].append((r.xMin(),r.xMax()))
print('RING_GROUPS',len(groups),'targets',sum(map(len,groups.values())),flush=True)
moves=[]
for y, cells in sorted(groups.items()):
    cells.sort(key=lambda t:t[0])
    occupied=other[y]
    for x,w,i in cells:
        occupied.append((x,x+w))
    for x,w,i in sorted(cells,key=lambda t: -abs(t[0]-350440)):
        target=350440 + (x-350440)*1.45
        occupied.remove((x,x+w))
        intervals=sorted(occupied)
        sites=[]
        for a,z,step in rows[y]:
            if step<=0: raise ValueError('row pitch')
            lo=max(a,294000);hi=min(z,406000)
            if hi<=lo:continue
            left=lo
            for l,r in intervals+[(hi,hi)]:
                if r<=lo:continue
                l=min(l,hi)
                first=a+((left-a+step-1)//step)*step
                last=a+((l-w-a)//step)*step
                if first<=last:
                    prefer=a+round((target-a)/step)*step
                    sites.append(min(last,max(first,prefer)))
                left=max(left,r)
                if left>=hi:break
        if not sites:raise ValueError(('no available original site',x,y,w))
        nx=min(sites,key=lambda z:(abs(z-target),abs(z-x)))
        if nx!=x:
            i.setPlacementStatus('PLACED')
            i.setLocation(nx,y)
            i.setPlacementStatus('FIRM')
            moves.append((i.getName(),x,y,nx,w))
        occupied.append((nx,nx+w))
print('MOVED',len(moves),'original_box',sum(318038<=x<382838 for _,x,y,nx,w in moves),'outside_box',sum(not 318038<=nx<382838 for _,x,y,nx,w in moves),flush=True)
Path('/out/ring_sites.tsv').write_text('instance\told_x_dbu\ty_dbu\tnew_x_dbu\twidth_dbu\n'+''.join('\t'.join(map(str,t))+'\n' for t in moves))
if str(design.evalTclString('catch {check_placement -verbose} reason')).strip() != '0':
    raise RuntimeError(design.evalTclString('set reason'))
print('RING_PLACEMENT_PASS',flush=True)
