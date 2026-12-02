#!/usr/bin/env python3
"""SVC-ATT-K (S10-SVC 12-01/02): uniform attention-cut depth around u_att on a slice without the dsdv_svc_att_cut wrapper.
`OT_SVC_ATT_K plain relay stages (default 0 = none, logic as before) on every registered att in-lane (cs) and the same count on
every registered out-lane of u_att (the lane set of tools/s81_dv/svc_rs/apply_cutdepth.py; HBM page-cache lanes unregistered).
K = 1 + KA + KR makes a plain slice equal to a hi4 cut slice (wrapper capture reg / output relay + KA + KR).
Patches, in one run and idempotently (a file that already has OT_SVC_ATT_K is left alone), the three copies of the slice:
  dsdv_svc_rs.sv                 module dsdv_svc_rs_c                       (u_att = dsdv_svc_att, ports q/hw split, ALLQ + hb lanes)
  dsdv_svc_rs_glue.sv            modules dsdv_svc_rs_attw / _attw1          (u_att = dsdv_svc_att_nt1 inside the att wrapper: relays
                                 sit inside the wrapper, i.e. under the u_att instance of dsdv_svc_rs_f / _entry_f)
  group72/dsdv_svc_rs_c_group72.sv  module dsdv_svc_rs_c_group72            (u_att = dsdv_svc_attw_n1_f_lp, one cs bundle; no ALLQ / hb lane)
usage: apply_attk.py SVC_RS_DIR [--out OUT_DIR]     (SVC_RS_DIR = rtl/dsrom_sys/s81_dv/svc_rs; in place unless --out)"""
import argparse, os, sys

# (port, signal as connected in the instance, width, kind)  D = data (no reset), C = control (reset)
def lanes(lw, pv=None, glue=False):
    L = [("l_v","l_v",1,"C"),("l_d","l_d",lw,"D"),("pv_ov","pv_ov" if glue else "a_pv_v",1,"C"),("pv_od","pv_od" if glue else "a_pv_d",513,"D"),
         ("sm_st","sm_st",1,"C"),("sm_kind","sm_kind",4,"C"),("sm_jid","sm_jid",8,"C"),("sm_rv","sm_rv",1,"C"),("sm_rp","sm_rp",1,"C"),
         ("sm_rj","sm_rj",3,"C"),("sm_rd","sm_rd",512,"D"),
         ("go_o","go_o" if glue else "go",1,"C"),("tjob_o","tjob_o" if glue else "tjob",10,"C"),("done","done",1,"C"),("tagj","tagj",8,"C"),
         ("hcr","hcr",2,"C"),("hack","hack",2,"C"),("fault","fault" if glue else "a_f",1,"C"),("fault_code","a_fc",32,"C")]
    if glue: L += [("pio_o","pio_o",16,"C"),("pvo_o","pvo_o",16,"C"),("jc_o","jc_o",16,"C"),("st_o","st_o",2,"C")]
    else:    L += [("pio_o","pio",16,"C"),("pvo_o","pvo_j",16,"C"),("jc_o","jcs",16,"C"),("st_o","a_st",2,"C")]
    return L

def must(s, old, new, n=1):
    if s.count(old) != n: sys.exit("ANCHOR missing or repeated (%d): %r" % (s.count(old), old[:70]))
    return s.replace(old, new)

def block(L, lw, ck, rn, cs_in, hb_allq):
    """text of the relay block; L = lane table (hb / allq added by the caller as extra control lanes)"""
    ctl = [o for o in L if o[3] == "C"]; dat = [o for o in L if o[3] == "D"]
    decl = "".join("    wire %sak_%s;\n" % ("" if wd == 1 else "[%s-1:0] " % wd, sg) for _, sg, wd, _ in L)
    cat = lambda l, p: ", ".join(p + o[1] for o in l)
    ncw = sum(o[2] for o in ctl)
    dw = "%s + 1025" % lw
    if hb_allq:   # main copy: stack-hb lane always, allq lane under OT_SVC_ALLQ
        decl += "    wire ak_a_hb;\n"; ctl = ctl + [("hb_o", "a_hb", 1, "C")]; ncw += 1
    cl = cat(ctl, "ak_"); cr = cat(ctl, "")
    if hb_allq:
        cdef = """`ifdef OT_SVC_ALLQ
    wire ak_a_allq;
    localparam integer AK_CW = %d;                       // control fields (valid, tags, fault, pio / pvo / jc, stack, hb, allq): reset
    wire [AK_CW-1:0] ak_cx = {ak_a_allq, %s};
    wire [AK_CW-1:0] ak_cs_o;
    assign {a_allq, %s} = ak_cs_o;
`else
    localparam integer AK_CW = %d;
    wire [AK_CW-1:0] ak_cx = {%s};
    wire [AK_CW-1:0] ak_cs_o;
    assign {%s} = ak_cs_o;
`endif
""" % (ncw + 1, cl, cr, ncw, cl, cr)
    else:
        cdef = """    localparam integer AK_CW = %d;                       // control fields (valid, tags, fault, pio / pvo / jc, stack): reset
    wire [AK_CW-1:0] ak_cx = {%s};
    wire [AK_CW-1:0] ak_cs_o;
    assign {%s} = ak_cs_o;
""" % (ncw, cl, cr)
    return """    // SVC-ATT-K (S10-SVC 12-01): uniform extra depth around u_att on a slice without the dsdv_svc_att_cut wrapper.  `OT_SVC_ATT_K plain
    // relay stages (default 0 = none, logic as before) on every registered in-lane (the cs capture -> u_att) and the same count on
    // every registered out-lane of u_att; the HBM page-cache lanes stay unregistered.  K = 1 + KA + KR makes the slice equal to a hi4
    // cut slice at (KA, KR) (wrapper capture reg + KA + KR each way; apply_cutdepth.py).  Valid / control bits reset, data fields do
    // not; plain flop vectors in generate-for loops, no register arrays.
`ifdef OT_SVC_ATT_K
    localparam integer AK_K = `OT_SVC_ATT_K;
`else
    localparam integer AK_K = 0;
`endif
%s    localparam integer AK_DW = %s;               // data fields {%s}: no reset
%s    wire [AK_DW-1:0] ak_dx = {%s};
    wire [AK_DW-1:0] ak_ds_o;
    assign {%s} = ak_ds_o;
    wire [804:0] ak_cs;
    wire [(AK_K+1)*805-1:0] ak_ic;
    wire [(AK_K+1)*AK_CW-1:0] ak_oc;
    wire [(AK_K+1)*AK_DW-1:0] ak_od;
    assign ak_ic[804:0] = %s; assign ak_oc[AK_CW-1:0] = ak_cx; assign ak_od[AK_DW-1:0] = ak_dx;
    genvar ak_g;
    generate
        for (ak_g = 1; ak_g <= AK_K; ak_g = ak_g + 1) begin : g_attk
            reg [804:0] u_attk_i;
            reg [AK_CW-1:0] u_attk_oc;
            reg [AK_DW-1:0] u_attk_od;
            always @(posedge %s or negedge %s) if (!%s) begin u_attk_i[0] <= 1'b0; u_attk_i[513] <= 1'b0; u_attk_oc <= '0; end
                else begin u_attk_i[0] <= ak_ic[(ak_g-1)*805]; u_attk_i[513] <= ak_ic[(ak_g-1)*805 + 513]; u_attk_oc <= ak_oc[(ak_g-1)*AK_CW +: AK_CW]; end
            always @(posedge %s) begin
                u_attk_i[512:1] <= ak_ic[(ak_g-1)*805 + 1 +: 512]; u_attk_i[804:514] <= ak_ic[(ak_g-1)*805 + 514 +: 291];
                u_attk_od <= ak_od[(ak_g-1)*AK_DW +: AK_DW];
            end
            assign ak_ic[ak_g*805 +: 805] = u_attk_i; assign ak_oc[ak_g*AK_CW +: AK_CW] = u_attk_oc; assign ak_od[ak_g*AK_DW +: AK_DW] = u_attk_od;
        end
    endgenerate
    assign ak_cs = ak_ic[AK_K*805 +: 805]; assign ak_cs_o = ak_oc[AK_K*AK_CW +: AK_CW]; assign ak_ds_o = ak_od[AK_K*AK_DW +: AK_DW];
""" % (decl, dw, ", ".join(o[1] for o in dat), cdef, cat(dat, "ak_"), cat(dat, ""), cs_in, ck, rn, rn, ck), ctl

def conn(inst, L, extra=()):
    """rename the out-lane connections of one instance text to the ak_ wires; exact counts per port"""
    for port, sg, wd, kd in list(L) + list(extra):
        old = ".%s(%s)" % (port, sg); n = inst.count(old)
        if n < 1 or (n > 1 and port not in ("pio_o","pvo_o","jc_o","st_o","hb_o")): sys.exit("ANCHOR %s x%d" % (old, n))
        inst = inst.replace(old, ".%s(ak_%s)" % (port, sg))
    return inst

def patch_main(s):
    L = lanes("LW")
    i0 = s.index("    dsdv_svc_att #(.MUT(MUT), .DIE_ID(DIE_ID)"); i1 = s.index("    // ------------------------------------------------------------------ score exchange", i0)
    inst = s[i0:i1]
    inst = must(inst, ".q_v(cs[0]), .q_d(cs[512:1]), .hw_v(cs[513]), .hw_d(cs[DW-1:514]),", ".q_v(ak_cs[0]), .q_d(ak_cs[512:1]), .hw_v(ak_cs[513]), .hw_d(ak_cs[804:514]),")
    inst = conn(inst, L, [("hb_o", "a_hb", 1, "C"), ("allq_o", "a_allq", 1, "C")])
    blk, _ = block(L, "LW", "ck", "rn", "cs", True)
    return s[:i0] + blk + inst + s[i1:]

def patch_glue(s):
    L = lanes("H*132+20", glue=True)
    pos = 0
    for n in range(2):          # dsdv_svc_rs_attw, dsdv_svc_rs_attw1
        i0 = s.index("    dsdv_svc_att_nt1 #(", pos); i1 = s.index(");", s.index(".tx_i(txi)", i0)) + 3 if ".tx_i(txi)" in s[i0:i0+4000] else None
        if i1 is None: sys.exit("glue: no tx_i anchor")
        inst = s[i0:i1]
        inst = must(inst, ".q_v(cs[0]), .q_d(cs[512:1]), .hw_v(cs[513]), .hw_d(cs[804:514]),", ".q_v(ak_cs[0]), .q_d(ak_cs[512:1]), .hw_v(ak_cs[513]), .hw_d(ak_cs[804:514]),")
        Li = [o for o in L if ".%s(%s)" % (o[0], o[1]) in inst]   # dsdv_svc_rs_attw leaves pio_o / pvo_o / jc_o / st_o unconnected
        inst = conn(inst, Li)
        blk, _ = block(Li, "(H*132+20)", "ck", "rn", "cs", False)
        s = s[:i0] + blk + inst + s[i1:]
        pos = i0 + len(blk) + len(inst)
    return s

def patch_g72(s):
    L = lanes("2132")
    i0 = s.index("    dsdv_svc_attw_n1_f_lp #("); i1 = s.index(";", s.index(".st_o(a_st)", i0)) + 1
    inst = s[i0:i1]
    inst = must(inst, ".cs(cs),", ".cs(ak_cs),")
    inst = conn(inst, L)
    blk, _ = block(L, "2132", "ck", "rn", "cs", False)
    return s[:i0] + blk + inst + s[i1:]

FILES = (("dsdv_svc_rs.sv", patch_main), ("dsdv_svc_rs_glue.sv", patch_glue), ("group72/dsdv_svc_rs_c_group72.sv", patch_g72))
ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--out", default=None); a = ap.parse_args()
for rel, fn in FILES:
    src = os.path.join(a.dir, rel); dst = os.path.join(a.out or a.dir, rel)
    s = open(src).read()
    if "OT_SVC_ATT_K" in s: out = s; print("already patched:", rel)
    else: out = fn(s); print("ATT_K patched:", rel)
    if a.out or out is not s:
        os.makedirs(os.path.dirname(dst), exist_ok=True); open(dst, "w").write(out)
