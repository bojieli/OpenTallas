"""SERDES-DLY-WLOCK (SERDES-ECO-STG 12-06): opt-in negedge lockup on the landing-0 output at the u_dly write port of
ot_s81_kp4_dec_native_flat_lp.

Cause (serdes__t13 routed 6_final + SPEF, FF, sign-off frame): u_lpl_0_r.g_ck[*].u_local/o[*] -> u_dly.u_dmem/wd_in[*] hold
-156.67 ps on 278 endpoints.  The 64 x 546 SRAM is the only sink of its clock leg and its routed insertion differs from the
u_lpl_0_r register leaves by 100-160 ps; the pairs are zero-logic flop -> macro pin, so a skew that fixes them breaks
u_dmem/rd_out -> next rank (the clk_rebal census limit cycle).
Form: under OT_S81_KP4_DLY_WLOCK the 544-bit landing-0 output is re-sampled on the FALLING edge of ck_dly; u_dmem still
writes it on the next RISING edge, so every word enters the delay line in the same cycle (0 added cycles, no multicycle:
both hops are half-cycle paths) with half a period of hold margin on either side.  Undefined = the original netlist (the
`else branch is the original assign, byte for byte).  WLOCK_MUT_POS (bench only): posedge re-sample, words +1 cycle late
against the corrections -> run_s81_kp4_lp_breg.sh must FAIL.

Applied by tools/landed_parent/lp.py gen() as a post-pass for top_lp ot_s81_kp4_dec_native_flat_lp (same pattern as
s81_dchn_klock.add_klock_option), and idempotent, so a regen reproduces the option."""
import sys

FLAG = "OT_S81_KP4_DLY_WLOCK"
DST, SRC, W = "x_q__l_dly", "(MUT == 1) ? x_q : lpl_0_o", 544
OLD = f"    assign {DST} = {SRC};\n"


def _block():
    r = f"{DST}__lk"
    return (f"`ifdef {FLAG}\n    (* keep *) reg [{W - 1}:0] {r};\n"
            f"`ifdef WLOCK_MUT_POS\n    always @(posedge ck_dly) {r} <= {SRC};\n`else\n"
            f"    always @(negedge ck_dly) {r} <= {SRC};   // lockup: same cycle at the u_dmem rising edge\n`endif\n"
            f"    assign {DST} = {r};\n`else\n{OLD}`endif\n")


def add_wlock_option(rtl):
    """Insert the define-gated write lockup; a text that already carries the block is returned unchanged."""
    b = _block()
    if rtl.count(b) == 1:
        return rtl
    if FLAG in rtl:
        raise ValueError("WLOCK option present but incomplete or edited; review the cut")
    if rtl.count(OLD) != 1:
        raise ValueError(f"WLOCK: landing output template changed for {DST}; review the cut")
    return rtl.replace(OLD, b)


def strip_wlock_option(rtl):
    """Inverse of add_wlock_option (the define-off text)."""
    b = _block()
    if rtl.count(b) != 1:
        raise ValueError(f"WLOCK block for {DST} missing or edited")
    rtl = rtl.replace(b, OLD)
    if FLAG in rtl:
        raise ValueError("stray WLOCK text")
    return rtl


if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    open(sys.argv[2], "w").write(add_wlock_option(s))
