#!/usr/bin/env python3
"""Build the content-independent KV BC4 calendar from its frozen reset banks."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "rtl/qwen_sys/d2d_static_20261015"


HOLD = """    // EPOCH_HOLD > 0 (version 3): after an abort the link end still shows halt when the next epoch's strobe arrives, and halt wins, so the
    // calendar stayed stopped until a second strobe or a reset.  halt is ignored on the strobe edge and for EPOCH_HOLD edges after it.  The
    // abort is a level that lasts until the next epoch begins, so a new one in that window still stops the calendar at its end, and the first
    // start of an epoch comes later than the window (ADM_OFS).  0 = as before.
    reg [5:0] hold_n;
    wire hold_go = epoch_go && !epoch_go_q;
    wire hold = (EPOCH_HOLD != 0) && (hold_go || hold_n != 0);
    always @(posedge ck or negedge land1[0])
        if (!land1[0]) hold_n <= 0; else if (hold_go) hold_n <= EPOCH_HOLD[5:0]; else if (hold_n != 0) hold_n <= hold_n - 6'd1;
    always @(posedge ck or negedge land1[0])
        if (!land1[0]) halt_q <= 1; else halt_q <= halt && !hold;
"""


def drop_auto_go(core):
    """KV-KITS-5 10-27 (COORD sys_c LEC ruling): auto_go and tok_start have the same next state (both cleared every
    edge, both set at e == E_TOK - GO_OFS - 2 and at pcnt == rom_period under AUTO && eact && !halt) and the same reset
    value; synthesis merged auto_go into tok_start, so the kit LEC saw a gold-only flop.  The design keeps ONE flop:
    go_in reads tok_start, the auto_go register and its next-state block are removed (function unchanged)."""
    rep = [("    reg          auto_go, prun;\n", "    reg          prun;\n"),
           ("    wire         go_in = AUTO ? auto_go : tok_go;", "    wire         go_in = AUTO ? tok_start : tok_go;"),
           ("    reg [0:0] auto_go_next;\n", ""), ("    reg [0:0] auto_go_part0;\n", "")]
    for a, b in rep:
        assert core.count(a) == 1, a
        core = core.replace(a, b)
    blk = re.search(r"    always @\* begin\n        auto_go_part0 = auto_go;\n.*?        auto_go_next\[0:0\] = auto_go_part0\[0:0\];\n    end\n",
                    core, flags=re.S)
    tok = re.search(r"    always @\* begin\n        tok_start_part0 = tok_start;\n.*?        tok_start_next\[0:0\] = tok_start_part0\[0:0\];\n    end\n",
                    core, flags=re.S)
    assert blk and tok and blk.group(0).count("always") == 1 and tok.group(0).count("always") == 1
    # the two next-state blocks must be the same statement for statement (names aside)
    norm = lambda t, n: re.sub(r"[ ;]+", " ", t.replace(n, "X"))
    assert norm(blk.group(0), "auto_go") == norm(tok.group(0), "tok_start"), "auto_go / tok_start next state differ"
    core = core.replace(blk.group(0), "")
    ff = re.search(r"    always @\(posedge ck or negedge rst_bank_n\[(\d+)\]\)\n        if \(!rst_bank_n\[\1\]\) auto_go <= 1'b0;\n"
                   r"        else auto_go <= auto_go_next;\n", core)
    assert ff and re.search(r"if \(!rst_bank_n\[\d+\]\) tok_start <= 1'b0;", core)
    core = core.replace(ff.group(0), "")
    assert "auto_go" not in core
    return core


def build():
    core = (D / "ot_qwen_d2d_cal_seq_bc4.sv").read_text()
    core = core.replace("ot_qwen_d2d_cal_seq_bc4", "ot_qwen_d2d_cal_seq_rom64_core")
    fields = ["TX_SEG1", "RX_SEG1", "TX_SEG2", "RX_SEG2", "ADM_OFS", "ADM_LEN", "FIRST_OFS", "PERIOD"]
    remove = fields + ["START", "TX_IMG", "RX_IMG"]
    core = "\n".join(l for l in core.splitlines() if not ("parameter " in l and any(re.search(r"\b" + n + r"\b", l.split("//")[0]) for n in remove))) + "\n"
    core = core.replace("    input  wire [15:0] rst_bank_n,", "    input  wire [15:0] rst_bank_n,\n" + "\n".join("    input wire [31:0] rom_" + n.lower() + "," for n in fields) + "\n    input wire [19:0] rom_start,\n    output wire [5:0] profile_li,")
    core = re.sub(r"    initial begin\n.*?    end\n", "", core, count=1, flags=re.S)
    core = core.replace("    localparam integer E_ADM", "    wire [31:0] E_ADM").replace("    localparam [31:0] TXB0", "    wire [31:0] TXB0")
    for n in fields:
        core = re.sub(r"\b" + n + r"\b", "rom_" + n.lower(), core)
    core = re.sub(r"    wire \[19:0\] nxt = .*?;", "    wire [19:0] nxt = rom_start;\n    assign profile_li = li;", core)
    core = re.sub(r"(cfg_data_part\d+\[\d+ \+: 8\]\s*=)[^;]*;", r"\1 8'b0;", core)
    assert not re.search(r"\b(?:START|TX_IMG|RX_IMG)\[", re.sub(r"//[^\n]*", "", core)), "unconverted profile table"
    core = drop_auto_go(core)
    top = (D / "qkd_d2d_cal_seq_bc4.sv").read_text()
    top = top.replace("module qkd_d2d_cal_seq_pin_bc4 #(", "module qkd_d2d_cal_seq_pin_rom64 #(parameter VIAMAP = \"\", parameter INSTANCE = \"kv_dcal\", ")
    top = re.sub(r"    `include \"d2d_cal_image_mu.svh\"\n", "", top)
    old_head = "parameter integer EP_SKEW = 3, parameter integer MUT = 0) ("
    old_halt = "    always @(posedge ck or negedge land1[0])\n        if (!land1[0]) halt_q <= 1; else halt_q <= halt;\n"
    assert top.count(old_head) == 1 and top.count(old_halt) == 1, "halt capture of the tile changed"
    top = top.replace(old_head, old_head[:-3] + ",\n                                parameter integer EPOCH_HOLD = 0) (").replace(old_halt, HOLD)
    a = top.index("    ot_qwen_d2d_cal_seq_bc4 #(")
    z = top.index("    // ---- merge", a)
    inst = """    wire [5:0] profile_li;
    wire [31:0] profile_data;
    reg [3:0] profile_phase;
    reg [5:0] profile_tag;
    reg profile_tag_valid;
    reg [31:0] profile_tx_seg2, profile_rx_seg2, profile_period;
    reg [31:0] profile_tx_seg1, profile_rx_seg1;
    reg [31:0] profile_adm_ofs, profile_adm_len, profile_first_ofs;
    reg [5:0] profile_addr;
    always @* begin
        case (profile_phase)
            0: profile_addr = 39;
            1: profile_addr = 40;
            2: profile_addr = 36;
            3: profile_addr = 37;
            4: profile_addr = 38;
            5: profile_addr = 41;
            6: profile_addr = 42;
            7: profile_addr = 43;
            default: profile_addr = profile_li;
        endcase
    end
    // The reader has its own registered copy of the lane reset, and the eight profile words load on profile_tag_valid
    // alone: the raw lane reset is no term of their 256 enables (kv3_sys_c trial g6: 267 failing setup ends from it).
    // The sequencer first uses SEG2 long after rel1 rises (see test_dcal_reset_copy.py for the measured reserve); the other
    // scalar reads finish inside the already suppressed 66-edge init stream.
    (* keep = 1, dont_touch = 1 *) reg land_profile;
    always @(posedge ck) begin
        land_profile <= rst_n;
        profile_tag <= profile_addr;
        if (!land_profile) begin profile_phase <= 0; profile_tag_valid <= 0; end
        else begin
            if (profile_phase < 8) profile_phase <= profile_phase + 1'b1;
            profile_tag_valid <= 1;
        end
        if (profile_tag_valid) begin
            case (profile_tag)
                36: profile_period <= profile_data;
                37: profile_tx_seg1 <= profile_data;
                38: profile_rx_seg1 <= profile_data;
                39: profile_tx_seg2 <= profile_data;
                40: profile_rx_seg2 <= profile_data;
                41: profile_adm_ofs <= profile_data;
                42: profile_adm_len <= profile_data;
                43: profile_first_ofs <= profile_data;
                default: ;
            endcase
        end
    end
    ot_rom_64x32_m2 #(.VIAMAP(VIAMAP), .INSTANCE(INSTANCE)) u_profile (
        .clk(ck), .ce_in(1'b1), .addr_in(profile_addr), .rd_out(profile_data));
    ot_qwen_d2d_cal_seq_rom64_core #(.ADM(1), .AUTO(1), .EP_SKEW(EP_SKEW - 2)) u_seq (
        .ck(ck), .rst_bank_n({1'b0,rel1[14:0]}),
        .rom_tx_seg1(profile_tx_seg1), .rom_rx_seg1(profile_rx_seg1),
        .rom_tx_seg2(profile_tx_seg2), .rom_rx_seg2(profile_rx_seg2),
        .rom_adm_ofs(profile_adm_ofs), .rom_adm_len(profile_adm_len),
        .rom_first_ofs(profile_first_ofs), .rom_period(profile_period),
        .rom_start(profile_data[19:0]), .profile_li(profile_li),
        .reload(reload_q), .tok_go(1'b0), .epoch_go(epoch_go_q), .halt(halt_q),
        .cfg_tx_we(s_tx), .cfg_rx_we(s_rx), .cfg_addr(s_addr), .cfg_data(s_data),
        .cal_start(s_cs), .cal_seg(s_seg), .cal_ready(s_rdy), .running(s_run),
        .layer(s_layer), .adm_done(s_adm), .tok_start(s_tok), .fault(s_fault));
"""
    top = top[:a] + inst + top[z:]
    top = top.replace("D2D_CAL_K_TX_SEG2", "profile_tx_seg2").replace("D2D_CAL_K_RX_SEG2", "profile_rx_seg2")
    assert "D2D_CAL_" not in top
    header = "// Generated by tools/qwen_static_kv/dcal_rom/build_rtl.py; profile content only in ROM via maps.\n"
    (D / "ot_qwen_d2d_cal_seq_rom64_core.sv").write_text(header + core)
    (D / "qkd_d2d_cal_seq_rom64.sv").write_text(header + top)


if __name__ == "__main__":
    build()
