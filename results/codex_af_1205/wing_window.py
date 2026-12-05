from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent
for src in sorted(root.glob('sweep-*/ff/session.tcl')):
 dest=root/('window-'+src.parents[1].name[6:]);dest.mkdir(exist_ok=True)
 t=src.read_text().split('so_timing STD\n')[0]+'''so_timing STD
proc sample {delta} {
 set_clock_latency -source [expr {$::pin+$delta}] [lindex $::so_vclk 0]
 return [sta::time_sta_ui [sta::worst_slack_cmd min]]
}
set pin [expr {$so_ff_mean-$so_ff_hsum/$so_ff_n}]
set mid [expr {$so_ff_hsum/$so_ff_n}]
if {[sample $mid]<0} {error "no midpoint pass"}
foreach {side far} {low -833 high 833} {
 set pass $mid
 set fail $far
 if {[sample $far]>=0} {puts "AF_OPEN $side $far";continue}
 while {abs($pass-$fail)>0.01} {
  set x [expr {($pass+$fail)/2.}]
  if {[sample $x]>=0} {set pass $x} else {set fail $x}
 }
 puts "AF_WINDOW $side passing $pass slack [sample $pass] failing $fail slack [sample $fail]"
}
exit
'''
 (dest/'window.tcl').write_text('set_thread_count 2\n'+t)
 cmd=(src.parent/'cmd.sh').read_text().replace(':/out ',':/unused ').replace(' -no_init -exit /out/session.tcl',' -no_init -exit /out/window.tcl')
 cmd=cmd.replace('openroad/orfs:',f'-v {dest}:/out openroad/orfs:')
 with (dest/'window.log').open('w') as log:subprocess.run(['bash','-c',cmd],stdout=log,stderr=subprocess.STDOUT,check=True)
