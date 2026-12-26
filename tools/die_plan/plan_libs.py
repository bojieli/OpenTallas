# plan_libs.py PLAN.json TREE OUT.tsv : libraries a die plan names per type and core, with the sha of the files in TREE (lane DRC-FIX helper)
import json,sys,hashlib,os
P,T,O=sys.argv[1:4]
def sha(f):
    h=hashlib.sha256()
    with open(f,"rb") as x:
        for b in iter(lambda:x.read(1<<22),b""): h.update(b)
    return h.hexdigest()
c={}
def s(p):
    p=os.path.join(T,p)
    if p not in c: c[p]=sha(p) if os.path.isfile(p) else "missing"
    return c[p]
d=json.load(open(P)); r=set()
for t,v in d["partition_types"].items():
    for h in v.get("hard_cores") or []:
        l=h.get("lib")
        if not l: r.add((t,h["module"],"none","none","-")); continue
        f=h.get("lib_ff") or (l[:-7]+"_ff.lib" if l.endswith("_tt.lib") else "")
        r.add((t,h["module"],s(l),s(f) if f else "none",l))
# memory macros: the plan names no library for them; every copy in the tree is listed under type "*memory*"
import glob
for f in glob.glob(os.path.join(T,"physical/**/ot_*_tt.lib"),recursive=True):
    m=os.path.basename(f)[:-7]
    if m.startswith(("ot_sram_","ot_rom_")):
        l=os.path.relpath(f,T); r.add(("*memory*",m,s(l),s(l[:-7]+"_ff.lib"),l))
with open(O,"w") as o:
    o.write(f"# plan {os.path.basename(P)} sha256 {sha(P)} tree {T}\ntype\tmodule\ttt_sha256\tff_sha256\ttt_path\n")
    for x in sorted(r): o.write("\t".join(x)+"\n")
print(len(r),"rows",sum(x[2]=="missing" for x in r),"tt missing",sum(x[3]=="missing" for x in r),"ff missing",len({x[0] for x in r}),"types")
