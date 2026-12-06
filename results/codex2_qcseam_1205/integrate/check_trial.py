"""Summarize measured target-only parent stage timing with coverage and skew checks."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


def evaluate(j, targets):
    checks = {}
    corners = j["corners"]
    if set(corners)!={"FF","TT"} or any(c["exit"] != 0 for c in corners.values()):
        raise ValueError("expected two completed STA corners")
    if (j["spine"] != "tree" or not j["spine_tree"]["spef"] or
            j["period_ps"] != 833 or j["unc_hold_ps"] != 25 or j["unc_setup_ps"] < 0):
        raise ValueError("unexpected clock constraints")
    for k in targets:
        src,tgt=k.split("->")
        dst=tgt.split("/")[0]
        result={}
        widths=[]
        timed=True
        for corner,role in (("TT","max"),("FF","min")):
            r=corners[corner]["seams"].get(k,{}).get(role,{})
            width=r.get("bits",0)
            widths.append(width)
            result[corner]=dict(bits=width, paths=r.get("paths",0), worst_ps=r.get("worst"),
                                start=r.get("start"),end=r.get("end"))
            if (not width or r.get("paths")!=width or r.get("worst") is None
                    or not (r.get("start") or "").startswith(src+"/")
                    or not (r.get("end") or "").startswith(dst+"/")):
                timed=False
            pair=corners[corner].get("pairskew",{}).get(k,{})
            ends=[pair.get("min_cppr"),pair.get("max_cppr")]
            result[corner]["max_abs_related_skew_ps"] = max(abs(v) for v in ends) if None not in ends else None
        if widths[0]!=widths[1]:
            timed=False
        result["timing"]="INCOMPLETE"
        if timed:
            result["timing"]="PASS" if result["TT"]["worst_ps"]>=-42 and result["FF"]["worst_ps"]>=0 else "FAIL"
        skew=[result[c]["max_abs_related_skew_ps"] for c in corners]
        result["skew"]="INCOMPLETE" if None in skew else "WITHIN_TARGET" if max(skew)<=80 else "ABOVE_DESIGN_TARGET"
        checks[k]=result
    return checks

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("measurement","targets","out"):
        p.add_argument(n,type=Path)
    a=p.parse_args()
    raw=a.measurement.read_bytes()
    j=json.loads(raw)
    groups=evaluate(j,json.loads(a.targets.read_text()))
    summary=dict(source_file=str(a.measurement.resolve()), source_sha256=hashlib.sha256(raw).hexdigest(),
                 tree=j["spine_tree"]["dir"], period_ps=j["period_ps"], setup_uncertainty_ps=j["unc_setup_ps"],
                 hold_uncertainty_ps=j["unc_hold_ps"],groups=len(groups),
                 timing=Counter(r["timing"] for r in groups.values()),skew=Counter(r["skew"] for r in groups.values()))
    with a.out.open("x") as f:
        json.dump(dict(summary=summary,groups=groups),f,indent=2)
        f.write("\n")
    print(json.dumps(summary))
