`timescale 1ns/1ps
// FUND-KVHUB 12-03: optional registered stations on the one-way fault input `a` of qkd_astk_fault_join (kv3_hub_Wo bin
// kf -> u_hp_fault_1, 1.86 mm).  The join is a sticky status (q <= a | b, b = q at the instance), so staging `a` only
// delays the fault report by A_STAGES edges; no data, issue or result edge moves.  Every cycle is sampled, so a one-cycle
// pulse is not lost.  A_STAGES = 0 (default) is the unchanged join.  Not instantiated by any bound kit yet.
// MUT (bench negative control): the first station samples every second cycle only.
module qkd_astk_fault_join_ast #(parameter integer A_STAGES = 0, parameter integer PORT_REGS = 0, parameter integer MUT = 0)
  (input wire ck, rst_n, input wire a, b, output wire q);
    wire a_s;
    generate if (A_STAGES == 0) begin : g_direct
        assign a_s = a;
    end else begin : g_st
        // one flop a station, kept apart so the placer can spread them along the leg
        (* keep *) reg [A_STAGES-1:0] st;
        reg ph;
        integer k;
        always @(posedge ck or negedge rst_n)
            if (!rst_n) begin st <= {A_STAGES{1'b0}}; ph <= 1'b0; end
            else begin
                ph <= (MUT != 0) ? ~ph : 1'b0;
                if (!ph) st[0] <= a;
                for (k = 1; k < A_STAGES; k = k + 1) st[k] <= st[k-1];
            end
        assign a_s = st[A_STAGES-1];
    end endgenerate
    qkd_astk_fault_join #(.PORT_REGS(PORT_REGS)) u_join (.ck(ck), .rst_n(rst_n), .a(a_s), .b(b), .q(q));
endmodule
