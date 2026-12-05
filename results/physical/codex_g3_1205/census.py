"""Count worst reported path per failing endpoint, grouped by start/end hierarchy."""
import argparse
import collections
import json
import re
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("directory", type=Path)
args = ap.parse_args()

def family(pin):
    pin = pin.removeprefix("u_bound.").split("$")[0]
    return re.sub(r"\[\d+\]|\d+", "#", pin)

report = {}
for corner, threshold in [("TT", -42), ("FF", 0)]:
    records = {}
    for line in (args.directory / f"negative_{corner}.tsv").read_text().splitlines():
        a, b, raw = line.split("\t")
        slack = float(raw)
        if slack < threshold and (b not in records or slack < records[b][0]):
            records[b] = (slack, a)
    groups = collections.defaultdict(list)
    for b, (s, a) in records.items():
        groups[(family(a), family(b))].append(s)
    report[corner] = dict(endpoints=len(records), worst_ps=min((v[0] for v in records.values()),default=None),
                          classes=[dict(start=a,end=b,endpoints=len(vals),worst_ps=min(vals)) for (a,b),vals in
                                   sorted(groups.items(),key=lambda item:(-len(item[1]),item[0]))])
print(json.dumps(report, indent=2))
