# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 99, 'NO-DATA': 15, 'EXCLUDED': 1, 'KEEP': 2, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-coll_core-2258303 | coll_core | 5_1_grt | 4.4 | grt rounds 2 overflow 5:19750 -> 10:3252 | GRT-LABEL: DESIGN-FAIL: overflow 3252 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | 5_1_grt | 4.4 | grt rounds 2 overflow 5:19470 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: overflow 3427 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-2038440 | kv3_pc_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (8624/8624 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | rtl_lint | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 2.0 | grt_overflow best 1260 last 1260 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 5.6 | drt_violations best 181635 last 181635 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-1482114 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4198/4198 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2833073 | ot_s81sl_leaf__t12 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2881363 | ot_s81sl_leaf__t12 | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2898627 | ot_s81sl_leaf__t12 | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 6.3 | last meaningful line 2.4 h ago (1310/1808 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | eco2-base-3994377 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | p3-drt-H1-2172720 | p3-drt-H1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-bk_sel__t2-3736139 | bk_sel__t2 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 7819.42 last 7819.42 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 106073 last 106073 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-754440 | slice_station__t42 | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t7__cl362204c4-747189 | slice_station__t7 | 3_2_place_iop | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-ot-s81sl-kv-leaf--t3-dump-2998074 | ot-s81sl-kv-leaf--t3-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1957602 | cbf_q00 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1204/1204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-1739822 | cbn_q00 | 2_3_floorplan_tapcell | 0.5 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-1738361 | cbx_q10 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1412038 | coll_core | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1421/1421 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | 5_1_grt | 1.5 | repair_TNS best 17.486 last 17.486 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v2-1412295 | kv3_pv_v2 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-1260903 | kv3_pv_v6n | 2_2_floorplan_macro | 0.6 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3084073 | ot_s81sl_kv_leaf__t3 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-1784033 | ot_s81sl_leaf__t12 | 2_4_floorplan_pdn | 0.5 | last meaningful line -0.0 h ago (1026/1026 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-901269 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1994 last 0.1994 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1524340 | ot_s81sl_leaf__t27 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2955670 | ot_s81sl_leaf__t33 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-3023081 | ot_s81sl_leaf__t33 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t59-2958726 | ot_s81sl_leaf__t59 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (15812/15812 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__clbe630b9c-1116928 | sle_stm_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-594597 | slw_fe_v1 | 3_1_place_gp_skip_io | 0.9 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 1.9 | last meaningful line 1.0 h ago (700/700 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-428260 | tt_ctlm | 2_3_floorplan_tapcell | 0.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | klegacy-dsdv_svc_sx_hrow_c-2053974 | dsdv_svc_sx_hrow_c | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (184/911 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2977783-7111 | 2977783 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2981111-2274 | 2981111 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (24/24 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1431612 | hd_lep0N_w | 3_3_place_gp | 0.4 | overflow best 0.2051 last 0.2051 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-2043727 | hd_lep0N_w | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2217573 | hd_lep0N_w | 2_2_floorplan_macro | 0.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2702071 | hd_lep0N_w | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2718545 | hd_lep0N_w | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v3-251462 | kv3_pc_v3 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (9863/9863 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-1771226 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1432/1432 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (269/1273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-1432670 | ot_s81sl_leaf__t2 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (1061/1061 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_2_route | 3.1 | last meaningful line 0.1 h ago (260/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2187047 | ot_s81sl_leaf__t61 | 1_synth | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t71-1593534 | ot_s81sl_leaf__t71 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8399 last 0.8641 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-1173426 | seqhost__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v2__cl8f84514c-2206955 | slw_fw_v2 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-tt_ctlm-2387524 | tt_ctlm | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-base-591253 | eco2-base | - | 3.6 |  | NO-DATA: no log found |  |
| epyc8 | klegacy-dsdv_gunit_l4r_c-1029753 | dsdv_gunit_l4r_c | 5_2_route | 0.5 | drt_violations best 1008 last 1008 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otproto_3642968_1795950851 | otproto_3642968_1795950851 | ff | 2.5 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otproto_429793_1795957337 | otproto_429793_1795957337 | grt | 0.7 | last meaningful line 0.1 h ago (47/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otproto_660699_1795957586 | otproto_660699_1795957586 | grt | 0.6 | last meaningful line 0.1 h ago (45/50 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otproto_936622_1795957907 | otproto_936622_1795957907 | grt | 0.6 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbx_q10__cl89936551-2762712 | cbx_q10 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (195/195 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (10547/10547 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 1.8 | last meaningful line 0.3 h ago (10918/10918 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (1308/1838 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (278/338 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 3.3 | last meaningful line 0.3 h ago (286/1293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | eco2-base-1595787 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_A | lecguide-hdm_A | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_B | lecguide-hdm_B | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 0.9 | last meaningful line 0.8 h ago (336/336 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 4.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-87511 | kv3_pc_v1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (7270/7270 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-3429597 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.1 | repair_Viol best 2898 last 2898 rows 406 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3394334 | sle_hc0 | 3_4_place_resized | 0.7 | repair_Remaining best 23047 last 23047 rows 345 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-834414 | sle_sc_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl7479a5ec-4038393 | sle_sc_v1 | 3_3_place_gp | 0.6 | overflow best 0.0998 last 0.0998 rows 53 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-872247 | sle_stm_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.485 last 0.485 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slice_station__t12-3885981 | slice_station__t12 | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__clcedefe91-3622926 | slice_station__t30 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t41-3503975 | slice_station__t41 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t50__cld84c9e24-3868730 | slice_station__t50 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cl6bcaba89-510058 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cla3497502__cl16607c7a-361873 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-181032 | slw_sc_v1 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (4414/4414 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 1.7 | last meaningful line 0.8 h ago (626/626 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-140556 | tt_ctlm | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-633050 | tt_ctlm | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | so_3940974_ff_96394 | so_3940974_ff_96394 | merged_gds_drc | 0.0 |  | NO-DATA: empty log |  |
| intel1 | so_3940974_tt_96394 | so_3940974_tt_96394 | merged_gds_drc | 0.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 2_1_floorplan | 0.3 | repair_Viol best 4941 last 4941 rows 70 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 2_1_floorplan | 0.7 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (1383/1383 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t20-987845 | slice_station__t20 | 3_3_place_gp | 0.1 | overflow best 0.236 last 0.237 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t23-970655 | slice_station__t23 | 3_3_place_gp | 0.1 | overflow best 0.2063 last 0.22 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t25-1330811 | slice_station__t25 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t30__cl6a190133-1014688 | slice_station__t30 | 3_3_place_gp | 0.1 | overflow best 0.2282 last 0.2282 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slice_station__t40__clc8fb2c8c-1343929 | slice_station__t40 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t50__cl39451317-1195115 | slice_station__t50 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t51-1229445 | slice_station__t51 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t6__cl0755c26e-1205943 | slice_station__t6 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t7__cl945bc067-1198785 | slice_station__t7 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc2__cla3497502__cldc737267-2501522 | slw_hc2 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4128773-30326 | 4128773 | gen_lint_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | tt_setup_repair | 1.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | cts-rd-3044136 | cts-rd | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-hd_lep0N_w-1561346 | hd_lep0N_w | pregrt_ff_hold | 2.2 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otproto_3354345_1795954646 | otproto_3354345_1795954646 | repair | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_2266047_1795954406 | otproto_2266047_1795954406 | cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_2280321_1795954421 | otproto_2280321_1795954421 | repair | 1.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 5_1_grt | 3.0 | grt_overflow best 0 last 541 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 3.0 | grt_overflow best 0 last 556 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | eco2-base-3330759 | eco2-base | tt_setup_repair_grt | 0.1 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | klegacy-dsfd_su_t_rxsb_c-266282 | dsfd_su_t_rxsb_c | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 160 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
