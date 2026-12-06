"""Size parent-side hold chains for a measured seam inventory. A subsequent STA is required."""
import argparse
import json
import math
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("measurement",type=Path)
p.add_argument("inventory",type=Path)
p.add_argument("out",type=Path)
p.add_argument("--prior",type=Path)
a=p.parse_args()
j=json.loads(a.measurement.read_text())
inventory=json.loads(a.inventory.read_text())
spec=json.loads(a.prior.read_text()) if a.prior else {}
if (j["spine"]!="tree" or not j["spine_tree"]["spef"] or j["period_ps"]!=833
        or any(j["corners"][c]["exit"]!=0 for c in ("FF","TT"))):
    raise ValueError("expected completed, SPEF-annotated 833 ps tree STA")
report={}
for k in inventory:
    ff=j["corners"]["FF"]["seams"].get(k,{}).get("min",{})
    tt=j["corners"]["TT"]["seams"].get(k,{}).get("max",{})
    n=ff.get("bits",0)
    if not n or n!=ff.get("paths") or n!=tt.get("paths") or n!=tt.get("bits"):
        report[k]={"coverage":"incomplete", "ff":ff, "tt":tt}
        continue
    pin=k.split("->")[1]
    s=spec.get(pin,{"stages":0})["stages"]
    h,t=ff["worst"],tt["worst"]
    # E1 b_hw_i: seven HB4 stages improved FF by 291.263 ps and cost TT 470.061 ps.
    # W2/W4/W5 reset and start: three stages improved FF by at least 123.7 ps.
    per_stage_ff,per_stage_tt=41.0,67.2
    need=math.ceil((4-h)/per_stage_ff) if h<0 else 0
    new=max(0,s+need)
    if t < -42 and h >= 0 and s:
        new=max(0,s-min(math.ceil((-42-t)/per_stage_tt),math.floor(h/per_stage_ff)))
    if new:
        spec[pin]={"stages":new}
    elif pin in spec:
        del spec[pin]
    report[k]={"coverage":"timed","bits":n,"measured_ff":h,"measured_tt":t,
               "current_stages":s,"trial_stages":new,"estimated_tt_after_ps":round(t-(new-s)*per_stage_tt,3)}
a.out.mkdir(exist_ok=False)
(a.out/"spec.json").write_text(json.dumps(spec,indent=2,sort_keys=True)+"\n")
(a.out/"sizing.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
