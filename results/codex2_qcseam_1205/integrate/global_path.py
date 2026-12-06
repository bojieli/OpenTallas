"""Find the actual worst setup and hold path in a retained partial parent."""
import argparse, subprocess, shutil
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("corner_script",type=Path);p.add_argument("out",type=Path)
a=p.parse_args()
a.out.mkdir(exist_ok=False)
t=a.corner_script.read_text()
i=t.index("set fh [open ")
# Use the precise original initialization and clocks, but open private report files.
s=t[:i]
s+='''
foreach dly {min max} {
 set pes [find_timing_paths -path_delay $dly -group_path_count 5 -endpoint_path_count 1]
 foreach pe $pes {
   puts [list WORST $dly [get_property $pe slack] [get_full_name [get_property $pe startpoint]] [get_full_name [get_property $pe endpoint]]]
 }
 report_checks -path_delay $dly -group_path_count 5 -endpoint_path_count 1 -format full_clock_expanded -digits 4
}
puts "QC_GLOBAL_REPORT_COMPLETE"
'''
script=a.out/"global.tcl";script.write_text(s)
exe=shutil.which("sta") or str(Path.home()/".local/opentallas-tools/bin/sta")
with (a.out/"log").open("x") as log:
 subprocess.run([exe,"-exit","-no_splash","-threads","4",str(script)],stdout=log,stderr=subprocess.STDOUT,check=True)
if "QC_GLOBAL_REPORT_COMPLETE" not in (a.out/"log").read_text(): raise ValueError("incomplete report")
