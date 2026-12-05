import gzip
import json
import re
from pathlib import Path

p = Path(__file__).resolve().parent
initial = gzip.decompress((p/'initial_violators.tsv.gz').read_bytes()).decode().splitlines()
nine = (p/'nine_violators.tsv').read_text().splitlines()
assert (len(initial), len(nine)) == (2443, 9)
assert all('u_u_e13e.u_view/' not in row.split('\t')[1] and 'u_u_e13w.u_view/' not in row.split('\t')[1] for row in initial+nine)
assert not (p/'final_violators.tsv').read_text()
for case, expected in [('endpoint_eco', (-1.01,9)), ('residual_eco', (0.,0))]:
    ff = (p/f'{case}_ff.log').read_text()
    tt = (p/f'{case}_tt.log').read_text()
    assert (float(re.search(r'^SO STD_WNS_MIN (\S+)',ff,re.M)[1]),int(re.search(r'^SO STD_NVIOL_MIN (\d+)',ff,re.M)[1])) == expected
    assert 'SO STD_WNS_MAX 54.03' in tt and 'SO STD_NVIOL_MAX 0' in tt
    assert 'CODEX_TARGETED_LEGAL' in (p/f'{case}.log').read_text()
native = (p/'native_violators.tsv').read_text().splitlines()
assert len(native) == 326 and all('/' not in row.split('\t')[1] for row in native)
assert 'SO SDC_WNS_MIN -98.05' in (p/'residual_eco_ff.log').read_text()
assert json.loads((p/'result.json').read_text()) == dict(old_iterms_checked=815062,bterms_checked=1576,added_noninverting_buffers=2792,added_supply_connections=5584,connectivity_mismatches=0)
assert json.loads((p/'resume.json').read_text())['start_odb_sha256'] == (p/'odb.sha256').read_text().split()[0]
print('Legal FF placement hold 0.00 ps / 0 in standard frame, TT +54.03 ps; native external-output debt retained in evidence.')
