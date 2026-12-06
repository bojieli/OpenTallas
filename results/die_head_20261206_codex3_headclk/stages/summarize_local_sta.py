"""Collect the three true-RCX clock sensitivity STA records."""
import json
from pathlib import Path
import sys

out = Path(sys.argv[1])
samples = {}
for slew in (30, 120, 300):
    path = out / f'slew{slew}/signoff/signoff.json'
    record = json.loads(path.read_text())
    tt, ff = (record['corners'][k] for k in ('tt', 'ff'))
    if not all(c['done'] and c['rc'] == 0 and c['parasitics'] == 'spef' for c in (tt, ff)):
        raise ValueError(f'Incomplete extracted STA at {slew} ps')
    census = ff['std_min_start']
    if census['trunc'] != 0 or census['err'] != 0:
        raise ValueError(f'Incomplete internal FF hold census at {slew} ps')
    samples[slew] = {
        'tt_setup_wns_ps': record['checks']['setup_tt']['wns_ps'],
        'ff_internal_hold_violators': census['core_n'],
        'ff_internal_hold_wns_capped_at_zero_ps': census['core_wns'],
        'source': str(path),
    }
report = {
    'scope': 'EXTRACTED partition and ck_b284 local clock region',
    'samples_by_entry_slew_ps': samples,
    'worst_tt_setup_wns_ps': min(s['tt_setup_wns_ps'] for s in samples.values()),
    'worst_ff_internal_hold_wns_capped_at_zero_ps': min(
        s['ff_internal_hold_wns_capped_at_zero_ps'] for s in samples.values()
    ),
}
receipt = out / 'sensitivity.json.pending'
receipt.write_text(json.dumps(report, indent=2) + '\n')
receipt.replace(out / 'sensitivity.json')
print(json.dumps(report))
