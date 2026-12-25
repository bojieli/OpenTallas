`timescale 1ns/1ps
// HUBWI-RETIME 12-05: lockstep of qkd_host_pc_slice_die built with OT_KV_PC_HBM_RELEASE20 against the default wrapper.
// The release copies keep the assertion edge of the face capture hbm_rn and release one edge later, i.e. the DUT must be
// cycle-exact with the default wrapper whose hbm_rst_n is (hbm_rst_n AND its previous edge sample).  Every output is
// compared every cycle, under random inputs and random HBM / host reset pulses; 200k cycles.
module tb_qkd_pc_hbm_release;
  reg ck=0; always #5 ck=~ck;
  reg host_rst_n=0,hbm_rst_n=0,prev=0,bgi=0,fault_i=0,cv=0,cwe=0;
  reg[4:0]lpc=5'd3; reg[290:0]fi=0; reg[31:0]ci=0,ai=0,ski=0,sdi=0,soi=0,sfi=0; reg[287:0]land_es=0; reg[260:0]ctrl_er=0;
  wire ref_rst=hbm_rst_n&prev;
  always @(posedge ck) prev<=hbm_rst_n;
  `define OUTS(p) wire p``bgo,p``fault_o; wire[290:0]p``fo; wire[31:0]p``co,p``ao,p``sko,p``sdo,p``soo,p``sfo; wire[260:0]p``land_er; wire[287:0]p``ctrl_es;
  `OUTS(d_) `OUTS(r_)
  `define CONN(p,r) .ck(ck),.host_rst_n(host_rst_n),.hbm_rst_n(r),.lpc(lpc),.bgi(bgi),.bgo(p``bgo),.fi(fi),.fo(p``fo),.ci(ci),.co(p``co),.ai(ai),.ao(p``ao),.fault_i(fault_i),.fault_o(p``fault_o),.land_es(land_es),.land_er(p``land_er),.ctrl_es(p``ctrl_es),.ctrl_er(ctrl_er),.ctrl_completion_v(cv),.ctrl_completion_we(cwe),.ski(ski),.sdi(sdi),.soi(soi),.sfi(sfi),.sko(p``sko),.sdo(p``sdo),.soo(p``soo),.sfo(p``sfo)
  qkd_host_pc_slice_die dut(`CONN(d_,hbm_rst_n));
  qkd_host_pc_slice_die_ref refm(`CONN(r_,ref_rst));
  integer cyc,errors=0,len=0,hlen=0,rel=0,es_live=0,boots=0,k;
  function [511:0] rnd512(); for(int j=0;j<16;j++) rnd512[32*j+:32]=$urandom; endfunction
  initial begin
    for(cyc=0;cyc<200000;cyc++) begin
      @(negedge ck);
      if(len==0) begin hbm_rst_n=~hbm_rst_n; len=hbm_rst_n?$urandom_range(1,600):$urandom_range(1,6); if(hbm_rst_n)rel++; end len--;
      if(hlen==0) begin host_rst_n=~host_rst_n; hlen=host_rst_n?$urandom_range(1,1500):$urandom_range(1,6); end hlen--;
      bgi=($urandom%16)==0; fault_i=($urandom%997)==0; lpc=($urandom%500)==0?5'($urandom):lpc;
      fi=291'(rnd512()); if($urandom%4) fi[0]=0; ci=$urandom&$urandom; ai=$urandom&$urandom; land_es=288'(rnd512()); if($urandom%8) land_es[0]=0;
      ctrl_er=261'(rnd512()); ctrl_er[260]=($urandom%2000)==0; ctrl_er[259]=($urandom%4)==0; ctrl_er[0]=($urandom%4)==0; ctrl_er[258]=($urandom%64)==0;
      if($urandom%2) ctrl_er[256:1]=$urandom%2?256'h0123456789abcdef_ffeeddccbbaa9988_7766554433221100_fedcba9876543210:256'hfedcba9876543210_0011223344556677_8899aabbccddeeff_0123456789abcdef;
      cv=($urandom%6)==0; cwe=$urandom; ski=$urandom&$urandom&$urandom; sdi=$urandom&$urandom&$urandom; soi=$urandom&$urandom&$urandom; sfi=$urandom&$urandom&$urandom;
      #1; check("async");
      @(posedge ck); #1; check("edge");
      if(d_ctrl_es[0]) es_live++; if(d_bgo) boots++;
    end
    if(rel<100||es_live<100||boots<100) begin errors++; $display("NOCOVER rel %0d es %0d bgo %0d",rel,es_live,boots); end
    if(errors==0) $display("BENCH PASS cycles %0d releases %0d es_v %0d bgo %0d",cyc,rel,es_live,boots); else $display("BENCH FAIL errors %0d",errors);
    $finish;
  end
  task check(input string w);
    if({d_bgo,d_fault_o,d_fo,d_co,d_ao,d_sko,d_sdo,d_soo,d_sfo,d_land_er,d_ctrl_es}!=={r_bgo,r_fault_o,r_fo,r_co,r_ao,r_sko,r_sdo,r_soo,r_sfo,r_land_er,r_ctrl_es}) begin
      errors++; if(errors<10) $display("MISMATCH %s @%0d bgo %b%b ctrl_es0 %b%b sdo %h %h",w,cyc,d_bgo,r_bgo,d_ctrl_es[0],r_ctrl_es[0],d_sdo,r_sdo);
    end
  endtask
endmodule
