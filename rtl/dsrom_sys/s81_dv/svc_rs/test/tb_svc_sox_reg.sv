`timescale 1ns/1ps
// lock-step of dsdv_svc_sx with OT_SVC_SOX (dut) against the same source without it (ref): only so_v[F], so_d[F][W-1:0] move, by 1 cycle
module tb;
  localparam F=`TF, W=`TW, SW=1076, H=8, GW=H*132+20;
  reg ck=0; always #1 ck=~ck; reg rst=0; reg [3:0] sid=`TSID;
  reg [7:0] l_vh=0; reg [39:0] l_th=0; reg l_v=0; reg [GW-1:0] l_d=0; reg [3:0] gi_v=0,si_v=0; reg [4*GW-1:0] gi_d=0; reg [4*SW-1:0] si_d=0;
  `define P(X) wire [3:0] X``go_v,X``so_v; wire [4*GW-1:0] X``go_d; wire [4*SW-1:0] X``so_d; wire X``rt_v,X``t_v,X``fl; wire [GW-1:0] X``rt_d; wire [19:0] X``tt; wire [127:0] X``ty; wire [3:0] X``tf;
  `P(a) `P(b)
  `define C(X) .ck(ck),.rst(rst),.sid(sid), .l_vh(l_vh),.l_th(l_th), .l_v(l_v),.l_d(l_d),.gi_v(gi_v),.gi_d(gi_d),.go_v(X``go_v),.go_d(X``go_d),.si_v(si_v),.si_d(si_d),.so_v(X``so_v),.so_d(X``so_d),.rt_v(X``rt_v),.rt_d(X``rt_d),.t_v(X``t_v),.t_tag(X``tt),.t_y(X``ty),.t_f(X``tf),.fault(X``fl)
  dsdv_svc_sx_ref #(.H(H),.FM_SO(`TSO),.FM_SI(`TSI),.FM_GO(`TGO),.FM_GI(`TGI)) r(`C(a));
  dsdv_svc_sx     #(.H(H),.FM_SO(`TSO),.FM_SI(`TSI),.FM_GO(`TGO),.FM_GI(`TGI)) d(`C(b));
  reg pv=0; reg [W-1:0] pd=0; reg [SW-1:0] x,y; reg [3:0] mv; integer i,N=60000,chk=0,ev=0,ed=0,eo=0,nv=0,ngap=0,nrst=0,moved=0,skip=0; reg [31:0] q;
  function automatic [4*GW-1:0] rnd(); for (int k=0;k<4*GW;k+=32) rnd[k +: 32]=$urandom; endfunction
  initial begin
    void'($urandom(32'd77)); if ($value$plusargs("n=%d",N));
    for (i=0;i<N;i++) begin @(negedge ck);
`ifdef TNONE
      pv=aso_v[F]; pd=aso_d[SW*F +: W];   // expected: no register in this slice
`endif
      if (skip==0 && i>30) begin chk++;
        x=aso_d[SW*F +: SW]; y=bso_d[SW*F +: SW]; mv=4'd1<<F;
        if (bso_v[F]!==pv) ev++;
        if (y[W-1:0]!==pd) ed++;
        if (W<SW && (y>>W)!==(x>>W)) eo++;
        for (int g=0;g<4;g++) if (g!=F && {bso_v[g],bso_d[SW*g +: SW]}!=={aso_v[g],aso_d[SW*g +: SW]}) eo++;
        if ({ago_v,ago_d,art_v,art_d,at_v,att,aty,atf,afl}!=={bgo_v,bgo_d,brt_v,brt_d,bt_v,btt,bty,btf,bfl}) eo++;
        if (aso_v[F]) nv++; if (aso_v[F]!=pv) ngap++; if (x[W-1:0]!==pd) moved++;
      end
      if (skip>0) skip--;
      pv=aso_v[F]; pd=aso_d[SW*F +: W];
      // one valid per lane and beat; data also changes without valid
      q=$urandom; l_v=q[0]; l_d=rnd(); gi_d=rnd(); si_d=rnd(); l_vh={8{l_v}}; for (int k=0;k<8;k++) l_th[5*k +: 5]=l_d[132*H+5*(k/2) +: 5];
      gi_v=(q[7:4]&{4{q[1]}}); si_v=(q[11:8]&{4{q[2]}});
      if (i<10) rst=0; else if (i==10) rst=1; else if (q[31:18]==0) begin rst=0; end else if (!rst && q[17:16]==0) begin rst=1; end
      if (!rst) begin nrst++; skip=8; pv=0; end
    end
    $display("SOX sid=%0d face=%0d bits=%0d %s checked=%0d wrong_valid=%0d wrong_data=%0d wrong_other=%0d | valid_beats=%0d valid_changes=%0d data_changes=%0d reset_cycles=%0d", sid,F,W,(ev+ed+eo)==0?"PASS":"DIFFERENT",chk,ev,ed,eo,nv,ngap,moved,nrst);
    $finish;
  end
endmodule
