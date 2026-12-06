"""Export the real tap samples taken from the routed combo RCX database."""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'tools'))
from trial_tap_arrivals import export

tree, raw, corner, output = sys.argv[1:]
result, missing = export(tree, raw, corner, physical_paths=True)
if missing:
    raise ValueError(f'{corner}: missing {missing} measured clock taps')
for tap in result['taps']:
    for key in ('late_ps', 'early_ps', 'slew_ps', 'fall_late_ps', 'fall_early_ps'):
        value = tap.get(key)
        if value is None or not math.isfinite(value) or abs(value) > 1e6:
            raise ValueError(f'{corner}: invalid {key} for {tap["port"]}: {value}')
result['source'] = f'{raw} (detailed-routed combo ODB, OpenRCX SPEF, OpenSTA {corner})'
Path(output).write_text(json.dumps(result))
print(corner, len(result['taps']), 'physical clock taps measured with finite both-edge timing')
