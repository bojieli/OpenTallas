`timescale 1ps/1ps
module delay #(parameter W=1,D=1)(input clk, input [W-1:0] d, output [W-1:0] q);
  reg [W-1:0] pipe[0:D-1];
  integer i;
  always @(posedge clk) begin
    pipe[0]<=d;
    for(i=1;i<D;i=i+1) pipe[i]<=pipe[i-1];
  end
  assign q=pipe[D-1];
endmodule
module tb;
  reg clk=0, rst_n=0, start=0;
  always begin #416 clk=1; #417 clk=0; end
  reg issue=0;
  wire header, take, rhead;
  wire [59:0] cmd;
  wire fault;
  delay #(.D(`HDR)) h(clk,issue,header);
  ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1),.TRUNK_D(90),.FLAG_D(87)) ctl(
    .clk(clk),.rst_n(rst_n),.cfg_fia(8'(`FIA)),.pair_id(1'b0),.start(start),
    .context_len(14'd1),.epoch(16'd0),.in_valid({7'd0,header}),.in_t(112'd0),
    .in_epoch(128'd0),.col_valid(32'd0),.col_fault(32'd0),.cmd(cmd),.fault(fault));
  delay #(.D(`CMD)) c(clk,cmd[1],take);
  delay #(.D(`READ)) r(clk,issue,rhead);
  wire [3:0] nv[0:7],pv[0:7],rd[0:7],prev[0:7];
  wire [255:0] ed[0:7],preve[0:7];
  wire [7:0] ef;
  assign rd[0]={3'b0,rhead};
  assign prev[0]=0;
  assign preve[0]=0;
  for(genvar i=0;i<8;i=i+1) begin:g
    if(i>0) begin
      localparam D=i==1?`HOP1:i==2?`HOP2:i==3?`HOP3:i==4?`HOP4:i==5?`HOP5:i==6?`HOP6:`HOP7;
      delay #(.W(4),.D(D)) f(clk,nv[i-1],rd[i]);
      delay #(.W(4),.D(D)) b(clk,pv[i-1],prev[i]);
      delay #(.W(256),.D(D)) data(clk,ed[i-1],preve[i]);
    end
    // For a single address zero, only owner 0 reads its EP. Its SRAM stores BF16 1.
    qkd_astk_er_owner_st u(.ck(clk),.rst_n(rst_n),.owner_id(3'(i)),.read_v(rd[i]),.read_addr(44'd0),
      .next_v(nv[i]),.prev_v(prev[i]),.prev_data(preve[i]),.prev_fault(1'b0),.prev_addr(44'd0),
      .response_v(pv[i]),.response_data(ed[i]),.fault(ef[i]),.eso_v(1'b0),.com(16'hffff),.esi(64'h3f803f803f803f80));
  end
  wire [16:0] bank;
  delay #(.W(17),.D(`RETURN)) pe(clk,{pv[7][0],ed[7][15:0]},bank);
  // Once V is aligned to its command, retime that coherent group at the bank.
  // HOPs plus 2 relay clocks per hop and 7 local owner clocks form the E path.
  localparam REPAIR=`READ+7+14+`HOP1+`HOP2+`HOP3+`HOP4+`HOP5+`HOP6+`HOP7+`RETURN-`HDR-`CMD;
  wire [150:0] full_group, short_group;
  // The 23 bank command bits and 128 selected V bits are 151 flops per edge.
  // A sentinel checks V-command identity through the proposed stage group.
  wire [150:0] group_in={{16{8'h38}},22'd0,take};
  delay #(.W(151),.D(REPAIR)) repair(clk,group_in,full_group);
  delay #(.W(151),.D(REPAIR-1)) mutant(clk,group_in,short_group);
  integer step, shift, t=-1,e=-1,err=0,nt=0,ne=0,fixed=0,detected=0;
  reg [15:0] sampled;
  initial begin
    if(!$value$plusargs("shift=%d",shift)) shift=0;
    for(step=0;step<490;step=step+1) begin
      @(negedge clk);
      rst_n=step>=10;
      start=step==40;
      issue=step==40+`FIA+2-`HDR+shift;
      @(posedge clk); #1;
      if(step>44 && fault!==0) err=err+1;
      if(step>45 && (|ef)!==0) err=err+1;
      if(take===1) begin t=step; sampled=bank[15:0]; nt=nt+1; end
      if(full_group[0]===1) begin
        if(full_group[150:23]!=={16{8'h38}} || bank!=={1'b1,16'h3f80}) $fatal;
        fixed=fixed+1;
      end
      if(short_group[0]===1) begin
        if(bank[16]!==0 || bank[15:0]!==16'd0) $fatal;
        detected=detected+1;
      end
      if(bank[16]===1) begin e=step; ne=ne+1; if(bank[15:0]!==16'h3f80) $fatal; end
    end
    $display("FIA=%0d cmd_take=%0d E_valid=%0d E_minus_take=%0d E_at_take=%h nt=%0d ne=%0d sticky_errors=%0d",`FIA,t,e,e-t,sampled,nt,ne,err);
    $display("repair_edges=%0d good=%0d short_by_one_rejected=%0d",REPAIR,fixed,detected);
    if(err || nt!=1 || ne!=1 || sampled!==16'd0 || e-t!=REPAIR || fixed!=1 || detected!=1) $fatal;
    $finish;
  end
endmodule
