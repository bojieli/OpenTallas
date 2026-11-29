# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'NO-DATA': 19, 'YOUNG': 82, 'KEEP': 2, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-coll_core-2258303 | coll_core | 5_1_grt | 4.1 | grt rounds 2 overflow 5:19750 -> 10:3252 | GRT-LABEL: DESIGN-FAIL: overflow 3252 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | 5_1_grt | 4.1 | grt rounds 2 overflow 5:19470 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: overflow 3427 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-kv3-pv-v1n-dump-3930273 | kv3-pv-v1n-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-2038440 | kv3_pc_v1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (8601/8601 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 5.3 | last meaningful line 0.3 h ago (1275/1276 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-1482114 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.7 | repair_Violations best 3441 last 3518 rows 124 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2830/2830 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2833073 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.8 | overflow best 0.2496 last 0.2496 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2881363 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.7 | overflow best 0.3012 last 0.3012 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2898627 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.7 | overflow best 0.2479 last 0.2479 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 6.0 | last meaningful line 2.2 h ago (1310/1808 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | otproto_2090312_1795954375 | otproto_2090312_1795954375 | ff | 1.3 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | p3-drt-G0-2172116 | p3-drt-G0 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | p3-drt-H1-2172720 | p3-drt-H1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3792910_ff_14172 | so_3792910_ff_14172 | merged_gds_drc | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3792910_tt_14172 | so_3792910_tt_14172 | merged_gds_drc | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-bk_sel__t2-3736139 | bk_sel__t2 | pregrt_ff_hold | 1.4 | repair_TNS best 87238.2 last 87238.2 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 57187.9 last 57187.9 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 106073 last 106073 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1957602 | cbf_q00 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-1739822 | cbn_q00 | 2_1_floorplan | 0.2 | repair_Viol best 6148 last 6148 rows 90 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-1738361 | cbx_q10 | 2_1_floorplan | 0.2 | repair_Viol best 4612 last 4612 rows 577 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_core-1412038 | coll_core | 1_synth | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-1561346 | hd_lep0N_w | pregrt_ff_hold | 2.0 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-1412295 | kv3_pv_v2 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (327/327 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-1260903 | kv3_pv_v6n | 1_synth | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-2983380 | ot_s81sl_kv_leaf__t3 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3084073 | ot_s81sl_kv_leaf__t3 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3089804 | ot_s81sl_kv_leaf__t4 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3117523 | ot_s81sl_kv_leaf__t4 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-1784033 | ot_s81sl_leaf__t12 | reg_fanout | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-901269 | ot_s81sl_leaf__t12 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (1163/1163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1524340 | ot_s81sl_leaf__t27 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2955670 | ot_s81sl_leaf__t33 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-3023081 | ot_s81sl_leaf__t33 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (15808/15808 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__clbe630b9c-1116928 | sle_stm_v1 | 2_1_floorplan | 0.5 | repair_Viol best 467 last 467 rows 80 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-594597 | slw_fe_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 1.6 | last meaningful line 0.8 h ago (700/700 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-428260 | tt_ctlm | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | eco2-base-4039062 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | klegacy-dsdv_svc_sx_hrow_c-2053974 | dsdv_svc_sx_hrow_c | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | klegacy-dsdv_svc_sx_hrow_c-2053974-lec | dsdv_svc_sx_hrow_c | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | mvt-lep-lvt-1964496 | mvt-lep-lvt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otproto_2976579_1795954086 | otproto_2976579_1795954086 | ffh | 1.4 | repair_TNS best 153510 last 153510 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otproto_3281952_1795954549 | otproto_3281952_1795954549 | ff | 1.2 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otproto_3354345_1795954646 | otproto_3354345_1795954646 | grt | 1.2 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1431612 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v3-251462 | kv3_pc_v3 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (9850/9850 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-1771226 | ot_s81sl_leaf__t12 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (269/1273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-1432670 | ot_s81sl_leaf__t2 | 2_1_floorplan | 0.1 | repair_Viol best 1095 last 1095 rows 686 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | postcts_gate_FF | 2.9 | last meaningful line 0.0 h ago (27078/27078 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-2443274 | ot_s81sl_leaf__t66 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t71-1593534 | ot_s81sl_leaf__t71 | 2_1_floorplan | 0.1 | repair_Viol best 946 last 946 rows 114 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-1173426 | seqhost__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3660 last 3660 rows 198 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | eco2-base-591253 | eco2-base | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | klegacy-dsdv_gunit_l4r_c-1029753 | dsdv_gunit_l4r_c | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1099/1172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otproto_2280321_1795954421 | otproto_2280321_1795954421 | repair | 1.3 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otproto_660699_1795957586 | otproto_660699_1795957586 | grt | 0.4 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (10475/10475 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (10918/10918 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 5_1_grt | 2.9 | repair_Remaining best 198803 last 198803 rows 126 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (271/1279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (271/1278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (252/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (286/287 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | eco2-base-1595787 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_A | lecguide-hdm_A | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_B | lecguide-hdm_B | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 0.6 | last meaningful line 0.5 h ago (336/336 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2300381-3768 | 2300381 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 4.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-87511 | kv3_pc_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (7232/7232 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3394334 | sle_hc0 | 3_3_place_gp | 0.5 | overflow best 0.5977 last 0.5977 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-834414 | sle_sc_v1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9865 last 0.9873 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_sc_v1__cl7479a5ec-4038393 | sle_sc_v1 | 3_3_place_gp | 0.3 | overflow best 0.3276 last 0.3276 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-872247 | sle_stm_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc0__cl1bc59e1c-2539929 | slw_hc0 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cl6bcaba89-510058 | slw_hc2 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9985 last 0.9985 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-slw_hc2__cla3497502__cl16607c7a-361873 | slw_hc2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9954 last 0.9954 rows 19 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-181032 | slw_sc_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4330/4330 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 1.4 | last meaningful line 0.5 h ago (626/626 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-140556 | tt_ctlm | 3_3_place_gp | 0.3 | overflow best 0.2065 last 0.2065 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-tt_ctlm-633050 | tt_ctlm | 3_3_place_gp | 0.2 | overflow best 0.8336 last 0.8336 rows 12 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | eco2-fin-260113 | eco2-fin | 6_report | 0.3 | last meaningful line 0.2 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | klegacy-dsfd_su_t_rxsb_c-266282 | dsfd_su_t_rxsb_c | 5_1_grt | 0.3 | repair_TNS best 265.562 last 265.562 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | otc-3645479-1774 | 3645479 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-4016945-19473 | 4016945 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 2_1_floorplan | 0.4 | repair_Viol best 4934 last 4934 rows 129 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| intel2 | dpkit-slw_hc2__cla3497502__cldc737267-2501522 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | pregrt_ff_hold | 1.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | cts-rd-3044136 | cts-rd | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | 5_1_grt | 1.2 | grt_overflow best 0 last 42 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | otproto_2266047_1795954406 | otproto_2266047_1795954406 | cts | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3642968_1795950851 | otproto_3642968_1795950851 | repair | 2.3 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_429793_1795957337 | otproto_429793_1795957337 | cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_936622_1795957907 | otproto_936622_1795957907 | cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
