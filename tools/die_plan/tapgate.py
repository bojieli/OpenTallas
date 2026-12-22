#!/usr/bin/env python3
"""tapgate.py tapodb.json : verdict of the chain-db tap check (tapcheck_odb.py).  PASS only if EVERY die clock tap is connected (its bterm and the instance terminal on the same net) AND overlaps the
terminal geometry, and no clock/landing terminal of an instance sits on no net; reset/start terminals on no net are listed (they are not tap failures: reset/START pass nets) but a non-empty list also FAILS.
Missing json / unreadable = FAIL."""
import json, sys
try: d = json.load(open(sys.argv[1]))
except Exception as e: print('TAPGATE FAIL unreadable', e); sys.exit(1)
bad = []; taps = conn = ovl = 0
for mn, c in d['taps'].items():
    taps += c.get('taps', 0); conn += c.get('connected_same_net', 0); ovl += c.get('geom_overlap', 0)
    if c.get('taps', 0) != c.get('connected_same_net', 0) or c.get('taps', 0) != c.get('geom_overlap', 0): bad.append(f"{mn}: taps {c.get('taps',0)} connected {c.get('connected_same_net',0)} overlap {c.get('geom_overlap',0)} no_instance {c.get('no_instance',0)} no_terminal {c.get('no_such_terminal',0)}")
for mn, c in d['unconnected'].items():
    for k, v in c.items():
        if k.endswith('_on_no_net') and v: bad.append(f'{mn}: {k} {v} of {c.get(k[:-len("_on_no_net")] + "_pins")}')
print(f'TAPGATE taps {taps} connected {conn} geometry_overlap {ovl}'); [print('TAPGATE_BAD', b) for b in bad[:60]]
print('TAPGATE', 'PASS' if not bad and taps else 'FAIL'); sys.exit(0 if not bad and taps else 1)
