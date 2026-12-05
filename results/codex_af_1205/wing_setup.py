from pathlib import Path
import sys,subprocess
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'repo/tools/die_plan'))
import signoff
for rel in ('COL-BFT/armC','S81-COL-REP/armW','S81-COL-REP/armP','WING-NM/s1'):
 k=root.parent/rel/'ot_s81_bfwing__t1'
 base=k/'run/results/asap7/dp_ot_s81_bfwing__t1/base'
 out=root/('sweep-'+k.parent.name)
 disc=signoff.discover(base,kit=k)
 signoff.run_corner('tt',disc,out,dry=True,ff_vclk='rebind')
 f=out/'tt/session.tcl';t=f.read_text()
 t=t[:t.index('so_timing STD\n')]+'''so_timing STD
if {!$so_ff_hard || !$so_reference_ok} {error "unexpected reference"}
set_clock_latency -source [expr {$so_ff_mean-$so_ff_hsum/$so_ff_n}] [lindex $so_vclk 0]
so_timing BARE
exit
'''
 f.write_text('set_thread_count 2\n'+t)
 with (out/'tt/sweep.log').open('w') as l:subprocess.run(['bash',out/'tt/cmd.sh'],stdout=l,stderr=subprocess.STDOUT,check=True)
 print('DONE',rel,flush=True)
