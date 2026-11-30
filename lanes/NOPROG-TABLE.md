# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 21:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 108, 'NO-DATA': 14, 'KEEP': 4, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:3035 -> 10:2216 | GRT-LABEL: DESIGN-FAIL: overflow 2216 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:3217 -> 10:1318 | GRT-LABEL: DESIGN-FAIL: overflow 1318 at round 10 > 1000 |  |
| intel1 | dpkit-hd_lep0N_w-1287447 | hd_lep0N_w | 5_1_grt | 2.4 | grt rounds 2 overflow 5:3295 -> 10:1405 | GRT-LABEL: DESIGN-FAIL: overflow 1405 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | pregrt_ff_hold | 1.4 | repair_Violations best 5809 last 5809 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1805498 | cbn_q11 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (283/1288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-782691 | kv3_hub_Wi | 3_3_place_gp | 2.1 | overflow best 0.0943 last 0.0943 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (1991/1997 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (2018/2033 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | postcts_gate_TT | 1.9 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | postcts_gate_TT | 1.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 2.4 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | rd-fix-3506266 | rd-fix | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | 5_2_route | 3.2 | drt_violations best 30800 last 30800 rows 2 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5030/5030 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3812138 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3859222 | sle_ctl | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | pregrt_ff_hold | 3.2 | repair_TNS best 210.264 last 210.264 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | pregrt_ff_hold | 3.2 | repair_TNS best 41426.2 last 41426.2 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | pregrt_ff_hold | 3.2 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.6 h < 2.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t12-3753863 | slice_station__t12 | hat_gate_after_FF | 0.5 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3760394 | slice_station__t24 | 5_1_grt | 0.5 | repair_TNS best 289236 last 289236 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slice_station__t45-3771291 | slice_station__t45 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (9019/9019 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3307413 | slw_fe_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (8045/8045 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5426/5427 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8427/8427 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6433/6433 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 14.4 | last meaningful line 2.1 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t21-2499986 | slice_station__t21 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (472/502 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3129/3129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | lecr4-ten-5f0a6e959a94 | lecr4-ten-5f0a6e959a94 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1t-1349509 | eco_20261129_200512_2214452-i1t | 5_2_route | 1.6 | drt_violations best 1067 last 1067 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | pregrt_ff_hold | 2.6 | repair_Violations best 467 last 467 rows 12 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-3345299 | cbf_q11 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (276/289 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-1884969 | coll_ft | 5_2_route | 2.0 | drt_violations best 751 last 751 rows 3 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | 5_2_route | 2.5 | drt_violations best 52765 last 52765 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | abstract_exact | 2.9 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5424/5424 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 12.7 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 1.1 | last meaningful line 0.2 h ago (8459/8459 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 4_1_cts | 2.4 | last meaningful line 0.3 h ago (7209/7209 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (2149/2198 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (2190/2196 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6197/6197 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | tt_setup_repair_grt | 1.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | tt_setup_repair | 0.4 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (10017/10017 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (5264/5264 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cl6bcaba89-146832 | slw_hc2 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4934/4935 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5376/5376 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6351/6351 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (4824/4824 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4983/4983 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | lecr4-ten-c716aae84b6e | lecr4-ten-c716aae84b6e | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (8945/8946 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-2235819 | hd_serdes | 3_3_place_gp | 1.0 | overflow best 0.1596 last 0.1596 rows 47 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (308/1327 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (5219/5219 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (5884/5884 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (1319/2018 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | tt_setup_repair_grt | 1.9 | last meaningful line 0.0 h ago (614/614 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6284/6284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2856/2856 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t24__cleece78ec-3586552 | slice_station__t24 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (1714/1714 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-3572308 | slice_station__t7 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6542/6542 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 4_1_cts | 1.4 | last meaningful line 0.3 h ago (4984/4984 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6970/6970 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4539/4539 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (5210/5210 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (8136/8137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6101/6102 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-9ff25e313432 | lecr4-ten-9ff25e313432 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 2.4 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | pregrt_ff_hold | 1.2 | repair_TNS best 8730.54 last 8730.54 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (58/59 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-796724 | kv3_pv_v4e | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8984/8984 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-476362 | kv3_pv_v6ne | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (10012/10012 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-492635 | kv3_pv_v6ne | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (10332/10332 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (10268/10269 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | tt_setup_repair | 1.2 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t17-1595606 | slice_station__t17 | tt_setup_repair_grt | 0.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t30__cl1653104c-1617803 | slice_station__t30 | tt_setup_repair_grt | 0.4 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t7__cl503f4913-1624422 | slice_station__t7 | tt_setup_repair_grt | 0.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (5750/5750 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (274/276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | lecr4-ten-160e7f2877d1 | lecr4-ten-160e7f2877d1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | dpkit-coll_ft__cl78c7b300-2433005 | coll_ft | 5_2_route | 1.8 | drt_violations best 10270 last 10270 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | 5_2_route | 2.2 | last meaningful line 0.1 h ago (256/257 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (48/51 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (48/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (48/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (8197/8197 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5461/5461 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (5573/5573 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (5124/5124 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (5349/5349 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (6274/6274 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 3.2 | last meaningful line 0.1 h ago (259/260 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (4605/4605 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (8245/8245 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3639/3639 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | gpltd-dump-gplu-3100752 | gpltd-dump-gplu | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 13.5 | drt_violations best 2477 last 2477 rows 10 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | generate_abstract | 13.6 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1t-3142033 | eco_20261129_202441_1118725-i1t | 5_2_route | 1.3 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_4142796_ff_14398 | so_4142796_ff_14398 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_4142796_tt_14398 | so_4142796_tt_14398 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 13.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-glue-1265880 | glue | pregrt_ff_hold | 1.8 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-hd_lep0N_w-1122776 | hd_lep0N_w | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-tt_ctlm-2006408 | tt_ctlm | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 848 last 973 rows 37 | before-window best 1537, window best 848 | PROGRESS: drt_violations improved 44.8 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 875 last 2316 rows 26 | before-window best 6707, window best 875 | PROGRESS: drt_violations improved 87.0 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 850 last 947 rows 31 | before-window best 3147, window best 850 | PROGRESS: drt_violations improved 73.0 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 14.4 | drt_violations best 3905 last 3905 rows 14 | before-window best 241760, window best 3905 | PROGRESS: drt_violations improved 98.4 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 14.3 | drt_violations best 2 last 2 rows 48 | before-window best 213952, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-hd_serdes-1837451 | hd_serdes | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | tt_setup_repair | 1.2 | repair_TNS best 0 last 0 rows 81 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 16.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 17.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 13.6 | drt_violations best 3446 last 3446 rows 5 | before-window best 225516, window best 3446 | PROGRESS: drt_violations improved 98.5 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 13.6 | drt_violations best 11 last 11 rows 14 | before-window best 212885, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
