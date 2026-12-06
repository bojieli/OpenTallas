import collections
import json
import sys
from pathlib import Path
sys.path.insert(0,"/src")
from merged_gds_drc import parse_lyrdb
mapping=json.loads(Path("mapping.json").read_text())
rows=[collections.defaultdict(collections.Counter) for _ in mapping]
for kind in ("parent_only","merged"):
    for cat,box in parse_lyrdb(Path("trials_"+kind+".lyrdb"),.00025):
        tile=box[0]//8000 + 100*(box[1]//8000)
        j,variant=divmod(tile,2)
        rec=mapping[j]
        shift=(4000+8000*(tile%100)-rec["cx"],4000+8000*(tile//100)-rec["cy"])
        global_box=tuple(v-shift[i%2] for i,v in enumerate(box))
        rows[j][kind,variant][cat,global_box]+=1
baseline={ (r["category"],tuple(r["bbox_dbu"])) for line in Path("/base/new_markers.jsonl").read_text().splitlines() if (r:=json.loads(line))["zone"]=="HARDCORE" and not r["category"].startswith("SHORT.") }
good=[]
for rec,counts in zip(mapping,rows):
    new=sum(sum((counts[k,1]-counts[k,0]).values()) for k in ("merged","parent_only"))
    fixed=set(counts["merged",0]-counts["merged",1]) & baseline
    if fixed and new==0:
        good.append(dict(**rec["row"],fixed=sorted(fixed)))
Path("good.json").write_text(json.dumps(good))
print("isolated candidates with no new parent/merged markers",len(good),"distinct target markers",len({(c,tuple(b)) for r in good for c,b in r["fixed"]}),flush=True)
