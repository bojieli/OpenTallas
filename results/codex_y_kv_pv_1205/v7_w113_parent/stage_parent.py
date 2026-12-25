"""Stage the routed-child v7 variant after verifying the regenerated physical interface."""
from pathlib import Path
import hashlib,json,os,re,shutil,sys
r=Path.cwd();s=Path(sys.argv[1]);g=r/'generated-bound/kv3_pv_v7';k=r/'physical';k.mkdir(exist_ok=True)
mod='kv_cland_w113_ns_541f9_f17280'
def js(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pins(p):return {x['name']:x for x in js(p/'plan_pins.json')['pins']}
old,new=map(pins,(s,g))
assert new.keys()-old.keys()=={'clk_c14'} and all(new.get(n)==v for n,v in old.items())
a,b=[set((p/'macro_place.tcl').read_text().splitlines()) for p in (s,g)]
assert a<=b and b-a=={'place_macro -macro_name {u_bound.u_cland_i_pvw__u_ctl_req_t} -location {371.5320 1477.4520} -orientation MX -exact'}
oldviews={f.name:sha(f) for f in (s/'macros').glob('*') if f.suffix in {'.lib','.lef'}}
newviews={f.name:sha(f) for f in (g/'macros').glob('*') if f.suffix in {'.lib','.lef'}}
for n,h in oldviews.items():assert newviews.get(n)==h,n
assert newviews.keys()-oldviews.keys()=={mod+'.lef',mod+'_tt.lib',mod+'_ff.lib'}
view=r/'explicit-model/view'
for n in newviews.keys()-oldviews.keys():assert sha(view/n)==newviews[n],n
assert js(g/'count_strap_evidence.json')['verification']=='VERIFIED'
assert js(g/'sdc_lint.json')['period_ps']==833
sn=r/'synth-early'; sb=Path('run/results/asap7/dp_kv3_pv_v7/base')
for f in (sn/'rtl').glob('*'):
 if f.suffix in {'.sv','.v'}:assert sha(f)==sha(g/'rtl'/f.name),f.name
if not (sn/sb/'1_synth.odb').is_file():raise SystemExit('synthesis checkpoint pending')
for n in js(s/'.kw_inputs.json')['files']:
 t=k/n;t.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(s/n,t)
shutil.copytree(g,k,dirs_exist_ok=True)
# Preserve the stage-balance source configuration of the actual parent. Generated clock and macro inputs take precedence.
cfg=k/'config.mk'
extra=[ln for ln in (s/'config.mk').read_text().splitlines() if re.match(r'^export OT_STAGEBAL\w* =',ln) and ln not in cfg.read_text().splitlines()]
with cfg.open('a') as f:f.write('\n'+'\n'.join(extra)+'\n')
for n in ('stage_balance.tcl','stage_balance.py','adder_map_dontuse.v'):shutil.copy2(s/n,k/n)
shutil.copy2(r.parent/'v7/inc/stage_make.sh',k/'stage_make.sh')
# Re-read the newly generated timing constraints when linking the mapped Verilog.
dest=k/sb;dest.mkdir(parents=True,exist_ok=True)
for n in ('1_2_yosys.v','1_1_yosys_canonicalize.rtlil'):
 if not (dest/n).exists():
  try:os.link(sn/sb/n,dest/n)
  except PermissionError:shutil.copy2(sn/sb/n,dest/n)
shutil.copy2(g/'constraint.sdc',dest/'1_2_yosys.sdc')
net=(dest/'1_2_yosys.v').read_text()
assert re.search(r'\b'+mod+r'\s+\\u_bound\.u_cland_i_pvw__u_ctl_req_t\s*\((?:(?!\);).)*?\.clk\(clk_c14\)',net,re.S)
assert not re.search(r'_ASAP7_75t_(?:L|SL)\s+\\?',net)
record={'period_ps':833,'historic_pins':len(old),'new_pins':len(new),'added_pin':new['clk_c14'],'original_macros':len(a)-1,'new_macros':len(b)-1,'existing_views':oldviews,'new_views':{n:newviews[n] for n in sorted(newviews.keys()-oldviews.keys())},'new_port_bound':True,'bind_tie_sha':js(g/'count_strap_evidence.json')['tie_audit']['sha256'],'mapped_rtl':sha(dest/'1_2_yosys.v'),'physical_sdc':sha(dest/'1_2_yosys.sdc'),'source_kit':str(s)}
(k/'physical_audit.json').write_text(json.dumps(record,indent=2)+'\n')
print('Parent verified',len(old),'retained',len(new),'current pins;',len(b)-1,'macros and signed W113',flush=True)
