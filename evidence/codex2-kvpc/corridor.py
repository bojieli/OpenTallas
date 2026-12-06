from collections import defaultdict
from heapq import heappop, heappush
import sys

def path_between(start, end, boxes):
    xs = sorted({start[0],end[0],*[x for b in boxes for x in (b[0],b[2])]})
    ys = sorted({start[1],end[1],*[y for b in boxes for y in (b[1],b[3])]})
    queue = [(0,start,0)]
    prev = {(start,0):None}
    dist = {(start,0):0}
    while queue:
        cost,p,axis=heappop(queue)
        if dist[p,axis]!=cost:continue
        if p==end:
            points=[]
            state=(p,axis)
            while state:
                points.append(state[0])
                state=prev[state]
            return list(reversed(points))
        x,y=p
        for direction,coords,idx in [(1,xs,xs.index(x)),(2,ys,ys.index(y))]:
            for j in (idx-1,idx+1):
                if not 0<=j<len(coords):continue
                q=(coords[j],y) if direction==1 else (x,coords[j])
                mx,my=(x+q[0])/2,(y+q[1])/2
                if any(x0<mx<x1 and y0<my<y1 for x0,y0,x1,y1 in boxes):continue
                new=cost+abs(q[0]-x)+abs(q[1]-y)+(3000 if axis and axis!=direction else 0)
                if new<dist.get((q,direction),float('inf')):
                    dist[q,direction]=new
                    prev[q,direction]=(p,axis)
                    heappush(queue,(new,q,direction))
    raise ValueError(f'unreachable {start} to {end}')

def length(p,q):
    return abs(p[0]-q[0])+abs(p[1]-q[1])

def position(path,offset):
    for a,b in zip(path,path[1:]):
        step=length(a,b)
        if offset<=step:
            f=offset/step
            return tuple(round(u+(v-u)*f) for u,v in zip(a,b))
        offset-=step
    return path[-1]

def main():
    links=defaultdict(list)
    for line in open(sys.argv[1]):
        bit,stage,_,inst,pin,master,x,y,clock,terms=line.rstrip('\n').split('\t')
        links[int(bit),stage].append((inst,pin,master,(int(x),int(y)),int(terms)))
    boxes=[]
    for line in open(sys.argv[2]):
        if line.startswith("obstacle "):
            x0,y0,x1,y1=map(int,line.split()[2:])
            boxes.append((x0-3500,y0-3500,x1+3500,y1+3500))
    with open(sys.argv[3],"w") as out:
        for bit in (634,595,52):
            chain=links[bit,"1"][::-1]
            assert chain[0][2].startswith("DFF") and chain[-1][2].startswith("DFF")
            assert all(r[4]==2 for r in chain)
            assert all(r[2].startswith(("BUF","INV")) for r in chain[1:-1])
            while len(chain)>2 and length(chain[-1][3],chain[-2][3])<4000:
                chain.pop()
            path=path_between(chain[0][3],chain[-1][3],boxes)
            old=sum(length(a[3],b[3]) for a,b in zip(chain,chain[1:]))
            total=sum(length(a,b) for a,b in zip(path,path[1:]))
            print(f"bit {bit} existing {old/1000:.1f} um shortest legal {total/1000:.1f} um")
            if total>=old:continue
            for j,(name,pin,master,(ox,oy),_) in enumerate(chain[1:-1],1):
                x,y=position(path,j*total/(len(chain)-1))
                print(name,pin,master,ox,oy,x,y,sep="\t",file=out)
if __name__=="__main__":main()
