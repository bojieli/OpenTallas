from pathlib import Path
import hashlib,json
g=Path('/srv/opentallas-scratch2/claude/PV-CONG/gate_v12e_g')
r=json.loads((g/'ROW-READY.json').read_bytes())
def load(path, sha):
    data=path.read_bytes()
    assert hashlib.sha256(data).hexdigest()==sha
    return json.loads(data)['partition_types']['kv3_pv_v12e']
a=load(Path('source')/r['base']['path'],r['base']['sha256'])
b=load(g/'plan.json',r['plan']['sha256'])
before={c['inst']:c for c in a['hard_cores']}
assert a['outline_um']==b['outline_um']
rows=[]
for c in b['hard_cores']:
    o=before[c['inst']]
    d=[round(v-u,6) for u,v in zip(o['origin_um'],c['origin_um'])]
    t=c.get('track_offset_um',[0,0])
    xy=[round(v+w,6) for v,w in zip(c['origin_um'],t)]
    assert o['orient']==c['orient'] and o['physical_inst']==c['physical_inst']
    rows.append(dict(inst=c['physical_inst'],orient=c['orient'],plan_delta_um=d,expected_physical_lower_left_um=xy))
assert len(rows)==16 and sum(row['plan_delta_um']==[-34.56,0] for row in rows)==6
Path('floorplan_expectations.json').write_text(json.dumps(dict(plan_sha256=r['plan']['sha256'],base_sha256=r['base']['sha256'],outline_um=b['outline_um'],cores=rows),indent=2)+'\n')
