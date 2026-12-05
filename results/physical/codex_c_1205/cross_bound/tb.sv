`timescale 1ns/1ps
module kv_cland_w1560_ew_0433f(input wire clk,fclk,rst_n,t_rst_n,input [50:0] rst_xn,
    input [5:0] strap_k,input [1559:0] d,output [1559:0] q,output ready,fault);
    ot_dp_clk_landing_cas #(.W(1560),.DEPTH(4),.CONTROL_STATUS_COPY(1),.STATUS_REG(1),
        .GUARD_REG(1),.WFALL(1),.WREG(1),.DSREP(8),.RSTREP(51)) ring(.*);
endmodule
module tb;
    reg clk=0,fclk_t=0,fclk_e=0;
    always #5 clk=~clk;
    initial begin #0.75; forever #5 fclk_t=~fclk_t; end
    initial begin #1.8; forever #5 fclk_e=~fclk_e; end
    reg writer_t=0,writer_e=0,cland_start=0,ft6_reader_start_1=0;
    reg [7:0] raw=0;
    wire rr_t19=raw[0],rr_t23=raw[1],rr_t31=raw[2],rr_t40=raw[3],rr_t63=raw[4],rr_t21=raw[5],
         rst_n_t21=raw[6],rst_n_t58=raw[7];
    wire [5:0] strap_t=6'd2,strap_e=6'd2;
    reg [1559:0] i_ectl_tN_i=0;
    reg [32:0] i_ectl_eN_i=0;
    wire [1558:0] a_bt_o,bt;
    wire [31:0] a_be_o,be;
    wire t_ready,t_fault,e_ready,e_fault,t_epoch,e_epoch;
    wire tr,tf,er,ef,te,ee;
    kv3_hgland_e dut(.*);
    reference gold(.a_bt_o(bt),.a_be_o(be),.t_ready(tr),.t_fault(tf),.e_ready(er),.e_fault(ef),
                   .t_epoch(te),.e_epoch(ee),.*);
    integer cycle=0,bad=0,live=0,tfault=0,tactive=0,eactive=0;
    reg [1592:0] history[0:3];
    always @(posedge fclk_t) begin #0.1; writer_t<=gold.cland_reader_start_i_ectl_Q_N_tN_4 && !(cycle>=330 && cycle<410); end
    always @(posedge fclk_e) begin #0.1; writer_e<=gold.cland_reader_start_i_ectl_Q_N_eN_4; end
    always @(negedge clk) begin
        cycle=cycle+1;
        for(integer j=0;j<8;j++) raw[j]<=cycle>j+7 && !(cycle>=480 && cycle<520+j);
        cland_start<=cycle>=24 && !(cycle>=480 && cycle<550);
        ft6_reader_start_1<=cycle>=36 && !(cycle>=480 && cycle<544);
        for(integer j=0;j<1560;j+=32) i_ectl_tN_i[j+:32] <= $urandom;
        i_ectl_eN_i <= {$urandom,$urandom};
    end
    always @(posedge clk) begin
        history[0]<={te,ee,be,bt};
        for(integer j=1;j<4;j++) history[j]<=history[j-1];
        #0.3;
        if(cycle>5) begin
            if({t_ready,t_fault,e_ready,e_fault} !== {tr,tf,er,ef} ||
               {t_epoch,e_epoch,a_be_o,a_bt_o} !== history[3]) bad++;
            if(tr && er) live++;
            if(tf) tfault++;
            if(te) tactive++;
            if(ee) eactive++;
        end
        if(cycle==900) begin
            $display("checked=895 mismatches=%0d both_ready=%0d t_fault=%0d t_epoch_high=%0d e_epoch_high=%0d",bad,live,tfault,tactive,eactive);
            if(bad!=0 || live<100 || tfault==0 || tactive<100 || eactive<100) $fatal;
            $finish;
        end
    end
endmodule
