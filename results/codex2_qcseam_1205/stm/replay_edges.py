"""Emit a matched baseline/candidate pair from generated die STA. All libs, RC,
clock constraints and connected pins are preserved. Only clock-tree or receiver
cell masters change. Compute per-bit slack by the identical canonical query."""
from pathlib import Path
import argparse,re,subprocess
p=argparse.ArgumentParser()
for key in ["source","tree","inputs","out"]:
    p.add_argument("--"+key,type=Path,required=True)
p.add_argument("--corners",nargs="+",default=["TT","FF"])
p.add_argument("--arms",nargs="+",default=["fall","rise"])
a=p.parse_args()
for corner in a.corners:
    src=a.source.resolve()/f"sta_ilm_{corner}.tcl"
    t=src.read_text().split("set fh [open ",1)[0]
    assert f"set_clock_uncertainty 0.0000 -setup" in t and f"set_clock_uncertainty 25.0000 -hold" in t
    t,n=re.subn(r"^read_verilog \S+/ctree\.v$","read_verilog "+str((a.tree/'ctree.v').resolve()),t,flags=re.M)
    assert n==1
    for arm in a.arms:
        out=(a.out/f"{arm}_{corner}").resolve()
        out.mkdir(parents=True,exist_ok=False)
        text=t
        if arm=="fall":
            text,n=re.subn(r"^read_verilog \S+/ilm/(s\w+_stm_\w+)/6_final\.v$",lambda m:"read_verilog "+str((a.inputs/"parts"/m[1]/"6_final.v").resolve()),t,flags=re.M)
            assert n>=1
        text+=f"source {src.with_name(f'sta_ilm_{corner}_seams.tcl')}\nset fh [open {out/'slack.tsv'} w]\n"
        text+='''
set x [sta::worst_slack_cmd max]
set x [sta::worst_slack_cmd min]
puts $fh "group\tmode\tbits\ttimed\tworst\tnegative\tworst_pin"
foreach entry $OT_SEAMS {
    lassign $entry name bits
    foreach mode {max min} {
        set worst {}; set timed 0; set neg 0; set path {}
        foreach bit $bits {
            lassign $bit d s
            set best {}
            foreach q [ot_leaf $d input] {
                set val [get_property $q slack_$mode]
                if {$val eq "" || [string match *INF* $val]} continue
                if {$best eq "" || $val < $best} {set best $val}
            }
            if {$best eq ""} continue
            incr timed
            if {$best<0} {incr neg}
            if {$worst eq "" || $best < $worst} {set worst $best; set path $d}
        }
        puts $fh "$name\t$mode\t[llength $bits]\t$timed\t$worst\t$neg\t$path"
    }
    flush $fh
}
close $fh
puts "EDGE_COMPARE_DONE"
exit
'''
        f=out/"sta.tcl"; f.write_text(text)
        with (out/"sta.log").open("w") as log:
            subprocess.run([str(Path.home()/".local/opentallas-tools/bin/sta"),"-no_splash","-threads","4","-exit",str(f)],stdout=log,stderr=subprocess.STDOUT,check=True)
        assert 'EDGE_COMPARE_DONE' in (out/'sta.log').read_text()
        print(out,flush=True)
