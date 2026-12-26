`timescale 1ns/1ps
// Two model dies for tools/s81/s81_host_start.py, driven line by line over stdin / stdout (tools/s81/test_s81_host_start.py).
// Real here: dsdv_hostb_seqhost_mux with its status hold, fault word and fault rings.  Model: START (the die hears nothing before it),
// the two units inside the mux (stubs below), the s_7N sender (a frame on a token or on any change of the 12 status bits) and the links.
//  N k   run k clocks, then answer "K"        R v     reset level, both dies        W d hex   host word to die d
//  F d   fault inside die d                   G d     fault on die d's fault ring   answers: S d time hex (status frame at the host)
module tb;
 parameter integer START=5905;
 reg ck=0;always #0.5 ck=~ck;
 reg rn=1;reg [1:0] flt=0,ring=0;reg [514:0] w [0:1];integer t=0,UP[0:1],DN=300;
 initial begin w[0]=0;w[1]=0;UP[0]=300;UP[1]=300;void'($value$plusargs("UP0=%d",UP[0]));void'($value$plusargs("UP1=%d",UP[1]));end
 genvar g;
 generate for(g=0;g<2;g=g+1)begin:die
  reg [514:0] dn [0:4095];reg [77:0] up [0:4095];integer i,rel=0;initial for(i=0;i<4096;i=i+1)begin dn[i]=0;up[i]=0;end
  wire started=rel>START;wire [514:0] f=started?dn[(t-DN)&4095]:515'd0;wire [76:0] q;reg [11:0] h=0;wire [77:0] a=up[(t-UP[g])&4095];
  dsdv_hostb_seqhost_mux dut(.ck(ck),.rst_n(rn),.f_host(f),.t_host(q),.sid_ri(ring[g]),.vid_ri(1'b0),.tap_k({7'd0,flt[g]}),.sink_k({7'd0,started}),
   .vi_s(276'd0),.vi_n(276'd0),.select_hbe(1'b0),.hbe_f_host(515'd0),.starter_f_ks(53'd0),.hbe_ks_slot(3'd0),.f_lf(4'd0),.f_ks(53'd0),
   .s_jd_w(2'd0),.s_jd_e(2'd0),.s_hc_w(9'd0),.s_hc_e(9'd0),.st_rg_w(2'd0),.st_rg_e(2'd0),.mu_rt_7n(32'd0),.mu_rt_0n(32'd0));
  always @(posedge ck)begin rel<=rn?rel+1:0;
   dn[t&4095]<=w[g];up[t&4095]<={rn&&(q[64]||q[76:65]!=h),q};h<=rn?q[76:65]:12'd0;
   if(t>4096&&a[77])$display("S %0d %0d %020x",g,t,a[76:0]);end
 end endgenerate
 string l;integer n,d,k;reg [514:0] x;reg [7:0] c;
 always @(posedge ck)t<=t+1;
 initial begin
  repeat(4200)@(negedge ck);
  while($fgets(l,32'h8000_0000)!=0)begin c=l[0];
   if(c=="N")begin void'($sscanf(l.substr(1,l.len()-1),"%d",n));for(k=0;k<n;k=k+1)begin @(negedge ck);w[0]=0;w[1]=0;flt=0;end $display("K");$fflush;end
   else if(c=="R")begin void'($sscanf(l.substr(1,l.len()-1),"%d",n));rn=n[0];ring=n[0]?ring:2'd0;end
   else if(c=="F")begin void'($sscanf(l.substr(1,l.len()-1),"%d",d));flt[d]=1;end
   else if(c=="G")begin void'($sscanf(l.substr(1,l.len()-1),"%d",d));ring[d]=1;end
   else if(c=="W")begin void'($sscanf(l.substr(1,l.len()-1),"%d %h",d,x));w[d]=x;end
   else begin $display("E bad command");$finish;end
  end
  $finish;end
endmodule
module dsdv_hostb_source #(parameter integer HOSTB_ENABLE=0,STATIC_KS6=0,STATIC_KS_SPAN=0,parameter [31:0] STATIC_KS_GRAPH_TAG=0)(
 input wire ck,rst_n,select_hbe,upstream_fault,input wire [514:0] f_host,hbe_f_host,input wire [52:0] f_ks,starter_f_ks,
 input wire [2:0] hbe_ks_slot,output wire [514:0] issue_host,output wire [52:0] issue_ks,engram_f_ks,
 output wire [2:0] hostb_fault,output wire hb_starter_armed);
 assign issue_host=f_host;assign issue_ks=0;assign engram_f_ks=0;assign hostb_fault=0;assign hb_starter_armed=0;
endmodule
// stub: alive 42 clocks after START (measured on the built seqhost); word code 20 = a job, its token comes 200 clocks later and is the
// job's payload + 1; sink_k[0] = START, tap_k[0] = fault inside this die
module dsdv_seq_host_mux(input wire ck,rst_n,input wire [7:0] tap_k,sink_k,input wire [275:0] vi_s,vi_n,output wire [275:0] vo_s,vo_n,
 input wire [514:0] f_host,output reg [76:0] t_host,input wire [3:0] f_lf,input wire [52:0] f_ks,output wire [53:0] t_kd,
 output wire [3:0] t_mf,output wire [32:0] s_j,input wire [1:0] s_jd_w,s_jd_e,output wire [291:0] s_hw_w,s_hw_e,
 input wire [8:0] s_hc_w,s_hc_e,input wire [1:0] st_rg_w,st_rg_e,output wire cw_v,output wire [9:0] cw_a,output wire [255:0] cw_d,
 output wire [33:0] mu_c_7n,mu_c_7s,mu_c_0n,mu_c_0s,output wire [10:0] mu_rc_7n,mu_rc_7s,mu_rc_0n,mu_rc_0s,
 input wire [31:0] mu_rt_7n,mu_rt_0n);
 integer n=0,j=0;reg [63:0] p=0;reg [5:0] sq=0;assign t_mf={3'd0,tap_k[0]};
 always @(posedge ck)if(!rst_n)begin n<=0;j<=0;sq<=0;t_host<=0;end
  else begin if(sink_k[0]&&n<42)n<=n+1;
   if(f_host[0]&&f_host[8:1]==8'h20)begin j<=200;p<=f_host[72:9];end else if(j!=0)j<=j-1;
   if(j==1)sq<=sq+1;t_host<={n==42,5'd0,sq,j==1,(j==1)?p+64'd1:64'd0};end
endmodule
