"""Verify the installed wing view, source ownership, full material audit and router PA."""
from pathlib import Path
import gzip,hashlib,json,re
p=Path(__file__).resolve().parent
refs={Path(path).name:sha for sha,path in (line.split() for line in (p/'source.sha256').read_text().splitlines())}
for filename,ref in [('armC_access.lef.gz','armC_corridors.lef'),('segments.json.gz','segments.json')]:
    assert hashlib.sha256(gzip.decompress((p/filename).read_bytes())).hexdigest()==refs[ref]
audit=json.loads((p/'independent_audit.json').read_text())
assert set(audit)=={f'M{i}' for i in range(2,8)}
assert all(x['foreign_metal_um2']==x['new_pin_overlap_um2']==0 for x in audit.values())
pa=(p/'pa.log').read_text()
for key,val in [('scanned instances',226744),('stdCellPinNoAp',0),('macroNoAp',0),('macroValidViaAp',117815),('macroValidPlanarAp',134433)]:
    assert re.search(r'^#'+key+r'\s*=\s*'+str(val)+r'$',pa,re.M)
assert 'Complete 13815 pins.' in pa and 'CODEX_PIN_ACCESS_COMPLETED' in pa and 'exit 0' in pa and 'DRT-0073' not in pa
assert 'PRE_TT_REBIND_PASS 226823 5382' in (p/'checkpoint_rebind.log').read_text()
print('PASS: exact armC source conductor correspondence, independent merged GDS and full-column pin access')
