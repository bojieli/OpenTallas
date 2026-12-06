"""Measure the effect of an unresolvable far-end clock node on adjacent-wire capacitance."""
from pathlib import Path
import subprocess
from fix_alias import fix
root=Path.cwd()
base=root/"fixture_input"
src=root/"couple_input"
src.mkdir()
v=(base/"6_final.v").read_text().replace("clk,out","clk,out,data,observed").replace("  output out;","  output out;\n  input data;\n  output observed;\n  wire payload;\n  BUFx24_ASAP7_75t_R dsource (.A(data),.Y(payload));\n  BUFx6f_ASAP7_75t_R dload (.A(payload),.Y(observed));")
(src/"6_final.v").write_text(v)
s=(base/"6_final.spef").read_text().replace("*3 load_gate","*3 load_gate\n*4 payload\n*5 dsource\n*6 dload")
s=s.replace("*RES\n1 *2:Y","2 *1:36 *4:1 0.01\n*RES\n1 *2:Y")
s+="""
*D_NET *4 0.015
*CONN
*I *5:Y O
*I *6:A I
*CAP
1 *4:1 0.005
2 *4:1 *1:36 0.01
*RES
1 *5:Y *4:1 44
2 *4:1 *6:A 59
*END
"""
(src/"6_final.spef").write_text(s)
fixed=root/"couple_fixed";fix(src,fixed)
ground=root/"couple_ground";ground.mkdir()
(ground/"6_final.v").write_text((fixed/"6_final.v").read_text())
(ground/"6_final.spef").write_text((fixed/"6_final.spef").read_text().replace("2 *1:36 *4:1 0.01","2 *1:36 0.01").replace("2 *4:1 *1:36 0.01","2 *4:1 0.01"))
for d in (src,fixed,ground):
    t=(base/"TT.tcl").read_text().replace(str(base),str(d)).replace("[get_ports clk]","[all_inputs]").replace("[get_ports out]","[all_outputs]")
    t=t.split("puts \"MEASURE_RISE_LATE")[0]+'''foreach port {out observed} {
      puts "$port [expr {833 - [get_property [get_ports $port] slack_max_rise]}] [expr {833 - [get_property [get_ports $port] slack_max_fall]}]"
    }
    exit
    '''
    (d/"tt.tcl").write_text(t)
    with (d/"tt.log").open("w") as f:subprocess.run([str(Path.home()/".local/opentallas-tools/bin/sta"),"-no_splash","-exit",str(d/"tt.tcl")],stdout=f,stderr=subprocess.STDOUT,check=True)
