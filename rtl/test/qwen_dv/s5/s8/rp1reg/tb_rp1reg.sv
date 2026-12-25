`timescale 1ns/1ps
module tb;
 reg ck=0, rst_n=0; always #5 ck=~ck;
 reg [115:0] cmd_q; reg [1037:0] chd_q; reg tw_we; reg [1:0] tw_kind; reg [23:0] tw_addr; reg [1023:0] tw_data;
 wire [115:0] cc_r, cc_d; wire [1037:0] ch_r, ch_d; wire [1023:0] vd_r, vd_d; wire [23:0] va_r, va_d; wire [1:0] vk_r, vk_d; wire vw_r, vw_d, f_r, f_d;
 localparam NW=89;
 // VREG=2: the dut sees chd one cycle early; the reference sees it at its nominal cycle
 reg [1037:0] chd_n; always @(posedge ck) chd_n<=chd_q;
 wire [1037:0] chd_ref = (`VREG==2) ? chd_n : chd_q;
 qfd_dv_s8_rp1_ref #(.NW(NW)) r(.ck(ck),.rst_n(rst_n),.cmd_q(cmd_q),.chd_q(chd_ref),.tw_we(tw_we),.tw_kind(tw_kind),.tw_addr(tw_addr),.tw_data(tw_data),
   .ctl_cmd(cc_r),.ctl_chd(ch_r),.vtw_we(vw_r),.vtw_kind(vk_r),.vtw_addr(va_r),.vtw_data(vd_r),.fault(f_r),.w519_cp({NW{1'b0}}),.w518_cp({NW{1'b0}}));
 qfd_dv_s8_rp1 #(.NW(NW),.VREG(`VREG)) d(.ck(ck),.rst_n(rst_n),.cmd_q(cmd_q),.chd_q(chd_q),.tw_we(tw_we),.tw_kind(tw_kind),.tw_addr(tw_addr),.tw_data(tw_data),
   .ctl_cmd(cc_d),.ctl_chd(ch_d),.vtw_we(vw_d),.vtw_kind(vk_d),.vtw_addr(va_d),.vtw_data(vd_d),.fault(f_d),.w519_cp({NW{1'b0}}),.w518_cp({NW{1'b0}}));
 reg [1023:0] p_vd; reg [23:0] p_va; reg [1:0] p_vk; reg p_vw; // reference vtw one cycle earlier
 reg [51:0] w1_in, w1_dly; reg [551:0] p1_ref_d; reg [550:0] p2_ref_d; integer err_bus=0;
 integer cyc=0, err_ctl=0, err_vtw=0, wcnt=0, armc=0, mixc=0, i, seed;
 reg [1023:0] x1; 
 task rnd; begin
   cmd_q = {$urandom,$urandom,$urandom,$urandom,$urandom}; 
   // bias: setid/ARM commands often; dest id matches sid sometimes
   case ($urandom%6)
    0: begin cmd_q[0]=1; cmd_q[3:1]=3'd7; cmd_q[7:4]=4'd3; end
    1,2: begin cmd_q[0]=1; cmd_q[3:1]=3'd0; cmd_q[5:4]=2'd1; cmd_q[115:112]=($urandom%2)?4'd3:4'hf; end
    default: ;
   endcase
   for (i=0;i<1038;i=i+1) chd_q[i]=$urandom;
   chd_q[519]=($urandom%4)!=0; chd_q[518]=($urandom%4)!=0; chd_q[514:512]=($urandom%3==0)? chd_q[514:512] : 3'd0;
   w1_in={$urandom,$urandom}; tw_we=($urandom%3)==0; tw_kind=$urandom; tw_addr=$urandom; for(i=0;i<1024;i=i+32) tw_data[i+:32]=$urandom;
 end endtask
 always @(posedge ck) begin : chk
   if (rst_n) begin
     cyc<=cyc+1;
     if (cc_r!==cc_d || ch_r!==ch_d || f_r!==f_d) err_ctl<=err_ctl+1;
     if (`VREG==1) begin
       if (cyc>4 && (p_vd!==vd_d || p_va!==va_d || p_vk!==vk_d || p_vw!==vw_d)) err_vtw<=err_vtw+1;
     end else begin
       if (vd_r!==vd_d || va_r!==va_d || vk_r!==vk_d || vw_r!==vw_d) err_vtw<=err_vtw+1;
     end
     if (r.rp_w) wcnt<=wcnt+1;
     if (r.rp_arm) armc<=armc+1;
     if (vw_r) mixc<=mixc+1;
     // packed p1/p2 station inputs: vtw bits from rp1 + w1_* (from u_ctl, delayed by the bind row D=1 when VREG)
     if (`VREG==1) begin
       if (cyc>4 && ({vd_d[475:0],va_d,w1_dly}!==p1_ref_d || {vw_d,vk_d,vd_d[1023:476]}!==p2_ref_d)) err_bus<=err_bus+1;
     end else begin
       if ({vd_d[475:0],va_d,w1_in}!=={vd_r[475:0],va_r,w1_in} || {vw_d,vk_d,vd_d[1023:476]}!=={vw_r,vk_r,vd_r[1023:476]}) err_bus<=err_bus+1;
     end
     p1_ref_d<={vd_r[475:0],va_r,w1_in}; p2_ref_d<={vw_r,vk_r,vd_r[1023:476]}; w1_dly<=w1_in;
     p_vd<=vd_r; p_va<=va_r; p_vk<=vk_r; p_vw<=vw_r;
   end
 end
 initial begin
   if (!$value$plusargs("seed=%d",seed)) seed=1; x1=$urandom(seed);
   cmd_q=0; chd_q=0; tw_we=0; tw_kind=0; tw_addr=0; tw_data=0;
   repeat(4) @(negedge ck); rst_n=1;
   repeat(20000) begin @(negedge ck); rnd; end
   @(negedge ck);
   $display("RP1REG VREG=%0d cycles=%0d err_ctl=%0d err_vtw=%0d err_bus=%0d rp_w_cycles=%0d arm_cycles=%0d vtw_we_cycles=%0d %s", `VREG, cyc, err_ctl, err_vtw, err_bus, wcnt, armc, mixc, (err_ctl==0&&err_vtw==0&&err_bus==0&&wcnt>50)?"PASS":"FAIL");
   $finish;
 end
endmodule
