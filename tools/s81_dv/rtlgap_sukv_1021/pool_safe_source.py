#!/usr/bin/env python3
"""RTLGAP-POOL 10-22: emit the census-safe pool successors (MAIN / ALTERNATE) from pool_safe_template.sv.

The ln2 table bits are taken from the unchanged shared source rtl/hdc/v41x/ot_hdc_v41x_sfu.sv (ln2_nk case), so the
successor's table is the original's table, default zeros included.  MAIN: copy factor 1, 2 table bits per kept
decode copy.  ALTERNATE: copy factor 2 (every select copy count doubled), 1 table bit per kept decode copy.
"""
import hashlib
import json
import re
from pathlib import Path

R = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
TPL = HERE / 'pool_safe_template.sv'
SFU = R / 'rtl/hdc/v41x/ot_hdc_v41x_sfu.sv'
OUT = R / 'rtl/dsrom_sys/s81_dv/slice'


def ln2_table():
    src = SFU.read_text()
    m = re.search(r'function automatic \[63:0\] ln2_nk.*?endfunction', src, re.S)
    rows = re.findall(r"8'd(\d+)\s*: ln2_nk = \{32'h([0-9A-Fa-f]+), 32'h([0-9A-Fa-f]+)\}", m[0])
    vals = {int(k): int(h + l, 16) for k, h, l in rows}
    assert len(vals) == 254 and all(0 <= k < 256 for k in vals)
    return vals


def ln2_module(vals):
    word = 0
    for bit in range(64):
        for k in range(256):
            if (vals.get(k, 0) >> bit) & 1:
                word |= 1 << (256 * bit + k)
    return ('// {n LN2_HI, RN(n LN2_LO)} by the low 8 bits of n (from ot_hdc_v41x_sfu.sv ln2_nk, default 0): bit\n'
            '// 256 b + k = bit b of entry k\n'
            'module ot_psf_ln2_bits (output wire [64*256-1:0] b);\n'
            f"    assign b = 16384'h{word:04096x};\nendmodule\n")


# KVLEAF 12-25: hard lanes of the ALTERNATE pool (the one the S81 as-built list names).  HARD 0 stays the soft pool of
# the template; HARD 1 puts each lane into the block dsfd_sl_t_cplsa.  The block has a name of its own on purpose:
# dsfd_sl_t_cpl is the lane of ot_s81sl_cmp_pool.sv with LM 5 / LA 4, i.e. another number of cycles.
HARD_VARIANT = 'alternate'
GUARD_SOFT = """    generate if (HARD != 0) begin : g_unsupported_hard_lanes
        initial $error("pool_safe_alternate only supports HARD=0");
    end endgenerate
"""
GUARD_HARD = """    generate if (HARD != 0 && (HARD != 1 || LM != 7 || LA != 6 || MUT != 0)) begin : g_unsupported_hard_lanes
        initial $error("pool_safe_alternate: HARD is 0 or 1, and HARD=1 needs LM 7, LA 6, MUT 0");
    end endgenerate
"""
PARAM_SOFT = "// ot_s81sl_kv_leaf HARD select: the safe pool has only the soft lanes"
PARAM_HARD = "// ot_s81sl_kv_leaf HARD select: 0 = soft lanes, 1 = eight blocks dsfd_sl_t_cplsa"
LOOP_SOFT = "    generate for (l = 0; l < 8; l = l + 1) begin : g_lane\n"
LOOP_HARD = "    generate for (l = 0; l < ((HARD != 0) ? 0 : 8); l = l + 1) begin : g_lane\n"
LANES_END = "    end endgenerate\n    assign dbg_y32 = lo_y32;\n"
LANES_HARD = """    end
    for (l = 0; l < ((HARD != 0) ? 8 : 0); l = l + 1) begin : g_lanec
        dsfd_sl_t_cplsa u_l (
            .ck(clk), .rst(rl[4 + l]), .i_v(l_v[l]), .i_role(l_role[2*l +: 2]), .i_d(l_d[32 * l +: 32]),
            .o_v(lo_v[l]), .o_y(lo_y[32 * l +: 32]), .o_y32(lo_y32[32 * l +: 32]), .fault(lf[l]));
    end endgenerate
    assign dbg_y32 = lo_y32;
"""
HARD_MODULE = """
// KVLEAF 12-25: one lane of this pool as a block (x8 in ot_s81sl_cmp_pool HARD 1).  Wrapper only: LM 7, LA 6, PADZ 1.
// Not dsfd_sl_t_cpl: that is the LM 5 / LA 4 lane of ot_s81sl_cmp_pool.sv, which has another number of cycles.
module dsfd_sl_t_cplsa (
    input  wire        ck, rst,
    input  wire        i_v, input wire [1:0] i_role, input wire [31:0] i_d,
    output wire        o_v, output wire [31:0] o_y, output wire [31:0] o_y32, output wire fault
);
    ot_s81sl_cmp_pool_lane #(.LM(7), .LA(6), .MUT(0), .PADZ(1)) u_l (
        .clk(ck), .rst_n(rst), .i_v(i_v), .i_role(i_role), .i_d(i_d), .o_v(o_v), .o_y(o_y), .o_y32(o_y32), .fault(fault));
endmodule
"""
# KVLEAF 12-26: the ALTERNATE pool also takes a tag queue of 16 entries (TQB 4).  A read is open for POUT + PIN + VM latency + 1
# edges: 8 in kv_leaf t2 at VM latency 4, but 9 with the registered leaf-store pins (OT_S81SL_VP_SRAMREG), one more than TQB 3
# holds.  TQB 3 stays the default and the same netlist.
TAG_STEPS = (
    ("// ot_s81sl_kv_leaf KV_CPQ: the safe pool's tag queue is fixed at 8 entries (TQB 3)",
     "// ot_s81sl_kv_leaf KV_CPQ: tag queue of 2^TQB open reads, 3 or 4"),
    ("generate if (TQB != 3) begin : g_unsupported_tag_queue", "generate if (TQB != 3 && TQB != 4) begin : g_unsupported_tag_queue"),
    ('$error("pool_safe_alternate only supports TQB=3")', '$error("pool_safe_alternate: TQB is 3 or 4")'),
    ("(* keep *) reg [1:0] tq [0:7];", "(* keep *) reg [1:0] tq [0:(1 << TQB) - 1];"),
    ("(* keep *) reg [2:0] tw, tr; (* keep *) reg [3:0] tn;", "(* keep *) reg [TQB-1:0] tw, tr; (* keep *) reg [TQB:0] tn;"),
    ("tn == 4'd8 && push", "tn == (1 << TQB) && push"),
    ("if (!rl[2]) begin tw <= 3'd0; tr <= 3'd0; tn <= 4'd0; end", "if (!rl[2]) begin tw <= 0; tr <= 0; tn <= 0; end"),
    ("if (go[5]) begin tw <= 3'd0; tr <= 3'd0; tn <= 4'd0; end", "if (go[5]) begin tw <= 0; tr <= 0; tn <= 0; end"),
    ("tw <= tw + 3'd1;", "tw <= tw + 1'b1;"),
    ("tr <= tr + 3'd1;", "tr <= tr + 1'b1;"),
    ("tn <= tn + {3'd0, push} - {3'd0, pop};", "tn <= tn + {{TQB{1'b0}}, push} - {{TQB{1'b0}}, pop};"))
# PADZ 1, only in the block dsfd_sl_t_cplsa: the low half of the BF16 result is padding.  As a load-enabled 0 without reset it is undefined
# until the first result, while synthesis ties it to 0: the layout of the block could not be proven equal.  Written on every edge, as
# ot_s81sl_cmp_pool.sv does (KVLEAF 12-26).  PADZ 0 stays the default and the same netlist.
PAD_STEPS = (
    ("module ot_s81sl_cmp_pool_lane #(\n    parameter integer LM = 7, LA = 6, MUT = 0\n",
     "module ot_s81sl_cmp_pool_lane #(\n    parameter integer LM = 7, LA = 6, MUT = 0,\n"
     "    parameter integer PADZ = 0  // 1: the 16 padding bits of o_y are written 0 on every edge (block dsfd_sl_t_cplsa)\n"),
    ("always @(posedge clk) if (yvc[g]) begin o_y[4*g +: 4] <= ybf[4*g +: 4]; o_y32[4*g +: 4] <= yy[4*g +: 4]; end",
     "always @(posedge clk) begin\n            if (PADZ != 0 && g < 4) o_y[4*g +: 4] <= 4'd0; else if (yvc[g]) o_y[4*g +: 4] <= ybf[4*g +: 4];\n"
     "            if (yvc[g]) o_y32[4*g +: 4] <= yy[4*g +: 4];\n        end"))
HARD_STEPS = ((GUARD_SOFT, GUARD_HARD), (PARAM_SOFT, PARAM_HARD), (LOOP_SOFT, LOOP_HARD), (LANES_END, LANES_HARD)) + TAG_STEPS + PAD_STEPS


def add_hard_lanes(text):
    for old, new in HARD_STEPS:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text + HARD_MODULE


def soft_only(text):
    """Inverse of add_hard_lanes; a text without hard lanes comes back unchanged (pool_regional_source: soft lanes only)."""
    if HARD_MODULE not in text:
        return text
    text = text.replace(HARD_MODULE, '')
    for old, new in reversed(HARD_STEPS):
        assert text.count(new) == 1, new
        text = text.replace(new, old)
    return text


def main():
    vals = ln2_table()
    tpl = TPL.read_text()
    mod = ln2_module(vals)
    for variant, x, tb in (('main', 1, 2), ('alternate', 2, 1)):
        text = (tpl.replace('@@VARIANT@@', variant).replace('@@PSFX@@', str(x)).replace('@@PSFTB@@', str(tb))
                .replace('@@LN2_BITS@@', mod))
        assert '@@' not in text
        # every register is kept: a plain register with the same D as a kept copy would otherwise be folded INTO that
        # copy by opt_merge and hand it all of its loads (measured: mul p[47] -> top copy 0, 43 loads)
        text = re.sub(r'\(\* keep \*\) reg\b', 'reg', text)
        text = re.sub(r'(?<![\w$])reg\b', '(* keep *) reg', text)
        text = text.replace('output (* keep *) reg', '(* keep *) output reg')
        if variant == HARD_VARIANT:
            text = add_hard_lanes(text)
        out = OUT / f'pool_safe_{variant}.sv'
        out.write_text(text)
        manifest = dict(
            variant=variant, top='ot_s81sl_cmp_pool', copy_factor=x, table_bits_per_copy=tb,
            generator=str(Path(__file__).relative_to(R)),
            inputs_sha256={str(p.relative_to(R)): hashlib.sha256(p.read_bytes()).hexdigest() for p in (TPL, SFU)},
            generated_sha256=hashlib.sha256(text.encode()).hexdigest(),
            unit_latency=dict(add=6, mul=7, div=35, exp='7 LM + 8 LA + 6'),
            original_unit_latency=dict(add=4, mul=5, div=33, exp='7 LM + 8 LA + 4'),
            qualification='UNQUALIFIED until numeric (positive + swap_kv) and native census outcomes')
        out.with_suffix('.json').write_text(json.dumps(manifest, indent=2) + '\n')
        print(out, manifest['generated_sha256'])


if __name__ == '__main__':
    main()
