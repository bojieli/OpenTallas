"""Select wire arcs on failing setup paths using OpenSTA's incident pin delays."""
from pathlib import Path
import re

source = Path(__file__).parent
edges = {}
pins = re.compile(r'^\s*([\d.]+)\s+([\d.]+)\s+[\d.]+\s+[v^]\s+(\S+) \(')
for path in (source/'input.rpt').read_text().split('Startpoint:')[1:]:
    slack = float(re.search(r'(-?[\d.]+)\s+slack',path)[1])
    if slack >= -38: continue
    for line in path.split('data arrival time',1)[0].splitlines():
        m = pins.match(line)
        if not m: continue
        slew, delay = map(float, m.groups()[:2])
        pin = m[3]
        if '/' not in pin or pin.endswith(('/CLK','/CK')):continue
        if delay >= 30 or (slew >= 115 and delay >= 10):
            edges[pin] = max(delay,edges.get(pin,0))
(source/'edges.tsv').write_text(''.join(f'{p}\t{d}\n' for p,d in sorted(edges.items())))
print('selected',len(edges),'sink arcs')
