# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 5, 'NO-PROGRESS': 1, 'GRT-LABEL': 5, 'YOUNG': 86, 'NO-DATA': 7, 'KEEP': 3, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-kv3_pv_v6ne-3007383 | kv3_pv_v6ne | tt_setup_repair | 3.6 | repair_TNS best 259714 last 259714 rows 972 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -1084.27 ps (< -300, gate TT >= -42); job a | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2065634 | cbn_q00 | tt_setup_repair_grt | 3.2 | repair_Viol best 540 last 540 rows 22 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -486.57 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 5_1_grt | 7.8 | grt rounds 2 overflow 5:64728 -> 10:66497 | UNSIGNABLE: GRT overflow flat: overflow 64728 at iteration 5 -> 66497 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 6.8 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best 188478 | NO-PROGRESS: repair_TNS best 188478 vs 188478 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v5ne-1485157 | kv3_pv_v5ne | tt_setup_repair | 3.3 | repair_TNS best 260188 last 260188 rows 334 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -771.48 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v5ne-1485493 | kv3_pv_v5ne | tt_setup_repair | 3.3 | repair_TNS best 139346 last 139346 rows 370 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -750.82 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:7946 -> 10:5290 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-hd_lep0N_w-2864942 | hd_lep0N_w | 5_1_grt | 2.2 | grt rounds 2 overflow 5:32681 -> 10:19624 | GRT-LABEL: DESIGN-FAIL: overflow 19624 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | 5_1_grt | 6.6 | grt rounds 10 overflow 25:405 -> 30:157 -> 35:84 -> 40:109 -> 45:97 -> 50:113 | GRT-LABEL: DESIGN-FAIL: overflow rising at round 50: 97 -> 113 |  |
| epyc8 | dpkit-hd_lep0N-2914756 | hd_lep0N | 5_1_grt | 0.7 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:9468 -> 10:5472 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-glue-3417018 | glue | 5_1_grt | 3.3 | last meaningful line 0.1 h ago (1966/1994 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 5.1 | last meaningful line 0.1 h ago (15843/15843 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-952541 | kv3_sys_c | tt_setup_repair_grt | 2.5 | repair_Viol best 344 last 344 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-947024 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.5 | repair_Remaining best 280387 last 280387 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | 5_1_grt | 3.6 | repair_TNS best 3.683 last 3.683 rows 9 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (270/1280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 6.6 | drt_violations best 4 last 5 rows 55 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv8995e794-3243052 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 157215 last 157215 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 206772 last 206772 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 39376.9 last 39376.9 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 46493.6 last 46493.6 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 90059 last 90059 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 94512 last 94512 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 1.8 h ago (61/109 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (266/1276 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_Violations best 8481 last 8481 rows 13 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (266/1272 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | 5_2_route | 3.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_1_grt | 3.4 | repair_Remaining best 198254 last 198254 rows 213 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | postcts_gate_TT | 3.4 | last meaningful line 0.0 h ago (1902/1902 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | 5_2_route | 3.4 | drt_violations best 18475 last 18475 rows 2 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | 5_2_route | 2.6 | drt_violations best 12569 last 12569 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_2_route | 3.4 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | postcts_gate_FF | 3.4 | last meaningful line -0.0 h ago (49676/49676 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | pregrt_ff_hold | 3.3 | repair_TNS best 2.37002e+06 last 2.37002e+06 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (5162/5162 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | postcts_gate_TT | 3.3 | last meaningful line 0.0 h ago (2193/2193 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 100009 last 100009 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-410397 | coll_core | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (261/1269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-262229 | hd_lep0N | 3_5_place_dp | 1.8 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-3901376 | hd_lep0N | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (8314/8315 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | tt_setup_repair | 0.8 | repair_TNS best 685.936 last 685.936 rows 141 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (3080/3104 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-2116109 | kv3_sys_c | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (3027/3042 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 5_1_grt | 4.5 | repair_TNS best 105.295 last 105.295 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 5_1_grt | 4.3 | last meaningful line 0.5 h ago (1309/1876 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (8437/8437 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-1536630 | sle_su_l1 | postcts_gate_FF | 2.8 | last meaningful line -0.0 h ago (20792/20792 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 3.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | pregrt_ff_hold | 2.8 | repair_TNS best 46484.8 last 46484.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 135438 last 135438 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N-1500591 | hd_lep0N | 4_2_tapbal_grt | 1.3 | last meaningful line 0.1 h ago (48/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3733554 | hd_lep0N_w | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | 5_1_grt | 3.0 | last meaningful line 0.7 h ago (304/1313 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | 5_1_grt | 2.9 | last meaningful line 0.5 h ago (306/1314 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | postcts_gate_TT | 8.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | tt_setup_measure_grt | 5.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-948162 | ot_s81sl_leaf__t12 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (271/1280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | pregrt_ff_hold | 2.5 | repair_TNS best 126822 last 126822 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | pregrt_ff_hold | 2.5 | repair_TNS best 1359.42 last 1359.42 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-slw_su_l0__cl1e5219ea-2125703 | slw_su_l0 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l0__cl76fb247e-2116129 | slw_su_l0 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (267/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-3613803 | bk_sel__t2 | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (275/1285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 5.5 | last meaningful line 0.5 h ago (11490/11490 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 3.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 9.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 5.9 | last meaningful line 5.8 h ago (336/336 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 5.8 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 9.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1934225 | hd_lep0N | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8552/8552 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3421610 | hd_lep0N | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (8483/8483 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2321754 | hd_lep0N_w | 4_2_tapbal_grt | 1.8 | last meaningful line 1.0 h ago (46/76 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2494287 | hd_lep0N_w | 4_2_tapbal_grt | 1.7 | last meaningful line 1.0 h ago (46/61 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 4.0 | repair_TNS best 796233 last 796233 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-2925570 | slice_station__t24 | 5_2_route | 3.7 | drt_violations best 7207 last 7207 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | 5_2_route | 3.7 | drt_violations best 20791 last 20791 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (2670/2718 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 4.9 |  | NO-DATA: no log found |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 4.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 4.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 64769.6 last 64769.6 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | pregrt_ff_hold | 2.6 | repair_Violations best 149 last 149 rows 14 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-1746937 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 204252 last 204252 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1763591 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 115436 last 115436 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 27147.7 last 27147.7 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 156717 last 156717 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvf71da13a-1774706 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 142643 last 142643 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 5544.79 last 5544.79 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel2 | dpkit-hd_mesh-1211567 | hd_mesh | pregrt_ff_hold | 2.6 | repair_TNS best 588899 last 588899 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-458936 | kv3_hub_Eo | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (9885/9885 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-676743 | kv3_hub_Eo | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (9861/9861 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3018790 | kv3_pc_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6839/6839 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (4991/4991 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_1_grt | 2.6 | repair_Remaining best 232792 last 232792 rows 189 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (253/254 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-1731730 | slice_station__t23 | abstract_exact | 2.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t30__cl6a190133-2017914 | slice_station__t30 | abstract_exact | 2.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (5821/5821 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (1303/1920 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | pregrt_ff_hold | 2.6 | repair_TNS best 6200.98 last 6200.98 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 6.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | pregrt_ff_hold | 2.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-4165084 | ot_s81sl_leaf__t12 | 5_1_grt | 2.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_Violations best 15876 last 15878 rows 119 | before-window best 345438, window best 15876 | PROGRESS: repair_Violations improved 95.4 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_Violations best 28681 last 28681 rows 19 | before-window best 481115, window best 28681 | PROGRESS: repair_Violations improved 94.0 % in window |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | pregrt_ff_hold | 3.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | tt_setup_repair | 1.3 | repair_TNS best 0 last 0 rows 385 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-hd_lep0N_w-2746355 | hd_lep0N_w | 5_1_grt | 2.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-tt_ctlm-26848 | tt_ctlm | 5_1_grt | 3.0 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
