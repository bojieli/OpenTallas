"""Synthetic overlap probes against measured control footprints; these are not DRC markers."""
import json
from pathlib import Path
import sys

from footprints import classify, digest

source, out = map(Path, sys.argv[1:])
rows=json.loads(source.read_text())["footprints"]
examples=[]
for r in rows:
    a,b,c,d = r["bbox_um"]
    # A marker wholly inside each physical memory, and a non-overlapping edge touch.
    center_x,center_y=(a+c)/2,(b+d)/2
    inside=[center_x,center_y,center_x+0.01,center_y+0.01]
    touching=[c,center_y,c+0.01,center_y+0.01]
    for bbox,condition in [(inside,"inside"),(touching,"touch_only")]:
        zone="PARENT" if r["level"]=="top" else "HARDCORE"
        hit=classify(dict(zone=zone,category="FIXTURE",bbox=bbox),rows)
        assert (r["path"] in hit["memory_paths"]) == (condition=="inside"), (r,hit)
        assert hit["native_zone"]==zone
        expected="UNCHECKED" if condition=="inside" and zone=="PARENT" else zone
        assert hit["supplemental_zone"]==expected
        examples.append(dict(mode=condition,target=r["path"],native_zone=zone,
                             supplemental_zone=hit["supplemental_zone"],hit=bool(hit["memory_paths"])))
report=dict(source_control=str(source),control_summary_sha256=digest(source),implementation_sha256=digest(Path(__file__).with_name("footprints.py")),
            input="synthetic center and edge-touch rectangles on real B3 memory footprints", cases=len(examples),
            actual_merged_markers_tested=0, examples=examples)
out.write_text(json.dumps(report,indent=2)+"\n")
print("passed",len(examples),"synthetic B3-overlap fixtures")
