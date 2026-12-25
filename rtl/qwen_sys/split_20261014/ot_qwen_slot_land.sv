`timescale 1ns/1ps
// =====================================================================================================================
// PAIR-ELASTIC 2026-12-06 (owner: "no one designs accelerators with a fixed latency budget in hardware").
// LATENCY-INSENSITIVE RECEIVE of the static slot link (QC <-> KV pair link).  Built only with +define+OT_PAIR_ELASTIC;
// instantiated by ot_qwen_static_slot_ctl, ot_qwen_static_slot_ctl_sfm (KV master) and ot_qwen_static_slot_ctl_s7
// (compute master) in place of their fixed-date receive check.  Without the define none of those files changes.
//
// Before: the RX calendar fires rx_expect_v at the compiled PIN-ARRIVAL cycle and the frame must be on the pins in that
// very cycle (rv && ev, slot == expected, else epoch abort).  LINK_PHY and CAL_OFS are then exact numbers: one package
// edge or one register more on either die aborts the pair at admission (KV-PAIR 12-06: zero tolerance, measured).
//
// Now: a frame is accepted on its OWN header, whenever it arrives:
//   pin valid + CRC + epoch8 == this epoch + format bits + slot8 == the next slot IN ORDER (arrival count mod 64)
//                                                           ->  landing store entry [slot mod D], present = 1
// and the RX calendar event (ev, es = the expected slot) is the READ date of that slot:
//   present[es] (and the stored slot == es)  ->  take: data out, present cleared (one read per arrival, as the TX map)
//   the frame of slot es is on the pins in the read cycle itself  ->  bypass (zero added latency: an image compiled
//                                                                     with no slack still passes at its exact date)
// rx_v / rx_flit keep their cycle relative to the read, so every consumer keeps its calendar date.  The receiver is
// independent of the package edge count and of the register depth of either die's link path inside the window
//   0 <= read date - arrival < the time the sender needs to send D further frames (at most 1 per cycle: >= D cycles)
// The slack is a property of the COMPILE (link latency compiled = as built + S), no longer of the hardware.
//
// Faults (same cause bits as the fixed-date receive, all abort the epoch; nothing is ever silently dropped):
//   [0] CRC mismatch of ANY frame on the pins
//   [1] format / stale or foreign epoch / slot out of ORDER of any frame: the sender numbers its frames 0, 1, 2 ... mod 64
//       per epoch (all three link ends), so a duplicated, lost or re-numbered frame is refused when it (or its successor)
//       ARRIVES, not when its slot is next read
//   [2] read of a slot that has not arrived (arrival LATER than the read date: slack exhausted, or frame lost)
//   [3] overwrite: a frame lands on an entry that still holds an unread frame (duplicate slot, or more than D early)
// Storage: D x FW payload flops (no reset), D x 6 tag flops, D present flops, 6 arrival-count flops.  D = OT_PAIR_ELASTIC_DEPTH, default 16
// since 2026-12-25 (link slack 5; no plan, bind or kit passes a value, so both dies build this default; the binder stops when
// the plan row or the tools name another depth: tools/die_plan/pair_cdc.py).  64 = one entry per slot, no aliasing.
// =====================================================================================================================
`ifndef OT_PAIR_ELASTIC_DEPTH
 `define OT_PAIR_ELASTIC_DEPTH 16
`endif
module ot_qwen_slot_land #(
    parameter integer FW=548, CW=16, PW=FW+19+CW, D=`OT_PAIR_ELASTIC_DEPTH
)(
    input  wire          clk, rst_n,
    input  wire          epoch_begin, epoch_abort,
    input  wire          rv,              // registered pin valid
    input  wire [PW-1:0] rf,              // registered pin frame {CRC, 0, epoch8, 0, data-valid1, slot8, payload}
    input  wire [CW-1:0] rx_crc,          // CRC of rf[FW+18:0] (the control's own CRC tree, aligned with rf)
    input  wire [7:0]    re,              // this end's epoch (registered)
    input  wire          ev,              // compiled read of slot es (the RX calendar event, registered)
    input  wire [5:0]    es,
    output wire [3:0]    fault,           // {overwrite, not arrived, format/epoch, crc}
    output wire          take,            // the read finds its frame: rx_v next edge
    output wire [FW-1:0] data             // rx_flit next edge
);
    localparam integer AW=$clog2(D);
    initial if(!(D==16 || D==32 || D==64))$error("ot_qwen_slot_land: D must be 16, 32 or 64");
    reg [D-1:0]  present;
    reg [FW-1:0] mem [0:D-1];
    reg [5:0]    tag [0:D-1];             // full slot of the resident frame
    wire [5:0] fslot=rf[FW+5:FW];
    wire crc_ne=(rx_crc!==rf[PW-1-:CW]);
    wire fmt_ne=(rf[FW+7:FW+6]!==2'b00 || rf[FW+17-:8]!==re || rf[FW+8]!==1'b1 || rf[FW+9]!==1'b0 || rf[FW+18]!==1'b0);
    reg [5:0] acnt;                       // frames accepted this epoch mod 64 = the slot the next frame must carry
    wire ord_ne=(rf[FW+5:FW]!==acnt);
    wire f_ok=rv && !crc_ne && !fmt_ne && !ord_ne;   // the next frame of THIS epoch, proven by its own header
    wire hit=present[es[AW-1:0]] && tag[es[AW-1:0]]==es;
    wire byp=f_ok && ev && fslot==es && !hit;
    wire land_wr=f_ok && !byp && !epoch_abort;
    wire over=land_wr && present[fslot[AW-1:0]];
    assign fault={over, ev && !hit && !byp, rv && !crc_ne && (fmt_ne || ord_ne), rv && crc_ne};
    assign take=ev && (hit || byp);
    assign data=byp ? rf[FW-1:0] : mem[es[AW-1:0]];
    always @(posedge clk)if(land_wr && !over)begin
        mem[fslot[AW-1:0]]<=rf[FW-1:0];tag[fslot[AW-1:0]]<=fslot;
    end
    always @(posedge clk or negedge rst_n)
        if(!rst_n)begin present<={D{1'b0}};acnt<=6'd0; end
        else if(epoch_begin)begin present<={D{1'b0}};acnt<=6'd0; end
        else if(!epoch_abort)begin
            if(f_ok)acnt<=acnt+6'd1;
            if(ev && hit)present[es[AW-1:0]]<=1'b0;
            if(land_wr && !over)present[fslot[AW-1:0]]<=1'b1;
        end
endmodule
`ifdef OT_QC_GS_LINK
// S81-RTL-MAIN 2026-12-25 (QC glue timing): ot_qwen_slot_land with the CRC result and the slot select taken from registers beside rf.  Its own module:
// the other users of ot_qwen_slot_land are untouched by the switch.  Same fault, take, present and data of every take, same cycles
// (tools/qwen_split/record32/prove_link_stages.sh L2).
module ot_qwen_slot_land_gs #(
    parameter integer FW=548, CW=16, PW=FW+19+CW, D=`OT_PAIR_ELASTIC_DEPTH
)(
    input  wire          clk, rst_n,
    input  wire          epoch_begin, epoch_abort,
    input  wire          rv,              // registered pin valid
    input  wire [PW-1:0] rf,              // registered pin frame {CRC, 0, epoch8, 0, data-valid1, slot8, payload}
    input  wire          crc_ne_i,        // CRC(rf[FW+18:0]) != rf's CRC field, from ot_qwen_crc_split_ne, aligned with rf
    input  wire [5:0]    fslot_n,         // slot field of the frame one register earlier (rf's own D)
    input  wire [7:0]    re,              // this end's epoch (registered)
    input  wire          ev,              // compiled read of slot es (the RX calendar event, registered)
    input  wire [5:0]    es,
    output wire [3:0]    fault,           // {overwrite, not arrived, format/epoch, crc}
    output wire          take,            // the read finds its frame: rx_v next edge
    output wire [FW-1:0] data             // rx_flit next edge
);
    localparam integer AW=$clog2(D);
    initial if(!(D==16 || D==32 || D==64))$error("ot_qwen_slot_land_gs: D must be 16, 32 or 64");
    reg [D-1:0]  present;
    reg [FW-1:0] mem [0:D-1];
    reg [5:0]    tag [0:D-1];             // full slot of the resident frame
    wire [5:0] fslot=rf[FW+5:FW];
    wire crc_ne=crc_ne_i;
    wire fmt_ne=(rf[FW+7:FW+6]!==2'b00 || rf[FW+17-:8]!==re || rf[FW+8]!==1'b1 || rf[FW+9]!==1'b0 || rf[FW+18]!==1'b0);
    reg [5:0] acnt;                       // frames accepted this epoch mod 64 = the slot the next frame must carry
    wire ord_ne=(rf[FW+5:FW]!==acnt);
    wire f_ok=rv && !crc_ne && !fmt_ne && !ord_ne;   // the next frame of THIS epoch, proven by its own header
    wire hit=present[es[AW-1:0]] && tag[es[AW-1:0]]==es;
    wire byp=f_ok && ev && fslot==es && !hit;
    wire land_wr=f_ok && !byp && !epoch_abort;
    wire over=land_wr && present[fslot[AW-1:0]];
    assign fault={over, ev && !hit && !byp, rv && !crc_ne && (fmt_ne || ord_ne), rv && crc_ne};
    assign take=ev && (hit || byp);
    // S81-RTL-MAIN 12-25: neither the read mux nor the 554 x D write enables wait for the frame check.  Read: without a hit the only data
    // that can be taken is the frame on the pins (take needs byp).  Write: an entry that holds no unread frame is written with any
    // frame; `present`, set only by a checked frame, alone says that the entry counts.  take, fault, present and the data of every take: unchanged.
    assign data=hit ? mem[es[AW-1:0]] : rf[FW-1:0];
    reg [D-1:0] fsel;                     // one-hot fslot, registered with rf
    always @(posedge clk) fsel<={{(D-1){1'b0}},1'b1}<<fslot_n[AW-1:0];
    for(genvar k=0;k<D;k=k+1)begin:g_w
        always @(posedge clk)if(fsel[k] && rv && !present[k])begin mem[k]<=rf[FW-1:0];tag[k]<=fslot; end
    end
    always @(posedge clk or negedge rst_n)
        if(!rst_n)begin present<={D{1'b0}};acnt<=6'd0; end
        else if(epoch_begin)begin present<={D{1'b0}};acnt<=6'd0; end
        else if(!epoch_abort)begin
            if(f_ok)acnt<=acnt+6'd1;
            if(ev && hit)present[es[AW-1:0]]<=1'b0;
            if(land_wr && !over)present[fslot[AW-1:0]]<=1'b1;
        end
endmodule
`endif
