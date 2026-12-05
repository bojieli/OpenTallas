from pathlib import Path
import hashlib,json,re
k=Path('generated/kv3_pv_v12e')
plan=json.loads(Path('floorplan_expectations.json').read_bytes())
p=k/'macro_place.tcl'
rows={m[1]:(list(map(float,m.group(2,3))),m[4]) for m in re.finditer(r'place_macro -macro_name \{([^}]+)\} -location \{([\d.]+) ([\d.]+)\} -orientation (\S+)',p.read_text())}
pinband=json.loads((k/'pinband_sites.json').read_bytes())
snaps=json.loads((k/'macro_grid_snap.json').read_bytes())
assert not pinband['refused'] and pinband['checked']==16
adjust={r['inst']:r for r in pinband['moved']}
assert len(adjust)==4 and all(x['rows_left']==0 for x in adjust.values())
out=[]
for c in plan['cores']:
    name=c['inst'];xy=c['expected_physical_lower_left_um'].copy()
    if name in adjust:
        r=adjust[name]
        assert c['plan_delta_um']==[0.,0.] and [round(r['x'],6),round(r['y'],6)]==xy
        xy[1]=round(xy[1]+r['dy'],6)
        assert xy[1]==r['y_new']
    assert rows[name]==(xy,c['orient']), name
    out.append(dict(inst=name,orient=c['orient'],expected_physical_lower_left_um=xy))
for r in snaps['macros']:
    assert r['master']=='ot_sram_1r1w_128x256_m1_r2c2'
    name=r['inst'].replace('[',r'\[').replace(']',r'\]')
    assert rows[name]==(r['snapped_um'],r['orient']),name
    out.append(dict(inst=name,orient=r['orient'],expected_physical_lower_left_um=r['snapped_um']))
assert len(rows)==len(out)==23 and {r['inst'] for r in out}==set(rows)
result=dict(scope='Static generated macro positions after native PINBAND and SRAM grid corrections',
            plan_sha256=plan['plan_sha256'],macro_place_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
            outline_um=plan['outline_um'],cores=out,pinband_moves=pinband['moved'],native_sram_snaps=snaps['macros'])
Path('generated_placement_check.json').write_text(json.dumps(result,indent=2)+'\n')
print('CODEX_Y_V12E_MACROS',len(rows),'plan',len(plan['cores']),'pinband',len(adjust),'SRAMs',len(snaps['macros']))
