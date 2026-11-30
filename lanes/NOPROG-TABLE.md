# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 102, 'NO-DATA': 5, 'KEEP': 4, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 12.6 | grt rounds 10 overflow 25:584 -> 30:198 -> 35:26 -> 40:8 -> 45:4 -> 50:1 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 12.6 | grt rounds 10 overflow 25:619 -> 30:244 -> 35:18 -> 40:9 -> 45:6 -> 50:5 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6676/6676 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | tt_setup_repair | 0.6 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1805498 | cbn_q11 | tt_setup_repair | 0.6 | repair_TNS best 18528.9 last 18528.9 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6534/6534 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1122776 | hd_lep0N_w | 4_2_tapbal_grt | 1.2 | last meaningful line 0.8 h ago (46/86 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-782691 | kv3_hub_Wi | 3_3_place_gp | 1.4 | last meaningful line 0.1 h ago (522/522 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-2176097 | kv3_sys_c | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5132/5132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-485446 | kv3_sys_c | 5_1_grt | 1.6 | repair_Remaining best 167599 last 167599 rows 109 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-2174925 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5141/5141 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-480542 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 1.6 | repair_Remaining best 89305 last 89305 rows 160 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | 5_1_grt | 2.8 | last meaningful line 0.4 h ago (1308/1865 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | 5_1_grt | 2.8 | repair_Remaining best 69019 last 69019 rows 256 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-473422 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.6 | repair_TNS best 877032 last 877032 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-476357 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.6 | repair_TNS best 875640 last 875640 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-2006992 | ot_s81sl_leaf__t27 | pregrt_ff_hold | 0.5 | repair_TNS best 321048 last 321048 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | tt_setup_repair_grt | 1.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (2045/2062 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-2006408 | tt_ctlm | tt_setup_repair | 0.5 | repair_Viol best 802 last 802 rows 36 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 1.7 | repair_TNS best 439984 last 439984 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | 5_2_route | 2.4 | drt_violations best 130542 last 130542 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3424649 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3357226 | hd_lep0N | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | tt_setup_repair | 2.5 | repair_TNS best 47.073 last 47.073 rows 1601 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | tt_setup_repair | 2.5 | repair_TNS best 1953.25 last 1953.25 rows 1091 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | tt_setup_repair | 2.5 | repair_TNS best 19.998 last 19.998 rows 1434 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3307413 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 13.6 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1t-1349509 | eco_20261129_200512_2214452-i1t | 5_2_route | 0.9 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-3345299 | cbf_q11 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4472/4472 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2408407 | cbn_q00 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-1884969 | coll_ft | 5_2_route | 1.3 | last meaningful line 0.0 h ago (233/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | 5_2_route | 1.7 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_k5-2989078 | hd_st_k5 | abstract_exact | 2.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | 5_2_route | 2.1 | drt_violations best 15613 last 15613 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_turn-2992639 | hd_st_turn | abstract_exact | 2.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 12.0 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (8307/8307 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (7178/7178 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | pregrt_ff_hold | 0.8 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5905/5905 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (9573/9573 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (5188/5188 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5190/5191 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | fence-carve-N | fence-carve-N | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-56113 | cbf_q00 | 3_4_place_resized | 1.1 | repair_Remaining best 34296 last 34296 rows 174 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-hd_host_e-349062 | hd_host_e | 5_2_route | 1.0 | last meaningful line 0.0 h ago (234/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1837451 | hd_serdes | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5380/5380 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-2235819 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (308/1317 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (5071/5071 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5825/5825 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | tt_setup_repair | 0.8 | repair_Remaining best 29804 last 29804 rows 122 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1946/1960 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6093/6093 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5887/5887 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc0__cl1bc59e1c-2573456 | slw_hc0 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (4913/4913 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-2540130-29853 | 2540130 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 1.7 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6763/6763 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-60774 | cbn_q01 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7597/7597 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | pregrt_ff_hold | 0.9 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (10148/10148 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-796724 | kv3_pv_v4e | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-476362 | kv3_pv_v6ne | 4_1_cts | 0.6 | repair_TNS best 1.0931e+06 last 1.0931e+06 rows 131 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-492635 | kv3_pv_v6ne | 4_1_cts | 0.6 | repair_Viol best 4944 last 4944 rows 121 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4106031 | sle_ctl | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (9902/9902 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6696/6696 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (5446/5446 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 57899.9 last 57899.9 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3784569 | col_h10_r2__t1 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-coll_ft__cl78c7b300-2433005 | coll_ft | 5_2_route | 1.1 | last meaningful line 0.0 h ago (228/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | postcts_gate_FF | 1.4 | last meaningful line 0.0 h ago (1109/1109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8566/8566 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8479/8479 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8737/8737 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-1287447 | hd_lep0N_w | pregrt_ff_hold | 1.6 | repair_Violations best 420 last 420 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-native59-3503591 | native59 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (5052/5052 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5516/5516 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 4_1_cts | 1.4 | last meaningful line 0.3 h ago (5048/5048 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5281/5281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6102/6102 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 2.5 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4387/4387 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-3851475-27201 | 3851475 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 12.7 | drt_violations best 15780 last 15780 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 12.9 | drt_violations best 10740 last 10740 rows 2 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 3.7 | drt_violations best 36839 last 36839 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | pregrt_ff_hold | 1.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 12.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 848 last 1037 rows 35 | before-window best 2341, window best 848 | PROGRESS: drt_violations improved 63.8 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 877 last 877 rows 23 | before-window best 31812, window best 877 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 850 last 961 rows 28 | before-window best 21099, window best 850 | PROGRESS: drt_violations improved 96.0 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 13.6 | drt_violations best 4796 last 4796 rows 13 | before-window best 241760, window best 4796 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 13.6 | drt_violations best 2 last 2 rows 48 | before-window best 213952, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | tt_setup_repair | 1.9 | repair_TNS best 0 last 0 rows 537 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | tt_setup_repair | 2.4 | repair_TNS best 0 last 0 rows 580 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-912868 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 15.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 17.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 12.9 | drt_violations best 38376 last 38376 rows 3 | before-window best 225516, window best 38376 | PROGRESS: drt_violations improved 83.0 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 12.9 | drt_violations best 3306 last 3306 rows 4 | before-window best 212885, window best 3306 | PROGRESS: drt_violations improved 98.4 % in window |  |
| intel2 | prd-eco_20261129_202441_1118725-i1t-3142033 | eco_20261129_202441_1118725-i1t | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
