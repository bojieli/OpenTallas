from pathlib import Path
import subprocess
from fix_alias import fix
root=Path.cwd()
src=root/"fixture_input"
src.mkdir()
(src/"6_final.v").write_text("""module example (clk,out);
  input clk;
  output out;
  wire cland_forward;
  BUFx24_ASAP7_75t_R cland_forward (.A(clk), .Y(cland_forward));
  BUFx6f_ASAP7_75t_R load_gate (.A(cland_forward), .Y(out));
endmodule
""")
(src/"6_final.spef").write_text("""*SPEF "IEEE 1481-1998"
*DESIGN "example"
*DATE "2026"
*VENDOR "OpenTallas"
*PROGRAM "qcseam"
*VERSION "1"
*DESIGN_FLOW "PIN_CAP NONE"
*DIVIDER /
*DELIMITER :
*BUS_DELIMITER []
*T_UNIT 1 NS
*C_UNIT 1 PF
*R_UNIT 1 OHM
*L_UNIT 1 HENRY
*NAME_MAP
*1 cland_forward
*2 cland_forward
*3 load_gate
*D_NET *1 0.0244852
*CONN
*I *2:Y O
*I *3:A I
*CAP
1 *1:36 0.0244852
*RES
1 *2:Y *1:36 44
2 *1:36 *3:A 59
*END
""")
dst=root/"fixture_corrected"
fix(src,dst)
for arm in (src,dst):
    for cn in ("TT","FF"):
        lib=next((root.parents[1]/"PARENT-HOLD/qc/tools/die_plan/nomcap_libs").glob(f"*INVBUF_RVT_{cn}*.gz"))
        sc=arm/f"{cn}.tcl"
        sc.write_text(f"""read_liberty {lib}
read_verilog {arm}/6_final.v
link_design example
read_spef {arm}/6_final.spef
create_clock -name ref -period 833
set_input_delay 0 -clock ref [get_ports clk]
set_input_transition 20 [get_ports clk]
set_output_delay 0 -clock ref [get_ports out]
set_load 3 [get_ports out]
set dummy [sta::worst_slack_cmd max]
puts "MEASURE_RISE_LATE [expr {{833 - [get_property [get_ports out] slack_max_rise]}}]"
puts "MEASURE_FALL_LATE [expr {{833 - [get_property [get_ports out] slack_max_fall]}}]"
exit""")
        with (arm/f"{cn}.log").open("w") as log: subprocess.run([str(Path.home()/".local/opentallas-tools/bin/sta"),"-no_splash","-exit",str(sc)],check=True,stdout=log,stderr=subprocess.STDOUT)
