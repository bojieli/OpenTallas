# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 97, 'NO-DATA': 14, 'KEEP': 2, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-bk_sel__t2-3736139 | bk_sel__t2 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:37476 -> 10:5564 | GRT-LABEL: DESIGN-FAIL: overflow 5564 at round 10 > 1000 |  |
| epyc7 | dpkit-hd_lep0N_w-1561346 | hd_lep0N_w | 5_1_grt | 3.2 | grt rounds 2 overflow 5:15736 -> 10:8771 | GRT-LABEL: DESIGN-FAIL: overflow 8771 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 4.3 | grt rounds 2 overflow 5:44151 -> 10:32265 | GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | tt_setup_repair_grt | 5.4 | repair_Violations best 131 last 131 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-glue-1562911 | glue | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (5401/5401 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-glue-761848 | glue | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1534106 | hd_lep0N | 3_3_place_gp | 0.3 | overflow best 0.553 last 0.553 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (57/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (14897/14897 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-809252 | kv3_pv_v2 | 3_4_place_resized | 0.6 | repair_Remaining best 123910 last 123910 rows 121 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2-827204 | kv3_pv_v2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 3.0 | last meaningful line 1.0 h ago (272/1279 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-860228 | kv3_pv_v6ne | 3_3_place_gp | 0.6 | overflow best 0.0991 last 0.0991 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 6.6 | drt_violations best 181635 last 181635 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4641/4641 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.5 | repair_Violations best 6418 last 6418 rows 24 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1216626 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.5 | overflow best 0.5103 last 0.5103 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (1931/1963 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-1112575 | tt_ctlm | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc10 | lecguide-rs_dsdv_gunit_l5f | lecguide-rs_dsdv_gunit_l5f | gate.ys | 0.5 | last meaningful line 0.3 h ago (23772/23772 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1902559-23380 | 1902559 | cmake_build | 0.2 | last meaningful line 0.1 h ago (21166/21166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2134770-4171 | 2134770 | 3_3_place_gp | 0.1 | overflow best 0.646 last 0.646 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-2135015-31614 | 2135015 | 3_3_place_gp | 0.1 | overflow best 0.646 last 0.646 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-2135458-22750 | 2135458 | 3_3_place_gp | 0.1 | overflow best 0.6784 last 0.6818 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | postcts_gate_TT | 2.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 106073 last 106073 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.9 | last meaningful line 0.2 h ago (620/620 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1957602 | cbf_q00 | 3_3_place_gp | 1.4 | overflow best 0.0991 last 0.0991 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-1739822 | cbn_q00 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1412038 | coll_core | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 3_3_place_gp | 1.3 | overflow best 0.4542 last 0.4542 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_st_turn-3611858 | hd_st_turn | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (1893/1908 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-146711 | kv3_sys_c | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (855/855 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-3604554 | kv3_sys_c | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-147280 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4265/4265 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | tt_setup_repair | 0.8 | repair_TNS best 872.259 last 872.259 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-1784033 | ot_s81sl_leaf__t12 | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-901269 | ot_s81sl_leaf__t12 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-4093476 | ot_s81sl_leaf__t27 | 3_2_place_iop | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (8146/8146 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (7852/7853 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | pregrt_ff_hold | 3.8 | repair_TNS best 704388 last 704388 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3605215 | sle_st_b_v1 | 1_2_yosys | 0.8 | last meaningful line 0.1 h ago (3606/3606 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3251593 | sle_su_l1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3251998 | sle_su_l1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3366874 | sle_su_l1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3562470 | sle_su_l1 | 3_3_place_gp | 0.8 | overflow best 0.0994 last 0.0994 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-594597 | slw_fe_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-3078533 | slw_fw_v3 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3489433 | slw_st_b_v1 | 1_2_yosys | 0.8 | last meaningful line 0.2 h ago (3593/3593 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 2.9 | last meaningful line 2.0 h ago (700/700 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | eco2-fin-265822 | eco2-fin | 6_report | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-ot-s81sl-leaf--t2-dump-1602061 | ot-s81sl-leaf--t2-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-coll_ftm-1391439 | coll_ftm | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_ftn-1381097 | coll_ftn | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_s-1478996 | coll_s | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8940/8940 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1116595 | kv3_pv | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.1 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1548783 | kv3_pv | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-3338382 | kv3_pv | 3_3_place_gp | 0.8 | overflow best 0.5677 last 0.5717 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 4.1 | last meaningful line 0.8 h ago (272/1277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 4.0 | repair_Remaining best 243728 last 243728 rows 84 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8245/8245 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3612202 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.7 | overflow best 0.3463 last 0.3708 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_2_route | 4.1 | drt_violations best 56395 last 56395 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-3299163 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.8 | overflow best 0.5549 last 0.5549 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2187047 | ot_s81sl_leaf__t61 | 3_3_place_gp | 1.2 | overflow best 0.3053 last 0.3053 rows 37 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-1173426 | seqhost__t1 | 3_3_place_gp | 1.5 | overflow best 0.1795 last 0.1927 rows 62 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_fe_v2-3331467 | sle_fe_v2 | 3_3_place_gp | 0.8 | overflow best 0.1967 last 0.1967 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-119759 | sle_fw_v1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9168 last 0.9168 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_fw_v2__cl8f84514c-2206955 | slw_fw_v2 | 3_3_place_gp | 1.2 | overflow best 0.0991 last 0.0991 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_sc_v2-3000590 | slw_sc_v2 | 3_3_place_gp | 0.9 | overflow best 0.4294 last 0.4294 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_sc_v3-121015 | slw_sc_v3 | 3_3_place_gp | 0.5 | overflow best 0.3285 last 0.3285 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-tt_ctlm-2387524 | tt_ctlm | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3711439 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (46/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 | last meaningful line 0.1 h ago (57/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (10918/10918 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 2.8 | last meaningful line 0.2 h ago (11102/11102 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3187220 | kv3_pv_v5ne | 3_3_place_gp | 0.8 | overflow best 0.0998 last 0.0998 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3257278 | kv3_pv_v5ne | 3_3_place_gp | 0.8 | overflow best 0.0998 last 0.0998 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-3854342 | ot_s81sl_kv_leaf__t3 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1990/2005 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3873087 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.4 | overflow best 0.4912 last 0.4912 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (1933/1950 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-318720 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 1.9 | last meaningful line 1.8 h ago (336/336 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 5.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-87511 | kv3_pc_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (7479/7479 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t27-230054 | ot_s81sl_leaf__t27 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cl6bcaba89-510058 | slw_hc2 | 3_3_place_gp | 1.5 | overflow best 0.099 last 0.099 rows 426 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cla3497502__cl16607c7a-361873 | slw_hc2 | 3_3_place_gp | 1.5 | overflow best 0.098 last 0.0991 rows 425 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 2.7 | last meaningful line 1.8 h ago (626/626 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-2045080 | tt_ctlm | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-2052886 | tt_ctlm | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | otc-1146600-19567 | 1146600 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | so_3940974_ff_96394 | so_3940974_ff_96394 | merged_gds_drc | 1.0 |  | NO-DATA: empty log |  |
| intel1 | so_3940974_tt_96394 | so_3940974_tt_96394 | merged_gds_drc | 1.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.3 | overflow best 0.8899 last 0.8899 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 1.4 | last meaningful line 0.2 h ago (669/669 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 1.3 | last meaningful line 0.2 h ago (615/615 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.8 | last meaningful line 0.1 h ago (431/431 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 1.1 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_1_grt | 2.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-coll_core-2258303 | coll_core | tt_setup_repair_grt | 5.4 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-1023569 | ot_s81sl_leaf__t27 | pregrt_ff_hold | 0.5 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | tt_setup_repair | 0.8 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | tt_setup_repair | 0.8 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_660699_1795957586 | otproto_660699_1795957586 | repair | 1.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 5_1_grt | 4.0 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 4.0 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
