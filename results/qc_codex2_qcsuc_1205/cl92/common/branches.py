import math
from pathlib import Path

obs=[]
for line in Path("logic_points.tsv").read_text().splitlines():
    r=line.split("\t")
    if r[0]=="macro":
        x,y,X,Y=[int(v)/1000 for v in r[2:]]
        obs.append((x-1,y-1,X+1,Y+1))
def legal(q):
    return not any(x<q[0]<X and y<q[1]<Y for x,y,X,Y in obs)
def length(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])
def solve(a,b):
    d=length(a,b)
    n=max(1,math.ceil(d/57)-1)
    states={a:(0,[])}
    for i in range(1,n+2):
        t=i/(n+1)
        mid=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        xs={mid[0],a[0],b[0]}; ys={mid[1],a[1],b[1]}
        for x,y,X,Y in obs:
            xs.update([x,X]);ys.update([y,Y])
        opts={ (x,y) for x in xs for y in ys if legal((x,y)) and length((x,y),mid)<280}
        if i==n+1: opts={b}
        if not opts: return []
        nxt={}
        for q in sorted(opts):
            # Prefer short unbuffered stems at weak logic outputs.
            weight=1.8 if i==1 else 1.0
            cost,prev=min((s+weight*length(p,q)**2,p) for p,(s,h) in states.items())
            nxt[q]=(cost,states[prev][1]+[q])
        states=nxt
    return states[b][1][:-1]
with Path('buffers.tsv').open('w') as out:
    for line in Path('branches.tsv').read_text().splitlines():
        sid,src,po,dst,pi,x,y,X,Y=line.split('\t')
        a,b=(float(x),float(y)),(float(X),float(Y))
        for i,(xx,yy) in enumerate(solve(a,b)):
            out.write(f'{sid}\t{i}\t{xx:.4f}\t{yy:.4f}\n')
