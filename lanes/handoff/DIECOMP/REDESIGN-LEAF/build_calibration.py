"""Index existing paid GRT controls and 25 um directional congestion bins."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import math
import re

base = Path(__file__).parent
arms = ("t74_ctl","t74_court","t60_ctl","t60_strip","t75_ctl_pg","t75_court_pg")
fold = base / "calibration"
metadata = {}
with (base / "routing_demand_bins_25um.tsv").open("w") as output:
    tsv = csv.writer(output,delimiter="\t",lineterminator="\n")
    tsv.writerow(("arm","direction","bin_x_um","bin_y_um","congestion"))
    for arm in arms:
        og = fold / (arm+".log")
        rpt = fold / (arm+".rpt")
        text = og.read_text()
        summary = re.findall(r"(?m)^Total\s+([0-9]+)\s+([0-9]+)\s+([.0-9]+)%\s+([0-9]+)\s*/\s*([0-9]+)\s*/\s*([0-9]+)", text)
        assert summary,arm
        capacity,demand,usage,h,v,total=summary[-1]
        binned=Counter()
        pattern = r"violation type: (Horizontal|Vertical) congestion\n.*?capacity:(\d+) usage:(\d+) congestion:(\d+)\s+bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)"
        rows = re.findall(pattern, rpt.read_text(), flags=re.S)
        assert rows,arm
        for direction, cap, used, excess,x,y,x1,y1 in rows:
            assert int(used)-int(cap)==int(excess)
            xx,yy=(float(x)+float(x1))/2,(float(y)+float(y1))/2
            binned[(direction,int(math.floor(xx/25)*25),int(math.floor(yy/25)*25))] += int(excess)
        for (direction,x,y),n in sorted(binned.items()):
            tsv.writerow((arm,direction,x,y,n))
        family=arm.split("_")[0]
        typename="ot_s81sl_leaf__"+family
        placed_only=arm.endswith("_pg")
        path=f"/srv/opentallas-scratch2/claude/S81-LEAF-FP/probe/{arm}/"+("" if placed_only else "gen/")+f"{typename}/run"
        def sourced(stage,name,local_file):
            return dict(path=f"{path}/{stage}/asap7/dp_{typename}/base/{name}",
                        sha256=hashlib.sha256(local_file.read_bytes()).hexdigest())
        metadata[arm] = dict(host=("intel1" if placed_only else "epyc13"),scope=("place-DB GRT, clocks excluded" if placed_only else "full flow through GRT"),
            final_log=sourced("logs","5_1_grt.log",og), marker_report=sourced("reports","congestion.rpt",rpt),
            final_log_total_overflow=int(total), report_marker_congestion_sum=sum(binned.values()), report_markers=len(rows),
            top_bins_25um=[dict(direction=k[0],origin_um=k[1:],congestion=n) for k,n in binned.most_common(5)])
summary = {"schema":"opentallas.diecomp.routing_control_evidence.v1",
           "scope":"existing paid classical GRT controls; no prediction and no closure; distinct report and log totals",
           "method":"index GRT markers by center into 25 um bins; sum comment congestion separately by direction", "arms":metadata}
(base/"routing_demand_calibration.json").write_text(json.dumps(summary,indent=2)+"\n")
print(*(f"{k} {a['final_log_total_overflow']} markersum {a['report_marker_congestion_sum']} {a['top_bins_25um'][:1]}" for k,a in metadata.items()),sep="\n")
