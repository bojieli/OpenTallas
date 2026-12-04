`timescale 1ns/1ps
module tb;
  reg ck=0, rs=0; reg [14:0] cci=0; reg [282:0] xai=0; reg [265:0] xbi=0; reg [1:0] e0=0,e1=0,c0=0,c1=0,si=0; reg nf=0;
  `define DUT(M,S) wire [14:0] cc_``S; wire [282:0] xa_``S; wire [265:0] xb_``S; wire [1:0] so_``S; \
    M u_``S(.ck(ck),.rs(rs),.cci(cci),.xai(xai),.xbi(xbi),.e0(e0),.e1(e1),.c0(c0),.c1(c1),.si(si),.nf(nf),.cc(cc_``S),.xa(xa_``S),.xb(xb_``S),.so(so_``S));
  `DUT(gate_sstn,g) `DUT(rtl_new,n) `DUT(rtl_old,o) `DUT(rtl_mut,m)
  localparam CYC=4000, WARM=40, ML=5;
  reg [14:0] hc[0:CYC]; reg [282:0] ha[0:CYC]; reg [265:0] hb[0:CYC]; reg [1:0] hs[0:CYC];
  integer k,L,d; integer mis[0:3][0:3][0:ML-1]; integer eq_n[0:3], eq_o, eq_m, cmp;
  function automatic [511:0] rnd(input integer x); integer j; begin for(j=0;j<16;j=j+1) rnd[j*32+:32]=$urandom; end endfunction
  task chk(input integer dut, input [14:0] c, input [282:0] a, input [265:0] b, input [1:0] s);
    integer l; begin for(l=0;l<ML;l=l+1) begin
      if(c!==hc[k-l]) mis[dut][0][l]=mis[dut][0][l]+1;
      if(a!==ha[k-l]) mis[dut][1][l]=mis[dut][1][l]+1;
      if(b!==hb[k-l]) mis[dut][2][l]=mis[dut][2][l]+1;
      if(s!==hs[k-l]) mis[dut][3][l]=mis[dut][3][l]+1;
    end end
  endtask
  initial begin
    for(d=0;d<4;d=d+1) for(k=0;k<4;k=k+1) for(L=0;L<ML;L=L+1) mis[d][k][L]=0;
    eq_n[0]=0;eq_n[1]=0;eq_n[2]=0; cmp=0;
    repeat(5) begin #5 ck=1; #5 ck=0; end rs=1; repeat(5) begin #5 ck=1; #5 ck=0; end
    for(k=0;k<CYC;k=k+1) begin
      {cci,xai[282:0]}={rnd(0),$urandom}; xai=rnd(1); xbi=rnd(2); cci=$urandom; {e0,e1,c0,c1,si}=($urandom&$urandom&$urandom); nf=($urandom%8)==0;
      hc[k]=cci; ha[k]=xai; hb[k]=xbi; hs[k]=e0|e1|c0|c1|si|{nf,1'b0};
      #5 ck=1; #5 ck=0; #1;
      // sampled after posedge k: a station of L register edges shows input[k-L+1]; stored index below is L = k-idx+1
      if(k>=WARM) begin k=k+1; chk(0,cc_g,xa_g,xb_g,so_g); chk(1,cc_n,xa_n,xb_n,so_n); chk(2,cc_o,xa_o,xb_o,so_o); chk(3,cc_m,xa_m,xb_m,so_m); k=k-1; cmp=cmp+1;
        if({cc_g,xa_g,xb_g,so_g}!=={cc_n,xa_n,xb_n,so_n}) eq_n[0]=eq_n[0]+1;
        if({cc_g,xa_g,xb_g}!=={cc_o,xa_o,xb_o}) eq_n[1]=eq_n[1]+1;
        if({cc_g,xa_g,xb_g}!=={cc_m,xa_m,xb_m}) eq_n[2]=eq_n[2]+1;
      end
    end
    $display("compared cycles %0d", cmp);
    for(d=0;d<4;d=d+1) for(k=0;k<4;k=k+1) begin
      $write("%s %s mismatch cycles by edges L:", d==0?"gate   ":d==1?"rtl_main":d==2?"rtl_9cb ":"rtl_main+DATA_1FLOP_MUT", k==0?"cc":k==1?"xa":k==2?"xb":"so");
      for(L=1;L<ML;L=L+1) $write(" L%0d=%0d", L, mis[d][k][L]); $display("");
    end
    $display("LOCKSTEP gate vs rtl_main (cc,xa,xb,so): mismatching cycles %0d", eq_n[0]);
    $display("NEGCTL   gate vs rtl_9cb  (cc,xa,xb)   : mismatching cycles %0d", eq_n[1]);
    $display("NEGCTL   gate vs 1FLOP_MUT (cc,xa,xb)  : mismatching cycles %0d", eq_n[2]);
    $finish;
  end
endmodule
