import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / 'tools'))
from trial_tap_arrivals import export

tree, raw, corner, out = sys.argv[1:]
full = json.loads(Path(tree).read_text())
parents = full['parent_of']
full['taps'] = [tap for tap in full['taps'] if tap['part'] in {'lep0N', 'lep0N_h'}]
drivers = json.loads((Path(out).parent / 'drivers.json').read_text())
entry = 'b284'
core = set()
full['node_buf']['0'] = entry
for tap in full['taps']:
    tap['driver'] = drivers[tap['port']]
    cell = tap['driver']
    while cell not in core:
        core.add(cell)
        if cell == entry:
            break
        cell = parents[cell]
full['parent_of'] = {cell: parent for cell, parent in parents.items() if cell in core and cell != entry}
subset = Path(out).parent / f'tree_subset_{corner}.json'
subset.write_text(json.dumps(full))
result, missing = export(subset, raw, corner, physical_paths=True)
if missing:
    raise ValueError(f'{corner}: {missing} clock samples missing from the regional extraction')
result['taps'] = [r for r in result['taps'] if r['part'] in {'lep0N', 'lep0N_h'}]
if len(result['taps']) != 220:
    raise ValueError(f'{corner}: expected 220 local taps, got {len(result["taps"])}')
for row in result['taps']:
    for key in ('late_ps', 'early_ps', 'fall_late_ps', 'fall_early_ps'):
        if key not in row or not math.isfinite(row[key]) or abs(row[key]) > 1e6:
            raise ValueError(f'{corner}: invalid arrival {row["port"]} {key}')
result['source'] = (f'{raw} (regional clock-only detailed route, OpenRCX SPEF, '
                    f'OpenSTA {corner}, local stimulus at ck_b284/A)')
Path(out).write_text(json.dumps(result))
print(corner, len(result['taps']), 'regional clock taps measured')
