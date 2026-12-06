import json
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,"/src")
from merged_gds_drc import parse_lyrdb
r=json.loads(Path("/seed/geometry.json").read_text())
targets={(s["category"],tuple(s["bbox_dbu"])) for s in r}
def marks(f):return Counter(parse_lyrdb(Path(f),.00025))
summary={}
for k in ("merged","parent_only"):
    base=marks("/feedback/"+k+".lyrdb")
    cur=marks("trial_"+k+".lyrdb")
    new,removed=cur-base,base-cur
    lost=set(removed)&targets
    summary[k]=dict(new=[[*x,n] for x,n in new.items()],fixed=sorted(lost),remaining=sorted(targets-lost))
    print(k,"new",sum(new.values()),"removed target",len(lost),"removing",sum(removed.values()),flush=True)
Path("deck_summary.json").write_text(json.dumps(summary,indent=1))
