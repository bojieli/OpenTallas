from pathlib import Path
import sys,json,subprocess,re,os
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'repo/tools/die_plan'))
import die_sta as D
p=root/'parent9'
top=D.module_of(p/'6_final.v')
nl=D.read_verilog(p/'6_final.v')[top]
cores={m:next(root.glob(m+'__*/6_final.v')).parent for m in ['qfd_qc_su_lane_w_l0','qfd_qc_su_lane_w_l1']}
inst={i:cores[m] for m,i,_ in nl.insts if m in cores}
assert len(inst)==2
seams,inner,outer,stats=D.write_stitch(nl,{m:D.port_dirs(v/'6_final.v') for m,v in cores.items()},{i:str(d/'6_final.spef') for i,d in inst.items()},root/'stitch',die_spef=p/'6_final.spef')
(root/'stitch.json').write_text(json.dumps(stats,indent=2))
assert stats['merged_die_nets']>=1520 and not stats['skipped_multi_top'],stats
def container(p):return '/work/'+str(Path(p).relative_to(root))
for c in ['FF','TT']:
 text=(root/'flat.tcl').read_text().replace('/work/qfd_qc_su_lane_w_l${lane}_ff.lib','/work/parent9/qfd_qc_su_lane_w_l${lane}_ff.lib')
 start=text.index('read_spef /work/parent9')
 stop=text.index('read_sdc /work/parent9')
 text=text[:start]+'\n'.join([f'read_spef -path {{{i}}} {{{container(sp)}}}' for i,sp in inner.items()]+['read_spef {'+container(outer)+'}','read_spef {'+container(seams)+'}'])+'\n'+text[stop:]
 if c=='TT':
  text=text.replace('_FF','_TT').replace('_ff.lib','_tt.lib').replace('read_sdc /work/parent9/core_taps_ff.sdc','set_clock_uncertainty -setup 0 [all_clocks]').replace('-path_delay min','-path_delay max')
 else:text=text.replace('exit','''set_clock_latency -source 400 [get_clocks vclk]
foreach lane {0 1} {
 set pins [get_pins -of_objects [get_cells u_bound.u_lane$lane] -filter {name =~ c_i*}]
 set path [lindex [find_timing_paths -through $pins -path_delay min -group_path_count 1] 0]
 puts "AF_VCLK_CONTROL lane=$lane slack=[get_property $path slack]"
}
exit''')
 script=root/('stitched_'+c+'.tcl');script.write_text(text)
 with (root/('stitched_'+c+'.log')).open('w') as f:
  subprocess.run(['sudo','-n','docker','run','--rm','--user',f'{os.getuid()}:{os.getgid()}','-v',f'{root}:/work:ro','-v',f'{root.parent}/n3libs:/libs:ro','-v',f'{root.parent}/repo/tools/die_plan/nomcap_libs:/nomcap:ro','openroad/orfs:asap7lock','/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/sta','-exit','/work/'+script.name],stdout=f,stderr=subprocess.STDOUT,check=True)
