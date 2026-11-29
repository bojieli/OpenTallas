# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 05:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 72, 'NO-DATA': 16, 'KEEP': 2, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-coll_core-2258303 | coll_core | 5_1_grt | 3.6 | grt rounds 2 overflow 5:19750 -> 10:3252 | GRT-LABEL: DESIGN-FAIL: overflow 3252 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | 5_1_grt | 3.6 | grt rounds 2 overflow 5:19470 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: overflow 3427 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc10 | cts-rd-3044136 | cts-rd | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2658112 | hd_lep0N_w | 3_3_place_gp | 0.4 | overflow best 0.2463 last 0.2463 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_C-1085121 | kv3_hub_C | 3_3_place_gp | 4.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-2038440 | kv3_pc_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (8507/8507 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-2193139 | kv3_pv_v1n | 3_5_place_dp | 3.6 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7548/7548 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 4.8 | last meaningful line 0.3 h ago (1271/1272 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-1482114 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.2 | repair_TNS best 384744 last 384744 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2833073 | ot_s81sl_leaf__t12 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1173/1173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2881363 | ot_s81sl_leaf__t12 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1159/1159 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2898627 | ot_s81sl_leaf__t12 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1160/1160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3218629 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 5.7 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3266706 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 5.6 | repair_Viol best 483 last 483 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 5.5 | last meaningful line 1.7 h ago (1310/1808 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | eco2-fin-2116176 | eco2-fin | 6_report | 0.8 | last meaningful line 0.2 h ago (65/65 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc10 | otproto_2109733_1795954407 | otproto_2109733_1795954407 | ff | 0.8 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | p3-drt-G0-2172116 | p3-drt-G0 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | p3-drt-H1-2172720 | p3-drt-H1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-canary-765576 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-bk_sel__t2-3736139 | bk_sel__t2 | tt_setup_repair | 0.9 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | pregrt_ff_hold | 0.9 | repair_TNS best 57187.9 last 57187.9 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (61/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | 5_1_grt | 0.7 | last meaningful line -0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-2983380 | ot_s81sl_kv_leaf__t3 | 3_2_place_iop | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3084073 | ot_s81sl_kv_leaf__t3 | 3_2_place_iop | 0.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3089804 | ot_s81sl_kv_leaf__t4 | 3_2_place_iop | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3117523 | ot_s81sl_kv_leaf__t4 | 3_2_place_iop | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-901269 | ot_s81sl_leaf__t12 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2955670 | ot_s81sl_leaf__t33 | 3_2_place_iop | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-3023081 | ot_s81sl_leaf__t33 | 3_2_place_iop | 0.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t6-2200087 | ot_s81sl_leaf__t6 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (285/285 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 4_1_cts | 2.1 | last meaningful line 0.3 h ago (15787/15787 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-594597 | slw_fe_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 1.1 | last meaningful line 0.3 h ago (700/700 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-428260 | tt_ctlm | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | eco2-base-4039062 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-547475-24175 | 547475 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otproto_2976579_1795954086 | otproto_2976579_1795954086 | grt | 0.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otproto_3281952_1795954549 | otproto_3281952_1795954549 | grt | 0.7 | last meaningful line -0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_902876_ff_70380 | so_902876_ff_70380 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_902876_tt_70380 | so_902876_tt_70380 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-kv3_pc_v3-251462 | kv3_pc_v3 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (9769/9769 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (7333/7333 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.2 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.8 h < 2.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_1_grt | 2.4 | last meaningful line 0.1 h ago (1673/1704 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2024098 | ot_s81sl_leaf__t27 | postcts_gate_TT | 2.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-2443274 | ot_s81sl_leaf__t66 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-591253 | eco2-base | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-2440933-27993 | 2440933 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otproto_2557247_1795954797 | otproto_2557247_1795954797 | ffh | 0.7 | repair_TNS best 31464.9 last 31464.9 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | otproto_2831099_1795955141 | otproto_2831099_1795955141 | ffh | 0.6 | repair_TNS best 10635.6 last 10635.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otproto_3428813_1795950564 | otproto_3428813_1795950564 | repair | 1.8 | repair_Violations best 15 last 15 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | otproto_3449462_1795950593 | otproto_3449462_1795950593 | ff | 1.8 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_214706_ff_33163 | so_214706_ff_33163 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_214706_tt_33163 | so_214706_tt_33163 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-glue-946209 | glue | tt_setup_repair_grt | 2.6 | last meaningful line 0.0 h ago (521/521 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 1.1 | last meaningful line 0.5 h ago (10547/10547 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3887279 | kv3_pv_v5ne | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3900982 | kv3_pv_v5ne | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-591037 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 0.4 | overflow best 0.7363 last 0.7391 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 5_1_grt | 2.4 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.3 | repair_TNS best 863081 last 863081 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.3 | repair_TNS best 871234 last 871234 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | pregrt_ff_hold | 2.6 | repair_TNS best 45133.4 last 45133.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-529800 | tt_ctlm | 3_3_place_gp | 0.4 | overflow best 0.0993 last 0.0993 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-tt_ctlm-534585 | tt_ctlm | 3_3_place_gp | 0.4 | overflow best 0.0993 last 0.0993 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-tt_ctlm-897067 | tt_ctlm | 3_3_place_gp | 0.3 | overflow best 0.6414 last 0.6414 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-tt_ctlm-898632 | tt_ctlm | 3_3_place_gp | 0.3 | overflow best 0.6414 last 0.6414 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-tt_ctlm-901999 | tt_ctlm | 3_3_place_gp | 0.3 | overflow best 0.6414 last 0.6414 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | lecguide-hdm_A | lecguide-hdm_A | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_B | lecguide-hdm_B | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 0.1 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-kvs_S2 | lecguide-kvs_S2 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otproto_4074204_1795954365 | otproto_4074204_1795954365 | ffh | 0.8 | repair_TNS best 121545 last 121545 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | otproto_4076505_1795954367 | otproto_4076505_1795954367 | repair | 0.8 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otproto_4078420_1795954369 | otproto_4078420_1795954369 | repair | 0.8 | last meaningful line 0.0 h ago (951/951 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 3.6 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-87511 | kv3_pc_v1 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (7080/7080 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_hc0__cl1bc59e1c-2539929 | slw_hc0 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.9 | last meaningful line 0.1 h ago (626/626 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | eco2-base-3903683 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| intel1 | eco2-fin-98901 | eco2-fin | 6_report | 0.5 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | otproto_2796756_1795954410 | otproto_2796756_1795954410 | ffh | 0.8 | repair_TNS best 532183 last 532183 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2627607 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | pregrt_ff_hold | 0.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | eco2-base-3796559 | eco2-base | tt_setup_repair_grt | 2.7 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otproto_1930944_1795954020 | otproto_1930944_1795954020 | ffh | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otproto_2090312_1795954375 | otproto_2090312_1795954375 | cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otproto_2100450_1795954394 | otproto_2100450_1795954394 | ffh | 0.8 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-hd_lep0N_w-1561346 | hd_lep0N_w | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otproto_3354345_1795954646 | otproto_3354345_1795954646 | tapbal | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_2266047_1795954406 | otproto_2266047_1795954406 | cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_2280321_1795954421 | otproto_2280321_1795954421 | cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3642968_1795950851 | otproto_3642968_1795950851 | cts | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-cbf_q00__cl1b5a6458-953313 | cbf_q00 | tt_setup_repair_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
