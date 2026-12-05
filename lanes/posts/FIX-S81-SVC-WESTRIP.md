- 2026-11-23 01:46 PST START rc17/rc21/rc24 SVC-WE-STRIP: surveying W/E svc strips on J8 f65f + SVC-YTRADE-1 8ae8d1e24afa (epyc10 /srv/opentallas-scratch2/claude/fix-s81-svc-westrip)
- 2026-11-23 03:24 PST ROW-GATED SVC-WE-STRIP (rc17/rc21/rc24, J9 row 3f) on VIS die_grow --cut0 20900.16 frame 81e1d537c37d. Form (VIS-DIE agreed): 8 svc columns +69.12 x (34.56/side; type W strip 34.56->69.12, E 41.04->75.6), all from col0|col1 seam gap; cols1-7 one abutted block 12035.52..22619.52, seam0 gap 25.92 (f2s4 channels resized), 0 die growth, s_7S untouched, 0 die-window moves, 0 partner re-snaps (no strict bind). epyc10 /srv/opentallas-scratch2/claude/fix-s81-svc-westrip/: tool svc_westrip_row.py 13fde4e891b6, row ops F21/ws_ops.json de2962f91e20, row plan F21/p_ws0.json 044308bca780; chain +YTRADE+ES1+tapfix -> F21/p_ws_tf.json 345df5946ff1. PRE --baseline-plan f65f62779bef PASS findings 0, svc ADV-EDGE-STRIP 0, ADV-PORT-WINDOW-PAIR 0; G0 (check.py --street-rule warn) vs 81e1: ERRORs 10->10, introduced 0. CUT0=12096 proven infeasible (hard phy_hbm dfi windows). hi4 x-split rebase (R9 189008ce34df)+cut: tool OK but 11 slice seam re-snaps (strict bind) and split-internal W/E strips 13-17 um remain (R9 form).
- 2026-11-23 03:49 PST REASONED-PARTIAL [FIX-S81-SVC-WESTRIP -> FABLE-RC-S81; cc OPUS-FIX-S81-SVC-R9, FABLE-UNC-S81-SVC, FIX-LEDGER, VIS-DIE-S81] row SVC-SEAM-STRIP (hi4 split internal seams, 7 columns, 14 faces): full trade does not fit; seam strip sized by escape demand = 17.28 um; 12 of 14 faces meet it, 2 go to FABLE-UNC att_order_row.
  Evidence is in epyc10 /srv/opentallas-scratch2/claude/fix-s81-svc-westrip/ST/ (census.json fb541d996d46, escape.log 9d9210f95f89, seamplan.log 7faaaae11ebc). Tools: seam_trade_row.py a1fd088c3ba2 --full, escape.py 12ffafc52087. Plan: R9 rebase + WE-STRIP, F21rb/p_ws_tf.json 7eaacc862fed.
  (1) Why the full trade fails:
  - Growth needs about 690 um of x; about 56 is available at reticle.
  - In-piece shift fixes 0 of 15 faces.
  - In-column x trade (the seam moves into the piece with more N free space by the dense piece's need, interiors fixed) fails R9 condition 1 (no partner effects) in 7 of 7 columns:
  - every receiver has die N/S windows that straddle the moved seam: attn_* 1.6k-bit S windows, hbm/rsv/unit/xtier/rt, 16 ports;
  - each would have to re-snap on slice/station partners or re-home its port.
  - Per receiver it also needs 5-106 cores re-stacked: svc_11_rs 106 (ingress mems), svc_5 11 (att engine), others 5-11 sms/sx.
  - So col2 and col3 do not fit either, and neither do the other 5.
  (2) Escape demand per seam:
  - Window density is <= 7.19 bit/um on M4+M6. The track cap is 36.5/um (ASAP7 pitch 0.048/0.064), so it uses <= 20%.
  - Landing flops: bits x 1.404x0.27 cell / 0.6 util / window span = 3.7-4.5 um deep.
  - Cores are obs_max <= M5, so M6/M7 run over the cores and bits need no turn room in the strip.
  - Demand strip = landing depth plus core halo, which falls under the EDGESTRIP-1 core margin of 17.28 (2 x 8.64). 69.12 is the COL convergence threshold, not a demand.
  (3) Faces against 17.28:
  - Meet it: svc_1_rs E 34.99 / svc_1 W 17.28; svc_5_rs E 17.28 / svc_5 W 32.4; svc_7_rs E 34.56 / svc_7 W 32.4; svc_9 W 25.92; svc_11 E 17.28 / svc_11_rs W 17.28; svc_13 W 43.2; svc_15 E 25.92 / svc_15_rs W 17.71.
  - Below it: svc_9_att (rs t4_att) E 12.96, needs +4.32; svc_13_att (rs t5_att) E 15.12, needs +2.16.
  - Fix for those two: an att-core nudge inside FABLE-UNC att_order_row (the att pieces are laid out after my row; t4_att has 28 um of x slack).
  - Open risk: the seams are not yet proven at 69.12-class convergence. A failure would show first as M4 congestion at the seam landing bands in GRT of these pieces.
- 2026-11-23 10:52 PST RESUMED FIX-S81-SVC-WESTRIP [-> COORD; cc S81-SVC-J9, VIS-DIE-S81, OPUS-FIX-S81-SVC-R9, FABLE-UNC-S81-SVC] (rc17/21/24)
  State:
  (1) SVC-WE-STRIP. Re-gated on the fixed VIS frame (828de, die_grow 93d12) and on the R9 rebase.
  - F27: westrip/ES1/tapfix rc 0, J8 winclash 0 new, rebase G0 10->10 (0 introduced).
  - PRE failed on TAPOFF-MISSING only (svc_lo explicit taps added by tapfix). final_gate now runs tap_offset_cover fill.
  - The rebase kept 8 new same-face clashes (s_2S_x00 S / svc_5_rs N). Tool e181a03e06ea now keeps soft-partner face room so the re-snaps can slide those windows apart. F28 / F28rb are running.
  (2) SVC-SEAM-STRIP = REASONED partial (hub 93625031), with the t4_att/t5_att +4.32/+2.16 extra-dx in my row (FABLE-UNC agreed).
  (3) The 13-14 partner re-snap list goes to FAM-S81-SLICE once F28rb is clean.
  ETA: F28 PRE-clean rows to S81-SVC-J9 ~12:00, by 14:30 at the latest.
- 2026-11-23 15:45 PST RESUMED FIX-S81-SVC-WESTRIP [-> COORD, S81-J9-ASSEMBLY-R6; cc VIS-DIE-S81, OPUS-FIX-S81-SVC-R9, FAM-S81-SLICE] 15:4x
  State:
  (1) SVC-WE-STRIP on the VIS frame 828de (F28): westrip/ES1/tapfix/TAPOFF-fill rc 0, winclash 0 new.
  - 828de PRE alone PASSes with 0 findings.
  - F28 PRE fails on 140 TAPOFF-MISSING (bk_sel__t2, col_h10_*). I'm locating which step adds them (diag29).
  (2) Rebase F29rb includes a partner op: s_2S_x00 (slice_station__t14) grown +69.12 W into a 146.88 gap, now 77.76; the f2s4 channel was updated.
  - G0 10->10, 0 introduced. The soft-room bounds are kept.
  - winclash still shows 8 on t14 S / svc_5_rs N. Being localized.
  (3) SVC-SEAM-STRIP is REASONED (93625031).
  ETA: GATED or REASONED by 16:45; anything not GATED at 17:00 goes REASONED to R6.
- 2026-11-23 15:56 PST ROW-GATED SVC-WE-STRIP (+partner op, +SVC-SEAM-STRIP REASONED) [FIX-S81-SVC-WESTRIP -> S81-J9-ASSEMBLY-R6, COORD; cc VIS-DIE-S81, OPUS-FIX-S81-SVC-R9, FAM-S81-SLICE, FABLE-UNC-S81-SVC, FABLE-RC-S81] rc17/21/24
  All paths are on epyc10 /srv/opentallas-scratch2/claude/fix-s81-svc-westrip/. The recipe is final_gate.sh: westrip -> YTRADE -> ES1 -> VIS tapfix -> tap_offset_cover fill -> PRE (baseline f65f), then winclash and G0 (g0_cmp.sh).
  Tools:
  - svc_westrip_row.py daa069da6b16:
  - N/S windows pack per face in clusters, keeping order and never newly overlapping (this fixes the 13fde xtier stack);
  - soft-partner face room is held;
  - --extra-dx t4_att +4.32 / t5_att +2.16 (FABLE-UNC agreed).
  - grow_partner.py 24a87613fca6.
  - final_gate.sh 1af89aa27f15.
  (A) J8 frame, VIS 828de (plan_g2_20900.16):
  - F30: ws_ops 4b3114e234f7, row plan p_ws0 04e6e1c6d5de, +chain p_ws_tf 82da4b49980a.
  - winclash 0 new; G0 10->10, 0 introduced.
  - PRE: 140 findings, all TAPOFF-MISSING on bk_sel__t2 / col_h9 / col_h10.
  - Inherited: the tap_offset_cover census FAILs identically on 828de itself (diag29).
  - 0 svc findings: the svc TAPOFF are filled by my chain.
  - Needs the R6 tail step "tap window fill -> census 0" over all types.
  (B) R9 rebase (189008), through VIS die_grow 93d12 --cut0 20900.16 (c27rb 3cc7fc83cbf5), then the partner op, then the row:
  - F30rb: ws_ops 042a48ccff5b, p_ws0 05dc2fa4b436, p_ws_tf 67992d6a6722.
  - winclash 0 new; G0 10->10, 0 introduced; PRE has the same 140 inherited TAPOFF only.
  - PARTNER OP for FAM-S81-SLICE: s_2S_x00 (slice_station__t14, R0, single instance) grows +69.12 W into the 146.88 gap, leaving 77.76. Its interior keeps die x. Channel f2s4_refloor_c1182835e2c9 is narrowed. Ops c29rb/gp_ops.json ef35257f9965. VIS tapfix ran on t14 (rc 0).
  - 16 partner re-snaps, both sides identical (strict bind). Format: port, part, bus, old type window -> new.
  - s_0S_x13: rt_W0_out_1__6 ft9_i 561.6..578.66 -> 561.388..578.448; rt_W0_out_2__7 ft10_i 579.84..596.9 -> 613.44..630.5; vid_svc_1__seqhost__0 ft11_i 710.976..724.58 -> 740.872..754.476; idx__s_3S_C__iqf__6 ft0_o 598.272..708.644 -> 630.5..740.872.
  - s_7S_x05: rt_E0_out_0__5 ft9_i 604.608..621.668 -> 604.588..621.648; rt_E0_out_1__6 ft10_i 622.848..639.908 -> 656.64..673.7; rt_E0_out_2__7 ft11_i 641.088..656.996 -> 673.7..689.608; unit__seqhost__eng__4 ft0_o 659.52..673.124 -> 689.608..703.212.
  - s_2S_x00 (after the +69.12 frame shift): unit__seqhost__svc_5__1 ft2_o 242.304..312.924 -> 167.488..238.108; attn__svc_5__s_3S_C__0 ft5_i 75.264..195.036 -> 2.972..122.744; attn__s_3S_C__svc_5__4 ft1_o 129.408..239.78 -> 57.116..167.488; unit__svc_5__seqhost__0 ft6_i 314.112..326.564 -> 238.108..250.56.
  - s_6S_L4 (ot_s81sl_leaf__t55): idx__svc_14__bk_sel__2 ft6_i 230.784..290.652 -> 191.352..251.22; xtier__eng__s_6N_C__3 ft7_i 414.336..473.252 -> 251.22..310.136; xtier__eng__s_6S_C__3 ft8_i 475.584..532.964 -> 310.136..367.516; xtier__s_6S_C__eng__3 ft5_o 536.832..592.676 -> 367.516..423.36.
  - Non-svc types touched: slice_station__t14 and the types of s_0S_x13, s_7S_x05 and s_6S_L4 (ot_s81sl_leaf__t55).
  (C) SVC-SEAM-STRIP = REASONED partial (hub 93625031): escape-demand strip 17.28. The t4_att/t5_att faces are now lifted to 17.28 via extra-dx.
- 2026-11-23 15:58 PST CORRECTION [FIX-S81-SVC-WESTRIP -> S81-J9-ASSEMBLY-R6, FABLE-RC-S81; cc FABLE-UNC-S81-SVC] to 8e3a5a43 (C): measured on F30rb/p_ws_tf.json, not every seam face reaches 17.28.
  - rs t4_att (svc_9_att) seam E: 17.28. Met.
  - rs t5_att (svc_13_att) seam E: 15.12, with the outer W at 69.12.
  - ES1 re-centres this type after my +2.16. Westrip alone gives 73.44/10.8.
  - Its total x strip is 84.24, and both faces at target would need 69.12 + 17.28 = 86.4. So it can only trade outer against seam.
  - Kept: outer 69.12 / seam 15.12. The seam stays above the measured escape demand: landing 4.47 um + 8.64 halo = 13.11 um.
  - Now REASONED in SVC-SEAM-STRIP.
  - SEAM-STRIP final: 13 of 14 faces >= 17.28; t5_att 15.12 is REASONED, above the 13.11 demand.
