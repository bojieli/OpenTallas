import json,hashlib,os,sys,shutil
from pathlib import Path
root=Path('/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r5f_pub_1203')
pd=root/'physical/die_plan/qwen_kvsys/plan_of_record'
here=Path.cwd()
sys.path.insert(0,'/srv/opentallas-scratch2/claude/rt/current/tools/die_plan')
import hard_ring_seat as hs, param_wrap, cland_band_fit as cf
seed=Path(sys.argv[1]); tag='kv3_pv_v7'; bus='i_pvw__u_ctl_req_t'; md=here/'explicit-model'
raw=json.loads((seed/'kit_plan.json').read_bytes()); t=raw['partition_types'][tag]
m=json.loads((md/'config.json').read_bytes());m['cells']=json.loads((here.parent/'ring-child-hub/explicit/native_cell_count.json').read_bytes())['stdcells']
(md/'config.json').write_text(json.dumps(m,indent=2)+'\n')
bound=(seed/'rtl'/f'{tag}_part_bound.sv').read_text()
out,rep=hs.run(raw,tag,bound,buses=[bus],drop=(),event='CODEX-Y-113',bases=(pd,root),master_dirs=(md,))
assert len(rep['seated'])==1,rep
p=out['partition_types'][tag]; row=next(h for h in p['hard_cores'] if h.get('inst')=='cl_'+bus)
master=hs.master_dir_entry(md); lc=t['clock']['landing_contract']; band=lc['bands'][bus]
xy=hs.landing_pin(cf,t,lc,bus);w,h=master['outline_um'];W,H=t['outline_um']
obs=cf.obstacles(t,tag,None,None,dict(lc,bands={k:v for k,v in lc['bands'].items() if k!=bus and not v.get('hard_core')}),bus)+hs.station_obstacles(t)
off=.012;shift=lambda a:[round(float(i)-off,6) for i in a]
org=hs.seat(shift(band['rect_um']),w,h,W-off,H-off,[shift(o[:4]) for o in obs],shift(xy))
assert org
actual=[round(i+off,6) for i in org]; row.update(origin_um=org,track_offset_um=[off,off])
tap,why=hs.core_tap_row(master,row['inst'],actual,row['orient'],(pd,root),'CODEX-Y');assert tap,why
taps=p['clock']['taps']; idx=next(i for i,x in enumerate(taps) if x['name']==tap['name']); taps[idx]=tap
assert row['param_wrap']['params']==m['params']
row['param_wrap']['params']=m['params']
new,receipt,sources=param_wrap.wrap_bound(bound,[row]);assert len(receipt)==1 and receipt[0]['cycles_changed']==0
assert next(iter(sources.values()))==(md/(master['module']+'.sv')).read_text()
outdir=here/'rtl';outdir.mkdir(exist_ok=True);(outdir/f'{tag}_part_bound.sv').write_text(new)
listline=next(l for l in (seed/'config.mk').read_text().splitlines() if l.startswith('export VERILOG_FILES = '))
files=[]
for token in listline.split(' = ',1)[1].split():
 name=Path(token).name; src=outdir/name
 if not src.exists():src.symlink_to(seed/'rtl'/name)
 files.append(str(src))
(outdir/'filelist.f').write_text('\n'.join(files)+'\n')
for name in ('bound_reset.json','reset_tree.tcl'):
 if (seed/'rtl'/name).exists() and not (outdir/name).exists():(outdir/name).symlink_to(seed/'rtl'/name)
# Preserve relative data paths of the physical generator while all outputs live in this lane.
project=here/'source';level=project
for seg in ('physical','die_plan','qwen_kvsys','plan_of_record'):
 level.mkdir(exist_ok=True)
 src=root/level.relative_to(project)
 for path in src.iterdir():
  entry=level/path.name
  if path.name!=seg and not entry.exists() and not entry.is_symlink():entry.symlink_to(path)
 level=level/seg
level.mkdir(exist_ok=True)
for path in pd.iterdir():
 entry=level/path.name
 if not entry.exists() and not entry.is_symlink():entry.symlink_to(path)
plan=level/'CODEX_Y_HARD113.json'
plan.write_text(json.dumps(out,separators=(',',':'))+'\n')
(here/'seat_receipt.json').write_text(json.dumps({'source_sha256':hashlib.sha256((seed/'kit_plan.json').read_bytes()).hexdigest(),'plan':str(plan),'module':master['module'],'bind':receipt,'clock_tap':tap,'origin_um':org,'track_offset_um':[off,off],'obstacles':len(obs),'pin_um':xy,'native_cells':row['cells'],'soft_kind':band.get('ring_place'),'ports':243,'view':str(md/'view')},indent=2)+'\n')
print('parent plan',org,tap['name'],tap['xy'],'inputs',len(files),'cells',row['cells'],flush=True)
