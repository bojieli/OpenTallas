`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// Qwen KV die, RTL-BUILD-KV/BOOT 2026-10-18 (results/arch/qwen_kv_boot_path_1018/note.md): the embedding gateway for
// the STATIC KV die, successor of qkd_embgw_boot.  The legacy gateway sent BOOT_WR / BOOT_END over four credit links
// (emf_<q> / emr_<q>) to the per-stack embedding strips (ot_qfd_emb_strip in qkd_land) and took {count, checksum}
// STATUS back; the static die removed the strips, so those links have no far end.  This cell does the strips' boot
// job itself, at the gateway:
//   hb {v, end, E 25, data 256} (host boot words, BD-word skid, hb_cr = one credit a word taken: the HOST boot
//   boundary, owner rule 10-14: credits stay at the boot / off-die boundaries)
//   BOOT_WR  -> map E (ot_qfd_emb_pkg.emb_loc, the strip's map, unchanged) -> ONE registered boot word a send edge
//               bw = {data 256, address 29 = {bank, col, row}, pc 5, stack 2, v} to the writer-side chain root
//               (qkd_kv_es_fan_root2_b), which carries it on the existing static PC chain to the home PC's station
//               (qkd_kv_pc_chain_station_b) -> that PC's HOST slice land_es (the slice's landing source, unchanged
//               qkd_host_pc_slice_die) -> the slice's boot-qualified static arbiter -> es merge _b -> the controller.
//               count + checksum (sum of crc_sector(E, data) mod 2^32, the strip's definition, cumulative from
//               reset as the strips' were) are taken on the words as sent.
//   BOOT_END -> expected {count [31:0], checksum [63:32]} (the HOST dispatcher sends it only after every boot write's
//               REAL controller completion has retired on its commit-order ledger); emb_ready drops, and HOLD edges
//               later rises iff the sums match (else fault code bit 5).  HOLD keeps the not-ready phase the HOST
//               boot barrier (qkd_host_emb_boot_barrier, require_fresh) must observe; the legacy STATUS round trip
//               gave the same window.
//   Re-load: a BOOT_WR at the skid head while emb_ready is high first drops emb_ready and holds the stream HOLD edges
//               (REOPEN), so every PC's es merge _b has handed its controller face back to the HOST slice before the
//               first new word can reach it (the est trunk is shorter than HOLD edges).  The HOST stops the static
//               programme before a re-load (boot is the exceptional phase).
//   est = {cause 11, fault, emb_ready}: cause [7:0] fault code ([0] BOOT_WR sector out of range, [5] sum mismatch),
//   [8] 0 (no strip link), [9] boot skid overrun, [10] 0 (no strip link credits).
// Pacing: one send every GAP edges (GAP >= 1).  A PC receives one word per 128 consecutive sectors of an ascending
// image; the slice's 4-word landing queue and the controller's static queue absorb the HBM side (credits inside the
// slice); an over-full slice queue is a fault there, never a stall here (boot contract, note.md).
// MUT (bench only): 1 = BOOT_WR mapped to pc ^ 1; 2 = BOOT_END checks the count only; 3 = no REOPEN (emb_ready stays
// high while a re-load is written).
// MUT 4 = the accumulator takes ck_c one edge early (misaligned with the checksum pipe); 5 = the compare ignores a
// word still in the pipe; 6 = one CRC mask bit wrong.
// ---------------------------------------------------------------------------------------------------------------------
module qkd_embgw_boot_s #(
    parameter integer BD   = 4,
    parameter integer GAP  = 1,
    parameter integer HOLD = 64,
    parameter integer ROW0 = 24427,
    parameter integer MUT  = 0
) (
    input  wire          ck,
    input  wire          rst_n,
    input  wire [282:0]  hb,
    output reg           hb_cr,
    output wire [12:0]   est,
    output reg  [292:0]  bw
);
    import ot_qfd_emb_pkg::*;
    localparam integer BA = (BD <= 2) ? 1 : $clog2(BD);
    localparam integer GW = (GAP <= 1) ? 1 : $clog2(GAP + 1);
    localparam integer HW = $clog2(HOLD + 2);
    // ---- reset: asynchronous assert, synchronous release (as qkd_embgw_boot) ----
    reg rs0, rs;
    always @(posedge ck or negedge rst_n) if (!rst_n) begin rs0 <= 1'b0; rs <= 1'b0; end else begin rs0 <= 1'b1; rs <= rs0; end
    // ---- hb pin capture ----
    reg          hbv_p, hbe_p;
    reg [24:0]   hbs_p;
    reg [255:0]  hbd_p;
    always @(posedge ck or negedge rs) if (!rs) hbv_p <= 1'b0; else hbv_p <= hb[0];
    always @(posedge ck) begin hbe_p <= hb[1]; hbs_p <= hb[26:2]; hbd_p <= hb[282:27]; end
    // ---- boot skid ----
    reg  [281:0] bq [0:BD-1];
    reg  [BA:0]  bwp, brp;
    wire         bne    = (bwp != brp);
    wire         bfull  = (bwp[BA-1:0] == brp[BA-1:0]) && (bwp[BA] != brp[BA]);
    wire [281:0] bh     = bq[brp[BA-1:0]];
    wire         bh_end = bh[281];
    wire [24:0]  bh_e   = bh[280:256];
    wire [255:0] bh_d   = bh[255:0];
    always @(posedge ck) if (hbv_p && !bfull) bq[bwp[BA-1:0]] <= {hbe_p, hbs_p, hbd_p};
    // ---- pacing / REOPEN ----
    reg  [GW-1:0] gc;
    reg  [HW-1:0] wc, hold;
    reg           emb_ready, pend, f_bq, ck_v;
    wire          reopen = bne && !bh_end && emb_ready && MUT != 3;
    wire          go     = bne && (gc == 0) && (wc == 0) && !reopen;
    wire [25:0]   loc    = emb_loc(bh_e);             // {valid, stack, pc, bank, col, row_off}
    wire [4:0]    mpc    = (MUT == 1) ? (loc[22:18] ^ 5'd1) : loc[22:18];
    wire [18:0]   mrow   = 19'(ROW0) + 19'(loc[7:0]);
    // ---- checksum pipe (KV-HUBWI-EMBGW 11-30): word register, then the CRC as one XOR tree a bit ----
    // crc_sector (ot_qfd_emb_pkg) is a 288-step bit-serial loop; in front of a flop it synthesises as a chain of about
    // 96 gate levels.  The CRC is affine over GF(2), so bit j = CRC_K[j] ^ (xor of the message bits in CRC_Mj): at most
    // 153 terms, 8 XOR2 levels.  The skid-head word is registered first (ck_e, ck_d), then reduced (ck_c).  The extra
    // edge sits only in front of the accumulator, which is read HOLD edges after BOOT_END: no output moves a cycle.
    // CRC_K = crc of the all-zero message; CRC_Mj = the message bits {data[255:0], 7'd0, E[24:0]} that flip bit j
    localparam [31:0] CRC_K = 32'h6ab6b2d5;
    localparam [287:0] CRC_M0 = 288'h04d101df481b4e5af182fa07eb46de2f17830a34c6f00657cee3d501744821120198da27;
    localparam [287:0] CRC_M1 = 288'h09a203be90369cb5e305f40fd68dbc5e2f0614698de00caf9dc7aa02e89042250131b44e;
    localparam [287:0] CRC_M2 = 288'h1344077d206d396bc60be81fad1b78bc5e0c28d31bc0195f3b8f5405d120844a0063689d;
    localparam [287:0] CRC_M3 = 288'h26880efa40da72d78c17d03f5a36f178bc1851a6378032be771ea80ba241089500c6d13a;
    localparam [287:0] CRC_M4 = 288'h4d101df481b4e5af182fa07eb46de2f17830a34c6f00657cee3d50174482112a018da275;
    localparam [287:0] CRC_M5 = 288'h9a203be90369cb5e305f40fd68dbc5e2f0614698de00caf9dc7aa02e89042255011b44ea;
    localparam [287:0] CRC_M6 = 288'h3091760d4ec8d8e6913c7bfd3af155eaf74187057af193a47616955c664065b801ae53f2;
    localparam [287:0] CRC_M7 = 288'h6122ec1a9d91b1cd2278f7fa75e2abd5ee830e0af5e32748ec2d2ab8cc80cb71015ca7e5;
    localparam [287:0] CRC_M8 = 288'hc245d8353b23639a44f1eff4ebc557abdd061c15ebc64e91d85a5571990196e300b94fca;
    localparam [287:0] CRC_M9 = 288'h805ab1b53e5d896e786125ee3ccc7178ad8f321f117c9b747e577fe2464b0cd400ea45b2;
    localparam [287:0] CRC_M10 = 288'h046462b534a05c860140b1db92de3cde4c9d6e0ae40930bf324d2ac5f8de38bb004c5143;
    localparam [287:0] CRC_M11 = 288'h08c8c56a6940b90c028163b725bc79bc993adc15c812617e649a558bf1bc71760098a286;
    localparam [287:0] CRC_M12 = 288'h11918ad4d28172180502c76e4b78f3793275b82b9024c2fcc934ab17e378e2ec0131450d;
    localparam [287:0] CRC_M13 = 288'h232315a9a502e4300a058edc96f1e6f264eb7057204985f99269562fc6f1c5d800628a1a;
    localparam [287:0] CRC_M14 = 288'h46462b534a05c860140b1db92de3cde4c9d6e0ae40930bf324d2ac5f8de38bb000c51435;
    localparam [287:0] CRC_M15 = 288'h8c8c56a6940b90c028163b725bc79bc993adc15c812617e649a558bf1bc71760018a286b;
    localparam [287:0] CRC_M16 = 288'h1dc9ac92600c6fdaa1ae8ce35cc9e9bc30d8888dc4bc299b5da9647f43c60fd2008c8af0;
    localparam [287:0] CRC_M17 = 288'h3b935924c018dfb5435d19c6b993d37861b1111b89785336bb52c8fe878c1fa5011915e0;
    localparam [287:0] CRC_M18 = 288'h7726b2498031bf6a86ba338d7327a6f0c362223712f0a66d76a591fd0f183f4a00322bc0;
    localparam [287:0] CRC_M19 = 288'hee4d649300637ed50d74671ae64f4de186c4446e25e14cdaed4b23fa1e307e9500645780;
    localparam [287:0] CRC_M20 = 288'hd84bc8f948ddb3f0eb6a343227d845ec1a0b82e88d329fe2147592f54828dc3901507527;
    localparam [287:0] CRC_M21 = 288'hb446902dd9a029bb27569263a4f655f723940fe5dc953993e608f0ebe419996001383069;
    localparam [287:0] CRC_M22 = 288'h6c5c2184fb5b1d2cbf2fdec0a2aa75c150ab15ff7fda757002f234d6bc7b13d301e8baf5;
    localparam [287:0] CRC_M23 = 288'hd8b84309f6b63a597e5fbd814554eb82a1562bfeffb4eae005e469ad78f627a701d175ea;
    localparam [287:0] CRC_M24 = 288'hb5a187cca5773ae80d3d810561ef092a552f5dc93999d397c52b065b85a46e5d003a31f3;
    localparam [287:0] CRC_M25 = 288'h6f920e4602f53b8aebf9f80d2898cc7bbdddb1a6b5c3a17844b5d9b67f00fda801ecb9c0;
    localparam [287:0] CRC_M26 = 288'hdf241c8c05ea7715d7f3f01a513198f77bbb634d6b8742f0896bb36cfe01fb5001d97381;
    localparam [287:0] CRC_M27 = 288'hba9938c743cfa0715e651a334925efc1e0f5ccae11fe83b6dc34b3d8884bd7b2002a3d24;
    localparam [287:0] CRC_M28 = 288'h71e37051cf840eb84d48ce61790d01acd6689368e50d013a768ab2b064df8e7701cca06f;
    localparam [287:0] CRC_M29 = 288'he3c6e0a39f081d709a919cc2f21a0359acd126d1ca1a0274ed156560c9bf1cef019940de;
    localparam [287:0] CRC_M30 = 288'hc35cc098760b74bbc4a1c3820f72d89c4e21479752c402be14c91fc0e73618cd00aa5b9a;
    localparam [287:0] CRC_M31 = 288'h826880efa40da72d78c17d03f5a36f178bc1851a6378032be771ea80ba24108900cc6d13;
    reg  [24:0]   ck_e;
    reg  [255:0]  ck_d;
    reg           ck_v2;
    wire [287:0]  ck_m = {ck_d, 7'd0, ck_e};
    reg  [31:0]   ck_c, a_cnt, a_csum, x_cnt, x_csum;
    reg  [7:0]    fc;
    always @(posedge ck) begin ck_e <= bh_e; ck_d <= bh_d; end
    always @(posedge ck) begin
        ck_c[0] <= CRC_K[0] ^ (^(ck_m & CRC_M0));
        ck_c[1] <= CRC_K[1] ^ (^(ck_m & CRC_M1));
        ck_c[2] <= CRC_K[2] ^ (^(ck_m & CRC_M2));
        ck_c[3] <= CRC_K[3] ^ (^(ck_m & CRC_M3));
        ck_c[4] <= CRC_K[4] ^ (^(ck_m & CRC_M4));
        ck_c[5] <= CRC_K[5] ^ (^(ck_m & CRC_M5));
        ck_c[6] <= CRC_K[6] ^ (^(ck_m & CRC_M6));
        ck_c[7] <= CRC_K[7] ^ (^(ck_m & (MUT == 6 ? CRC_M7 ^ (288'd1 << 100) : CRC_M7)));
        ck_c[8] <= CRC_K[8] ^ (^(ck_m & CRC_M8));
        ck_c[9] <= CRC_K[9] ^ (^(ck_m & CRC_M9));
        ck_c[10] <= CRC_K[10] ^ (^(ck_m & CRC_M10));
        ck_c[11] <= CRC_K[11] ^ (^(ck_m & CRC_M11));
        ck_c[12] <= CRC_K[12] ^ (^(ck_m & CRC_M12));
        ck_c[13] <= CRC_K[13] ^ (^(ck_m & CRC_M13));
        ck_c[14] <= CRC_K[14] ^ (^(ck_m & CRC_M14));
        ck_c[15] <= CRC_K[15] ^ (^(ck_m & CRC_M15));
        ck_c[16] <= CRC_K[16] ^ (^(ck_m & CRC_M16));
        ck_c[17] <= CRC_K[17] ^ (^(ck_m & CRC_M17));
        ck_c[18] <= CRC_K[18] ^ (^(ck_m & CRC_M18));
        ck_c[19] <= CRC_K[19] ^ (^(ck_m & CRC_M19));
        ck_c[20] <= CRC_K[20] ^ (^(ck_m & CRC_M20));
        ck_c[21] <= CRC_K[21] ^ (^(ck_m & CRC_M21));
        ck_c[22] <= CRC_K[22] ^ (^(ck_m & CRC_M22));
        ck_c[23] <= CRC_K[23] ^ (^(ck_m & CRC_M23));
        ck_c[24] <= CRC_K[24] ^ (^(ck_m & CRC_M24));
        ck_c[25] <= CRC_K[25] ^ (^(ck_m & CRC_M25));
        ck_c[26] <= CRC_K[26] ^ (^(ck_m & CRC_M26));
        ck_c[27] <= CRC_K[27] ^ (^(ck_m & CRC_M27));
        ck_c[28] <= CRC_K[28] ^ (^(ck_m & CRC_M28));
        ck_c[29] <= CRC_K[29] ^ (^(ck_m & CRC_M29));
        ck_c[30] <= CRC_K[30] ^ (^(ck_m & CRC_M30));
        ck_c[31] <= CRC_K[31] ^ (^(ck_m & CRC_M31));
    end
    always @(posedge ck) if (go && !bh_end) bw[292:1] <= {bh_d, loc[17:13], loc[12:8], mrow, mpc, loc[24:23]};
    always @(posedge ck or negedge rs)
        if (!rs) begin
            bwp <= 0; brp <= 0; gc <= 0; wc <= 0; hb_cr <= 1'b0; bw[0] <= 1'b0; ck_v <= 1'b0; ck_v2 <= 1'b0; f_bq <= 1'b0;
            a_cnt <= 0; a_csum <= 0; x_cnt <= 0; x_csum <= 0; pend <= 1'b0; emb_ready <= 1'b0; hold <= 0; fc <= 8'd0;
        end else begin
            hb_cr <= go;
            bw[0] <= go && !bh_end && loc[25];
            ck_v  <= go && !bh_end && loc[25];
            if (hbv_p) begin if (bfull) f_bq <= 1'b1; else bwp <= bwp + 1'b1; end
            if (go) begin brp <= brp + 1'b1; gc <= GW'(GAP - 1); end
            else if (gc != 0) gc <= gc - 1'b1;
            if (reopen) begin emb_ready <= 1'b0; wc <= HW'(HOLD); end
            else if (wc != 0) wc <= wc - 1'b1;
            if (go && !bh_end && !loc[25]) fc[0] <= 1'b1;   // out-of-range sector: never written
            ck_v2 <= ck_v;
            if (MUT == 4 ? ck_v : ck_v2) begin a_cnt <= a_cnt + 1'b1; a_csum <= a_csum + ck_c; end
            if (go && bh_end) begin
                x_cnt <= bh_d[31:0]; x_csum <= bh_d[63:32];
                emb_ready <= 1'b0; pend <= 1'b1; hold <= HW'(HOLD);
            end else if (pend) begin
                if (hold != 0) hold <= hold - 1'b1;
                else begin
                    pend <= 1'b0;
                    if (!(ck_v2 && MUT != 5) && a_cnt == x_cnt && (MUT == 2 || a_csum == x_csum)) emb_ready <= 1'b1;
                    else fc[5] <= 1'b1;
                end
            end
        end
    // ---- status (flops at the pins) ----
    reg  [12:0] st_q;
    wire        any_f = (|fc) | f_bq;
    always @(posedge ck or negedge rs)
        if (!rs) st_q <= 13'd0;
        else st_q <= {1'b0, f_bq, 1'b0, fc, any_f, emb_ready && !any_f};
    assign est = st_q;
endmodule
