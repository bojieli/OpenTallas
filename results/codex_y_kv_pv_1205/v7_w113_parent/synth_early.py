from pathlib import Path
import json,shutil,sys
p=Path.cwd();k=p/'synth-early';k.mkdir(exist_ok=True)
seed=Path(sys.argv[1])
for n in json.loads((seed/'.kw_inputs.json').read_bytes())['files']:
 t=k/n;t.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(seed/n,t)
for n in ['rtl','nomcap','macros']:shutil.copytree(seed/n,k/n,dirs_exist_ok=True)
shutil.copy2(p/'rtl-early/kv3_pv_v7_part_bound.sv',k/'rtl')
shutil.copy2(p/'rtl-early/kv3_pv_v7_part.sv',k/'rtl')
v=(p/'explicit-model/view').resolve();mod=v.name
for patt in ('*.lef','*.lib'):
 for f in v.glob(patt):shutil.copy2(f,k/'macros')
cfg=k/'config.mk';lines=cfg.read_text().splitlines()
for var,end in [('TC_LIB_FILES','_tt.lib'),('BC_LIB_FILES','_ff.lib'),('ADDITIONAL_LEFS','.lef'),('ADDITIONAL_LIBS','_tt.lib')]:
 ix,=[i for i,l in enumerate(lines) if l.startswith('export '+var+' = ')]
 lines[ix]+=' /work/macros/'+mod+end
cfg.write_text('\n'.join(lines)+'\n')
for n in ['adder_map_dontuse.v','abc_kit.script']:shutil.copy2(seed/n,k/n)
