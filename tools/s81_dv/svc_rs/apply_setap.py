#!/usr/bin/env python3
"""SVC-SE-TAP RTL patch (S10-SVC 12-01, COORD: cycles pre-approved): plain pipeline stages on the slice's two engine taps.

The SE row assembler (se_acc / se_d) and the P word path (phold / pp_d) of dsdv_svc_rs take the score-exchange taps (u_sx t_* and
rt_*) in ONE cycle; t_v / rt_v are ANDs over all 8 half-row macros (1.17 mm row), the registers sit ~1.3 mm away (svc_hi t2 placed:
73% of TT TNS).  The taps are qualified by slice state (pwin, hsel, tjob), so a station on the tap wires alone would change function.
This patch qualifies AT the tap and delays the qualified beat:
  SE: {t_vs, t_last, t_row[3:2], t_m, t_f & t_m, t_y} (140 b)  -> `OT_SVC_SETAP_D stages -> se_acc / se_d / se_v / se_flag
  P : {rtp, bad_beat(rt_d), pbeat(rt_d)} (2 + 64 H b)           -> `OT_SVC_PTAP_D stages  -> pph / phd / pwc / pp_v / pp_d / phold / p_f
Both defines default 0 = no flop, the same logic as before (pure renaming).  Stages are plain flop vectors in generate-for loops
(valid bit reset, data not), instance scopes g_setap[s] / g_ptap[s].  Effect at D: se_v / r_v (SE rows) resp. pp_v (PV words) leave
D edges later; uniform on every slice that uses the patched master.
usage: apply_setap.py FILE.sv OUT.sv [--se N] [--p N]   (--se / --p write `define lines at the top; refuses if an anchor is
       missing or the patch is already in)
"""
import argparse
import sys
from pathlib import Path

A_SE = '''    reg [511:0] se_nxt;
    always @(*) begin
        se_nxt = se_acc;
        for (int i = 0; i < 4; i++) if (t_m[i]) se_nxt[32 * (4 * t_row[3:2] + i) +: 32] = t_y[32*i +: 32];
            else se_nxt[32 * (4 * t_row[3:2] + i) +: 32] = 32'd0;
    end
    wire hsel = !P2 || tile[3] == a_hb;               // R5: this slice's SM head g = tile is in the running pass
    wire t_vs = t_v && !pwin && hsel;                 // P-window tap beats are P, not scores
    always @(posedge ck) begin
        if (t_vs) se_acc <= t_last ? 512'd0 : se_nxt;
        if (t_vs && t_last) se_d <= se_nxt;
    end
    always @(posedge ck or negedge rn)
        if (!rn) begin se_v <= 1'b0; se_flag <= 1'b0; end
        else begin
            se_v <= t_vs && t_last;
            if (go) se_flag <= 1'b0; else if (t_vs && |(t_f & t_m)) se_flag <= 1'b1;
        end
'''
B_SE = '''    wire hsel = !P2 || tile[3] == a_hb;               // R5: this slice's SM head g = tile is in the running pass
    wire t_vs0 = t_v && !pwin && hsel;                // P-window tap beats are P, not scores
    // SVC-SE-TAP (S10-SVC 12-01): the beat is qualified here, at the tap, then SETAP plain stages carry it to the assembler
    localparam integer SETAP = `OT_SVC_SETAP_D;
    wire [140*(SETAP+1)-1:0] tq_c;
    assign tq_c[139:0] = {t_vs0, t_last, t_row[3:2], t_m, t_f & t_m, t_y};
    generate for (genvar gs = 0; gs < SETAP; gs++) begin : g_setap
        reg v; reg [138:0] d;
        always @(posedge ck or negedge rn) if (!rn) v <= 1'b0; else v <= tq_c[140*gs + 139];
        always @(posedge ck) d <= tq_c[140*gs +: 139];
        assign tq_c[140*(gs+1) +: 140] = {v, d};
    end endgenerate
    wire t_vs = tq_c[140*SETAP + 139];
    wire tq_last = tq_c[140*SETAP + 138];
    wire [1:0] tq_q = tq_c[140*SETAP + 136 +: 2];
    wire [3:0] tq_m = tq_c[140*SETAP + 132 +: 4];
    wire [3:0] tq_fm = tq_c[140*SETAP + 128 +: 4];
    wire [127:0] tq_y = tq_c[140*SETAP +: 128];
    reg [511:0] se_nxt;
    always @(*) begin
        se_nxt = se_acc;
        for (int i = 0; i < 4; i++) if (tq_m[i]) se_nxt[32 * (4 * tq_q + i) +: 32] = tq_y[32*i +: 32];
            else se_nxt[32 * (4 * tq_q + i) +: 32] = 32'd0;
    end
    always @(posedge ck) begin
        if (t_vs) se_acc <= tq_last ? 512'd0 : se_nxt;
        if (t_vs && tq_last) se_d <= se_nxt;
    end
    always @(posedge ck or negedge rn)
        if (!rn) begin se_v <= 1'b0; se_flag <= 1'b0; end
        else begin
            se_v <= t_vs && tq_last;
            if (go) se_flag <= 1'b0; else if (t_vs && |tq_fm) se_flag <= 1'b1;
        end
'''
A_P1 = "    wire rtp = rt_v && pwin;\n"
B_P1 = '''    wire rtp0 = rt_v && pwin;
    // SVC-SE-TAP (S10-SVC 12-01): the P beat is reduced here, at the tap (valid, BF16 check, pbeat), then PTAP plain stages
    localparam integer PTAP = `OT_SVC_PTAP_D;
    localparam integer PQW = 64*H + 2;
    wire [PQW*(PTAP+1)-1:0] pq_c;
    assign pq_c[PQW-1:0] = {rtp0, bad_beat(rt_d), pbeat(rt_d)};
    generate for (genvar gp = 0; gp < PTAP; gp++) begin : g_ptap
        reg v; reg [PQW-2:0] d;
        always @(posedge ck or negedge rn) if (!rn) v <= 1'b0; else v <= pq_c[PQW*gp + PQW-1];
        always @(posedge ck) d <= pq_c[PQW*gp +: PQW-1];
        assign pq_c[PQW*(gp+1) +: PQW] = {v, d};
    end endgenerate
    wire rtp = pq_c[PQW*PTAP + PQW-1];
    wire pq_bad = pq_c[PQW*PTAP + PQW-2];
    wire [64*H-1:0] pq_b = pq_c[PQW*PTAP +: 64*H];
'''
HEAD = '''`ifndef OT_SVC_SETAP_D
`define OT_SVC_SETAP_D 0
`endif
`ifndef OT_SVC_PTAP_D
`define OT_SVC_PTAP_D 0
`endif
'''


QUALS = (  # (qualifier lines inside the anchor block, the same lines for the new block, expression of the qualified valid)
    ("    wire hsel = !P2 || tile[3] == a_hb;               // R5: this slice's SM head g = tile is in the running pass\n"
     "    wire t_vs = t_v && !pwin && hsel;                 // P-window tap beats are P, not scores\n", "t_vs"),
    ("    wire t_vs = t_v && !pwin;                         // P-window tap beats are P, not scores\n", "t_vs"),
    ("", "t_v"),                                            # dsdv_svc_rs_glue.sv: no P window in this copy
)
Q0 = QUALS[0][0]


def se_variant(txt):
    for q, v in QUALS:
        a = A_SE.replace(Q0, q).replace("t_vs", v)
        if txt.count(a) == 1:
            b = B_SE.replace(Q0.replace("wire t_vs =", "wire t_vs0 =").replace("hsel;                 //", "hsel;                //"), "@Q@")
            assert "@Q@" in b
            qn = q.replace("wire t_vs =", "wire t_vs0 =").replace(";  // P-window", "; // P-window").replace("  // P-window", " // P-window", 1) if q else "    wire t_vs0 = t_v;\n"
            b = b.replace("@Q@", qn)
            if not q:   # this copy names the qualified valid t_v: keep its uses, feed them from the staged bit under a new name
                b = b.replace("wire t_vs = tq_c", "wire t_vq = tq_c").replace("(t_vs", "(t_vq").replace("<= t_vs", "<= t_vq")
            return a, b
    return None


def patch(txt, se=None, p=None):
    if "OT_SVC_SETAP_D" in txt:
        raise SystemExit("apply_setap: patch already in")
    got = se_variant(txt)
    if not got:
        raise SystemExit("apply_setap: SE assembler anchor not found in any known form")
    txt = txt.replace(got[0], got[1])
    nb, nr, np_ = txt.count("if (bad_beat(rt_d))"), txt.count(A_P1), txt.count("phold <= pbeat(rt_d)")
    if (nr, np_) == (1, 1) and nb >= 1:
        txt = txt.replace("if (bad_beat(rt_d))", "if (pq_bad)").replace("phold <= pbeat(rt_d)", "phold <= pq_b").replace(A_P1, B_P1)
        assert txt.count("bad_beat(rt_d)") == 1 and txt.count("pbeat(rt_d)") == 1
    elif (nb, nr, np_) == (0, 0, 0) and "rtp" not in txt:
        if p is not None:
            raise SystemExit("apply_setap: --p given but this copy has no P word path")
    else:
        raise SystemExit("apply_setap: P path anchors found %d / %d / %d times" % (nb, nr, np_))
    head = ""
    if se is not None:
        head += "`define OT_SVC_SETAP_D %d\n" % se
    if p is not None:
        head += "`define OT_SVC_PTAP_D %d\n" % p
    return head + HEAD + txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--se", type=int); ap.add_argument("--p", type=int)
    A = ap.parse_args()
    out = patch(Path(A.src).read_text(), A.se, A.p)
    Path(A.out).parent.mkdir(parents=True, exist_ok=True)
    Path(A.out).write_text(out)
    print("SETAP patched %s -> %s (se %s, p %s)" % (A.src, A.out, A.se, A.p))


if __name__ == "__main__":
    sys.exit(main())
