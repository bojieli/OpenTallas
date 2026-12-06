"""Exercise the receipt gate with the R pin geometry and synthetic arrivals."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
case = root / 'pin_preflight' / 'fixture'
clock = case / 'out'
tree = case / 'kit' / 'clock' / 'tree.json'
tap_receipt = json.loads((root / 'input/tap_site_receipt.json').read_text())
physical = root / 'pin_preflight/physical_pins.json'
assert len(tap_receipt) == 68
tree.parent.mkdir(parents=True, exist_ok=True)
clock.mkdir(parents=True, exist_ok=True)
tree.write_text(json.dumps({'taps': [
    {'part': 'lep0N', 'tap': port, 'xy': entry['die_xy_um']}
    for port, entry in tap_receipt.items()]}))
fixtures = [tree, clock / 'combo_drt.odb']
fixtures[1].write_text('synthetic ODB for binding test')
source = root.parent / 'reset/kit'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def publish(swap=False):
    for corner in ('TT', 'FF'):
        sample = clock / f'tap_arrivals_{corner}.json'
        spef = clock / f'combo_{corner}.spef'
        rows = [{'port': f't_lep0N__{port}', 'part': 'lep0N', 'xy_um': entry['die_xy_um'],
                 'early_ps': entry['arrivals_ps'][corner] - 25,
                 'late_ps': entry['arrivals_ps'][corner] + 25}
                for port, entry in tap_receipt.items()]
        if swap and corner == 'FF':
            rows[0]['xy_um'], rows[1]['xy_um'] = rows[1]['xy_um'], rows[0]['xy_um']
        sample.write_text(json.dumps({'taps': rows}))
        spef.write_text(f'synthetic {corner} SPEF for binding test')
    records = fixtures + [clock / f for f in ('combo_TT.spef', 'combo_FF.spef',
                                             'tap_arrivals_TT.json', 'tap_arrivals_FF.json')]
    (clock / 'extracted.sha256').write_text(''.join(f'{sha(p)}  {p}\n' for p in records))

args = [sys.executable, '-I', '-B', str(root / 'bind_extracted.py'), 'lep0N',
        str(clock), str(physical), str(fixtures[1]), str(source)]
publish()
subprocess.run([*args, str(case / 'pass')], check=True)
receipt = json.loads((case / 'pass/tap_receipt.json').read_text())
for corner, record in receipt['corners'].items():
    assert len(record['offset_ps']) == 68
    assert record['offset_ps'] == {tap: info['offset_row'][corner]
                                   for tap, info in tap_receipt.items()}
publish(swap=True)
neg = subprocess.run([*args, str(case / 'swapped_sites')], capture_output=True, text=True)
assert neg.returncode != 0 and 'tap arrival at the wrong die site' in neg.stderr, neg.stderr
assert not (case / 'swapped_sites/tap_receipt.json').exists()
print('PASS 68 exact offsets in both corners. FF swapped-site mutant rejected.')
