import json,collections,re,hashlib
from pathlib import Path
import odb
p=Path('/work/run/results/asap7/dp_kv3_pv_v2/base/1_synth.odb')
db=odb.dbDatabase.create();odb.read_db(db,str(p));b=db.getChip().getBlock()
rows=collections.defaultdict(list)
for i in b.getInsts():
    n=i.getName()
    if 'u_ist_o_vport_W_N_vo_' in n and i.getMaster().getName().startswith(('DFF','SDFF')):
        h=re.search(r'u_ist_o_vport_W_N_vo_(\d+)[/.]',n)
        if h:
            m=i.getMaster()
            rows[int(h[1])].append([n,m.getName(),m.getWidth()*m.getHeight()/1e6])
assert set(rows)==set(range(4)) and all(len(g)==672 for g in rows.values()),{k:len(v) for k,v in rows.items()}
for k,rs in rows.items():
    assert sum('eq$_DFF_PN0_' in name for name,_,_ in rs)==1,(k,rs[:5])
digest=hashlib.sha256(p.read_bytes()).hexdigest()
r={'sha256':digest,'west_ff_stages':{k:{'cells':len(v),'masters':collections.Counter(m for _,m,_ in v),'area_um2':round(sum(a for _,_,a in v),6)} for k,v in rows.items()}}
Path('/out/synth-receipt.json').write_text(json.dumps(r,indent=2)+'\n')
print('EXTRA4_SYNTH',r,flush=True)
