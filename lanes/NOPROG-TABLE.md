# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 98, 'NO-DATA': 14, 'KEEP': 4, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 11.9 | grt rounds 10 overflow 25:584 -> 30:198 -> 35:26 -> 40:8 -> 45:4 -> 50:1 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 11.9 | grt rounds 10 overflow 25:630 -> 30:160 -> 35:27 -> 40:14 -> 45:6 -> 50:8 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 11.9 | grt rounds 10 overflow 25:619 -> 30:244 -> 35:18 -> 40:9 -> 45:6 -> 50:5 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | 5_1_grt | 1.0 | grt rounds 1 overflow 5:10167 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-glue-1265880 | glue | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1122776 | hd_lep0N_w | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (46/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-782691 | kv3_hub_Wi | 2_1_floorplan | 0.6 | last meaningful line 0.2 h ago (304/304 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-485446 | kv3_sys_c | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5758/5758 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-480542 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 0.8 | repair_TNS best 132491 last 132491 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.0 | repair_Violations best 50 last 50 rows 16 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-473422 | ot_s81sl_leaf__t12 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8311/8311 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-476357 | ot_s81sl_leaf__t12 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8378/8378 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | tt_setup_measure | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4448/4448 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-2755777 | tt_ctlm | tt_setup_repair_grt | 1.8 | repair_Viol best 5287 last 5287 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-9a5e106dcf | lecr4-9a5e106dcf | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 0.9 | repair_TNS best 439984 last 439984 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | 5_2_route | 1.7 | last meaningful line 0.0 h ago (261/262 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-2330748 | cbf_q00 | 3_3_place_gp | 0.6 | overflow best 0.5316 last 0.5316 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5301/5301 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (5429/5429 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (5281/5281 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-2780498 | sle_stm_v2 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (620/620 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-2859959 | slice_station__t24 | 3_2_place_iop | 0.1 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t45-2853409 | slice_station__t45 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9987 last 0.9987 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1879487 | slw_fe_v1 | 3_5_place_dp | 0.9 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-2549930 | slw_fw_v3 | 3_3_place_gp | 0.4 | overflow best 0.3025 last 0.3025 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-2190021 | slw_hc1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-2473980 | slw_hc3 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-2039609 | slw_st_b_v2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-769369 | tt_ctlm | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (2610/2616 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 12.9 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | lecr4-bf3db095ce | lecr4-bf3db095ce | - | 1.7 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1t-1349509 | eco_20261129_200512_2214452-i1t | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_1347107_ff_52005 | so_1347107_ff_52005 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_1347107_tt_52005 | so_1347107_tt_52005 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | ap-ageom-kw-sle-hc2--clcc5e3e61-dump-2744875 | sle-hc2--clcc5e3e61-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6003/6004 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2408407 | cbn_q00 | 2_1_floorplan | 0.2 | repair_Viol best 6148 last 6148 rows 362 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_ftn-299202 | coll_ftn | abstract_exact | 1.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (238/239 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_turn-2992639 | hd_st_turn | 5_2_route | 1.6 | drt_violations best 643 last 643 rows 3 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-native59-935998 | native59 | 3_3_place_gp | 0.9 | overflow best 0.2051 last 0.2051 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | generate_abstract | 11.2 | last meaningful line 0.2 h ago (29/29 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (7092/7092 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (5757/5757 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (3875/3875 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3334/3334 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-2055603 | slice_station__t29 | 3_3_place_gp | 0.4 | overflow best 0.2436 last 0.2436 rows 43 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slice_station__t42__clcf44e680-2049596 | slice_station__t42 | 3_3_place_gp | 0.4 | overflow best 0.3791 last 0.3811 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cl6bcaba89-1182611 | slw_hc2 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3877121 | slw_hc2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | east6dpl-hd_lep0N_1129081628 | east6dpl-hd_lep0N_1129081628 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | fence-carve-N | fence-carve-N | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-56113 | cbf_q00 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2085424 | cbn_q01 | 3_3_place_gp | 1.1 | overflow best 0.1661 last 0.1661 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-hd_host_e-349062 | hd_host_e | pregrt_ff_hold | 0.3 | repair_TNS best 10480.1 last 10480.1 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-hd_serdes-3491773 | hd_serdes | 3_3_place_gp | 0.7 | overflow best 0.8535 last 0.8535 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | pregrt_ff_hold | 2.0 | repair_TNS best 12936.8 last 12936.8 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5429/5429 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-785453 | slice_station__t22 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t24__cleece78ec-783536 | slice_station__t24 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-761626 | slice_station__t7 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2888579 | slw_fw_v1 | 3_3_place_gp | 0.8 | overflow best 0.5206 last 0.5206 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc0__cl1bc59e1c-2802622 | slw_hc0 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-780334 | slw_hc1 | 3_3_place_gp | 1.6 | overflow best 0.1113 last 0.1214 rows 281 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 0.9 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | otc-435132-30307 | 435132 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01_s2-3646764 | cbf_q01_s2 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-4015849 | cbn_q00 | 3_3_place_gp | 0.4 | overflow best 0.1911 last 0.1934 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-60774 | cbn_q01 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4755/4755 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3717062 | hd_lep0N | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-15733 | hd_lep0N_w | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4159/4159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3205824 | kv3_pv_v4e | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3226449 | kv3_pv_v6ne | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3235501 | kv3_pv_v6ne | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4106031 | sle_ctl | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-3974580 | slw_stm_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1956 last 0.1956 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 57899.9 last 57899.9 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-coll_ft__cl78c7b300-2433005 | coll_ft | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_ctl_n-3227542 | hd_ctl_n | 5_2_route | 1.7 | drt_violations best 902 last 902 rows 2 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8356/8356 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8261/8261 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (8536/8536 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-2226796 | hd_lep0N | 3_3_place_gp | 0.4 | overflow best 0.4881 last 0.4881 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_lep0N_w-1287447 | hd_lep0N_w | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-hd_st_str-2472700 | hd_st_str | 6_report | 2.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-native59-3802292 | native59 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (5152/5152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (4984/4984 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (1715/1723 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-2493185 | slw_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.5664 last 0.5684 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | lep0n-eq-2759777 | lep0n-eq | 3_3_place_gp | 0.1 | overflow best 0.4881 last 0.4881 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | ap-ageom-kw-slice-station--t50--cl39451317-dump-2099466 | slice-station--t50--cl39451317-dump | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 12.0 | drt_violations best 84207 last 84207 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 12.1 | drt_violations best 54133 last 54133 rows 2 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t25-4181819 | slice_station__t25 | 3_3_place_gp | 0.4 | overflow best 0.5605 last 0.5605 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t28-4106329 | slice_station__t28 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t42__cl4bd1432c-4154750 | slice_station__t42 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t52-4068771 | slice_station__t52 | 3_3_place_gp | 0.4 | overflow best 0.4894 last 0.4947 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 6_report | 12.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 12.1 | drt_violations best 81828 last 81828 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 3.0 | drt_violations best 36839 last 36839 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | so_146411_ff_6433 | so_146411_ff_6433 | signoff | 0.9 |  | NO-DATA: empty log |  |
| intel2 | so_146411_tt_6433 | so_146411_tt_6433 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | pregrt_ff_hold | 1.2 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 4_1_cts | 0.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 12.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 848 last 891 rows 32 | before-window best 25336, window best 848 | PROGRESS: drt_violations improved 96.7 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 887 last 887 rows 21 | before-window best 113515, window best 887 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 852 last 852 rows 24 | before-window best 109343, window best 852 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 12.9 | drt_violations best 5494 last 5494 rows 12 | before-window best 241760, window best 5494 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 12.8 | drt_violations best 2 last 2 rows 45 | before-window best 213952, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-1884969 | coll_ft | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-hd_st_k5-2989078 | hd_st_k5 | 5_2_route | 1.6 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 12.5 | drt_violations best 3113 last 3405 rows 25 | before-window best 4441, window best 3113 | PROGRESS: drt_violations improved 29.9 % in window |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 15.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 16.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 12.1 | drt_violations best 48492 last 48492 rows 2 | before-window best 212885, window best 48492 | PROGRESS: drt_violations improved 77.2 % in window |  |
