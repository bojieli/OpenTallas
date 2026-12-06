"""Prove the changed west output cone equals the original cone delayed by one station."""
from pathlib import Path
import subprocess
d = Path(__file__).resolve().parent
bus = 'o_vport_W_N_vo'
parts = []
for label, file, count in [('old', 'before.sv',3),('added','rtl/kv3_pv_v2_part_bound.sv',4)]:
    lines = (d/file).read_text().splitlines()
    names = [f'u_ist_{bus}_{i}' for i in range(count)] + [f'u_bout_{bus}']
    block = [f'module cone_{label}(input clk,rst_n,input [670:0] i_vport_W_N_vo_d3_p_q,output [671:0] {bus});']
    for k in range(count):
        block += [f'wire [670:0] {bus}_is{k}_q;',f'wire {bus}_is{k}_eq;']
    for name in names:
        matches = [line for line in lines if f' {name} (' in line]
        assert len(matches)==1, name
        block.extend(matches)
    parts.extend(block+['endmodule'])
parts.append('''
module prove(input clk,rst_n,input [670:0] d,output ok,ready,negative);
wire [671:0] oldq,newq;
cone_old base(clk,rst_n,d,oldq);
cone_added actual(clk,rst_n,d,newq);
reg [670:0] expected_data;
reg expected_epoch;
always @(posedge clk) expected_data <= oldq[670:0];
always @(posedge clk or negedge rst_n)
   if (!rst_n) expected_epoch <= 0; else expected_epoch <= oldq[671];
reg [4:0] fill = 0;
always @(posedge clk) fill <= {fill[3:0],1'b1};
assign ready = fill[4];
assign ok = !ready || {expected_epoch,expected_data} == newq;
assign negative = !ready || {expected_epoch,expected_data ^ 671'd1} == newq;
endmodule
''')
(d/'formal-cone.sv').write_text('\n'.join(parts))
cmds = ['read_verilog -sv '+str(d/'rtl/bind_cells.sv')+' '+str(d/'formal-cone.sv'),'hierarchy -top prove','proc','setattr -mod -unset keep_hierarchy','setattr -unset keep_hierarchy','flatten','opt','clk2fflogic','opt -full','sat -verify -tempinduct -maxsteps 15 -seq 2 -prove ok 1 -set-def-inputs',
        'sat -falsify -seq 12 -prove ready 0 -set-def-inputs',
        'sat -falsify -seq 12 -prove negative 1 -set-def-inputs']
subprocess.run(['yosys','-Q','-T','-p','; '.join(cmds)],check=True)
