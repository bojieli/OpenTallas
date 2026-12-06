`timescale 1ns/1fs
module tb_sum_phase;
    reg clk=0,rst_n=0,start=0;
    always #0.4165 clk=~clk;
    wire [59:0] cmd;
    wire [511:0] ts;
    wire fault,slice_fault;
    // Pair 1 has no active rows at context 1. It still initializes and reduces
    // all banks under END_FLOOR, requiring no mocked return-valid handshake.
    ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1)) ctl(
        .clk(clk),.rst_n(rst_n),.cfg_fia(8'd20),.pair_id(1'b1),.start(start),
        .context_len(14'd1),.epoch(16'd1),.in_valid(8'd0),.in_t(112'd0),
        .in_epoch(128'd0),.col_valid(32'd0),.col_fault(32'd0),.cmd(cmd),.fault(fault));
    wire [22:0] bc={cmd[30:15],cmd[14:11],cmd[9],cmd[1],cmd[0]};
    ot_qwen_tp8_pv_slice_lc_t #(.RESET_PIN(1)) bank(
        .clk(clk),.rst_n(rst_n),.pv2(256'd0),.pe2(32'd0),.bc(bc),
        .bcx({{3{cmd[26]}},{3{cmd[25]}}}),.ts(ts),.fault(slice_fault));
    integer cycle,issue=-1,ready_edge=-1,go_edge=-1;
    initial begin
        for(cycle=0; cycle<400; cycle=cycle+1) begin
            @(negedge clk);
            rst_n=cycle>=8;
            start=cycle==24;
            if(cmd[25] && cmd[27]) issue=cycle;
            if(go_edge<0 && (fault===1'b1 || slice_fault===1'b1))
                $fatal(1,"unexpected fault before join at %0d",cycle);
            if(ready_edge<0 && ts===512'd0) ready_edge=cycle;
            if(cmd[31]) go_edge=cycle;
            if(go_edge>=0 && cycle==go_edge+10) begin
                if(issue<0 || ready_edge!=go_edge || ready_edge-issue!=10 || ts!==512'd0)
                    $fatal(1,"issue=%0d sum=%0d go=%0d",issue,ready_edge,go_edge);
                $display("PASS issue=%0d sum=%0d go=%0d held_after_go=10",issue,ready_edge,go_edge);
                $finish;
            end
        end
        $fatal(1,"no join");
    end
endmodule
