"""Measure restored original signal segments at edges flagged by the later FF retry."""
import collections
import json
import re
from pathlib import Path

windows={"north":(950,1500,1050,1521),"east":(1000,200,1050,250)}
pitch=570
markers={w:{} for w in windows}
for line in Path("congestion.rpt").open():
    if line.startswith("violation type:"):
        orient=line.split()[-2][0]
    elif "comment:" in line:
        cap,demand,excess=map(int,re.findall(r"\d+",line))
    elif "bbox =" in line:
        x,y=map(float,re.findall(r"\d+\.\d+",line)[:2])
        for name,(xl,yl,xh,yh) in windows.items():
            if xl<=x<xh and yl<=y<yh:
                k=(orient,round(x*1000/pitch),round(y*1000/pitch))
                if k in markers[name]:
                    raise ValueError(f"duplicate congestion edge {k}")
                markers[name][k]=[cap,demand,0]
bbox={w:(int(1000*xl/pitch)-1,int(1000*yl/pitch)-1,int(1000*xh/pitch)+1,int(1000*yh/pitch)+1)
      for w,(xl,yl,xh,yh) in windows.items()}
nets=set()
hit={w:set() for w in windows}
with Path("original_signal.seg").open() as f:
    for line in f:
        row=line.split()
        if len(row)==1:
            if row[0] not in ("(",")"):
                net=row[0]
                nets.add(net)
            continue
        x0,y0,l0,x1,y1,l1=row
        if l0!=l1:
            continue
        x0,y0,x1,y1=(int(v)//pitch for v in (x0,y0,x1,y1))
        if x0==x1 and y0==y1:
            continue
        for w,(xl,yl,xh,yh) in bbox.items():
            if y0==y1 and yl<=y0<=yh:
                a,b=sorted((x0,x1))
                for ix in range(max(xl,a),min(xh+1,b)):
                    m=markers[w].get(("H",ix,y0))
                    if m:
                        m[2]+=1
                        hit[w].add(net)
            elif x0==x1 and xl<=x0<=xh:
                a,b=sorted((y0,y1))
                for iy in range(max(yl,a),min(yh+1,b)):
                    m=markers[w].get(("V",x0,iy))
                    if m:
                        m[2]+=1
                        hit[w].add(net)
out={"segment_set":"retained pre-setup-repair signal segments; unweighted per-layer runs aggregated at marked edge",
     "edge_set":"rolled-back FF trial congestion.rpt; no original capacity assumption","routed_net_sections":len(nets),"windows":{}}
for w,rows in markers.items():
    values=list(rows.values())
    out["windows"][w]={"ff_report_edges":len(values),"ff_report_excess":sum(d-c for c,d,_ in values),
                       "ff_report_demand":sum(d for _,d,_ in values),"original_unit_edge_crossings":sum(n for _,_,n in values),
                       "original_distinct_crossing_nets":len(hit[w]),"original_occupied_marked_edges":sum(n>0 for _,_,n in values)}
Path("original_demand.json").write_text(json.dumps(out,indent=2)+"\n")
print(out)
