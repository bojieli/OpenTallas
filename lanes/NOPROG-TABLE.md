# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 126, 'NO-DATA': 11, 'KEEP': 3, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 7.3 | grt rounds 2 overflow 5:44151 -> 10:32265 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -355.89 ps (< -300, gate TT >= -42); job age 7. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-hd_lep0N_w-166094 | hd_lep0N_w | 5_1_grt | 1.8 | grt rounds 2 overflow 5:1873 -> 10:2202 | GRT-LABEL: DESIGN-FAIL: overflow 2202 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N_w-2251409 | hd_lep0N_w | 5_1_grt | 3.0 | grt rounds 2 overflow 5:31819 -> 10:15887 | GRT-LABEL: DESIGN-FAIL: overflow 15887 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:7946 -> 10:5290 | GRT-LABEL: DESIGN-FAIL: overflow 5290 at round 10 > 1000 |  |
| epyc7 | dpkit-cbx_q10__cl89936551-257553 | cbx_q10 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:1659 -> 10:1506 | GRT-LABEL: DESIGN-FAIL: overflow 1506 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-1536630 | sle_su_l1 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:27416 -> 10:4060 | GRT-LABEL: DESIGN-FAIL: overflow 4060 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-373285 | sle_su_l1 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:27416 -> 10:4060 | GRT-LABEL: DESIGN-FAIL: overflow 4060 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:27416 -> 10:4060 | GRT-LABEL: DESIGN-FAIL: overflow 4060 at round 10 > 1000 |  |
| epyc8 | dpkit-hd_lep0N_w-3511752 | hd_lep0N_w | 5_1_grt | 2.4 | grt rounds 2 overflow 5:6486 -> 10:4908 | GRT-LABEL: DESIGN-FAIL: overflow 4908 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 7.1 | grt rounds 2 overflow 5:119689 -> 10:96366 | GRT-LABEL: DESIGN-FAIL: overflow 96366 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:9468 -> 10:5472 | GRT-LABEL: DESIGN-FAIL: overflow 5472 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-2517826 | glue | tt_setup_repair_grt | 2.8 | repair_Violations best 24 last 42 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-glue-3417018 | glue | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (1077/1083 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1055814 | hd_lep0N_w | postcts_gate_TT | 1.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | 5_1_grt | 3.5 | last meaningful line 0.4 h ago (274/1283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-958305 | hd_lep0N_w | tt_setup_measure_grt | 1.5 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 4.1 | last meaningful line 0.2 h ago (15382/15382 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3007383 | kv3_pv_v6ne | tt_setup_repair | 2.6 | repair_TNS best 535068 last 535068 rows 482 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-29345 | kv3_sys_c | 5_1_grt | 1.9 | repair_TNS best 3.548 last 3.548 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-3397400 | kv3_sys_c | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (3026/3032 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-952541 | kv3_sys_c | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (1262/2268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-3393563 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.3 | repair_Remaining best 280401 last 280401 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-947024 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-4165084 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.9 | repair_TNS best 852113 last 852113 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.9 | repair_TNS best 929628 last 929628 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cldc737267-1478085 | slw_hc2 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-1425565 | tt_ctlm | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-4086249 | tt_ctlm | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (2658/2707 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-4162828 | tt_ctlm | tt_setup_repair_grt | 1.9 | repair_Viol best 3174 last 3174 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-tt_ctlm-4163873 | tt_ctlm | tt_setup_repair_grt | 1.9 | repair_Viol best 4958 last 4958 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-2065623 | cbf_q00 | tt_setup_measure_grt | 2.2 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2065634 | cbn_q00 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (269/1276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2864942 | hd_lep0N_w | 4_2_tapbal_grt | 1.2 | last meaningful line 0.0 h ago (131/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 5.6 | drt_violations best 1128 last 1128 rows 4 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv8995e794-3243052 | col_h9_r0_p5__t1 | tt_setup_repair | 1.4 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | 5_1_grt | 5.6 | last meaningful line 1.7 h ago (274/1313 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.8 h ago (61/85 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 1.0 h ago (61/96 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 1.3 h ago (61/88 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 1.3 h ago (61/88 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 1.0 h ago (61/84 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 1.0 h ago (61/85 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.8 h ago (61/86 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 77174.7 last 77174.7 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 81154.9 last 81154.9 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 98437.8 last 98437.8 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 96464.3 last 96464.3 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 78690 last 78690 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | postcts_gate_TT | 2.4 | last meaningful line 0.0 h ago (1352/1352 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | pregrt_ff_hold | 2.4 | repair_TNS best 28703.1 last 28703.1 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t20-3041996 | slice_station__t20 | generate_abstract | 1.6 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (236/237 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__clcedefe91-3186527 | slice_station__t30 | generate_abstract | 1.4 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | postcts_gate_TT | 2.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_1_grt | 2.4 | last meaningful line 0.1 h ago (1733/1739 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t7__cl362204c4-3423356 | slice_station__t7 | 5_2_route | 1.2 | drt_violations best 4212 last 4212 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (8910/8910 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (7285/7285 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (5009/5009 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-slw-st-b-v1--cle6023ec2-dump-2554039 | slw-st-b-v1--cle6023ec2-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 5_2_route | 5.1 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-262229 | hd_lep0N | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-378706 | hd_lep0N | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5292/5292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-3091645 | kv3_pv | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-573942 | kv3_pv | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9619 last 0.9619 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 5_1_grt | 1.7 | last meaningful line -0.0 h ago (1108/1108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-2116109 | kv3_sys_c | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1087/1087 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | tt_setup_measure_grt | 3.8 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 5_1_grt | 6.8 | last meaningful line 1.0 h ago (295/1305 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (8346/8346 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-484866 | sle_st_b_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9374/9374 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5140/5140 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-2870244 | slw_st_a_v2 | postcts_gate_TT | 2.6 | last meaningful line 0.0 h ago (938/938 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3900330 | slw_st_b_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5631/5631 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3394602 | slw_su_l1 | postcts_gate_TT | 2.4 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | tt_setup_repair | 1.3 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1500591 | hd_lep0N | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2746355 | hd_lep0N_w | 4_2_tapbal_grt | 1.4 | last meaningful line 1.0 h ago (46/68 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3733554 | hd_lep0N_w | 4_2_tapbal_grt | 2.3 | last meaningful line 2.0 h ago (46/88 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_st_n3_transit-138348 | hd_st_n3_transit | abstract_exact | 2.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_st_n3_turn-140180 | hd_st_n3_turn | abstract_exact | 2.1 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | pregrt_ff_hold | 2.0 | repair_Violations best 1180 last 1180 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | pregrt_ff_hold | 1.9 | repair_TNS best 12936.8 last 12936.8 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-948162 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.9 | repair_TNS best 842395 last 842395 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-2903018 | sle_hc1 | 3_3_place_gp | 1.3 | overflow best 0.1993 last 0.1993 rows 356 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (5496/5496 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-2207971 | slw_hc1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6699/6699 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (5152/5152 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l0__cl76fb247e-2116129 | slw_su_l0 | tt_setup_repair_grt | 1.5 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-3613803 | bk_sel__t2 | pregrt_ff_hold | 1.0 | repair_TNS best 90477.7 last 90477.7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (274/1278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 4.5 | last meaningful line 0.3 h ago (11174/11174 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 5.8 | last meaningful line 0.3 h ago (11490/11490 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-1485157 | kv3_pv_v5ne | tt_setup_repair | 2.3 | repair_TNS best 443591 last 443591 rows 117 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-1485493 | kv3_pv_v5ne | tt_setup_repair | 2.3 | repair_TNS best 277404 last 277404 rows 139 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_1_grt | 2.7 | repair_Remaining best 229189 last 229189 rows 110 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_hc1__cl22c1ff36__pve289215f-3540125 | sle_hc1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-3413353 | tt_ctlm | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (2447/2451 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 8.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 4.9 | last meaningful line 4.8 h ago (336/336 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 8.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1518421 | hd_lep0N | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-311417 | hd_lep0N | 3_5_place_dp | 1.9 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3421610 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2321754 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (46/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2494287 | hd_lep0N_w | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (46/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | tt_setup_repair | 3.0 | repair_TNS best 564.673 last 564.673 rows 771 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-320198 | sle_st_b_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-2925570 | slice_station__t24 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (235/236 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | 5_2_route | 2.7 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 3.7 | last meaningful line 2.0 h ago (683/683 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | pregrt_ff_hold | 2.1 | repair_TNS best 37606.6 last 37606.6 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-tt_ctlm-2572690 | tt_ctlm | 3_3_place_gp | 0.7 | overflow best 0.296 last 0.3223 rows 183 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-tt_ctlm-26848 | tt_ctlm | hold_gate | 2.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 3.9 |  | NO-DATA: no log found |  |
| intel1 | otc-1328439-29948 | 1328439 | - | 1.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1770316-16852 | 1770316 | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | prd-eco-i1-3185640 | eco-i1 | 5_2_route | 2.6 | drt_violations best 20569 last 20569 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 3.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 3.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 57363.5 last 57363.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 24378.3 last 24378.3 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-1746937 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 34 last 34 rows 12 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 93124.2 last 93124.2 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-hd_mesh-1211567 | hd_mesh | pregrt_ff_hold | 1.6 | repair_TNS best 588899 last 588899 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Eo-458936 | kv3_hub_Eo | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (50/50 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-676743 | kv3_hub_Eo | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (49/49 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 3_5_place_dp | 4.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 3_5_place_dp | 4.7 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3018790 | kv3_pc_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6558/6558 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-2181579 | sle_hc1 | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (4940/4940 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | hold_gate | 1.6 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | postcts_gate_FF | 1.6 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-1731730 | slice_station__t23 | 5_2_route | 1.6 | drt_violations best 3563 last 3563 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-slice_station__t30__cl6a190133-2017914 | slice_station__t30 | 5_2_route | 1.5 | drt_violations best 11318 last 11318 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (5746/5746 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | pregrt_ff_hold | 1.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (9528/9528 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 3.8 | last meaningful line 2.5 h ago (650/650 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 5.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 5.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_sys_c-28865 | kv3_sys_c | 5_1_grt | 1.9 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_1_grt | 2.4 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_1_grt | 2.3 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-coll_core-410397 | coll_core | tt_setup_repair | 2.1 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 3.8 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 5_1_grt | 3.5 | grt_overflow best 0 last 1674 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 5_1_grt | 3.3 | grt_overflow best 0 last 1809 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 5_1_grt | 4.1 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_su_l0__cl1e5219ea-2125703 | slw_su_l0 | tt_setup_repair_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1763591 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvf71da13a-1774706 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
