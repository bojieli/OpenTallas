from pathlib import Path
import sys, hashlib, subprocess
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'repo/tools/die_plan'))
import signoff as so
for rel in ('COL-BFT/armC','S81-COL-REP/armW','S81-COL-REP/armP','WING-NM/s1'):
 k=root.parent/rel/'ot_s81_bfwing__t1'
 base=k/'run/results/asap7/dp_ot_s81_bfwing__t1/base'
 disc=so.discover(base,kit=k)
 out=root/('sweep-'+k.parent.name)
 c=so.run_corner('ff',disc,out,dry=True,ff_vclk='rebind')
 f=out/'ff/session.tcl'; t=f.read_text(); t=t[:t.index('so_timing STD\n')]+'''so_timing STD
set ref [expr {$so_ff_mean-$so_ff_hsum/$so_ff_n}]
foreach {tag ins} {bare 0 minimum 296.65158 low 300 pass_edge 310 midpoint 327.638655 upper 400} {
  set_clock_latency -source [expr {$ref+$ins}] [lindex $so_vclk 0]
  so_timing $tag
}
drt::check_drc -output_file /out/fresh.rpt
exit
'''
 f.write_text(t)
 print(k,'odb',hashlib.sha256((base/'6_final.odb').read_bytes()).hexdigest(),flush=True)
 with (out/'ff/sweep.log').open('w') as log: subprocess.run(['bash',out/'ff/cmd.sh'],stdout=log,stderr=subprocess.STDOUT,check=True)
