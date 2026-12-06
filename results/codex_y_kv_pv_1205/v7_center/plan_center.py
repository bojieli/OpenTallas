import bisect,collections,csv,json,odb
from pathlib import Path
db=odb.dbDatabase.create();odb.read_db(db,'/seed/run/results/asap7/dp_kv3_pv_v7/base/5_1_grt.odb')
block=db.getChip().getBlock()
rows=collections.defaultdict(list)
oris={}
for row in block.getRows():
 box=row.getBBox(); y=box.yMin()
 if not 728000 <= y <= 815000:continue
 rows[y].append((box.xMin(),box.xMax(),row.getSpacing()))
 oris[y]=str(row.getOrient())
ys=sorted(rows); occupied=collections.defaultdict(list)
def obstruct(r):
 if r.xMax()<625000 or r.xMin()>925000 or r.yMax()<728000 or r.yMin()>815000:return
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
heat=collections.Counter({(x,y):n for x,y,n in json.loads(Path("/out/heat.json").read_bytes())}); load=collections.Counter()
selected=[]; failures=collections.Counter()
with open('/out/instances.tsv') as f: candidates=list(csv.DictReader(f,delimiter='\t'))
for c in candidates:
 name=c['inst'];w=int(c['w']);x=int(c['x']);y=int(c['y'])
 if c['status']!='PLACED' or int(c['weight'])<2 or int(c['h'])!=270 or not c['master'].startswith(('BUF','INV')):continue
 inst=block.findInst(name)
 assert inst and tuple(inst.getLocation())==(x,y), name
 if inst.isDoNotTouch() or any(t.getNet() and str(t.getNet().getSigType())=='CLOCK' for t in inst.getITerms()):continue
 # Search matching row sites near the source and score measured M2 marker density.
 if y not in oris:continue
 home=(x//5000,y//5000)
 nearby=heat[home]
 if nearby<20:continue
 best=None
 for cy in ys[bisect.bisect_left(ys,y-16000):bisect.bisect_right(ys,y+16000)]:
  if oris[cy]!=oris[y]:continue
  gaps=free[cy];ix=bisect.bisect_left(gaps,(x-16500,))-1
  for j in range(max(0,ix),len(gaps)):
   lo,hi,root,step=gaps[j]
   if lo>x+16500:break
   if hi<x-16500:continue
   lo=max(lo+step,x-16000);hi=min(hi-step-w,x+16000)
   first=root+((lo-root+step-1)//step)*step
   last=root+((hi-root)//step)*step
   if first>last:continue
   for gx in range(first//5000,last//5000+1):
    low=max(first,root+((gx*5000-root+step-1)//step)*step)
    high=min(last,root+(((gx+1)*5000-1-root)//step)*step)
    if low>high:continue
    xx=max(low,min(high,root+round((x-root)/step)*step))
    dist=abs(xx-x)+abs(cy-y)
    if dist>16500:continue
    dest=(gx,cy//5000)
    if heat[dest]*2>nearby:continue
    if load[dest]>=8:continue
    candidate=(heat[dest]+3*load[dest]+dist/1250,dist,xx,cy,j)
    if best is None or candidate<best:best=candidate
 found=best is not None
 if found:
  _,_,xx,cy,j=best
  lo,hi,root,step=free[cy][j]
  free[cy][j:j+1]=[(lo,xx,root,step),(xx+w,hi,root,step)]
  load[xx//5000,cy//5000]+=1
  selected.append((name,x,y,xx,cy,w,c['weight']))
 if not found:failures['unplaced']+=1
with open('/out/center_moves.tsv','w') as f:
 print('inst','x','y','nx','ny','width','weight',sep='\t',file=f)
 for item in selected:print(*item,sep='\t',file=f)
print('CODEX_Y CENTER selected',len(selected),'distinct target rows',len({i[4] for i in selected}),dict(failures),flush=True)
assert selected
