"""Exercise the changed production cone using its actual stage instances and primitive."""
import re,subprocess,sys
from pathlib import Path
d=Path(sys.argv[1]).resolve()
name='o_vport_W_N_vo'
blocks=[]
for mode,where,depth in [('old','before.sv',3),('new','rtl/kv3_pv_v2_part_bound.sv',4)]:
    body=(d/where).read_text().splitlines()
    regs=[f'u_ist_{name}_{i}' for i in range(depth)]+['u_bout_'+name]
    lines=[next(l for l in body if ' '+u+' (' in l) for u in regs]
    ls=[f'module cone_{mode}(input wire clk,rst_n,input wire [670:0] i_vport_W_N_vo_d3_p_q,output wire [671:0] {name});']
    for n in range(depth):
        ls.extend([f'wire [670:0] {name}_is{n}_q;',f'wire {name}_is{n}_eq;'])
    blocks.append('\n'.join(ls+lines+['endmodule']))
tb="""
`timescale 1ps/1ps
module tb;
reg clk=0,rst_n=1;
reg [670:0] d;
wire [671:0] oldq,newq;
cone_old a(clk,rst_n,d,oldq);
cone_new b(clk,rst_n,d,newq);
reg [670:0] shadow_d;
reg shadow_epoch;
always @(posedge clk) shadow_d<=oldq[670:0];
always @(posedge clk or negedge rst_n) if(!rst_n) shadow_epoch<=0; else shadow_epoch<=oldq[671];
integer i,j;
reg [670:0] seen0=0,seen1=0;
integer checked=0,resets=0;
initial begin
 for(i=0;i<1400;i=i+1) begin
   if(i<671) d=671'b1<<i;
   else for(j=0;j<671;j=j+1)d[j]=$random&1;
   #200; if((i%31)==0 || (i%73)==12)begin rst_n=0;resets=resets+1; end
   else rst_n=1;
   #216;clk=1; #1;
   if(i>=5)begin
     if(newq !== {shadow_epoch,shadow_d}) $fatal(1,"mismatch at cycle %0d",i);
     seen0=seen0|~newq[670:0];seen1=seen1|newq[670:0];checked=checked+1;
   end
   #416;clk=0;
 end
 if(seen0!={671{1'b1}} || seen1!={671{1'b1}} || checked!=1395 || resets<40)$fatal;
 $display("PV_STAGE_SIM PASS period_ps 833 bits 671+epoch cycles %0d async_reset_assertions %0d all_bits_transition 1",checked,resets);
end
endmodule
"""
(d/'cone.sv').write_text('\n'.join(blocks)+'\n'+tb)
subprocess.run(['iverilog','-g2012','-s','tb','-o',str(d/'cone.vvp'),str(d/'rtl/bind_cells.sv'),str(d/'cone.sv')],check=True)
subprocess.run(['vvp',str(d/'cone.vvp')],check=True)
