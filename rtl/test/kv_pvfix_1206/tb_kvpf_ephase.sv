`timescale 1ps/1ps
// KV-PVFIX 12-06: E-read phase at one bank with the EARLY E-READ LAUNCH, on the bound depths of one V port.
// Real RTL: ot_qwen_tp8_pv_wide_ctl_tbf (boot FIA), qkd_pv16_vport_b (boot {DQ, RT}, landing model RT), qkd_pv16_erlead,
// eight qkd_astk_er_owner_st.  Every extracted link is its landed register count (extract_ephase.py: header, command,
// read launch, 7 owner hops, final owner -> bank pe2 of the witness halfword).  Owner OWN answers (address offset) with its
// own value 16'h3f80 + OWN.   +mode=0 fix (read launched from rd_valid, LEAD = the port's L)
//                             +mode=1 as bound today (read launched from out_valid)          -> must be L late, wrong E at take
//                             +mode=2 / 3 lead one edge short / long (erlead MUT 2 / 1)      -> must miss the take
// derived from rtl/test/kv_pvalign_ephase/tb.sv (CODEX2-PVALIGN @81b88d8fc10), which has no V port and tests WS0 only.
module dly #(parameter W=1,D=1)(input clk, input [W-1:0] d, output [W-1:0] q);
  generate if(D==0) begin:g0 assign q=d; end else begin:g1
    reg [W-1:0] pipe[0:D-1]; integer i;
    always @(posedge clk) begin pipe[0]<=d; for(i=1;i<D;i=i+1) pipe[i]<=pipe[i-1]; end
    assign q=pipe[D-1];
  end endgenerate
endmodule
module tb;
  reg clk=0, rst_n=0, start=0;
  always begin #416 clk=1; #417 clk=0; end
  integer mode;
  reg prv=0, erv=0;
  wire vq0v,vq1v,ov,vfault; wire [13:0] vq0t,vq1t,ot; wire [15:0] oe; wire [511:0] vlo,vhi;
  wire i0v,i1v; wire [13:0] i0t,i1t;
  dly #(.W(15),.D(`RT)) l0(clk,{vq0v,vq0t},{i0v,i0t});
  dly #(.W(15),.D(`RT)) l1(clk,{vq1v,vq1t},{i1v,i1t});
  wire [15:0] cfg={8'd`DQ,8'd`RT};
  qkd_pv16_vport_b #(.DQ(15),.RT(95)) vp(.ck(clk),.rst_n(rst_n),.cfg_age(cfg),.pr_valid(prv),.pr_t(14'd0),
    .vq0_valid(vq0v),.vq0_t(vq0t),.vq1_valid(vq1v),.vq1_t(vq1t),
    .in0_valid(i0v),.in0_vflag(1'b1),.in0_t(i0t),.in0_epoch(16'd0),.in0_d({8{128'h38383838383838383838383838383838}}),
    .in1_valid(i1v),.in1_vflag(1'b1),.in1_t(i1t),.in1_epoch(16'd0),.in1_d(1024'd0),
    .out_valid(ov),.out_t(ot),.out_epoch(oe),.out_v_lo(vlo),.out_v_hi(vhi),.fault(vfault));
  wire [2:0] rdv,erf; wire [13:0] rdt[0:2];
  qkd_pv16_erlead #(.LEAD(`LEAD),.ADV(`ADV),.DQ(15),.RT(95),.MUT(0)) er0(.ck(clk),.rst_n(rst_n),.cfg_age(cfg),.er_valid(erv),.er_t(14'd0),.rd_valid(rdv[0]),.rd_t(rdt[0]),.fault(erf[0]));
  qkd_pv16_erlead #(.LEAD(`LEAD),.ADV(`ADV),.DQ(15),.RT(95),.MUT(2)) er2(.ck(clk),.rst_n(rst_n),.cfg_age(cfg),.er_valid(erv),.er_t(14'd0),.rd_valid(rdv[1]),.rd_t(rdt[1]),.fault(erf[1]));
  qkd_pv16_erlead #(.LEAD(`LEAD),.ADV(`ADV),.DQ(15),.RT(95),.MUT(1)) er1(.ck(clk),.rst_n(rst_n),.cfg_age(cfg),.er_valid(erv),.er_t(14'd0),.rd_valid(rdv[2]),.rd_t(rdt[2]),.fault(erf[2]));
  wire lv = mode==1 ? ov : mode==0 ? rdv[0] : mode==2 ? rdv[1] : rdv[2];
  wire [13:0] lt = mode==1 ? ot : mode==0 ? rdt[0] : mode==2 ? rdt[1] : rdt[2];
  wire header, take, rhead; wire [10:0] raddr;
  wire [59:0] cmd; wire fault;
  dly #(.D(`HDR)) h(clk,ov,header);
  ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1),.TRUNK_D(90),.FLAG_D(87)) ctl(
    .clk(clk),.rst_n(rst_n),.cfg_fia(8'd`FIA),.pair_id(1'b0),.start(start),
    .context_len(14'd1),.epoch(16'd0),.in_valid({7'd0,header}),.in_t(112'd0),
    .in_epoch(128'd0),.col_valid(32'd0),.col_fault(32'd0),.cmd(cmd),.fault(fault));
  dly #(.D(`CMD)) c(clk,cmd[1],take);
  // the plan maps out_t / rd_t bits [6:0],[12:9] onto the lane's 11 read_addr bits; OWN picks the answering owner
  dly #(.W(12),.D(`READ)) r(clk,{lv,({lt[12:9],lt[6:0]} ^ (11'd`OWN<<3))},{rhead,raddr});
  wire [3:0] nv[0:7],pv[0:7],rd[0:7],prev[0:7];
  wire [43:0] na[0:7],ra[0:7];
  wire [255:0] ed[0:7],preve[0:7];
  wire [7:0] ef;
  assign rd[0]=4'd1<<`LANE;
  wire [3:0] rd0 = rhead ? (4'd1<<`LANE) : 4'd0;
  assign ra[0]=44'(raddr)<<(11*`LANE);
  assign prev[0]=0; assign preve[0]=0;
  for(genvar i=0;i<8;i=i+1) begin:g
    wire [3:0] rin; wire [43:0] ain;
    if(i>0) begin:gi
      localparam D=i==1?`HOP1:i==2?`HOP2:i==3?`HOP3:i==4?`HOP4:i==5?`HOP5:i==6?`HOP6:`HOP7;
      dly #(.W(48),.D(D)) f(clk,{nv[i-1],na[i-1]},{rin,ain});
      dly #(.W(4),.D(D)) b(clk,pv[i-1],prev[i]);
      dly #(.W(256),.D(D)) data(clk,ed[i-1],preve[i]);
    end else begin:g0
      assign rin=rd0; assign ain=ra[0];
    end
    qkd_astk_er_owner_st u(.ck(clk),.rst_n(rst_n),.owner_id(3'(i)),.read_v(rin),.read_addr(ain),
      .next_v(nv[i]),.next_addr(na[i]),.prev_v(prev[i]),.prev_data(preve[i]),.prev_fault(1'b0),.prev_addr(44'd0),
      .response_v(pv[i]),.response_data(ed[i]),.fault(ef[i]),.eso_v(1'b0),.com(16'hffff),.esi({4{16'(16'h3f80+i)}}));
  end
  wire [16:0] bank;
  dly #(.W(17),.D(`RETURN)) pe(clk,{pv[7][`LANE],ed[7][64*`LANE+:16]},bank);
  localparam L=`READ+7+14+`HOP1+`HOP2+`HOP3+`HOP4+`HOP5+`HOP6+`HOP7+`RETURN-`HDR-`CMD;
  // out_valid is set DQ + RT + 3 edges after the edge that samples pr_valid; the header must reach the ctl pin for the
  // registered arrival of q = 0 (CODEX2 bench: source step 40 + FIA + 2 - HDR, start at step 40)
  localparam SP=40+`FIA+2-`HDR-1-(`DQ+`RT+3);
  integer step, t=-1,e=-1,err=0,nt=0,ne=0,nov=0;
  reg [15:0] sampled; reg sv;
  initial begin
    if(!$value$plusargs("mode=%d",mode)) mode=0;
    if(L!=`LEAD || SP-`ADV<14) begin $display("KVPF_EPHASE BADCFG L=%0d LEAD=%0d SP=%0d",L,`LEAD,SP); $finish; end
    for(step=0;step<560;step=step+1) begin
      @(negedge clk);
      rst_n=step>=10;
      start=step==40;
      prv=step==SP; erv=step==SP-`ADV;
      @(posedge clk); #1;
      if(step>44 && fault!==0) err=err+1;
      if(step>45 && ((|ef)!==0 || vfault!==0 || (mode==0 && erf[0]!==0))) err=err+1;
      if(ov===1) nov=nov+1;
      if(take===1) begin t=step; sampled=bank[15:0]; sv=bank[16]; nt=nt+1; end
      if(bank[16]===1) begin e=step; ne=ne+1; if(bank[15:0]!==16'h3f80+`OWN) err=err+1; end
    end
    $display("KVPF_EPHASE mode=%0d FIA=%0d L=%0d ADV=%0d lane=%0d owner=%0d take=%0d E_valid=%0d E_minus_take=%0d E_at_take=%b:%h nt=%0d ne=%0d nov=%0d errors=%0d %s",
      mode,`FIA,L,`ADV,`LANE,`OWN,t,e,e-t,sv,sampled,nt,ne,nov,err,
      (err==0 && nt==1 && ne==1 && nov==1 && e==t && sv===1'b1 && sampled===16'h3f80+`OWN) ? "ALIGNED" : "MISALIGNED");
    $finish;
  end
endmodule
