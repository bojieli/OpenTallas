"""Reprice registered V sinks while preserving explicit V/command/header arrival ages."""
import collections
import gzip
import hashlib
import json
import os
from pathlib import Path

from trace_r8_peers import out, plan, r8, old, group, change, arch
source=Path('/source')
dst=out/'candidate'
dst.mkdir(exist_ok=True)
asbuilt=json.loads((source/'physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_C3_ROW6.json').read_bytes())
main,summary=r8.write_pads(plan,group,dst,old['replica'],old['bus'])
mmap={r['id']:r for r in json.loads(main.read_bytes())['members']}
test,stats=r8.check(group,plan,{k:r['landed'] for k,r in mmap.items()},old['replica'],old['bus'],strap_pads=asbuilt['land_r8_strap_pads'])
assert not [message for severity,message in test if severity=='ERROR'],test[:5]
extras=asbuilt['land_r8_extra']
table=json.loads((source/extras[-1]).read_bytes())
assert table['kind']=='kv_pv_v_landing'
spec=json.load(gzip.open(source/asbuilt['compose']))
remap={}
for core in spec['cores']:
    if not core['inst'].startswith('native_composite_pv_'):continue
    for pn,pd in core['ports'].items():
        if not pn.endswith('__pv2'):continue
        bits=pd['bits'];idx=pd.get('indices',list(range(pd.get('lo',0),pd.get('lo',0)+len(bits))))
        pairs=set()
        for i,anchors in enumerate(bits):
            for a in [anchors] if isinstance(anchors,dict) else anchors:
                assert a['bit']==idx[i]
                pairs.add((a['member'],a['port']))
        assert len(pairs)==1 and len(idx)==256 and set(idx)==set(range(256)),(pn,pairs,len(idx))
        key=pairs.pop()
        assert key not in remap
        remap[key]=core['inst'],pn
raw=json.load(open(out/'ref/bind/bus_groups.json'))
rawm={r8.mkey(g,m):m for g in raw['landing'] for m in g['members']}
by_id={r['id']:r for r in change};applied={}
for row in table['members']:
    name=remap.get((row['sink'],row['sink_port']))
    if name is None:continue
    k='.'.join(name)+row['id'][row['id'].index('['):]
    v=by_id.get(k)
    if v is None:continue
    assert k not in applied,k
    w=rawm[k];generic=mmap[k]
    assert (row['bound'],row['landed'],row['pad'])==(w['bound_stages'],w['landed_stages'],w['landed_stages']-w['bound_stages']),k
    assert row['pv_v_pad']+arch[k]['pad']==row['pad'],k
    prev=row.copy()
    row['bound']=v['new_bound']
    row['pad']=row['landed']-row['bound']
    row['pv_v_pad']=row['pad']-generic['pad']
    assert row['pad']>=0 and row['pv_v_pad']>=0 and row['landed']==prev['landed']
    applied[k]={'sink':row['sink'],'width':v['bits'],'original':{q:prev[q] for q in ('bound','pad','pv_v_pad','landed')},'candidate':{q:row[q] for q in ('bound','pad','pv_v_pad','landed')}}
assert set(applied)==set(by_id),(set(by_id)-set(applied),set(applied)-set(by_id))
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
table['source_r8_sha256']=hashlib.sha256(json.dumps(json.loads(main.read_bytes()),sort_keys=True).encode()).hexdigest()
table['source_bind']='physical 5974a7f6 baseline binder; forward-bit-specific delta on L2393 applied'
table['summary']['pad_flops_per_member']['V']-=sum(v['width']*(v['original']['pv_v_pad']-v['candidate']['pv_v_pad']) for v in applied.values())
table['summary']['pad_flops_per_member_total']=sum(table['summary']['pad_flops_per_member'].values())
sem=dst/'pv_v_pads_seam_4.json'
sem.write_text(json.dumps(table,indent=1)+'\n')
host=Path(os.environ['DURABLE_CANDIDATE'])
asbuilt['land_r8']=str(host/main.name)
asbuilt['land_r8_extra'][-1]=str(host/sem.name)
(dst/'asbuilt_seam_4.json').write_text(json.dumps(asbuilt,indent=2)+'\n')
result=dict(base_lane='L2393',main_r8_sha256=digest(main),semantic_r8_sha256=digest(sem),main_r8_errors=sum(s=='ERROR' for s,m in test),compensated_members=len(applied),total_compensated_landing_pins=sum(v['width'] for v in applied.values()),pins_whose_pad_is_shortened=sum(v['width'] for v in applied.values() if v['candidate']['pad']<v['original']['pad']),additional_fabric_source_flops=672,unchanged_terminal_arrivals=sum(v['width'] for v in applied.values() if v['candidate']['landed']==v['original']['landed']),unadjusted_semantic_landing_members=len(table['members'])-len(applied),minimum_remaining_pad=min(v['candidate']['pad'] for v in applied.values()),maximum_remaining_pad=max(v['candidate']['pad'] for v in applied.values()),members=applied)
(out/'semantic-receipt.json').write_text(json.dumps(result,indent=2)+'\n')
print('SEMANTIC_R8', {k:v for k,v in result.items() if k!='members'},flush=True)
