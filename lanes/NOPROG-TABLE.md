# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 5, 'NO-PROGRESS': 8, 'GRT-LABEL': 7, 'YOUNG': 53, 'NO-DATA': 9, 'KEEP': 3, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_leaf__t12-4165084 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 4.4 | last meaningful line 0.0 h ago (19/19 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -314.82 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv8995e794-3243052 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 157215 last 157215 rows 1 | before-window best 157215, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-ot_s81sl_leaf__t12-948162 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 4.4 | repair_Remaining best 339102 last 339102 rows 52 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -333.04 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 7.0 | repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best 152654 | NO-PROGRESS: repair_TNS best 152654 vs 152654 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 8.3 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best 188478 | NO-PROGRESS: repair_TNS best 188478 vs 188478 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:9468 -> 10:5472 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -1059.84 ps (< -300, gate TT >= -42); job age 5 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-hd_lep0N_w-2494287 | hd_lep0N_w | 4_2_tapbal_grt | 3.2 | repair_Violations best 0 last 0 rows 1 | UNSIGNABLE: 4_1_cts.json latest setup WNS -1113.33 ps (< -300, gate TT >= -42); job age 3.2  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 64769.6 last 64769.6 rows 1 | before-window best 64769.6, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-1746937 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 204252 last 204252 rows 1 | before-window best 204252, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1763591 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 115436 last 115436 rows 1 | before-window best 115436, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 156717 last 156717 rows 1 | before-window best 156717, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p5__t1__pvf71da13a-1774706 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 142643 last 142643 rows 1 | before-window best 142643, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3018790 | kv3_pc_v1 | tt_setup_repair | 3.3 | repair_TNS best 0 last 0 rows 389 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -990.76 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:7946 -> 10:5290 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-coll_core-410397 | coll_core | 5_1_grt | 4.6 | grt rounds 2 overflow 5:19491 -> 10:3487 | GRT-LABEL: DESIGN-FAIL: overflow 3487 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | 5_1_grt | 2.8 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1140364 | sle_ctl | 5_1_grt | 1.4 | grt rounds 2 overflow 5:64728 -> 10:66497 | GRT-LABEL: DESIGN-FAIL: overflow 66497 at round 10 > 1000 |  |
| epyc8 | dpkit-hd_lep0N-2914756 | hd_lep0N | 5_1_grt | 2.2 | grt rounds 1 overflow 5:65780 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | 5_1_grt | 4.5 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | 5_1_grt | 4.4 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-3417018 | glue | 5_2_route | 4.8 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (290/1294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | 5_1_grt | 4.4 | repair_Viol best 68 last 68 rows 11 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 206772 last 206772 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 58488.7 last 58488.7 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 90059 last 90059 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 94512 last 94512 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 142457 last 142457 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.1 h ago (264/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | 5_2_route | 4.9 | drt_violations best 59391 last 59391 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | postcts_gate_TT | 4.9 | last meaningful line 0.1 h ago (915/915 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 4.9 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | 5_2_route | 4.9 | drt_violations best 36 last 36 rows 11 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | abstract_exact | 4.1 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_2_route | 4.9 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_2_route | 4.9 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (2036/2042 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | pregrt_ff_hold | 4.8 | repair_TNS best 2.37002e+06 last 2.37002e+06 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | pregrt_ff_hold | 3.8 | repair_Violations best 637918 last 637920 rows 14 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 4.8 | last meaningful line 0.1 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 5_2_route | 7.6 | drt_violations best 1164 last 1164 rows 16 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-3901376 | hd_lep0N | 4_2_tapbal_grt | 2.0 | last meaningful line 0.8 h ago (48/50 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (307/1315 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | postcts_gate_TT | 4.2 | last meaningful line 0.0 h ago (58994/58994 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | postcts_gate_FF | 5.8 | last meaningful line 0.1 h ago (1277/1277 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | pregrt_ff_hold | 3.2 | repair_TNS best 36291.5 last 36291.5 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 4.5 | drt_violations best 152531 last 152531 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (1852/1886 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1500591 | hd_lep0N | 4_2_tapbal_grt | 2.8 | last meaningful line 1.5 h ago (48/52 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_2_route | 9.5 | drt_violations best 63790 last 63790 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1049/1083 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | 5_2_route | 4.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | 5_2_route | 4.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3455254_ff_87302 | so_3455254_ff_87302 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_3455254_tt_87302 | so_3455254_tt_87302 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_3567960_ff_87021 | so_3567960_ff_87021 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_3567960_tt_87021 | so_3567960_tt_87021 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 5.2 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 11.0 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 10.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1934225 | hd_lep0N | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (48/51 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3421610 | hd_lep0N | 4_2_tapbal_grt | 2.9 | last meaningful line 0.8 h ago (48/53 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | 5_1_grt | 5.5 | last meaningful line 0.5 h ago (1313/1881 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | abstract_exact | 5.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | postcts_gate_TT | 4.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | so_1683398_ff_10916 | so_1683398_ff_10916 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | so_1683398_tt_10916 | so_1683398_tt_10916 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 5_2_route | 4.1 | last meaningful line 0.1 h ago (266/267 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-458936 | kv3_hub_Eo | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (10034/10034 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-676743 | kv3_hub_Eo | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (10039/10039 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 5_1_grt | 4.2 | last meaningful line 0.2 h ago (288/905 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | postcts_gate_TT | 4.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | 5_2_route | 4.1 | drt_violations best 40287 last 40287 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | postcts_gate_TT | 4.1 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 8.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 7.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.0 | repair_Violations best 185 last 185 rows 26 | before-window best 99764, window best 185 | PROGRESS: repair_Violations improved 99.8 % in window |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_1_grt | 4.1 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
