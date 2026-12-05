import gzip
import hashlib
import json
from pathlib import Path

here = Path(__file__).resolve().parent
r = json.loads((here / 'resume.json').read_text())
old = gzip.decompress((here.parent / 'qualified/armC_access.lef.gz').read_bytes())
assert hashlib.sha256(old).hexdigest() == r['previous_view_sha256']
patch = (here / 'access.patch').read_text().splitlines(keepends=True)
added = [line[1:] for line in patch if line.startswith('+ ') ]
assert len(added) == 5 and not any(line.startswith('- ') for line in patch)
prefix, obs = old.decode().split('  OBS\n', 1)
before = '    LAYER M6 ;\n'
assert obs.count(before) == 1
fixed = (prefix + '  OBS\n' + obs.replace(before, before + ''.join(added))).encode()
assert hashlib.sha256(fixed).hexdigest() == r['view_sha256']
audit = json.loads((here / 'independent_audit.json').read_text())
assert all(row['foreign_metal_um2'] == row['new_pin_overlap_um2'] == 0 for row in audit.values())
assert json.loads((here / 'preflight.json').read_text())['verdict'] == 'PASS'
print('Corrected armC LEF reconstructs exactly, five M6 obstructions added, column preflight passed.')
