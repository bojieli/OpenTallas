import re
from pathlib import Path

base = Path(__file__).resolve().parent
for corner, sense, expected in [('ff', 'min', [38.344, 22.187]), ('tt', 'max', [397.189, 457.584])]:
    log = (base / f'{corner}.log').read_text()
    assert 'HIERARCHY_COMPLETE' in log
    for side, slack in zip(('e', 'w'), expected):
        section = log.split(f'PHYSICAL_SEAM {side} {sense} DATA\n')[1].split('PHYSICAL_SEAM', 1)[0]
        assert float(re.search(r'([-\d.]+)\s+slack \(', section)[1]) == slack
ff = (base / 'parent_ff.log').read_text()
assert 'latency_ps 333.820744 samples 1495 missing 0' in ff
assert 'SO STD_WNS_MIN -47.09' in ff
assert 'OT_TT_SETUP_REPAIR cells 10792 added' in (base / 'repair.log').read_text()
print('Post-CTS legal placement, physical sender and two extracted armC wings verified.')
