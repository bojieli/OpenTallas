// Ideal 833 ps core clock. The directed test starts after the two guarded
// rings have armed. START is applied at each ring boundary; boot sequencing
// and the other seven vport transports are outside this slice.
reg [31:0] age=0;
always @(posedge clk) age<=age+1;
assign rst_n=1;
assign rst_n_t155=1;
assign cland_fstart_in_i_vport_ES_N_vo_d2=age>=90;
assign cland_reader_start_i_vport_ES_N_vo_d2_0=age>=55;
assign cland_fstart_in_i_pvw__u_ctl_cmd=age>=60;
assign cland_reader_start_i_pvw__u_ctl_cmd_6=age>=94;
assign i_vport_E_N_vo_d2_p_q=0;
function automatic [127:0] tag(input integer t);
    tag={32'h8453ac90 ^ (t*32'd7039),32'h93821ad ^ (t*32'd16001),
         32'hbec0ae2f ^ (t*32'd38011),32'h12349876 ^ (t*32'd19927)};
endfunction
// Production bank/port ownership. Negative values are empty slots.
function automatic integer row(input integer slot, input integer port_n);
    integer r,b,n,t;
    begin
        r=slot/16;
        b=(port_n%4)+4*((r^(port_n/4))&1);
        n=r-(b/4);
        t=256*n+16*b+(slot%16);
        row=(slot<0 || n<0 || t>=1024)?-1:t;
    end
endfunction
// q=0 arrives at controller FIRSTI=cfg_fia+1. Start is asserted before
// edge 201, loaded from the input flop on edge 202 (pa=1).
localparam integer H=6, Q0=202+FIA;
wire [7:0] iv;
wire [111:0] it;
wire [127:0] ie;
wire [59:0] cmd;
wire ctrl_fault;
wire [31:0] gold_q = age - Q0;
generate for (genvar p=0;p<8;p=p+1) begin : headers
    wire signed [31:0] t = row($signed(gold_q),p);
    if(p==3) begin
        assign iv[p]=i_vport_ES_N_vo_d2_q[30];
        assign it[14*p+:14]=i_vport_ES_N_vo_d2_q[28:15];
    end else begin
        assign iv[p]=t>=0;
        assign it[14*p+:14]=t;
    end
    assign ie[16*p+:16]=16'h0142;
end endgenerate
wire signed [31:0] source_t=row($signed(age)-Q0+H,3);
assign w_vport_W_out_t=(age<190)?0:source_t[13:0];
assign w_vport_W_out_valid=(source_t>=0);
assign w_vport_W_out_epoch=16'h0142;
assign w_vport_W_out_v_hi={tag(age),384'b0};
`PV_CONTROLLER ctl (
 .clk(clk), .rst_n(age>=20), .start(age==200), .pair_id(1'b0), .cfg_fia(FIA[7:0]),
 .epoch(16'h0142),.context_len(14'd1024),.in_valid(iv),.in_t(it),.in_epoch(ie),
 .col_valid(32'd0),.col_fault(32'd0),.cmd(cmd),.fault(ctrl_fault));
wire [7:0] iv_gold;
wire [111:0] it_gold;
wire [59:0] cmd_gold;
wire golden_fault;
for(genvar p=0; p<8; p=p+1) begin
    wire signed [31:0] t=row($signed(gold_q),p);
    assign iv_gold[p]=t>=0;
    assign it_gold[14*p+:14]=t[13:0];
end
`PV_CONTROLLER golden (
 .clk(clk),.rst_n(age>=20),.start(age==200),.pair_id(1'b0),.cfg_fia(FIA[7:0]),
 .epoch(16'h0142),.context_len(14'd1024),.in_valid(iv_gold),.in_t(it_gold),.in_epoch(ie),
 .col_valid(32'd0),.col_fault(32'd0),.cmd(cmd_gold),.fault(golden_fault));
assign w_pvS_u_ctl_cmd=cmd;
// Golden pin-level pair: V and header from the same slot reach an unpiped
// column together. Capture the golden word for every legal bank-7/port-3
// take, then compare the sequence observed after the bound transport.
reg [127:0] expected[0:127];
integer issued=0,seen=0,bad=0,fixed_bad=0,mut_bad=0,ctl_bad=0;
integer first_source,first_capture;
wire [127:0] padded,mutant,relative_only;
integer rel_bad=0;
ot_dp_dly #(.D(19),.W(128)) match_relative(.clk(clk),.d(vword),.q(relative_only));
ot_dp_dly #(.D(21),.W(128)) repair(.clk(clk),.d(vword),.q(padded));
ot_dp_dly #(.D(20),.W(128)) mutate(.clk(clk),.d(vword),.q(mutant));
always @(negedge clk) begin
    if(age>=Q0 && age<Q0+80) begin
        if (cmd_gold[8] && cmd_gold[0]) begin
            if (!iv[3] || it[42+:14]!==row($signed(gold_q),3)) $fatal(1,"invalid golden header");
            if(issued==0) first_source=age-H;
            expected[issued]=tag(age-H);
            issued=issued+1;
        end
        if(ctrl_fault!==0 || golden_fault!==0 || cmd!==cmd_gold) ctl_bad=ctl_bad+1;
    end
    if(age>=Q0+45 && age<Q0+132 && take && swap) begin
        if(seen==0) begin
            first_capture=age;
            $display("first source=%0d capture=%0d gold=%032h bound=%032h padded=%032h",first_source,first_capture,expected[seen],vword,padded);
        end
        if(vword!==expected[seen]) bad=bad+1;
        if(relative_only!==expected[seen]) rel_bad=rel_bad+1;
        if(padded!==expected[seen]) fixed_bad=fixed_bad+1;
        if(mutant!==expected[seen]) mut_bad=mut_bad+1;
        seen=seen+1;
    end
    if(age==Q0+132) begin
        $display("boot FIA=%0d relative_only_bad=%0d",FIA,rel_bad);
        $display("CTRL issued=%0d seen=%0d ctrl_fault_edges=%0d hready=%b cready=%b hfault=%b cfault=%b bad=%0d fixed_bad=%0d mutant_bad=%0d",issued,seen,ctl_bad,landing_ready_i_vport_ES_N_vo_d2,landing_ready_i_pvw__u_ctl_cmd,landing_fault_i_vport_ES_N_vo_d2,landing_fault_i_pvw__u_ctl_cmd,bad,fixed_bad,mut_bad);
        if({landing_ready_i_vport_ES_N_vo_d2,landing_ready_i_pvw__u_ctl_cmd,landing_fault_i_vport_ES_N_vo_d2,landing_fault_i_pvw__u_ctl_cmd}!==4'b1100 || issued!=32 || seen!=32 || bad!=seen || fixed_bad!=0 || mut_bad!=seen || ctl_bad!=0 || rel_bad!=seen) $fatal(1);
        $finish;
    end
end
endmodule
