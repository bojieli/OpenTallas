"""Compare STA paths and slacks in an extracted model to its unpruned parent."""
import argparse
import json
from pathlib import Path
import sys
import re


def extract(path, wanted=None):
    rows={}
    for line in path.read_text().splitlines():
        if not line.startswith("SEAM "):
            continue
        _, group, mm, *rest = line.split()
        if wanted is not None and group not in wanted:
            continue
        if rest[:1]==["NO_PATH"]:
            raise ValueError(f"unmeasured: {group} {mm}")
        for field in ("paths","worst","from","to"):
            if field not in rest:
                raise ValueError(f"{path}: incomplete {group} {mm}")
        row={field:rest[rest.index(field)+1] for field in ("paths","worst","from","to")}
        rows[(group,mm)]=row
    return rows


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline",type=Path)
    p.add_argument("reduced",type=Path)
    p.add_argument("targets",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    targets=json.loads(a.targets.read_text())
    summary={}
    for c in ("FF","TT"):
        x=extract(a.baseline/f"sta_ilm_{c}.txt",set(targets))
        y=extract(a.reduced/f"sta_ilm_{c}.txt",set(targets))
        result=[]
        for group in targets:
            for mm in ("max","min"):
                ref,v=x[group,mm],y[group,mm]
                result.append(dict(group=group,mm=mm,
                            delta_ps=round(float(v["worst"])-float(ref["worst"]),6),
                            paths_equal=v["paths"]==ref["paths"],
                            endpoints_equal=(v["from"],v["to"])==(ref["from"],ref["to"]),
                            reference=ref["worst"],reduced=v["worst"]))
        summary[c]=result
    a.out.write_text(json.dumps(summary,indent=2)+"\n")
    for c,rs in summary.items():
        print(c,len(rs),"comparisons, max |slack difference| ps",max(abs(r["delta_ps"]) for r in rs),
              "endpoints unequal",sum(not r["endpoints_equal"] for r in rs),
              "path counts unequal",sum(not r["paths_equal"] for r in rs))
    sys.exit(any(r["delta_ps"] or not r["paths_equal"] or not r["endpoints_equal"]
                 for rs in summary.values() for r in rs))
