`timescale 1ps/1fs
module tb_controller #(parameter integer D=215,F=87,MUT=0,FIA=255,JG=2);
    reg clk=0,rst_n=0,start=0;
    always #416.5 clk=~clk;
    wire [59:0] cmd;
    wire go,valid,feedback,busy,fault,join_fault;
    wire [15:0] age;
    // Pair 1 / context 1 generates no receive-side V/e traffic but runs the
    // production FSM through the complete bank and join schedule.
    ot_qwen_tp8_pv_wide_ctl_tbf #(.FIRST_INPUT_AGE(FIA),.RESET_PIN(1),.MUT(MUT),.JOIN_GO(JG),.TRUNK_D(D),.FLAG_D(F)) ctl(
        .clk(clk),.rst_n(rst_n),.cfg_fia(8'd20),.pair_id(1'b1),.start(start),
        .context_len(14'd1),.epoch(16'd1),.in_valid(8'd0),.in_t(112'd0),
        .in_epoch(128'd0),.col_valid({32{feedback}}),.col_fault(32'd0),.cmd(cmd),
        .fault(fault),.busy(busy),.out_age(age));
    ot_dp_dly #(.D(D)) cmd_pipe(.clk(clk),.d(cmd[31]),.q(go));
    ot_qwen_tp8_pv_join_t #(.RESET_PIN(1)) reducer(.clk(clk),.rst_n(rst_n),
        .ts0(1024'd0),.ts1(1024'd0),.ts2(1024'd0),.ts3(1024'd0),.sf(8'd0),.join_go(go),
        .y_valid(valid),.fault(join_fault));
    ot_dp_dly #(.D(F)) flag_pipe(.clk(clk),.d(valid),.q(feedback));
    integer c,go_cycle=-1,out_cycle=-1,ack_cycle=-1,seen_busy=0;
    initial begin
        for(c=0;c<800;c=c+1) begin
            @(negedge clk);
            start=c==24;
            rst_n=c>=8;
            if(cmd[31]) go_cycle=c;
            if(valid) out_cycle=c;
            if(feedback) ack_cycle=c;
            if(fault===1'b1 || join_fault===1'b1) $fatal(1,"fault at %0d, go=%0d ack=%0d",c,go_cycle,ack_cycle);
            if(busy) seen_busy=1;
            if(seen_busy && !busy && c>25) begin
                if(go_cycle!=164+JG) $fatal(1,"join start at %0d, expected %0d",go_cycle,164+JG);
                if(go_cycle<0 || out_cycle<go_cycle+D || ack_cycle!=out_cycle+F)
                    $fatal(1,"premature completion cycle=%0d go=%0d out=%0d ack=%0d",c,go_cycle,out_cycle,ack_cycle);
                $display("PASS go=%0d result=%0d ack=%0d idle=%0d age=%0d params=%0d/%0d",go_cycle,out_cycle,ack_cycle,c,age,D,F);
                $finish;
            end
        end
        $fatal(1,"deadline not reached");
    end
endmodule
