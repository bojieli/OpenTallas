#!/bin/bash
# full leg census (all groups, not the top 12) of the old v12e placed db
set -e
E=/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/kv3_pv_v12e; O=$HOME/tmp/kv-pv/legs; mkdir -p $O
sed "s/\[:12\]$//; s/\[-60:\]/[-110:]/" $HOME/coord/lanes/evidence/PD-LINT/pd_legs.py > $O/pd_legs_all.py
R=$(ls -d $E/run/results/asap7/*/base)
timeout 3000 docker run --rm --name kvpv-legs --user $(id -u):$(id -g) -e HOME=/out --cpus=1 --memory=64g -e IN=/in/5_1_grt.odb -e OUT=/out/legs.json --mount type=bind,source=$R,target=/in,readonly --mount type=bind,source=$O,target=/out -w /out openroad/orfs:asap7lock-ot6 bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -threads 1 -python -exit /out/pd_legs_all.py' > $O/log 2>&1
python3 - $O/legs.json <<'PY'
import json,sys,re
R=json.load(open(sys.argv[1])); S=[g for g in R["groups"] if g[0].startswith(("data/STAGE","reset/STAGE"))]
def cls(g):
    a,b=g.split("|",1)[1].split(" -> ")
    if a.startswith("port:") or "u_cland" in a or "u_cland" in b: return "PLAN landing / port"
    if "u_pvg" in a or "u_pvg" in b or "_j" in a[-12:]: return "hard core pin <-> logic"
    return "block logic bus (flop to flop)"
tot={}
for g in S: tot[cls(g[0])]=tot.get(cls(g[0]),0)+g[1]
print("S total",sum(g[1] for g in S),"groups",len(S),tot)
for g in S[:30]: print(g[1],g[2],cls(g[0])[:5],g[0].split("|",1)[1].replace("u_bound.",""))
PY
