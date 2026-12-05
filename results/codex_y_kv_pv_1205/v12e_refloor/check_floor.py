from pathlib import Path
import json
import odb
root=Path('/work')
plan=json.loads((root/'generated_placement_check.json').read_bytes())
db=odb.dbDatabase.create()
r=root/'generated/kv3_pv_v12e/run/results/asap7/dp_kv3_pv_v12e/base/2_floorplan.odb'
odb.read_db(db,str(r))
block=db.getChip().getBlock()
units=block.getDbUnitsPerMicron()
rows=[]
for ex in plan['cores']:
    inst=block.findInst(ex['inst'])
    assert inst is not None, ex['inst']
    bbox=inst.getBBox()
    xy=[bbox.xMin(),bbox.yMin()]
    expect=[round(n*units) for n in ex['expected_physical_lower_left_um']]
    orient=str(inst.getOrient())
    rows.append(dict(inst=inst.getName(),xy_dbu=xy,orient=orient,expected_dbu=expect,ok=xy==expect and orient==ex['orient']))
die=block.getDieArea()
dimensions=[die.dx()/units,die.dy()/units]
out=dict(plan_sha256=plan['plan_sha256'],dbu_per_um=units,die_um=dimensions,rows=rows,match=sum(x['ok'] for x in rows))
(root/'floorplan_measured.json').write_text(json.dumps(out,indent=2)+'\n')
assert out['match']==len(rows) and dimensions==plan['outline_um'], out
print('CODEX_Y_V12E_FLOOR',out['match'],dimensions,flush=True)
