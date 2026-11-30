# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 96, 'NO-DATA': 9, 'KEEP': 4, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 12.4 | grt rounds 10 overflow 25:584 -> 30:198 -> 35:26 -> 40:8 -> 45:4 -> 50:1 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 12.4 | grt rounds 10 overflow 25:619 -> 30:244 -> 35:18 -> 40:9 -> 45:6 -> 50:5 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6535/6535 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5985/5985 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1805498 | cbn_q11 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4711/4711 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6320/6320 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1122776 | hd_lep0N_w | 4_2_tapbal_grt | 0.9 | last meaningful line 0.5 h ago (46/71 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-782691 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.1 | overflow best 0.247 last 0.247 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-2176097 | kv3_sys_c | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-485446 | kv3_sys_c | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (1262/2268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-2174925 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-480542 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (1308/1370 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-473422 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.3 | repair_TNS best 343086 last 343086 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-476357 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.3 | repair_TNS best 347898 last 347898 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-2006992 | ot_s81sl_leaf__t27 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5443/5443 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (1322/1952 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-2006408 | tt_ctlm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3972/3972 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 1.4 | repair_TNS best 439984 last 439984 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | 5_2_route | 2.2 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | tt_setup_repair | 2.2 | repair_TNS best 8562.76 last 8562.76 rows 860 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | tt_setup_repair | 2.2 | repair_TNS best 15618.7 last 15618.7 rows 363 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | tt_setup_repair | 2.2 | repair_TNS best 10379.4 last 10379.4 rows 744 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-2780498 | sle_stm_v2 | 3_5_place_dp | 0.6 | last meaningful line -0.0 h ago (109/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3307413 | slw_fe_v1 | postplace_setup | 0.0 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | postplace_setup | 0.0 | last meaningful line -0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3349357-18812 | 3349357 | 3_5_place_dp | 0.0 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 13.4 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | lecr4-bf3db095ce | lecr4-bf3db095ce | - | 2.2 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1t-1349509 | eco_20261129_200512_2214452-i1t | 5_2_route | 0.6 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (6348/6348 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-3345299 | cbf_q11 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3731/3731 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2408407 | cbn_q00 | 3_3_place_gp | 0.7 | overflow best 0.6038 last 0.6701 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-1884969 | coll_ft | postcts_gate_TT | 1.0 | last meaningful line 0.0 h ago (16645/16645 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | postcts_gate_TT | 1.5 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_k5-2989078 | hd_st_k5 | 6_report | 2.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | 5_2_route | 1.9 | drt_violations best 15613 last 15613 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-hd_st_turn-2992639 | hd_st_turn | 6_report | 2.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-native59-935998 | native59 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 11.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (8030/8030 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (7155/7155 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | tt_setup_repair | 2.2 | repair_Remaining best 289430 last 289430 rows 101 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5611/5611 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5104/5104 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | pregrt_ff_hold | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5157/5157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cl6bcaba89-1182611 | slw_hc2 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5004/5004 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | fence-carve-N | fence-carve-N | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | phscan-3518352 | phscan | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (5004/5004 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-cbn-q01--clab6e67f2-dump-2146842 | cbn-q01--clab6e67f2-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-56113 | cbf_q00 | 3_3_place_gp | 0.9 | overflow best 0.149 last 0.149 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-hd_host_e-349062 | hd_host_e | postcts_gate_TT | 0.8 | last meaningful line 0.0 h ago (492/492 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1837451 | hd_serdes | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4927/4927 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (4796/4796 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (5745/5745 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7369/7369 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (1312/1912 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | 4_1_cts | 0.2 | last meaningful line -0.0 h ago (5788/5788 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-785453 | slice_station__t22 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2888579 | slw_fw_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4838/4838 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-1787383-9080 | 1787383 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2098183-8392 | 2098183 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 1.4 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | 4_1_cts | 0.2 | last meaningful line -0.0 h ago (5682/5682 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-60774 | cbn_q01 | 3_3_place_gp | 0.7 | overflow best 0.0993 last 0.0993 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7164/7164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | tt_setup_repair | 0.7 | repair_Viol best 5746 last 5746 rows 205 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-912868 | col_h9_r1__t1 | 2_1_floorplan | 0.0 | repair_Viol best 3589 last 3589 rows 432 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (9806/9807 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-796724 | kv3_pv_v4e | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-476362 | kv3_pv_v6ne | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-492635 | kv3_pv_v6ne | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4106031 | sle_ctl | 3_3_place_gp | 0.8 | overflow best 0.2055 last 0.3213 rows 56 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5146/5146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 57899.9 last 57899.9 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-coll_ft__cl78c7b300-2433005 | coll_ft | postcts_gate_TT | 0.8 | last meaningful line -0.0 h ago (10715/10715 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | postcts_gate_TT | 1.2 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_ctl_n-3227542 | hd_ctl_n | abstract_exact | 2.2 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8562/8562 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (8470/8470 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (8729/8729 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | selrange | 0.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-hd_st_str-2472700 | hd_st_str | abstract_exact | 2.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (5473/5473 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5048/5048 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5249/5250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | postcts_gate_TT | 2.2 | last meaningful line 0.0 h ago (58413/58413 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4198/4198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 12.5 | drt_violations best 84207 last 84207 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t25-4181819 | slice_station__t25 | 3_5_place_dp | 0.9 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 12.6 | drt_violations best 10740 last 10740 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 3.5 | drt_violations best 36839 last 36839 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1t-3142033 | eco_20261129_202441_1118725-i1t | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 12.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | 5_1_grt | 2.5 | grt_overflow best 0 last 770 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_1_grt | 0.9 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 848 last 3763 rows 34 | before-window best 3275, window best 848 | PROGRESS: drt_violations improved 74.1 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 887 last 887 rows 22 | before-window best 31812, window best 887 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 850 last 1003 rows 27 | before-window best 28903, window best 850 | PROGRESS: drt_violations improved 97.1 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 13.4 | drt_violations best 4796 last 4796 rows 13 | before-window best 241760, window best 4796 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 13.3 | drt_violations best 2 last 2 rows 48 | before-window best 213952, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 2.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 15.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 16.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-hd_lep0N_w-1287447 | hd_lep0N_w | tt_setup_repair | 1.4 | repair_TNS best 0 last 0 rows 251 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 12.6 | drt_violations best 54133 last 54133 rows 2 | before-window best 225516, window best 54133 | PROGRESS: drt_violations improved 76.0 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 12.6 | drt_violations best 34477 last 34477 rows 3 | before-window best 212885, window best 34477 | PROGRESS: drt_violations improved 83.8 % in window |  |
