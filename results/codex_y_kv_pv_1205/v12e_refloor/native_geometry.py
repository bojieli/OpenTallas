from pathlib import Path
import json,sys
root=Path.cwd()
rt=Path('/srv/opentallas-scratch3/claude/rt-data/193e964c8e2d/tools/die_plan')
sys.path.insert(0,str(rt))
import kit_dly_ram as dram,kit_contract as contract
kit=root/'generated/kv3_pv_v12e'
q=contract._MacroPlan(kit,root/'source/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_CODEX_Y_PV12.json',directory=False)
t=q.type_entry.copy()
receipt=json.loads((kit/'dly_ram.json').read_bytes())
assert dram.cfg_of(t) is not None
chips=[c for doc in receipt['files'].values() for c in doc['rams']]
rows=dram.macros_of(chips)
expect=json.loads((root/'generated_placement_check.json').read_bytes())
snap={r['inst']:r for r in expect['native_sram_snaps']}
physical=contract._lef_sizes(kit,contract._mk(kit))[dram.MACRO]
add=[]
for name,master,lef,lib,x,y,orient in rows:
    a=snap[name]
    assert master==a['master'] and orient==a['orient'] and [x,y]==a['plan_um']
    add.append(dict(inst=name,module=master,outline_um=list(physical),origin_um=[x,y],orient=orient,lef=lef,lib=lib))
assert len(set(x['inst'] for x in add))==len(add)==len(snap)==7
t['contents']=list(t['contents'])+add
q.type_entry=t
out={'scope':'Read-only geometry measurement with seven generated SRAM instances resolved from dly_ram.json and verified against macro_grid_snap.json. Original plan and original preflight are preserved.','plan_sha256':expect['plan_sha256'],'plan_cores':16,'generated_srams':len(add),'sram_planner_size_um':list(dram.MACRO_UM),'staged_lef_size_um':list(physical)}
sites=[];boxes,err=contract.macro_boxes(kit,q,sites_out=sites)
assert not err and len(sites)==len(boxes)==23,err
for probe in (contract.macro_channels,contract.clock_entry_clear,contract.macro_pin_grid):
    errs,info=probe(kit,q)
    out[probe.__name__]=dict(errors=errs,info=info)
    print(probe.__name__,len(errs),str(errs[:4])[:590],flush=True)
(root/'macro_geometry_all23.json').write_text(json.dumps(out,indent=2)+'\n')
