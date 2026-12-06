import bisect,collections,csv,hashlib,odb
from pathlib import Path
db=odb.dbDatabase.create();odb.read_db(db,'/seed/run/results/asap7/dp_kv3_pv_v7/base/5_1_grt.odb')
block=db.getChip().getBlock()
rows=collections.defaultdict(list)
oris={}
for row in block.getRows():
 box=row.getBBox(); y=box.yMin()
 if y>65000:continue
 rows[y].append((box.xMin(),box.xMax(),row.getSpacing()))
 oris[y]=str(row.getOrient())
ys=sorted(rows); occupied=collections.defaultdict(list)
def obstruct(r):
 if r.xMax()<495000 or r.yMin()>=65000:return
 for y in ys[bisect.bisect_left(ys,r.yMin()-269):bisect.bisect_left(ys,r.yMax())]:
  occupied[y].append((r.xMin(),r.xMax()))
for inst in block.getInsts():obstruct(inst.getBBox())
for bl in block.getBlockages():obstruct(bl.getBBox())
free={}
for y,rr in rows.items():
 intervals=sorted(occupied[y]); fs=[]
 for x0,x1,step in rr:
  left=x0
  for lo,hi in intervals+[(x1,x1)]:
   if hi<=left:continue
   if lo>left and left<x1:fs.append((left,min(x1,lo),x0,step))
   left=max(left,hi)
   if left>=x1:break
 free[y]=sorted(fs)
selected=[]; failures=collections.Counter()
with open('/out/instances.tsv') as f: candidates=list(csv.DictReader(f,delimiter='\t'))
for c in candidates:
 name=c['inst'];w=int(c['w']);x=int(c['x']);y=int(c['y'])
 if c['status']!='PLACED' or int(c['weight'])<2 or int(c['h'])!=270 or not c['master'].startswith(('BUF','INV')):continue
 inst=block.findInst(name)
 if inst.isDoNotTouch() or any(t.getNet() and str(t.getNet().getSigType())=='CLOCK' for t in inst.getITerms()):continue
 tier=26000 if 'u_ist_' in name else 40000 if 'u_bout_' in name else 53000
 phase=int.from_bytes(hashlib.sha256(name.encode()).digest()[:2],'big')%11000-5500
 target=tier+phase
 found=False
 for cy in sorted((v for v in ys if 18000<v<61000 and oris[v]==oris[y]),key=lambda v:abs(v-target)):
  if abs(cy-target)>7000:break
  gaps=free[cy]; ix=bisect.bisect_left(gaps,(x-2500,))-1
  best=None
  for j in range(max(0,ix),len(gaps)):
   lo,hi,root,step=gaps[j]
   if lo>x+2500:break
   if hi<x-2500:continue
   first=root+((lo+step-root+step-1)//step)*step
   last=root+((hi-step-w-root)//step)*step
   if first>last:continue
   xx=max(first,min(last,root+round((x-root)/step)*step))
   if abs(xx-x)>2500:continue
   item=(abs(xx-x),j,xx)
   if best is None or item<best:best=item
  if best is None:continue
  _,j,xx=best;lo,hi,root,step=gaps[j];gaps[j:j+1]=[(lo,xx,root,step),(xx+w,hi,root,step)]
  selected.append((name,x,y,xx,cy,w,c['weight']))
  found=True;break
 if not found:failures['unplaced']+=1
with open('/out/south_moves.tsv','w') as f:
 print('inst','x','y','nx','ny','width','weight',sep='\t',file=f)
 for item in selected:print(*item,sep='\t',file=f)
print('CODEX_Y SOUTH selected',len(selected),'distinct target rows',len({i[4] for i in selected}),dict(failures),flush=True)
assert selected
