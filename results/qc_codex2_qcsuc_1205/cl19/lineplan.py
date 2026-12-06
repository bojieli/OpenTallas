import heapq,itertools,json,math
from pathlib import Path
rects=[tuple(map(float,line.split())) for line in Path("/work/rects.tsv").read_text().splitlines()]
def in_rect(x,y,b):
 return b[0] < x < b[2] and b[1] < y < b[3]
def valid(a,b):
 x,y=a
 xx,yy=b
 if x==xx: return not any(l<x<r and max(min(y,yy),d)<min(max(y,yy),u) for l,d,r,u in rects)
 return not any(d<y<u and max(min(x,xx),l)<min(max(x,xx),r) for l,d,r,u in rects)
def route(start,end):
 # A macro pin centre can be inside a macro. First escape to its nearest edge.
 def escape(p):
  x,y=p
  for l,d,r,u in rects:
   if in_rect(x,y,(l,d,r,u)):
    return min([(l,y),(r,y),(x,d),(x,u)],key=lambda q:math.dist(p,q))
  return p
 a,b=escape(start),escape(end)
 xs=sorted({a[0],b[0],*(v for box in rects for v in (box[0],box[2]))})
 ys=sorted({a[1],b[1],*(v for box in rects for v in (box[1],box[3]))})
 ia,ja=xs.index(a[0]),ys.index(a[1]); ib,jb=xs.index(b[0]),ys.index(b[1])
 h=[(0,(ia,ja,0))]; best={(ia,ja,0):0}; parent={}
 while h:
  cost,key=heapq.heappop(h)
  if cost!=best[key]: continue
  i,j,axis=key
  if (i,j)==(ib,jb):
   out=[]
   while key in parent:
    out.append((xs[key[0]],ys[key[1]])); key=parent[key]
   return [start,a,*reversed(out),end]
  for ii,jj,naxis in ((i-1,j,1),(i+1,j,1),(i,j-1,2),(i,j+1,2)):
   if not(0<=ii<len(xs) and 0<=jj<len(ys)): continue
   p,q=(xs[i],ys[j]),(xs[ii],ys[jj])
   if not valid(p,q):continue
   # Select a nearly shortest route with few bends. 
   new=cost+math.dist(p,q)+(0.25 if axis and naxis!=axis else 0)
   k=(ii,jj,naxis)
   if new<best.get(k,math.inf):
    parent[k]=key;best[k]=new;heapq.heappush(h,(new,k))
 return []
def run():
 moved={}
 for ln in Path("/work/chains.tsv").read_text().splitlines():
  fields=ln.split("\t")
  a,b,c,d=map(float,fields[:4]); cells=[tuple(fields[i:i+3]) for i in range(4,len(fields),3)]
  if not cells:continue
  points=route((a,b),(c,d))
  if len(points)<2:continue
  dists=[math.dist(p,q) for p,q in itertools.pairwise(points)]
  length=sum(dists)
  # No short corridor can place a long run with excessive series cell delay.
  if length<15*len(cells):continue
  for k,(name,ox,oy) in enumerate(cells):
   goal=(k+1)*length/(len(cells)+1)
   for p,q,distance in zip(points,points[1:],dists):
    if goal>distance: goal-=distance;continue
    if distance==0:continue
    x=p[0]+goal/distance*(q[0]-p[0]);y=p[1]+goal/distance*(q[1]-p[1])
    if abs(float(ox)-x)+abs(float(oy)-y)>4: moved.setdefault(name,(x,y))
    break
 Path("/work/seats.tsv").write_text("".join(f"{n}\t{x}\t{y}\n" for n,(x,y) in moved.items()))
run()
