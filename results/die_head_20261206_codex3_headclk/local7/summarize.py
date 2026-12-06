"""Summarize sensitivity of measured local tap offsets to entry slew."""
import hashlib
import json
import subprocess
import math
from pathlib import Path
from statistics import median

subprocess.run(['sha256sum', '--quiet', '-c', 'local_extracted.sha256'], check=True)
spef_sha256 = {}
for corner in ('TT', 'FF'):
    for slew in (30, 120, 300):
        path = Path(f'combo_{corner}-{slew}.spef')
        with path.open('rb') as stream:
            spef_sha256[path.name] = hashlib.file_digest(stream, 'sha256').hexdigest()

ranges = {}
for corner in ('TT', 'FF'):
    samples = {}
    for slew in (30, 120, 300):
        sample = json.loads(Path(f'tap_arrivals_{corner}-{slew}.json').read_text())
        parts = {}
        seen = set()
        for row in sample['taps']:
            port = row['port']
            if port in seen:
                raise ValueError(f'duplicate tap {port}')
            seen.add(port)
            value = (row['early_ps'] + row['late_ps']) / 2
            if not math.isfinite(value):
                raise ValueError(f'invalid tap arrival {port}')
            parts.setdefault(row['part'], {})[port] = (value, row['xy_um'])
        if {part: len(rows) for part, rows in parts.items()} != {'lep0N': 68, 'lep0N_h': 152}:
            raise ValueError('unexpected local tap coverage')
        samples[slew] = parts
    ranges[corner] = {}
    for part, nominal in samples[120].items():
        offsets = {}
        for slew, parts in samples.items():
            rows = parts[part]
            if {port: row[1] for port, row in rows.items()} != {port: row[1] for port, row in nominal.items()}:
                raise ValueError(f'{corner} {part}: tap names or sites change with slew')
            reference = median(row[0] for port, row in rows.items()
                               if not port.removeprefix(f't_{part}__').startswith('clk_c'))
            offsets[slew] = {port: row[0] - reference for port, row in rows.items()}
        drift = max(abs(off[port] - offsets[120][port])
                    for slew, off in offsets.items() if slew != 120 for port in nominal)
        ranges[corner][part] = {
            'tap_count': len(nominal),
            'centered_offset_min_ps_at_120_ps_slew': min(offsets[120].values()),
            'centered_offset_max_ps_at_120_ps_slew': max(offsets[120].values()),
            'max_offset_change_ps_from_120_ps_slew': drift,
        }
result = {'scope': 'local extracted R/H clock fixture rooted at ck_b284',
          'entry_slew_ps': [30, 120, 300], 'corners': ranges,
          'spef_sha256': spef_sha256}
pending = Path('local_summary.json.pending')
pending.write_text(json.dumps(result, indent=2) + '\n')
pending.replace('local_summary.json')
print(json.dumps(result))
