# place_an.py eol.json LAYER [window-name x0,y0,x1,y1 ...] : per window gaps between distinct polygons + strict EOL keepout hits (rowcls)
import json,sys,itertools
import rowcls
RULE={"M2":(25,0,12,31),"M3":(25,0,12,31),"M1":(18,0,0,31),"M4":(25,48,24,48),"M5":(25,48,24,48),"M6":(50,48,32,48),"M7":(50,48,32,48)}
SP={"M1":18,"M2":18,"M3":18,"M4":24,"M5":24,"M6":32,"M7":32}
rowcls.RULE.update(RULE)
def rectdist(a,b):
    dx=max(a[0]-b[2],b[0]-a[2],0); dy=max(a[1]-b[3],b[1]-a[3],0); return (dx*dx+dy*dy)**.5
def analyse(d,L,wins):
    out={}
    for w,sh in d["shapes"].items():
        bx=wins[w]; M=120
        sh=[s for s in sh if s[4]>=bx[0]-M and s[2]<=bx[2]+M and s[5]>=bx[1]-M and s[3]<=bx[3]+M]
        lab,info=rowcls.label(sh,bx[0]-M,bx[1]-M,bx[2]+M,bx[3]+M)
        import numpy as np
        # polygons -> rect lists (from shapes, same net union approximated by net)
        nets={}
        for n,k,a,b,c,e in sh: nets.setdefault(n,[]).append((a,b,c,e))
        # min gap between different nets, and same-net disjoint pieces ignored
        best=[]
        for (n1,r1),(n2,r2) in itertools.combinations(nets.items(),2):
            m=min(rectdist(a,b) for a in r1 for b in r2)
            if m<SP[L]+40: best.append((round(m,1),n1[-34:],n2[-34:]))
        best.sort()
        res={}
        for side in ({"M3":(11,12,13)}.get(L,(RULE[L][2],)) ):
            rowcls.RULE[L]=(RULE[L][0],RULE[L][1],side,RULE[L][3])
            res[side]=rowcls.hits(L,sh,bx,M)
        out[w]=(best[:6],res)
    return out
if __name__=="__main__":
    d=json.load(open(sys.argv[1])); L=sys.argv[2]
    wins=json.loads(sys.argv[3])
    for w,(best,res) in analyse(d,L,wins).items():
        print("==",w,"limit",SP[L]); 
        for b in best: print("  gap",b)
        for s,h in res.items(): print("  EOLhits side",s,len(h),[ (x["edge"],x["fedge"],x["net"][-20:],x["foreign_net"][-20:]) for x in h][:4])
