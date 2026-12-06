"""Partition long clock wire ladders and insert two real inverters without changing tap polarity."""
import argparse
from collections import defaultdict
from pathlib import Path
import re

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("src", type=Path)
p.add_argument("out", type=Path)
a=p.parse_args()
a.out.mkdir()
new_cells=[]
rebind={}
newnets=[]
worst_after=0.0
over_after=0
nlong=0

def emit(f, net, source, legs):
    # Each source/sink is (SPEF conn label, ordered caps on internal wire nodes, series resistances).
    global worst_after, over_after
    con=[source]
    cap=[]
    res=[]
    i=0
    for sink, caps, rs in legs:
        rc=sum(caps)*sum(rs)
        worst_after=max(worst_after,rc)
        over_after+=rc>100 and len(caps)>=5
        con.append(sink)
        nodes=[]
        for c in caps:
            i+=1
            nd=f"{net}:{i}"
            cap.append((nd,c))
            nodes.append(nd)
        pins=[source.split()[1],*nodes,sink.split()[1]]
        if len(pins)!=len(rs)+1: raise ValueError((net,len(caps),len(rs)))
        res.extend(zip(pins,pins[1:],rs))
    f.write(f"*D_NET {net} {sum(c for _,c in cap):.6f}\n*CONN\n")
    f.write("\n".join(con)+"\n*CAP\n")
    for i,(n,v) in enumerate(cap,1): f.write(f"{i} {n} {v:.6f}\n")
    f.write("*RES\n")
    for i,(x,y,v) in enumerate(res,1): f.write(f"{i} {x} {y} {v:.6f}\n")
    f.write("*END\n\n")

def process(block,f):
    global nlong
    name=block[0].split()[1]
    sections=defaultdict(list)
    sec=None
    for line in block[1:]:
        l=line.strip()
        if l in ("*CONN","*CAP","*RES","*END"): sec=l
        elif sec and l: sections[sec].append(l)
    conns=sections["*CONN"]
    src=conns[0]
    # Output ports at a die-clock tap use the original connection once the terminal is reached.
    if not src.endswith(" O") or any(not x.startswith("*I ") for x in conns):
        f.writelines(block)
        return
    caps={t.split()[1]:float(t.split()[2]) for t in sections["*CAP"]}
    legs=[]
    cur=[]
    for r in sections["*RES"]:
        _,x,y,v=r.split()
        cur.append((x,y,float(v)))
        if y.endswith(":A"):
            legs.append(cur)
            cur=[]
    if len(legs)!=len(conns)-1 or cur: raise ValueError(name)
    entries=[]
    later=[]
    for ix,(sink,rs) in enumerate(zip(conns[1:],legs)):
        if rs[-1][1]!=sink.split()[1] or rs[0][0]!=src.split()[1]: raise ValueError((name,sink))
        cs=[caps.get(k[1],0.) for k in rs[:-1]]
        resist=[k[-1] for k in rs]
        # The distributed wire-RC product is measured in ps (kOhm times fF).
        if len(cs)<5 or sum(cs)*sum(resist)<=100.:
            entries.append((sink,cs,resist))
            continue
        i,j=len(cs)//3,2*len(cs)//3
        # Duplicate cut node into two halves; add the same local pin via-stack as at the original endpoints.
        c1,c2=cs[i]/2,cs[j]/2
        left=f"refine_{name}_{ix}_a"
        right=f"refine_{name}_{ix}_b"
        ln="w_"+left; rn="w_"+right
        newnets.extend([ln,rn])
        new_cells.extend([(left,name,ln),(right,ln,rn)])
        oldpin=sink.split()[1]
        rebind[oldpin[:-2]]=(name,rn)
        entries.append((f"*I {left}:A I",cs[:i]+[c1],resist[:i+1]+[resist[-1]]))
        later += [(ln,f"*I {left}:Y O",[(f"*I {right}:A I",[c1]+cs[i+1:j]+[c2],[resist[0]]+resist[i+1:j+1]+[resist[-1]])]),
                  (rn,f"*I {right}:Y O",[(sink,[c2]+cs[j+1:],[resist[0]]+resist[j+1:])])]
        nlong+=1
    if later:
        emit(f,name,src,entries)
        for triple in later: emit(f,*triple)
    else:
        f.writelines(block)

with (a.src/"ctree.spef").open() as src,(a.out/"ctree.spef").open("x") as dest:
    block=[]
    for line in src:
        if line.startswith("*D_NET") and block:
            process(block,dest);block=[]
        if line.startswith("*D_NET") or block: block.append(line)
        else: dest.write(line)
    if block: process(block,dest)

with (a.src/"ctree.v").open() as src,(a.out/"ctree.v").open("x") as dst:
    for line in src:
        m=re.match(r"  \w+ (\w+) \(\.A\((\w+)\)",line)
        if m and m[1] in rebind:
            old,new=rebind[m[1]]
            if old!=m[2]: raise ValueError((m[1],m[2],old))
            line=line.replace(f".A({old})",f".A({new})",1)
        if line.strip()=="endmodule":
            for net in newnets: dst.write(f"  wire {net};\n")
            for i,x,y in new_cells: dst.write(f"  CKINVDCx20_ASAP7_75t_R {i} (.A({x}), .Y({y}));\n")
        dst.write(line)
print(f"{nlong} long loaded legs partitioned; {len(new_cells)} clock inverters added; {len(rebind)} sink pins rewired")

print(f"Largest regenerated per-leg R*C {worst_after:.2f} ps; {over_after} regenerated legs over 100 ps")
