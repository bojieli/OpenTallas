`timescale 1ns/1fs
// Equivalence bench: default phase_launch (reference, original text) vs OT_KVPH_HELD_PIPE build, cycle-exact.
module tb_kv_phase_held_pipe;
 parameter integer SAME=0;
 parameter integer NCYC=200000;
 reg ck=0,hck=0,rst_n=0,hrst_n=0;
 reg ctrl_go=0,kgo=0,vgo=0;reg[13:0]ctx_t=0;reg[15:0]epoch=0;reg[5:0]layer=0;
 wire [3:0] f_r,f_d; wire [3+14+16+6+3:0] o_r,o_d;
 wire r_cg,r_kg,r_vg,r_fc,r_fh,r_ic,r_ih,d_cg,d_kg,d_vg,d_fc,d_fh,d_ic,d_ih;
 wire[13:0]r_c,d_c;wire[15:0]r_e,d_e;wire[5:0]r_l,d_l;
 qkd_static_kv_phase_launch_ref #(.PH0(0),.SAFE_LOW_U(200),.SAFE_HIGH_U(600),.META_HOLD_CORE(8),.SAME_CLOCK(SAME)) r(.ck(ck),.rst_n(rst_n),.hck(hck),.hrst_n(hrst_n),.ctrl_go(ctrl_go),.kgo(kgo),.vgo(vgo),.ctx_t(ctx_t),.epoch(epoch),.layer(layer),.ctrl_go_h(r_cg),.kgo_h(r_kg),.vgo_h(r_vg),.ctx_t_h(r_c),.epoch_h(r_e),.layer_h(r_l),.fault_core(r_fc),.fault_hbm(r_fh),.idle_core(r_ic),.idle_hbm(r_ih));
 qkd_static_kv_phase_launch #(.PH0(0),.SAFE_LOW_U(200),.SAFE_HIGH_U(600),.META_HOLD_CORE(8),.SAME_CLOCK(SAME)) d(.ck(ck),.rst_n(rst_n),.hck(hck),.hrst_n(hrst_n),.ctrl_go(ctrl_go),.kgo(kgo),.vgo(vgo),.ctx_t(ctx_t),.epoch(epoch),.layer(layer),.ctrl_go_h(d_cg),.kgo_h(d_kg),.vgo_h(d_vg),.ctx_t_h(d_c),.epoch_h(d_e),.layer_h(d_l),.fault_core(d_fc),.fault_hbm(d_fh),.idle_core(d_ic),.idle_hbm(d_ih));
 // core clock 625 ps, HBM 768 ps (SAME: hck is ignored by SAME_CLOCK, ck used)
 always #312.5 ck=~ck;
 always #384 hck=~hck;
 integer lane=0,mden,gden,rv,cyc=0,err=0,upd=0,faults=0,cmp_hit=0,cmp_ne=0,resets=0,mode=0;
 wire en_ref = r.rn && (|r.go_q);
 integer seed=1;
 reg[35:0] pool[0:3];
 initial begin pool[0]=36'h123456789;pool[1]=36'h0;pool[2]=36'h7ffffffff;pool[3]=36'h2aaaaaaaa; end
 always @(negedge ck) begin
  // stimulus on negedge: sparse go, meta from small pool (+ occasional single-bit flips incl. bit 28)
  mode = (cyc/20000)%4;
  // go: one lane at a time (rotating, so gap_bad rarely fires); meta held steady most of the time
  gden = (mode==0)?5:(mode==1)?3:(mode==2)?9:2;
  if(($urandom%gden)==0) begin lane=(lane+1+($urandom%2))%3; {vgo,kgo,ctrl_go}=3'b001<<lane; end else {vgo,kgo,ctrl_go}=3'b000;
  mden=(mode==0)?30:(mode==1)?12:(mode==2)?4:60;
  if(($urandom%mden)==0) begin
   {ctx_t,epoch,layer} = pool[$urandom%4] ^ (($urandom%3==0)? (36'd1<<($urandom%36)) : 36'd0);
   if($urandom%5==0) {ctx_t,epoch,layer}={ctx_t,epoch,layer}^(36'd1<<28);
  end
  // resets: frequent, since fault_core is sticky
  if(rst_n && $urandom%150==0) begin rst_n=0; hrst_n=0; resets=resets+1; end
  else if(!rst_n && $urandom%4==0) begin rst_n=1; hrst_n=1; end
 end
 // compare every cycle (sampled just before posedge ck, and at hck edges)
 task chk; begin
  if({r_cg,r_kg,r_vg,r_c,r_e,r_l,r_fc,r_fh,r_ic,r_ih} !== {d_cg,d_kg,d_vg,d_c,d_e,d_l,d_fc,d_fh,d_ic,d_ih}
     || r.held!==d.held || r.hold_q!==d.hold_q || r.tag!==d.tag) begin
   err=err+1; if(err<5)$display("MISMATCH t=%0t cyc=%0d fc %b/%b ih %b/%b held %h/%h",$time,cyc,r_fc,d_fc,r_ih,d_ih,r.held,d.held);
  end
 end endtask
 always @(negedge ck) chk;
 always @(negedge hck) chk;
 always @(posedge ck) begin
  cyc=cyc+1;
  if(en_ref && r.hold_q!=0 && r.phase_ok) cmp_hit=cmp_hit+1;
  if(en_ref && r.hold_q!=0 && r.held!=r.meta_q) cmp_ne=cmp_ne+1;
    if(cyc>=NCYC) begin
   $display("RESULT SAME=%0d cycles=%0d mismatches=%0d resets=%0d compare_active=%0d compare_ne=%0d fault_core_now=%b",SAME,cyc,err,resets,cmp_hit,cmp_ne,r.fault_core);
   if(err==0) $display("BENCH PASS"); else $display("BENCH FAIL");
   $finish;
  end
 end
 integer prev_fc=0;
 always @(posedge ck) begin if(r.fault_core && !prev_fc) faults=faults+1; prev_fc=r.fault_core; end
 initial begin #1 rst_n=0; hrst_n=0; #3000 rst_n=1; hrst_n=1; end
endmodule
