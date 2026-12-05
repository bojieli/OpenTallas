"""Summarize a completed changed route using full precision and both clock corners."""
import csv
import json
import math
from pathlib import Path
import re
import sys

def measure(root):
    route = (root / "route.log").read_text()
    if "CAPSKEW_ROUTE_DONE" not in route or not re.search(r"^CAPSKEW_UNROUTED 0$", route, re.M):
        raise ValueError("detailed route or connectivity check incomplete")
    if (root / "unrouted.txt").read_bytes():
        raise ValueError("unrouted nets")
    for name in ("5_2_route.odb", "6_final.odb", "6_final.spef", "6_final.def", "6_final.v"):
        if not (root / name).stat().st_size:
            raise ValueError(f"empty export {name}")
    metrics = json.loads((root / "5_2_route.json").read_text())
    drc = metrics["detailedroute__route__drc_errors"]
    if type(drc) is not int or drc < 0:
        raise ValueError(f"invalid router count {drc}")
    result = {"router_drc": drc}
    for corner, sense, limit in [("tt","MAX",-42),("ff","MIN",0)]:
        log = (root / f"{corner}.log").read_text()
        periods = dict(re.findall(r"^SO PERIOD (\S+) (\S+)", log, re.M))
        if any(float(periods[k]) != 833 for k in ("clk","vclk","io_pma_rck")):
            raise ValueError(f"{corner} period")
        raw, = re.findall(rf"^SO STD_WNS_{sense} (\S+)",log,re.M)
        src = root / f"census_{corner}"
        with (src / "paths.tsv").open() as f:
            rows = list(csv.DictReader(f,delimiter="\t"))
        with (src / "top100.tsv").open() as f:
            top = list(csv.DictReader(f,delimiter="\t"))
        slacks = [float(row["slack_ps"]) for row in rows]
        if not slacks or not all(map(math.isfinite, slacks)):
            raise ValueError(f"{corner} nonfinite or empty timing data")
        worst = min(slacks)
        worstpath = top[0]
        if (len(top)!=100 or
                abs(worst-float(raw))>0.011 or worst!=float(worstpath["slack_ps"])):
            raise ValueError(f"{corner} census or STA reconciliation error")
        result[corner] = {"wns_ps":worst, "below_limit":sum(v<limit for v in slacks),
                          "rows":len(rows),"worst_start":worstpath["startpoint"],"worst_end":worstpath["endpoint"]}
    result["timing_met"] = result["tt"]["below_limit"] == result["ff"]["below_limit"] == 0
    result["timing_and_router_drc_met"] = result["timing_met"] and drc == 0
    return result

if __name__ == "__main__":
    print(json.dumps(measure(Path(sys.argv[1])), indent=2))
