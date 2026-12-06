"""Price all affected lanes, generate their compiler programming and materialize the extra native data+epoch station."""
import hashlib,json,sys,re
from pathlib import Path
d=Path(sys.argv[2]).resolve()
base=Path(sys.argv[1]);src=Path(__file__).resolve().parents[4]/"tools/die_plan";sys.path.insert(0,str(src))
import schema,gen,istation_respace,kit_istations
before=json.loads(base.read_bytes());after=json.loads((d/'bankplan.json').read_bytes())
P=schema.Plan(before,base);N=schema.Plan(after,d/'bankplan.json')
delta=istation_respace.reprice(before,after)
assert delta and set(delta.values())=={1},delta
T,s,p=gen.write_latency(after,d/'program')
old=gen.latency_table(P);diff={}
for lid in T:
    a,z=old[lid],T[lid]
    changes={k:[a.get(k),z.get(k)] for k in ('cycles','fixed','natural','pad','word_cycles') if a.get(k)!=z.get(k)}
    if changes:diff[lid]=changes
for key,inc in delta.items():
    assert T[key]['fixed']==old[key]['fixed']+inc
after.setdefault('latency',{})['lanes']=T
(d/'priced.json').write_text(json.dumps(after,separators=(',',':')))
rr={k:dict(src=N.ports[N.lanes[k]['ports'][0]]['src'],dst=N.ports[N.lanes[k]['ports'][-1]]['dst'],changes=v) for k,v in diff.items()}
r={'fixed_updates':delta,'affected_compiler_lanes':rr,'sv_sha256':hashlib.sha256(s.read_bytes()).hexdigest(),
'compiler_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
(d/'program-receipt.json').write_text(json.dumps(r,indent=2))
print('PROGRAM',r,flush=True)
bound=d/'rtl/kv3_pv_v2_part_bound.sv'
data=bound.read_bytes();(d/'before.sv').write_bytes(data)
kit_istations.main([str(d/'priced.json'),'kv3_pv_v2',str(d/'rtl'),'--apply'])
text=bound.read_text()
name='o_vport_W_N_vo'
for idx in range(4):
    line=next(l for l in text.splitlines() if f' u_ist_{name}_{idx} (' in l)
    assert f'.W(671)' in line
    if idx:assert f'.d({name}_is{idx-1}_q)' in line and f'.ea({name}_is{idx-1}_eq)' in line
    assert f'.q({name}_is{idx}_q)' in line and f'.eq({name}_is{idx}_eq)' in line
face=next(l for l in text.splitlines() if f' u_bout_{name} (' in l)
assert f'.d({name}_is3_q)' in face and f'.ea({name}_is3_eq)' in face and f'.eq({name}[671])' in face
r['west_new_stations']=4
r['rtl_before_sha256']=hashlib.sha256(data).hexdigest()
r['rtl_after_sha256']=hashlib.sha256(bound.read_bytes()).hexdigest()
r['new_registers_per_v2']=672
(d/'program-receipt.json').write_text(json.dumps(r,indent=2))
print('MATERIALIZED production west bus 671 data registers and epoch. RTL and compiler costs recorded.',flush=True)
