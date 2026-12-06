"""Trace each changed inter-partition bit through the loaded binder, then reprice actual R8 landing members."""
import collections
import functools
import json
from pathlib import Path
import sys

sys.path.insert(0, '/rt/tools/die_plan')
import r8
out=Path('/out')
ref=out/'ref'
data=ref/'bind'
old=json.loads((data/'r8_derived.json').read_bytes())
group=json.loads((data/'bus_groups.json').read_bytes())
lat=json.loads((data/'bind_latency.json').read_bytes())
plan=json.loads(Path('/private/priced.json').read_bytes())
reference=json.loads((ref/'ROW-READY.json').read_bytes())
assert reference['base']['sha256']=='5974a7f6a57773dd911f1169c9432520e3086d03ce51831f7c45f1ce25f75971'
bus={b['lane']:b for b in lat['buses'] if b.get('lane')}
prices=plan['latency']['lanes']
costs={k:prices[k]['cycles']-b['plan_cycles'] for k,b in bus.items() if k in prices}
assert {k:v for k,v in costs.items() if v}=={'L2393':1}
from_bit=collections.defaultdict(set)
for lane,b in bus.items():
    for i,src in enumerate(b['source_bits']):
        if src[0]=='forward':
            from_bit[src[1],src[2]].add((lane,i))
todo=[('L2393',i) for i in range(bus['L2393']['width'])]
marked=set(todo)
while todo:
    for key in from_bit[todo.pop()]:
        if key not in marked:
            todo.append(key)
            marked.add(key)
affected=sorted({l for l,i in marked})
@functools.cache
def origin(l,i):
    s=bus[l]['source_bits'][i]
    if s[0]=='forward':return origin(s[1],s[2])
    assert s[0]=='leaf',s
    return '.'.join(s[1:3]),s[3]
arrivals=collections.defaultdict(dict)
for l in affected:
    per_lane=arrivals[l]
    for i in range(bus[l]['width']):
        key=origin(l,i)
        bit=(l,i) in marked
        assert key not in per_lane or per_lane[key]==bit,(l,key)
        per_lane[key]=bit
r8.configure(old['exempt'],old['landed']['rx'],old['landed']['window'],old['landed']['stage_cycles'],old['landed']['over_margin'])
base,_=r8.solve(group,plan,old['replica'],old['bus'])
base={r['id']:r for r in base}
arch={r['id']:r for r in old['members']}
assert set(base)==set(arch)
assert all(base[k]['pad']==arch[k]['pad'] and base[k]['landed']==arch[k]['landed'] for k in base)
hits=[];partial=[]
def bits(ranges):
    return [v for a,z in ranges for v in range(a,z+1)]
for g in group['landing']:
    for m in g['members']:
        l=m.get('lane')
        if l not in arrivals:continue
        bset=bits(m['source_bits'])
        shifts={arrivals[l].get((m['source'],i)) for i in bset}
        assert None not in shifts,(l,m['source'],bset[:2])
        if shifts=={False}:continue
        if shifts!={True}:
            partial.append((g['sink'],l,m['sink_port'],m['source'],m['source_bits'],m['sink_bits']))
            continue
        hits.append(r8.mkey(g,m))
        m['bound_stages']+=1;m['landed_stages']+=1
assert not partial,partial
trial,_=r8.solve(group,plan,old['replica'],old['bus'])
change=[]
for n in trial:
    a=base[n['id']]
    if (a['pad'],a['landed'],a['bound'])==(n['pad'],n['landed'],n['bound']):continue
    nc=sum(z-x+1 for x,z in n['sink_bits'])
    change.append(dict(id=n['id'],sink=n['sink'],part=n['sink_part'],lane=n.get('lane'),bits=nc,old_pad=a['pad'],new_pad=n['pad'],old_bound=a['bound'],new_bound=n['bound'],old_arrival=a['landed'],new_arrival=n['landed']))
def nbits(rows,fn):
    return sum(r['bits'] for r in rows if fn(r))
totals=dict(landing_members_before=len(base),retimed_landing_members=len(hits),retimed_sink_pins=nbits(change,lambda r:r['new_bound']!=r['old_bound']),landing_pad_changes_bits=nbits(change,lambda r:r['new_pad']!=r['old_pad']),increased_pad_bits=nbits(change,lambda r:r['new_pad']>r['old_pad']),decreased_pad_bits=nbits(change,lambda r:r['new_pad']<r['old_pad']),final_arrival_changes_bits=nbits(change,lambda r:r['new_arrival']!=r['old_arrival']),total_pad_ff_delta=sum((r['new_pad']-r['old_pad'])*r['bits'] for r in change))
result=dict(source='Geometry-only v12e as-built binder, identical baseline compiler cycles on every common bus. Full derived R8 baseline reproduced exactly before applying one west cycle. Connectivity propagated through per-bit forward entries.',r8_baseline=old['bus_groups_digest'],native_replica=old['replica'],native_grouping=old['bus'],lanes={l:dict(total=bus[l]['width'],changed=sum(ln==l for ln,i in marked)) for l in affected},summary=totals,changed=change)
(out/'peers.json').write_text(json.dumps(result,indent=2)+'\n')
print('R8_PEERS',result['lanes'],totals,flush=True)
