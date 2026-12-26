`timescale 1ns/1ps
// KVLEAF 12-25: leaf handshake with KV_SEAM on: real ot_s81sl_kv_leaf, small models of bank, pool and result memory.  Back-to-back jobs of all
// five kinds; the leaf memory at the end must equal the one written by KV_SEAM 0; +DUP / +DUPCP / +CROSS plant a command into the busy window.
module ot_sram_1r1w2c_32x64_m1(input wclk,rclk,w_ce_in,input [4:0] w_addr_in,input [63:0] wd_in,w_mask_in,input r_ce_in,input [4:0] r_addr_in,output reg [63:0] rd_out);
 reg [63:0] m[0:31];always @(posedge wclk)if(w_ce_in)m[w_addr_in]<=wd_in;always @(posedge rclk)if(r_ce_in)rd_out<=m[r_addr_in];endmodule
module ot_s81sl_kv_bank #(parameter integer MUT=0,CNIK=0,HARD_RQ=0,CNIK_MUT=0,parameter [47:0] XD=0,parameter [63:0] KST=0,parameter integer XMRG=0,YBASE=0,parameter [63:0] XST=0,parameter integer CTD=0,STD=0)
 (input sk,rst_n,dn_st,input [3:0] dn_kind,input [1:0] dn_gsel,input [7:0] dn_jid,input [15:0] dn_v,input [8191:0] dn_d,
  output reg [15:0] wq_v,output reg [223:0] wq_row,output reg [255:0] wq_mask,output reg [8191:0] wq_d,output reg fault,online,input_done);
 // the bank's own last CTD stages of job word and row valid (KV_SEAM [27:24]); STD only delays constants inside the real bank
 wire b_st;wire [3:0] b_kind;wire [1:0] b_gsel;wire [7:0] b_jid;wire [15:0] b_v;
 ot_hdc_delay #(.W(17),.D(CTD),.RESET(1)) u_cv(.clk(sk),.rst_n(rst_n),.d({dn_st,dn_v}),.q({b_st,b_v}));
 ot_hdc_delay #(.W(14),.D(CTD)) u_cw(.clk(sk),.rst_n(rst_n),.d({dn_kind,dn_gsel,dn_jid}),.q({b_kind,b_gsel,b_jid}));
 reg [3:0] k;reg [7:0] j;reg [31:0] acc,ev;integer n,age,b,e;reg run;
 function integer nev(input [3:0] kk,input integer bb);nev=(kk==12)?3:(kk==13)?((bb<4)?2:0):((bb%2==0||bb%8==7)?2:1);endfunction
 always @(posedge sk or negedge rst_n)if(!rst_n)begin run<=0;wq_v<=0;fault<=0;n<=0;end else begin
  wq_v<=0;
  if(b_st)begin k<=b_kind;j<=b_jid;n<=0;acc<={b_gsel,b_jid};age<=0;run<=0;end
  else if(b_v[0])begin n<=n+1;acc<={acc[30:0],acc[31]}^dn_d[31:0]^dn_d[511:480];if(n+1==((k==7)?33:37))begin run<=(k!=7);age<=0;end end
  if(run)begin age<=age+1;for(b=0;b<16;b=b+1)for(e=0;e<nev(k,b);e=e+1)if(age==20+4*e+(b%3))begin
   ev=acc^(b*65537+e*257+j);wq_v[b]<=1;wq_row[14*b+:14]<=(b*3+e)*4>>0 & 14'hff;wq_mask[16*b+:16]<=16'hffff>>(b%5);wq_d[512*b+:512]<={16{ev}};end end end
endmodule
module ot_s81sl_cmp_pool #(parameter integer TQB=3,MUT=0,HARD=0)(input clk,rst_n,start,input [9:0] b0,b1,ob,output reg busy,done,output fault,output reg x_rv,output reg [9:0] x_ra,input x_qv,input [255:0] x_qd,
  output reg x_wv,output reg [9:0] x_wa,output [7:0] x_wm,output reg [255:0] x_wd,output [255:0] dbg_y32,output [15:0] dbg_age);
 reg [7:0] i,q;reg [9:0] c,o;assign fault=0;assign x_wm=8'hff;
 always @(posedge clk or negedge rst_n)if(!rst_n)begin busy<=0;done<=0;x_rv<=0;x_wv<=0;end else begin done<=0;x_rv<=0;x_wv<=0;
  if(start)begin busy<=1;i<=0;q<=0;c<=b0;o<=ob;end else if(busy)begin
   if(i<64)begin x_rv<=1;x_ra<=c+2*i;i<=i+1;end
   if(x_qv)begin x_wv<=1;x_wa<=o+2*q;x_wd<=~x_qd;q<=q+1;end
   if(q==64)begin busy<=0;done<=1;end end end
endmodule
module side #(parameter [31:0] SM=0,parameter REF=0)(input clk,rst_n);
 reg c_v=0;reg [159:0] c_d;wire busy,done,fault,x_rv,x_wv;wire [9:0] x_ra,x_wa;wire [7:0] x_wm;wire [255:0] x_wd;reg [255:0] mem[0:511];reg [2:0] v;reg [255:0] d[0:2];integer i,k,jobs=0,wr=0,rd=0;
 localparam integer RT=SM[3:0]+SM[7:4]+SM[19:16]+SM[23:20];
 generate if(REF)begin:g_r        // the reference: the same source, module renamed, never edited by the red controls
  ot_s81sl_kv_leaf_ref #(.CNIK(1),.CP(1),.KV_SEAM(SM)) dut(.clk(clk),.rst_n(rst_n),.c_v(c_v),.c_d(c_d),.busy(busy),.done(done),.fault(fault),.x_rv(x_rv),.x_ra(x_ra),.x_qv(v[2]),.x_qd(d[2]),.x_wv(x_wv),.x_wa(x_wa),.x_wm(x_wm),.x_wd(x_wd));
 end else begin:g_n
  ot_s81sl_kv_leaf #(.CNIK(1),.CP(1),.KV_SEAM(SM)) dut(.clk(clk),.rst_n(rst_n),.c_v(c_v),.c_d(c_d),.busy(busy),.done(done),.fault(fault),.x_rv(x_rv),.x_ra(x_ra),.x_qv(v[2]),.x_qd(d[2]),.x_wv(x_wv),.x_wa(x_wa),.x_wm(x_wm),.x_wd(x_wd));
 end endgenerate
 always @(posedge clk or negedge rst_n)if(!rst_n)v<=0;else begin v<={v[1:0],x_rv};d[0]<=mem[x_ra[9:1]];d[1]<=d[0];d[2]<=d[1];if(x_rv)rd=rd+1;
  if(x_wv)begin wr=wr+1;for(k=0;k<8;k=k+1)if(x_wm[k])mem[x_wa[9:1]][32*k+:32]<=x_wd[32*k+:32];end end
 task cmd(input [3:0] kd,input [7:0] jid);reg [127:0] im;begin im=0;im[3:0]=kd;if(kd==14)im[13:4]=880;else begin im[13:6]=jid;im[5:4]=jid[1:0];im[31:16]=400;end
  c_d={im,8'd32,(kd==14)?10'd256:(kd==7)?10'd896:(kd==13)?10'd768:10'd256,(kd==14)?10'd0:10'd528,4'd15};c_v=1;@(negedge clk);c_v=0;end endtask
 task job(input [3:0] kd,input [7:0] jid);begin cmd(kd,jid);while(!done)@(negedge clk);jobs=jobs+1;@(negedge clk);end endtask   // next command in the clock after done
 reg fin=0;reg [3:0] seq[0:11];
 initial begin for(i=0;i<512;i=i+1)mem[i]=(i>=384 && i<432)?256'd0:{8{i*32'h9e3779b1^32'h5a5a}};
  seq[0]=7;seq[1]=1;seq[2]=12;seq[3]=14;seq[4]=13;seq[5]=1;seq[6]=14;seq[7]=14;seq[8]=7;seq[9]=12;seq[10]=1;seq[11]=13;
  wait(rst_n);repeat(20)@(negedge clk);
  if($test$plusargs("DUP"))begin cmd(1,1);cmd(1,2);repeat(900)@(negedge clk);end
  else if($test$plusargs("2CP"))begin cmd(14,1);cmd(14,2);repeat(900)@(negedge clk);end
  else if($test$plusargs("CROSS"))begin cmd(14,1);cmd(1,2);repeat(900)@(negedge clk);end
  else if($test$plusargs("BACK"))begin cmd(1,1);cmd(14,2);repeat(900)@(negedge clk);end
  else for(i=0;i<12;i=i+1)job(seq[i],i+1);
  repeat(60)@(negedge clk);fin=1;end
endmodule
module tb_s81sl_kv_leaf_seam;reg clk=0,rst_n=0;always #1 clk=~clk;initial begin #21 rst_n=1;#400000 $display("TIMEOUT a %0d b %0d jobs",a.jobs,b.jobs);$finish;end
 parameter [31:0] SEAM=32'h00123B88;integer i,bad=0;
 side #(0,1) a(clk,rst_n);side #(SEAM) b(clk,rst_n);
 initial begin wait(a.fin&&b.fin);for(i=0;i<512;i=i+1)if(a.mem[i]!==b.mem[i]||^b.mem[i]===1'bx)bad=bad+1;
  $display("SEAM %h jobs %0d/%0d reads %0d/%0d writes %0d/%0d fault %b/%b memory rows different %0d",SEAM,a.jobs,b.jobs,a.rd,b.rd,a.wr,b.wr,a.fault,b.fault,bad);$finish;end
endmodule
