#!/usr/bin/env python3
"""s81_station_fold_check.py TYPE_bound.sv 1_2_yosys.v : register fold check of a street station (hierarchical netlist; reg_fold_check.py reads no ot_dp_st / ot_dp_rrelay and gives NO-DATA).
Expected: ot_dp_st #(.W(n)) = n + 1 flops, ot_dp_rrelay = 1. PASS (exit 0) only if the RTL top holds nothing but these two (no always, no reg), the netlist top has the
same number of instances of every one, every such netlist module has exactly its flops, no flop stands anywhere else. Exit 1 FAIL, 2 NO-DATA."""
import re,sys,collections
def stop(c,m): print("STFOLD",("FAIL" if c==1 else "NO-DATA"),m); sys.exit(c)
if len(sys.argv)!=3: stop(2,"need RTL and netlist")
t=re.sub(r"/\*.*?\*/|//[^\n]*","",open(sys.argv[1]).read(),flags=re.S)
if re.search(r"\balways\w*\b|^\s*(?:output\s+)?(?:reg|logic)\b",t,re.M): stop(2,"the RTL top has own registers or always blocks")
exp=collections.Counter(); KW={"module","wire","input","output","inout","assign","endmodule"}
for st in t.split(";")[1:]:
    m=re.match(r"\s*(?:\(\*.*?\*\)\s*)*([A-Za-z_]\w*)\b\s*(.*)",st,re.S)
    if not m or m[1] in KW: continue
    a=re.match(r"#\(\.W\((\d+)\)\)\s*\w+\s*\(",m[2])
    if m[1]=="ot_dp_st" and a: exp[("st",int(a[1]))]+=1
    elif m[1]=="ot_dp_rrelay" and re.match(r"\w+\s*\(",m[2]): exp[("rrelay",1)]+=1
    else: stop(2,f"the RTL top holds another cell: {m[1]} {m[2][:60]}")
if not exp: stop(2,"no register instance read")
mods={}; cur=None
for l in open(sys.argv[2]):
    m=re.match(r"module\s+(\\\S+|[A-Za-z_]\w*)",l)
    if m: cur=m[1]; mods[cur]=[0,collections.Counter()]; continue
    if l.startswith("endmodule"): cur=None; continue
    m=re.match(r"\s+(\\\S+|[A-Za-z_]\w*)\s+(?=\S)",l)
    if not cur or not m or m[1] in KW: continue
    if re.match(r"(DFF|DLL|DHL|SDF)\w*_ASAP7",m[1]): mods[cur][0]+=1
    else: mods[cur][1][m[1]]+=1
def key(n):
    if n=="ot_dp_rrelay": return ("rrelay",1)
    m=re.fullmatch(r"\\\$paramod\\ot_dp_st\\W=s32'([01]{32})",n); return ("st",int(m[1],2)) if m else None
kids={n:[c for c in v[1] if c in mods] for n,v in mods.items()}; used={c for v in kids.values() for c in v}
tops=[n for n in mods if n not in used]
if len(tops)!=1: stop(2,f"{len(tops)} netlist tops")
top=tops[0]; got=collections.Counter()
for c in kids[top]:
    k=key(c)
    if k is None: stop(2,f"netlist module not known: {c[:80]}")
    got[k]+=mods[top][1][c]
    want=k[1]+1 if k[0]=="st" else 1
    if mods[c][0]!=want or kids[c]: stop(1,f"module {k} has {mods[c][0]} flops, expected {want}")
if mods[top][0]: stop(1,f"{mods[top][0]} flops loose in the top")
if got!=exp: stop(1,f"instances differ: RTL {dict(exp)} netlist {dict(got)}")
print("STFOLD PASS instances",sum(exp.values()),"flops",sum(n*(k[1]+1 if k[0]=="st" else 1) for k,n in exp.items()),"(",", ".join(f"{k[0]} W{k[1]} x{n}" for k,n in sorted(exp.items())),")")
