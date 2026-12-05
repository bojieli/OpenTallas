"""Check global overflow and detailed-router access independently."""
import json,re
from pathlib import Path
d=Path(__file__).resolve().parent
assert json.loads((d/'m5_access/corridors.json').read_text())['exposed_um2']==0
grt=(d/'grt_m5/run.job').read_text()
assert 'Routed nets: 133451' in grt
assert re.search(r'^Total\s+[\d ]+[\d.]+%\s+1 /\s*9 / 1671$',grt,re.M)
for path,e,w in [('pa_stock/pa.job','clk_c0','clk_c0'),('drt_access/run.job','clk_c0','so_row[11]'),('pin_access_v1/pa.job','clk_c2','prow[4]')]:
    log=(d/path).read_text()
    for side,pin in [('e',e),('w',w)]:
        assert f'[ERROR DRT-0073] No access point for u_bound.u_u_e13{side}.u_view/{pin} ' in log
    assert 'exit 1' in log
geo=json.loads((d/'pin_access_v1/landing.json').read_text())
assert geo['nets']==847 and all(x['foreign_metal_exposed_um2']==0 for x in geo['layers'].values())
print('PASS: independent stock and edited pin access failures, actual material ownership and GRT overflow')
