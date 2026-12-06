"""Seat the chosen soft data buffers on empty sites of matching row orientation."""
from collections import defaultdict
from bisect import bisect_left,bisect_right,insort
from pathlib import Path
import hashlib
import json
from openroad import Tech,Design
out=Path('/work'); root=out/'kit/run/results/asap7/dp_kv3_pv_v2/base'
tech=Tech();design=Design(tech);design.evalTclString('read_db /work/east_first.odb')
b=design.getBlock(); u=b.getDbUnitsPerMicron()
rows=defaultdict(list); taken=defaultdict(list)
for r in b.getRows():
    bb=r.getBBox(); y=bb.yMin()
    if 560*u<=y<=810*u and bb.xMax()>=280*u and bb.xMin()<=710*u:
        rows[y].append((bb.xMin(),bb.xMax(),r.getSpacing(),str(r.getOrient())))
ys=sorted(rows)
def add_fixed(a):
    bb=a.getBBox(); x0,x1,y0,y1=bb.xMin(),bb.xMax(),bb.yMin(),bb.yMax()
    if x1<280*u or x0>710*u or y1<560*u or y0>810*u:return
    for y in ys[bisect_left(ys,y0):bisect_left(ys,y1)]:taken[y].append((x0,x1))
for i in b.getInsts():add_fixed(i)
for v in b.getBlockages():
    if not v.isSoft():add_fixed(v)
for rr in taken.values():rr.sort()
targets=json.loads((out/'guarded_moves.json').read_text())
done=[]; skipped=[]
for name,ox,oy,tx,ty,ori in targets:
    i=b.findInst(name); bb=i.getBBox()
    x0,y0,x1,y1=bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()
    assert i.getMaster().getName().startswith(('BUF','INV','HB'))
    if max(abs(x0-round(ox*u)),abs(y0-round(oy*u)))>10000 or str(i.getPlacementStatus())!='PLACED' or i.isDoNotTouch():
        skipped.append(name); continue
    ox,oy,ori=x0/u,y0/u,str(i.getOrient())
    w=x1-x0;tx=round(tx*u);ty=round(ty*u)
    # Keep the old site occupied while selecting: every applied move is individually legal.
    possible=[]
    for y in ys[bisect_left(ys,ty-2000):bisect_right(ys,ty+2000)]:
        for l,r,pitch,ro in rows[y]:
            if ro!=ori or r<tx-2000 or l>tx+2000:continue
            left=max(l,tx-2000); right=min(r,tx+2000+w)
            for a,z in taken[y]+[(right,right)]:
                if z<=left:continue
                lo=l+((left-l+pitch-1)//pitch)*pitch
                hi=l+((min(right,a)-w-l)//pitch)*pitch
                if lo<=hi:
                    nx=max(lo,min(hi,l+round((tx-l)/pitch)*pitch))
                    possible.append((abs(nx-tx)+abs(y-ty),nx,y))
                left=max(left,z)
                if left>=right:break
    if not possible:
        skipped.append(name); continue
    dist,nx,y=min(possible)
    taken[y0].remove((x0,x1))
    insort(taken[y],(nx,nx+w))
    snapshot={t.getMTerm().getName():t.getNet().getId() if t.getNet() else None for t in i.getITerms()}
    i.setLocation(nx,y)
    bounds=i.getBBox()
    assert (bounds.xMin(),bounds.yMin())==(nx,y) and str(i.getOrient())==ori
    assert {t.getMTerm().getName():t.getNet().getId() if t.getNet() else None for t in i.getITerms()}==snapshot
    done.append([name,ox,oy,nx/u,y/u,ori])
(out/'actual_moves.json').write_text(json.dumps(done,separators=(',',':')))
receipt=dict(proposed=len(targets),seated=len(done),unseated=len(skipped),unseated_names=skipped)
assert len(done)>0
if str(design.evalTclString('catch {check_placement -verbose} why')).strip()!='0':
    raise RuntimeError(design.evalTclString('set why'))
design.evalTclString('source /work/source_pg_connect.tcl')
# Correct any legacy open supply pins before preserving the alternative. The virgin seed stays immutable.
r=design.evalTclString('catch {ot_pg_require_bound central_before} why')
receipt['pre_pg_status']=str(r)
if str(r).strip()!='0':
    receipt['pre_pg_issue']=design.evalTclString('set why')
    design.evalTclString('ot_pg_connect_all central_fix')
receipt['reloaded_required_pg_terms']=design.evalTclString('ot_pg_require_bound central_after')
odb_path=out/'composite.odb'
assert not odb_path.exists()
design.evalTclString('write_db '+str(odb_path))
(out/'seat.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('CENTRAL_SEAT',len(done),'of',len(targets),'placement and port maps PASS',flush=True)
