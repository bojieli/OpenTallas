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
out=[]
for row in Path("/work/branch_ends.tsv").read_text().splitlines():
 k,x,y,xx,yy,parity,old=row.split("\t")
 pts=route((float(x),float(y)),(float(xx),float(yy)))
 ds=[math.dist(a,b) for a,b in itertools.pairwise(pts)]
 length=sum(ds)
 count=max(1,math.ceil(length/77)-1,int(parity))
 if not pts or count>int(old)+2: continue
 for i in range(1,count+1):
  pos=length*i/(count+1)
  for a,b,d in zip(pts,pts[1:],ds):
   if d==0:continue
   if pos>d:
    pos-=d
    continue
   out.append(f"{k}\t{i}\t{a[0]+(b[0]-a[0])*pos/d:.3f}\t{a[1]+(b[1]-a[1])*pos/d:.3f}\n")
   break
Path("/work/branch_seats.tsv").write_text("".join(out))
