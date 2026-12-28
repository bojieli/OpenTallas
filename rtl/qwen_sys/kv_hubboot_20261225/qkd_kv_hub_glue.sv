`timescale 1ns/1ps
// KV-HG 2026-12-25: small cells of hub_C around the boot-loaded lane values.

// Fault lock of the token path (KV-SIGN / KV-PC-LDPR): a unit fault of the attention service is held until the next die reset and
// raises kv_flush, so no token computed with it can leave.  f -> flush_out: 2 edges.  flush_in -> flush_out: no register (one cycle
// more lets a token out).  Watched from arm on (setup_ready of the boot loader: all images loaded): a fault that is still up then is taken, a
// pulse before it is not (registers without reset settle during boot; a false hold would block the die until the next reset).
// EN = 0: the old path (flush_out = flush_in).  MUT (bench): 1 = not held, 2 = input 0 not connected, 3 = armed from the reset on.
// LOCK: the inputs that may lock.  The others keep their old way through the fault root of the calendar block only.
module qkd_kv_flush_lock #(parameter integer NF = 13, parameter integer EN = 1, parameter integer MUT = 0, parameter [NF-1:0] LOCK = {NF{1'b1}}) (
    input wire ck, rst_n, arm, input wire [NF-1:0] f, input wire flush_in, output wire flush_out);
    reg [NF-1:0] f_q; reg held;
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin f_q <= {NF{1'b0}}; held <= 1'b0; end
        else begin f_q <= ((MUT == 2) ? {f[NF-1:1], 1'b0} : f) & {NF{arm || MUT == 3}}; held <= (|(f_q & LOCK)) | (held && MUT != 1); end
    assign flush_out = flush_in | (held && EN != 0);
endmodule

// Launch of the E read of one stack: each request of the control tile leaves n + 5 edges later (boot field E_DLY) with the bank
// address of the owner chain: er = {port 3..0 {t[12:9], t[6:0]}, valid 3..0}.  rq = {port 3..0 {t[13:0], valid}}.
module qkd_kv_er_launch (input wire ck, input wire [35:0] n, input wire [59:0] rq, output wire [47:0] er);
    genvar k;
    generate for (k = 0; k < 4; k = k + 1) begin : g_p
        wire [14:0] a = rq[15*k +: 15];
        qkd_kv_lane_ring #(.W(12), .NB(9)) u_r (.ck(ck), .n(n[9*k +: 9]), .d({a[13:10], a[7:1], a[0]}), .q({er[4 + 11*k +: 11], er[k]}));
    end endgenerate
endmodule

// End of the old E read tap at the bottom hg block: the V port lanes of the counted pv / hgi blocks stay driven and landed, one kept
// register row takes them, nothing reads it.
(* keep, keep_hierarchy = "yes" *) module qkd_kv_lane_end #(parameter integer W = 48) (input wire ck, input wire [W-1:0] d);
    (* keep = "true", dont_touch = "true" *) reg [W-1:0] q;
    always @(posedge ck) q <= d;
endmodule

// FIRST_INPUT_AGE travels twice in image 10: as age_pv through the control core (used by the control tile) and as a boot field of
// hub_C (used by the compiler's lane check).  Both must agree.  Compared once, 1023 edges after the fields are valid, when the
// longest age_pv lane has settled; a difference is held until power-on reset and joins the loader fault (no start).
module qkd_kv_fia_check #(parameter integer MUT = 0) (input wire ck, por_n, ok, input wire [17:0] field, age, input wire i_fault, output wire o_fault);
    (* keep *) reg [1:0] ps; reg [10:0] c; reg [17:0] a, b; reg ne, bad;
    always @(posedge ck or negedge por_n) if (!por_n) ps <= 2'b00; else ps <= {ps[0], 1'b1};
    always @(posedge ck) begin a <= field; b <= (MUT == 1) ? {age[17:9], field[8:0]} : age; ne <= a != b; end
    always @(posedge ck or negedge ps[1])
        if (!ps[1]) begin c <= 11'd0; bad <= 1'b0; end
        else begin if (!ok) c <= 11'd0; else if (!c[10]) c <= c + 11'd1; if (c == 11'd1023 && ne) bad <= 1'b1; end
    assign o_fault = i_fault | bad;
endmodule
