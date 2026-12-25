`timescale 1ns/1ps
// KV-AREA-RST A: the REAL host reset sequencer and step-acceptance path (qkd_host_rst_role_pins -> ot_qwen_sys_rst_seq,
// qkd_host_ctl_service_pins -> qkd_host_ctl -> ot_qfd_pkgctl), the generator's kvhw_settle gate on service_ready, and the
// staged reset legs (die 80 stages, hbm 76) with the destination synchronisers (2 / 5 / 6).  The host is the worst case: it
// asks to start a step in every cycle in which SYS_STATUS says ready.  GATE=0 is the negative control.
module tb;
    parameter integer GATE = 128;
    reg clk = 0, run = 0; always #0.4165 if (run) clk = ~clk;
    reg por_n = 1, soft_rst = 0, start = 0;
    reg [7:0] boot_done = 0, boot_ok = 8'hFF;
    wire host_rst_n, link_rst_n, hbm_rst_n, boot_go, die_rst_n, sys_ready, boot_fault;
    wire [3:0] bstate, berr; wire [31:0] bcyc;
    qkd_host_rst_role_pins #(.NL(2), .ND(8), .T_LINK(20000), .T_HBM(20000)) u_rst (
        .clk(clk), .por_n(por_n), .soft_rst(soft_rst), .die_id(3'd0), .link_up(2'b11), .boot_done(boot_done), .boot_ok(boot_ok),
        .host_rst_n(host_rst_n), .link_rst_n(link_rst_n), .hbm_rst_n(hbm_rst_n), .boot_go(boot_go), .die_rst_n(die_rst_n),
        .sys_ready(sys_ready), .boot_fault(boot_fault), .boot_state(bstate), .boot_err(berr), .boot_cycles(bcyc));
    wire svc;
    generate if (GATE != 0) begin : g
        kvhw_settle #(.N(GATE)) u (.clk(clk), .arst_n(die_rst_n), .d(1'b1), .q(svc));
    end else begin : g
        assign svc = 1'b1;
    end endgenerate
    wire [181:0] hc; wire [119:0] res;
    qkd_host_ctl_service_pins #(.ENABLE_SERVICE(1)) u_ctl (
        .ck(clk), .rst_n(host_rst_n), .sys_ready(sys_ready), .pb_fault(1'b0), .die_id(3'd0), .req({60'd0, start}), .pr(143'd0),
        .tk(744'd0), .service_abort(1'b0), .service_ready(svc), .begin_block(1'b0), .epoch_fault(1'b0), .service_ready8(8'hFF),
        .hc(hc), .res(res));
    // staged legs
    wire [80:0] dn; assign dn[0] = die_rst_n;
    wire [76:0] hn; assign hn[0] = hbm_rst_n;
    genvar i;
    generate
        for (i = 0; i < 80; i = i + 1) begin : d ot_dp_rrelay_aa c (.clk(clk), .d(dn[i]), .q(dn[i+1])); end
        for (i = 0; i < 76; i = i + 1) begin : h ot_dp_rrelay_aa c (.clk(clk), .d(hn[i]), .q(hn[i+1])); end
    endgenerate
    wire dst2, dst5, dst6, phy;
    ot_dp_rsync #(.W(1), .S(2)) s2 (.clk(clk), .a(dn[80]), .q(dst2));
    ot_dp_rsync #(.W(1), .S(5)) s5 (.clk(clk), .a(dn[80]), .q(dst5));
    ot_dp_rsync #(.W(1), .S(6)) s6 (.clk(clk), .a(dn[80]), .q(dst6));
    ot_dp_rsync #(.W(1), .S(2)) sp (.clk(clk), .a(hn[76]), .q(phy));

    integer low = 0, cyc = 0, errs = 0, t_die, t_hbm, t_go, t2, t5, t6, tp, t_step, t_ready, accepted = 0, boots = 0;
    always @(posedge clk) cyc <= cyc + 1;
    reg die_d = 0, hbm_d = 0, d2 = 0, d5 = 0, d6 = 0, p = 0, rdy = 0;
    always @(negedge clk) begin
        if (die_rst_n === 1 && !die_d) begin t_die = cyc; boots = boots + 1; end
        if (hbm_rst_n === 1 && !hbm_d) t_hbm = cyc;
        if (boot_go === 1) begin t_go = cyc; if (phy !== 1) begin errs++; $display("FAIL boot_go with phy in reset cyc=%0d", cyc); end end
        if (dst2 === 1 && !d2) t2 = cyc;
        if (dst5 === 1 && !d5) t5 = cyc;
        if (dst6 === 1 && !d6) t6 = cyc;
        if (phy === 1 && !p) tp = cyc;
        if (u_ctl.u_core.ready_q === 1 && !rdy) t_ready = cyc;
        // the invariant: the controller may only see READY while every destination class is out of reset
        // (while the source holds the die reset released; on a re-assert the ready register is allowed its 2 pipeline cycles)
        low = (die_rst_n === 1) ? 0 : low + 1;
        if (u_ctl.u_core.ready_q === 1 && low > 3) begin errs++; $display("FAIL ready stays after a die reset assert cyc=%0d", cyc); end
        if (u_ctl.u_core.ready_q === 1 && die_rst_n === 1 && !(dst2 === 1 && dst5 === 1 && dst6 === 1)) begin
            if (errs < 4) $display("FAIL ready with a destination in reset cyc=%0d dst=%b%b%b", cyc, dst2, dst5, dst6); errs++; end
        if (hc[38] === 1) begin
            accepted++; t_step = cyc;
            if (!(dst2 === 1 && dst5 === 1 && dst6 === 1)) begin $display("FAIL step issued with a destination in reset cyc=%0d", cyc); errs++; end
        end
        die_d = die_rst_n === 1; hbm_d = hbm_rst_n === 1; d2 = dst2 === 1; d5 = dst5 === 1; d6 = dst6 === 1; p = phy === 1; rdy = u_ctl.u_core.ready_q === 1;
    end
    // boot responder: boot_done a few cycles after boot_go (fast HBM check: worst case for the ordering)
    always @(posedge clk) if (boot_go === 1) begin repeat (3) @(posedge clk); boot_done <= 8'hFF; end

    task report(input [255:0] what);
        $display("%0s: hbm_rel@src=%0d phy=%0d(+%0d) boot_go=+%0d die_rel@src=%0d dst2=+%0d dst5=+%0d dst6=+%0d ready=+%0d first_step=+%0d accepted=%0d",
                 what, t_hbm, tp, tp - t_hbm, t_go - t_hbm, t_die, t2 - t_die, t5 - t_die, t6 - t_die, t_ready - t_die, t_step - t_die, accepted);
    endtask
    task power_cycle;
        begin
            por_n = 0; boot_done = 0; #3;
            if (!(dst2 === 0 && dst5 === 0 && dst6 === 0 && phy === 0)) begin errs++; $display("FAIL destinations not asserted without a clock"); end
        end
    endtask
    // host: one request in the very cycle SYS_STATUS turns ready (rejected by the controller while the gate is closed), and a
    // second one 200 cycles later.  One process drives `start`.
    reg sr_d = 0; integer since = 0;
    always @(negedge clk) begin
        since = (sys_ready === 1) ? since + 1 : 0;
        start <= (sys_ready === 1 && !sr_d) || since == 200;
        sr_d <= sys_ready === 1;
    end
    initial begin
        #1 power_cycle; run = 1; repeat (10) @(posedge clk); @(negedge clk) por_n = 1;
        repeat (900) @(posedge clk); report("POWER-UP");
        if (accepted < 1) begin errs++; $display("FAIL no step accepted"); end
        // re-assert / re-release mid-operation by soft reset (sequencer restarts; the controller stays out of reset)
        accepted = 0; @(negedge clk) soft_rst = 1; boot_done = 0; @(negedge clk) soft_rst = 0;
        repeat (8) @(posedge clk); #0.01;
        if (!(dst2 === 0 && dst5 === 0 && dst6 === 0)) begin errs++; $display("FAIL soft reset did not reach the destinations"); end
        repeat (900) @(posedge clk); report("SOFT-RESET");
        if (boots < 2) begin errs++; $display("FAIL no second die release"); end
        // mid-operation power-on reset, clock stopped at the assert
        accepted = 0; @(negedge clk) run = 0; #2 power_cycle; run = 1; repeat (10) @(posedge clk); @(negedge clk) por_n = 1;
        repeat (900) @(posedge clk); report("POR-AGAIN");
        if (accepted < 1) begin errs++; $display("FAIL no step accepted after the second power-on"); end
        $display("%s GATE=%0d errs=%0d", errs ? "TB_FAIL" : "TB_PASS", GATE, errs);
        $finish;
    end
    initial begin #20000; $display("TB_FAIL timeout"); $finish; end
endmodule
