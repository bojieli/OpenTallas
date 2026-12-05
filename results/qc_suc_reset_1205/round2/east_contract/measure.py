from pathlib import Path
import sys, shlex, subprocess
kit=Path(sys.argv[1])
corner=sys.argv[2]
out=Path.cwd()/corner
source=kit/"signoff"/corner
session=(source/"session.tcl").read_text()
anchor="so_timing STD"
assert session.count(anchor)==1
change='''
set selected [get_ports {x_hc1_i[*] cws0_i[*] arst_n start_i[*]}]
puts "CONTRACT inputs=[llength $selected]"
if {[llength $selected] < 1000} {error "missing station inputs"}
set_input_delay -min 40.0 -clock vclk $selected
so_timing PARENT
report_checks -path_delay min -format full_clock_expanded -digits 3
report_checks -path_delay max -format full_clock_expanded -digits 3
puts "CONTRACT_COMPLETE"
exit
'''
(out/"session.tcl").write_text(session.split(anchor)[0]+anchor+'\n'+change)
cmd=shlex.split((source/"cmd.sh").read_text())
cmd[cmd.index("--name")+1]="codex-l-contract-"+corner
cmd[cmd.index(str(source)+":/out")]=str(out)+":/out"
cmd[cmd.index(str(source/"sdcdir")+":/sdc")]+=":ro"
cmd[2:2]=["--cpus","10","--memory","49g"]
with (out/"sta.log").open("w") as log:
    subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
assert "CONTRACT_COMPLETE" in (out/"sta.log").read_text()
