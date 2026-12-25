`timescale 1ns/1ps
// KV-SIGN 2026-12-25: token lock of the KV host root, in the hub_Wi parent in front of the signed token endpoint.
// kv_flush = the KV die has stopped on a fault (never set in normal running, held until its reset).  While it is set a finished
// result reaches the endpoint as a fault that is not finished: no token retires, the fault stays visible to the host, and the
// result credit still returns.  Combinational: no state, no added cycle.
module qkd_hubwi_token_lock (
    input  wire       kv_flush,
    input  wire       result_done_i, result_fault_i,
    input  wire [3:0] result_cause_i,
    output wire       result_done_o, result_fault_o,
    output wire [3:0] result_cause_o
);
    localparam [3:0] CAUSE_KV_STOP = 4'he;
    assign result_done_o  = result_done_i & ~kv_flush;
    assign result_fault_o = result_fault_i | kv_flush;
    assign result_cause_o = (kv_flush & ~result_fault_i) ? CAUSE_KV_STOP : result_cause_i;
endmodule
