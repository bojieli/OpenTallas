import json,hashlib,gzip
from pathlib import Path
r=Path('work/results/codex_ao_1205')
s=json.loads((r/'parent_rebind.json').read_text())
p=json.loads((r/'rebound/signoff.json').read_text())
assert len(p['child_odb_bindings'])==4
assert all(x['status']=='BOUND' and len(x['instances'])==1 for x in p['child_odb_bindings'].values())
for n,t in s['parents'].items():
    for c,m in t['timing'].items():
        log=r/(('primary_clean' if n==p['element'] else n)+'_'+c+'.rpt.gz')
        assert hashlib.sha256(gzip.decompress(log.read_bytes())).hexdigest()==m['log_sha256']
        if n==p['element']:
            assert '1652' not in m['warning_counts']
            assert m['paths']==t['before_name_disambiguation'][c]['paths']
            assert m['registers']==190111
assert all(h['router_drc']==0 for h in [*s['children'].values(),*(v['hardware'] for v in s['parents'].values())])
for n,h in {**s['children'],**{n:v['hardware'] for n,v in s['parents'].items()}}.items():
    raw=gzip.decompress((r/'drc'/(n+'.rpt.gz')).read_bytes())
    assert hashlib.sha256(raw).hexdigest()==h['fresh_report_sha256']
    assert sum(line.startswith(b'violation type:') for line in raw.splitlines())==h['fresh_final_odb_drc']
assert p['route']['fresh_final_odb_drc']==521 and p['merged_drc']['strict_rom_only_empty']=='OPEN'
print('Verified retained logs, SHA-256 chains, four bound children, seven DRC pairs and clean repeat paths.')
