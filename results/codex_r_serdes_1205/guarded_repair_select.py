"""Choose mutable nets covering the measured marker sources; prefer edited data nets."""
from collections import Counter
from pathlib import Path
import sys
out = Path(sys.argv[1])
s = out.parent
dirty = set((s/"arm4/ripped.txt").read_text().splitlines())
clock = {line.split("\t")[0] for line in (s/"arm4clk/preserved_clock_nets.tsv").read_text().splitlines()}
entries = (s/"arm4first/5_route_drc.rpt").read_text().split("violation type: ")[1:]
markers = []
for entry in entries:
    line, = [line for line in entry.splitlines() if line.lstrip().startswith("srcs:")]
    nets = {token[4:] for token in line.split() if token.startswith("net:")} - {"VDD", "VSS"}
    if not nets:
        raise ValueError(entry)
    data = nets - clock
    eligible = data or nets
    markers.append((eligible & dirty) or eligible)
chosen = set()
remaining = markers.copy()
while remaining:
    hits = Counter(net for eligible in remaining for net in eligible)
    best = min(hits, key=lambda net: (-hits[net], net))
    chosen.add(best)
    remaining = [eligible for eligible in remaining if best not in eligible]
assert all(m & chosen for m in markers)
(out/"repair_nets.txt").write_text("\n".join(sorted(chosen))+"\n")
print("Markers",len(markers),"selected",len(chosen),"edited",len(chosen & dirty),"protected clocks",len(chosen & clock))
