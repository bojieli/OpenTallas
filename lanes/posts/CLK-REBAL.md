- 2026-12-05 CLK-REBAL CENSUS + CLK-OFFSET TARGET SET (static, signoff frame where *_sf exists; data copied off terminated hosts to epyc8:/srv/opentallas-scratch2/claude/CLK-REBAL/census_intel1 and localhost census_all):
  NOT-FIXABLE-BY-SKEW (3): kv3_pc_v1__cl4ea58a5c__r877307f5d, kv3_hub_Wi, ot_s81sl_leaf__t53__clb66fa5cb
  GATE-LIMITED by the 80 ps pair-skew gate (3): ot_s81sl_leaf__t26, kv3_hg_v1p2, cbn_q00__cldbcda913
  SKEW-FIXABLE-EXCEPT-PORT-PAIRS (19; internal pairs fixable by skew, only port pairs left = CLK-OFFSET target set): kv3_pv_v3, kv3_pv_v4, kv3_hgi_v7, kv3_hgi_v8, kv3_pve, kv3_pv, kv3_pv_v2, dsdv_slice_lepw_mus_LP__t2, dsdv_slice_lepw_mu_LP__t2, serdes__t1__clfe1f0815, serdes__t13, slw_su_c__cl92142dac, slw_su_c__cl19bb38ef, sle_st_a_v1__cl989804f6__cled3c1d7b, cbn_q00__cl622f65d2, ot_s81sl_leaf__t12, col_h9_r2__t1__clce45cab5__pvb6ec679e / __pv6827937d / __pvf390b1f5
  Not finished: kv3_pv_v3e and kv3_pv_v3e_sf (re-running on epyc8), dsdv_slice_c3x_C__t1 (no pairs dumped), kv3_hub_Wo (see KV-PC-HUB: 1331 failing setup pairs, 1244 >= -342 ps; retime/multicycle chosen).
  Tool: tools/die_plan/clk_rebal.py (main 92dddfe5f1): census/solve/groups/accept; CR_HOLD_EXTRA, CR_PIN, CR_NO_PORTS. East strip proof kit_armC SIGNED (TT +21.61, FF hold +16.50, DRC 0) = lane-private pilot, on HOLD (no plan row, no GDS for u_cl); west: kit_w6b (negedge) is the treatment, solver arms kit_wA1-3 NOT SIGNED (TT -100..-249 from pads).

## 2026-12-05 CLK-REBAL: pair-skew data for CODEX-H / LEAF-GATE
- signoff.py has pair_skew_info_only=True: 80 ps pair skew is INFO, not a sign-off FAIL (confirmed by LEAF-GATE).
- Routed signoff.json pair_skew max worst_abs_ps (TT / FF), CRPR 0.0: epyc7 CLK-REBAL/kit_armC 213.68 / 180.48 (worst launch rx[38] flop -> capture u_cl macro); kit_rep5 182.29 / 115.91 min-check TT (max-check TT 182.29). p99_raw max-check TT 108.4 / 95.2.
- clk_rebal.py solver fix on main a917a2a07e: async RESETN/SETN-only pairs exempt from the pair-skew bound (found by LEAF-GATE).
- t12 (ot_s81sl_leaf__t12): no latency kit needed. Non-port margin solves to +5.0 with <3 ps shifts; remaining failures are port pairs only: 3 in-port hold (worst -44.9, u_bound.u_rst_in), 254 out-port hold (worst -5.04, u_bound.u_ft_ft*).

## 2026-12-05 CLK-REBAL (08:3x-08:4x PST): macro mode, port-only types, t53
- TOOL-SINKLAT mode sinks skips hard macros: a macro-only group would raise OT_SINKLAT_EMPTY after a full CTS. New mode "macro" on main df7d2f0a284 (real-ODB check: serdes__t13 u_chn 4_cts, 1 HB4xp67 added FF +79.0 / TT +79.1 ps for a 30 ps target: overshoots, chain sits at the macro pin). Running pilots slw_su_c__cl19bb38ef (epyc13) and kv3_pv_v3 (epyc9) had the new tcl+groups swapped in before their hook sourced them.
- No latency kit needed (non-port pairs already pass; remaining fails are port pairs only): ot_s81sl_leaf__t12 (3 in-port hold worst -44.9; 254 out-port hold worst -5.0), kv3_pv (non-port +4.9, port -63.0), kv3_pve (non-port +4.9, port -47.5).
- t53 (ot_s81sl_leaf__t53__clb66fa5cb) NOT-FIXABLE-BY-SKEW, measured on 4_cts: u_bound.u_rrl_397/q (78,868 um) -> u_cland_monitor_0 u_dsel/di[3] D (842,1198 um): TT slack -225.9 ps, clock skew only +18.6 ps incl. library setup; data 1037 ps, of which 4 repeaters on the ~1.1 mm Manhattan route ~ 780 ps, then 7 gates ~ 195 ps. NEEDS: one extra register stage near mid-route on that relay net (u_rrl chain, die-plan row; +1 cycle on this control path, RTL/lock-step proof by the S81 owner). Estimated each half < 600 ps data. No clock change can close it.
- Latency kit serdes__t13 launched (epyc9 CLK-REBAL/ad_serdes__t13, unit container dpkit-serdes__t13-2624708; reruns from floorplan because the source kit dropped intermediate stage results). Static on census dump with +79 ps FF on u_bound.u_core.u_dec.u_chn: TT setup worst on macro pairs -71.3 -> -11.6 ps, FF hold worst on macro pairs +79.7; the -42.6 FF port-pair hold remains.
- Still running, no result yet: slw_su_c__cl19bb38ef (epyc13, CTS post hook), kv3_pv_v3 (epyc9), cbn_q00__cl622f65d2 (epyc10). Not running: ot_s81sl_leaf__t12 (not needed). t26 / kv3_hg_v1p2 are LEAF-GATE's.
- 08:41 PST CLK-REBAL: COORD retargeted the milestone to routed TT setup >= -42 and FF hold >= 0 on t26 or kv3_hg_v1p2 (80 ps pair skew = INFO); forwarded to LEAF-GATE, which owns those two arms.

## 2026-12-05 18:30 PST CLK-REBAL: PROBLEMS FIRST, corrected list on routed SPEF, t13 round 2
PROBLEMS
1. Census verdicts from databases without SPEF are not reliable (SERDES-CENSUS on t13). Every 4_cts census in my list is an ESTIMATE: treat SKEW-FIXABLE / M0 there as unproven (also LEAF-GATE's pruning defect, fixed in 4c261be019). Only 4 census types have a routed database: t13, col_h9 pvb6ec679e, pvf390b1f5, pv6827937d.
2. cbn_q00__cl622f65d2 latency kit FAILED (exit 6): post-GRT TT triage, setup est -195.46 < -150. Same stop as its source kit (-250.08, TNS -22273 -> -18364, 109 failing ends both; the +54.6 ps is the one added HB4 cell, 55 ps for a 10 ps target). Underlying: post-place u_bound.u_lpad_nb_i00 r[1]->r[2] -397 ps, 1616 um / 18 stages. Not a clock problem; not relaunched. Needs die-owner pipeline/placement.
3. My first t13 latency kit (u_chn only, from the estimate) was stopped (could not sign off against 776 routed internal hold ends) and relaunched from the latency step as round 2.
4. Sinklat overshoot: one HB4 at a macro / lone pin adds 55-79 ps FF for 10-30 ps targets.
OT_SINKLAT confirmed in both swapped kits: slw_su_c__cl19bb38ef (mc60, 2 cells; now GRT), kv3_pv_v3 (rb10..rb90 + mc groups; CTS done).
CORRECTED, routed+SPEF in sign-off frame (internal = reg/macro both ends; fail TT < -42, FF < 0)
- col_h9 pvb6ec679e: TT 0; FF internal 14 ep worst -4.84 (matches signoff.json exactly). Estimate list said M0 -55/-21: superseded.
- col_h9 pvf390b1f5: TT 0; FF internal 157 ep worst -9.62 (matches signoff).
- col_h9 pv6827937d: TT 0; FF internal 157 ep worst -9.62; port 0 (matches signoff).
  (in-port FF counts of the pvb/pvf dumps, 975/897 at -42.4, disagree with signoff.json port 0: my port frame is off there; do not use them.) These three are small internal hold residuals, hold-fix class.
- serdes__t13: TT 188 ep to -136.15, FF internal 776 ep to -156.67 (SERDES-CENSUS).
t13 round 2 (epyc9 CLK-REBAL/ad_serdes__t13, route running): remove the 18 delaybuf_otstb INVx4 on the private feed of clkbuf_0_rck_r86 (new clk_region_trim.tcl, main 58f0a3af5f2), add FF latency rck_r97 95 / r65 30 / r94 30 / r95 40 / r96 55 / r85 55 ps (sinklat), source chn_ck_pad.tcl which the kit's cts_post.tcl did not hook (main's cts_post.tcl already has the hook; the kit was an older copy). STATIC prediction on the routed SPEF pairs (not a result): internal TT failing pairs 205 -> 0, FF 1446 -> ~466 (worst -157 -> -85); input-port hold not treated. Round 2 does not close t13 by itself.
