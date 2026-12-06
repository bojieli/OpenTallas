import json
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,"/src")
from merged_gds_drc import parse_lyrdb

def records(n):
    return Counter(parse_lyrdb(Path(n+".lyrdb"),.00025))
sel=json.loads(Path("selection.json").read_text())
ban=set(json.loads(Path("skip.json").read_text()))
bad=set()
new_all=[]
removed=set()
for k in ("merged","parent_only"):
    before,after=records(k),records(k+"_group")
    new=after-before
    if k=="merged":removed=set(before-after)
    for (cat,box),count in new.items():
        near=[]
        for r in sel:
            a,b,c,d=(v*4 for v in r["rect_nm"])
            x,y,z,t=box
            distance=max(a-z,x-c,b-t,y-d,0)
            near.append((distance,r["id"]))
        if not near:raise RuntimeError("new violation on unmodified geometry")
        # Ban one culprit at a time per conflict; try another eligible extension next pass.
        bad.add(min(near)[1])
        new_all.append([k,cat,box,count])
if not bad:
    Path("accepted.json").write_text(json.dumps(sel,indent=1))
    Path("removed.json").write_text(json.dumps(sorted(removed)))
    print("passed group deck",len(sel),len(removed))
    sys.exit(0)
assert bad-ban
Path("skip.json").write_text(json.dumps(sorted(ban|bad)))
print("group conflicted",len(new_all),len(bad),flush=True)
sys.exit(3)
