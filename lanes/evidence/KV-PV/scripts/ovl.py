import re,sys
exec(open("facing.py").read().replace("import re,sys,glob,os","import re,sys,glob,os; K0=sys.argv[1]").replace("K=sys.argv[1]","K=sys.argv[1]").split("out=[]")[0])
import json
R=[]
for f in ["landing_placement.tcl","face_flops.tcl","ft_bit_sites.tcl","collector_sites.tcl","relay_polylines.txt","core_taps.txt"]:
    try: s=open(K+"/"+f).read()
    except Exception: continue
    for m in re.finditer(r"(\S+)\s+\{([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)\}",s): R.append((f,m[1],*map(float,m.groups()[1:])))
for k,v in json.load(open(K+"/landing_contract.json"))["bands"].items():
    if "rect_um" in v: R.append(("band",k,*v["rect_um"]))
hit={}
for r in R:
    for i in I:
        if min(r[4],i[4])-max(r[2],i[2])>0.05 and min(r[5],i[5])-max(r[3],i[3])>0.05: hit.setdefault((r[0],i[0]),[]).append(r[1])
print("rects",len(R),"overlaps",{k:(len(v),v[:3]) for k,v in hit.items()})
