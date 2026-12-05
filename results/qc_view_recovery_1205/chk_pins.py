import sys,json,os
src,plan_path,die=sys.argv[1:4]
sys.path.insert(0,src+"/tools/autopilot") if not os.path.isdir('/srv/opentallas-scratch2/claude/rt/current') else sys.path.insert(0,'/srv/opentallas-scratch2/claude/rt/current/tools/autopilot')
import prov_view as W
C=json.load(open('/srv/opentallas-scratch2/claude/QC-PUB/prov/_dirs.json'))
dirs={}
for m,d in C: dirs.setdefault(m,[]).append(d)
M=set(dirs)
plan=json.load(open(plan_path)); seen={}
from pathlib import Path
for parent in plan["partition_types"]:
    t=plan["partition_types"][parent]
    need=[(c,"noview" if c.get("lef") and not c.get("lib") else "hard" ) for c in (t.get("hard_cores") or [])+(t.get("contents") or []) if isinstance(c,dict)]
    for entry,kind in need:
        m=entry.get("module")
        if m not in M or m in seen: continue
        pins=W.plan_pins(entry,os.path.dirname(plan_path))
        lef=W.resolve(entry.get("lef"),[src,os.path.dirname(plan_path)]) if entry.get("lef") else None
        folder=dirs[m][0]
        # the wave staging form: detail files already named detail_view.lef beside the base
        ok,why=W.check_routed(folder,m,entry,pins,lef,src) if pins else (None,'no plan pin table')
        signed=W.signed_view_ok(folder,m,{"counted":True},lef)
        seen[m]=(parent,kind,bool(ok),str(why)[:200],bool(signed),"planlef_sha="+(__import__("hashlib").sha256(open(lef,"rb").read()).hexdigest()[:10] if lef else "-"),"planlib="+str(entry.get("lib"))[-70:])
for m in sorted(seen): print(die,m,*seen[m],sep=' | ')
print(die,'not needed by any plan type:',sorted(M-set(seen))[:40])
