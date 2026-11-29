# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 5, 'YOUNG': 129, 'NO-DATA': 11, 'KEEP': 2, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-coll_core-2258303 | coll_core | 5_1_grt | 4.9 | grt rounds 2 overflow 5:19750 -> 10:3252 | GRT-LABEL: DESIGN-FAIL: overflow 3252 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | 5_1_grt | 4.9 | grt rounds 2 overflow 5:19470 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: overflow 3427 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-1482114 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:10977 -> 10:5709 | GRT-LABEL: DESIGN-FAIL: overflow 5709 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 3.8 | grt rounds 2 overflow 5:44151 -> 10:32265 | GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-761848 | glue | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (14343/14343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-809252 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-827204 | kv3_pv_v2 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 2.5 | last meaningful line 0.5 h ago (272/1277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-860228 | kv3_pv_v6ne | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (525/525 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 6.1 | drt_violations best 181635 last 181635 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.0 | repair_TNS best 159976 last 159976 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-497633 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 0.3 | overflow best 0.6456 last 0.6456 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-1023569 | ot_s81sl_leaf__t27 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (4198/4198 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-1112575 | tt_ctlm | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-bk_sel__t2-3736139 | bk_sel__t2 | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (262/1266 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_1_grt | 2.1 | repair_Remaining best 90680 last 90680 rows 51 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 106073 last 106073 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (370/370 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1957602 | cbf_q00 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.0984 last 0.0984 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-1739822 | cbn_q00 | 3_3_place_gp | 1.0 | overflow best 0.1957 last 0.1957 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-1738361 | cbx_q10 | 3_3_place_gp | 1.0 | overflow best 0.0947 last 0.0947 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 13869.2 last 13869.2 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-coll_core-1412038 | coll_core | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 2_3_floorplan_tapcell | 0.8 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-1561346 | hd_lep0N_w | 5_1_grt | 2.7 | last meaningful line 0.4 h ago (253/1261 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_wshim_rx-4159382 | hd_spn_wshim_rx | 2_3_floorplan_tapcell | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_n4-3088060 | hd_st_n4 | 3_3_place_gp | 0.5 | overflow best 0.1574 last 0.1574 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_st_turn-3611858 | hd_st_turn | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-3604554 | kv3_sys_c | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4079/4079 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6624/6624 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6527/6527 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-1784033 | ot_s81sl_leaf__t12 | 3_2_place_iop | 1.0 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-901269 | ot_s81sl_leaf__t12 | 3_3_place_gp | 1.3 | overflow best 0.2479 last 0.2479 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-4093476 | ot_s81sl_leaf__t27 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t59-2958726 | ot_s81sl_leaf__t59 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1984 last 0.1984 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | tt_setup_repair | 3.3 | repair_Viol best 267 last 267 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3605215 | sle_st_b_v1 | 1_1_yosys_canonicalize | 0.3 | last meaningful line 0.1 h ago (1600/1600 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__clbe630b9c-1116928 | sle_stm_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (348/348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3251593 | sle_su_l1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3251998 | sle_su_l1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3366874 | sle_su_l1 | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3562470 | sle_su_l1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t42__cl4bd1432c-3106887 | slice_station__t42 | 3_3_place_gp | 0.5 | overflow best 0.1996 last 0.1996 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-594597 | slw_fe_v1 | 3_3_place_gp | 1.4 | overflow best 0.0992 last 0.0992 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v3-3078533 | slw_fw_v3 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-3087075 | slw_st_a_v2 | 3_3_place_gp | 0.5 | overflow best 0.0988 last 0.0988 rows 44 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3489433 | slw_st_b_v1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3254724 | slw_su_l1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 2.4 | last meaningful line 1.5 h ago (700/700 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-3254234 | tt_ctlm | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-428260 | tt_ctlm | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | klegacy-dsdv_svc_sx_hrow_c-2053974 | dsdv_svc_sx_hrow_c | 6_report | 0.9 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8844/8844 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2702071 | hd_lep0N_w | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2976164 | hd_lep0N_w | 3_3_place_gp | 0.4 | overflow best 0.3694 last 0.3694 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-3056417 | hd_lep0N_w | 3_3_place_gp | 0.4 | overflow best 0.5548 last 0.5548 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-3425149 | hd_lep0N_w | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3787482 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v3-251462 | kv3_pc_v3 | hold_gate | 2.7 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-3338382 | kv3_pv | 1_synth | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (272/1276 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (269/1273 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7879/7879 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-1432670 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.9 | overflow best 0.3434 last 0.3434 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3612202 | ot_s81sl_leaf__t24 | 2_1_floorplan | 0.2 | repair_Viol best 946 last 946 rows 975 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_2_route | 3.6 | last meaningful line 0.1 h ago (272/273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-3299163 | ot_s81sl_leaf__t43 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1555/1555 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2187047 | ot_s81sl_leaf__t61 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t71-1593534 | ot_s81sl_leaf__t71 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-1173426 | seqhost__t1 | 3_3_place_gp | 1.0 | overflow best 0.5868 last 0.8919 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_fe_v2-3331467 | sle_fe_v2 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v2__cl8f84514c-2206955 | slw_fw_v2 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-3000590 | slw_sc_v2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9864 last 0.9864 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3615522 | slw_st_a_v2 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-tt_ctlm-2387524 | tt_ctlm | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otproto_2266047_1795954406 | otproto_2266047_1795954406 | repair | 2.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otproto_429793_1795957337 | otproto_429793_1795957337 | ff | 1.2 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otproto_660699_1795957586 | otproto_660699_1795957586 | grt | 1.1 | last meaningful line 0.6 h ago (45/63 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otproto_936622_1795957907 | otproto_936622_1795957907 | ff | 1.1 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3711439 | hd_lep0N_w | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 1.0 | last meaningful line 0.5 h ago (10547/10547 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 2.3 | last meaningful line 0.3 h ago (11051/11051 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3187220 | kv3_pv_v5ne | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3257278 | kv3_pv_v5ne | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 5_1_grt | 3.5 | last meaningful line 0.5 h ago (1308/1871 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 3.5 | last meaningful line 0.5 h ago (1308/1863 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-3532962 | tt_ctlm | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-3034592 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_B | lecguide-hdm_B | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 5.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 1.4 | last meaningful line 1.3 h ago (336/336 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 4.8 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-87511 | kv3_pc_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (7314/7314 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-3429597 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.6 | overflow best 0.6404 last 0.6404 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t27-1780222 | ot_s81sl_leaf__t27 | 3_3_place_gp | 0.2 | overflow best 0.5688 last 0.5705 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-834414 | sle_sc_v1 | 3_3_place_gp | 0.9 | overflow best 0.0996 last 0.0996 rows 53 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-872247 | sle_stm_v1 | 3_3_place_gp | 0.9 | overflow best 0.1959 last 0.1959 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-1515708 | slice_station__t24 | 3_3_place_gp | 0.3 | overflow best 0.2672 last 0.2759 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t28-1951880 | slice_station__t28 | 3_3_place_gp | 0.2 | overflow best 0.3329 last 0.3329 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-416847 | slice_station__t29 | 3_4_place_resized | 0.4 | repair_Remaining best 23749 last 23749 rows 66 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-slice_station__t30__cl1653104c-1735857 | slice_station__t30 | 3_3_place_gp | 0.2 | overflow best 0.2021 last 0.2147 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t31-759282 | slice_station__t31 | 3_3_place_gp | 0.4 | overflow best 0.2345 last 0.2345 rows 43 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slice_station__t41-3503975 | slice_station__t41 | 3_4_place_resized | 0.6 | repair_Remaining best 157594 last 157594 rows 32 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-slice_station__t7__cl503f4913-1697678 | slice_station__t7 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t8-1417339 | slice_station__t8 | 3_3_place_gp | 0.3 | overflow best 0.3335 last 0.3335 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slw_hc2__cl6bcaba89-510058 | slw_hc2 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cla3497502__cl16607c7a-361873 | slw_hc2 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-181032 | slw_sc_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (4498/4498 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.0 h ago (660/660 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 2.2 | last meaningful line 1.3 h ago (626/626 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-2045080 | tt_ctlm | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-2052886 | tt_ctlm | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | klegacy-dsfd_su_t_rxsb_c-266282 | dsfd_su_t_rxsb_c | postcts_gate_FF | 1.0 | last meaningful line 0.1 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-4111630-22415 | 4111630 | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | so_3940974_ff_96394 | so_3940974_ff_96394 | merged_gds_drc | 0.5 |  | NO-DATA: empty log |  |
| intel1 | so_3940974_tt_96394 | so_3940974_tt_96394 | merged_gds_drc | 0.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (331/331 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (340/340 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1853463 | slice_station__t14 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2204722 | slice_station__t22 | 3_3_place_gp | 0.3 | overflow best 0.1982 last 0.1982 rows 47 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-3020961 | slice_station__t24 | 3_3_place_gp | 0.1 | overflow best 0.2314 last 0.2314 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slice_station__t25-1330811 | slice_station__t25 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t27-2248905 | slice_station__t27 | 3_3_place_gp | 0.3 | overflow best 0.1991 last 0.1991 rows 47 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t29__clc7772371-2034133 | slice_station__t29 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t36-1947276 | slice_station__t36 | 3_3_place_gp | 0.4 | overflow best 0.369 last 0.369 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t37-2152032 | slice_station__t37 | 3_3_place_gp | 0.3 | overflow best 0.2908 last 0.3005 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t40__clc8fb2c8c-1343929 | slice_station__t40 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t49-2284879 | slice_station__t49 | 3_3_place_gp | 0.3 | overflow best 0.2566 last 0.2582 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t51-1229445 | slice_station__t51 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t52-2327751 | slice_station__t52 | 3_3_place_gp | 0.3 | overflow best 0.3337 last 0.3337 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slw_hc2__cla3497502__cldc737267-2501522 | slw_hc2 | 3_3_place_gp | 1.2 | overflow best 0.0985 last 0.0995 rows 417 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.9 | last meaningful line 0.2 h ago (428/428 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.8 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.6 | last meaningful line 0.0 h ago (337/337 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 6.8 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | tt_setup_repair_grt | 2.0 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | 5_1_grt | 3.9 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
