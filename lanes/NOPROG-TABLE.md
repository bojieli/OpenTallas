# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 10:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 4, 'NO-PROGRESS': 1, 'GRT-LABEL': 4, 'YOUNG': 93, 'NO-DATA': 9, 'KEEP': 3, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-kv3_pv_v6ne-3007383 | kv3_pv_v6ne | tt_setup_repair | 3.3 | repair_TNS best 322776 last 322776 rows 837 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -1084.27 ps (< -300, gate TT >= -42); job a | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 5_1_grt | 7.6 | grt rounds 2 overflow 5:64728 -> 10:66497 | UNSIGNABLE: GRT overflow flat: overflow 64728 at iteration 5 -> 66497 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 6.6 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best 188478 | NO-PROGRESS: repair_TNS best 188478 vs 188478 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v5ne-1485157 | kv3_pv_v5ne | tt_setup_repair | 3.1 | repair_TNS best 300628 last 300628 rows 278 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -771.48 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v5ne-1485493 | kv3_pv_v5ne | tt_setup_repair | 3.1 | repair_TNS best 168508 last 168508 rows 309 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -750.82 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:7946 -> 10:5290 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2065634 | cbn_q00 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:48345 -> 10:44392 | GRT-LABEL: DESIGN-FAIL: overflow 44392 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 7.8 | grt rounds 2 overflow 5:119689 -> 10:96366 | GRT-LABEL: DESIGN-FAIL: overflow 96366 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:9468 -> 10:5472 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-glue-3417018 | glue | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1299/1873 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 4.9 | last meaningful line 0.2 h ago (15427/15427 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-952541 | kv3_sys_c | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (3026/3032 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-3393563 | ot_s81sl_kv_leaf__t4 | tt_setup_repair_grt | 3.1 | repair_Viol best 876 last 876 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-947024 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.2 | repair_Remaining best 280387 last 280387 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | 5_1_grt | 3.4 | last meaningful line 0.5 h ago (1323/1948 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-4165084 | ot_s81sl_leaf__t12 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (270/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-1425565 | tt_ctlm | tt_setup_repair_grt | 1.9 | last meaningful line 0.0 h ago (1098/1098 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N_w-2864942 | hd_lep0N_w | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (269/1282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 6.4 | drt_violations best 4 last 5 rows 49 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv8995e794-3243052 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 157215 last 157215 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | 5_1_grt | 6.4 | last meaningful line 2.5 h ago (274/1324 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | hold_gate | 2.2 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 39376.9 last 39376.9 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 46493.6 last 46493.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 1.5 h ago (61/105 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | postcts_gate_FF | 3.1 | last meaningful line 0.0 h ago (2830/2830 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (261/262 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | postcts_gate_FF | 3.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | 5_2_route | 3.2 | drt_violations best 92981 last 92981 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | 5_2_route | 2.3 | drt_violations best 12569 last 12569 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | postcts_gate_FF | 3.1 | last meaningful line 0.0 h ago (1525/1525 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | postcts_gate_FF | 3.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | pregrt_ff_hold | 3.1 | repair_TNS best 2.37002e+06 last 2.37002e+06 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (5135/5135 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | postcts_gate_TT | 3.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 5_2_route | 5.9 | drt_violations best 100009 last 100009 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-410397 | coll_core | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (261/1265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-262229 | hd_lep0N | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-3901376 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (24/24 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | tt_setup_repair | 1.0 | repair_TNS best 10.549 last 10.549 rows 226 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | tt_setup_repair | 0.6 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-573942 | kv3_pv | 3_5_place_dp | 1.5 | last meaningful line 0.3 h ago (51/51 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 5_1_grt | 4.2 | repair_Remaining best 191163 last 191163 rows 147 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 5_1_grt | 4.1 | repair_Remaining best 272576 last 272576 rows 68 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (8406/8406 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-484866 | sle_st_b_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (9509/9509 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-1536630 | sle_su_l1 | postcts_gate_TT | 2.5 | last meaningful line 0.0 h ago (1339/1339 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-373285 | sle_su_l1 | postcts_gate_FF | 2.8 | last meaningful line -0.0 h ago (12829/12829 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | postcts_gate_FF | 2.8 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | pregrt_ff_hold | 2.6 | repair_TNS best 46484.8 last 46484.8 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 135438 last 135438 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N-1500591 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8778/8778 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-2914756 | hd_lep0N | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2746355 | hd_lep0N_w | tt_setup_measure | 2.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3733554 | hd_lep0N_w | tt_setup_repair | 3.1 | repair_Viol best 44 last 44 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (304/1311 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (306/1312 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 4.8 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-948162 | ot_s81sl_leaf__t12 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | tt_setup_repair | 2.3 | repair_Remaining best 208391 last 208391 rows 154 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | pregrt_ff_hold | 2.3 | repair_TNS best 946.021 last 946.021 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | pregrt_ff_hold | 2.3 | repair_TNS best 250989 last 250989 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_su_l0__cl1e5219ea-2125703 | slw_su_l0 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (261/262 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l0__cl76fb247e-2116129 | slw_su_l0 | 5_2_route | 2.3 | last meaningful line 0.1 h ago (257/258 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-3613803 | bk_sel__t2 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (275/1280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 5.3 | last meaningful line 0.2 h ago (11490/11490 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 9.2 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 5.6 | last meaningful line 5.5 h ago (336/336 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 9.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1934225 | hd_lep0N | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (8081/8081 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3421610 | hd_lep0N | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8316/8316 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2321754 | hd_lep0N_w | 4_2_tapbal_grt | 1.6 | last meaningful line 0.8 h ago (46/69 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2494287 | hd_lep0N_w | 4_2_tapbal_grt | 1.5 | last meaningful line 0.8 h ago (46/57 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 3.7 | repair_TNS best 796233 last 796233 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-2925570 | slice_station__t24 | 5_2_route | 3.4 | last meaningful line 0.1 h ago (247/248 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | 5_2_route | 3.4 | last meaningful line 0.1 h ago (257/258 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 4.4 | last meaningful line 2.8 h ago (683/683 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (2611/2615 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-26848 | tt_ctlm | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (1280/2413 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 4.7 |  | NO-DATA: no log found |  |
| intel1 | otc-1770316-16852 | 1770316 | - | 1.9 |  | NO-DATA: no log found |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 4.1 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 4.1 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 4.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 64769.6 last 64769.6 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 2485.36 last 2485.36 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 3098.25 last 3098.25 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-1746937 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 204252 last 204252 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1763591 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 115436 last 115436 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 27147.7 last 27147.7 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 156717 last 156717 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvf71da13a-1774706 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 142643 last 142643 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 93124.2 last 93124.2 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel2 | dpkit-hd_mesh-1211567 | hd_mesh | pregrt_ff_hold | 2.4 | repair_TNS best 588899 last 588899 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-458936 | kv3_hub_Eo | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (9857/9857 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-676743 | kv3_hub_Eo | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9701/9702 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3018790 | kv3_pc_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (6810/6810 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (4987/4987 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (252/1256 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | 5_2_route | 2.3 | last meaningful line 0.1 h ago (249/250 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-1731730 | slice_station__t23 | abstract_exact | 2.3 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t30__cl6a190133-2017914 | slice_station__t30 | abstract_exact | 2.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (5820/5820 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (266/1273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (9813/9813 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 6.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 5.9 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_sys_c-29345 | kv3_sys_c | tt_setup_repair_grt | 2.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | tt_setup_repair | 3.2 | repair_TNS best 0 last 0 rows 653 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 5_1_grt | 2.4 | repair_TNS best 0 last 0 rows 76 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_sys_c-2116109 | kv3_sys_c | 5_1_grt | 2.4 | repair_TNS best 0 last 0 rows 23 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 4.6 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_1_grt | 3.4 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
