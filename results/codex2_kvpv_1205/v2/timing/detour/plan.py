import json
from pathlib import Path
here=Path("/eco")
g=json.loads(Path("/graph/local_graph.json").read_text())
m={i:m for _,_,ts in json.loads(Path("/graph/central_nets.json").read_text()) for i,m,*_ in ts}
protected=set((here/"protected_ff.txt").read_text().splitlines())
protected.update(line.split("\t")[1] for line in (here/"protected_tt.tsv").read_text().splitlines() if line.startswith("N\t"))
def hp(ts):
 xs=[p[2] for p in ts];ys=[p[3] for p in ts]
 return max(xs)-min(xs)+max(ys)-min(ys)
rows=[]
for n,c in g["cells"].items():
 if not m[n].startswith("BUFx"):continue
 na,nb=c["n"];a,b=[g["nets"][x] for x in (na,nb)]
 if any(p[0]==n and p[1]=="OUTPUT" for p in a):na,nb,a,b=nb,na,b,a
 if len(b)!=2 or len(a)>5 or {na,nb}&protected:continue
 merged=[p for p in a+b if p[0]!=n]
 dh=hp(a)+hp(b)-hp(merged)
 if dh<5:continue
 drv=next(p[0] for p in a if p[1]=="OUTPUT")
 sink=next(p[0] for p in b if p[1]=="INPUT")
 rows.append((dh,c["weight"],n,m[n],na,nb,drv,sink,len(a)))
used=set();out=[]
for row in sorted(rows,reverse=True):
 _,_,i,_,a,b,drv,sink,_=row
 if {a,b}&used:continue
 used.update((a,b));out.append(row)
with (here/"candidates.tsv").open("w") as f:
 for row in out:f.write("\t".join(map(str,row))+"\n")
print("DETOUR_SELECTED",len(out),sum(r[0] for r in out),"um HPWL before actual-DB checks",flush=True)
