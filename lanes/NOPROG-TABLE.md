# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 5, 'YOUNG': 115, 'NO-DATA': 40, 'KEEP': 4, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_2_tapbal_grt | 3.4 | last meaningful line 1.5 h ago (48/50 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -710.42 ps (< -300, gate TT >= -42); job age 3.4 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:3035 -> 10:2216 | GRT-LABEL: DESIGN-FAIL: overflow 2216 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1805498 | cbn_q11 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:146297 -> 10:145788 | GRT-LABEL: DESIGN-FAIL: overflow 145788 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N_w-1122776 | hd_lep0N_w | 5_1_grt | 2.9 | grt rounds 2 overflow 5:31912 -> 10:15941 | GRT-LABEL: DESIGN-FAIL: overflow 15941 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 4.5 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:1857 -> 10:1562 | GRT-LABEL: DESIGN-FAIL: overflow 1562 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 5_1_grt | 2.4 | last meaningful line 0.5 h ago (271/1278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | pregrt_ff_hold | 1.5 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (2125/2165 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-782691 | kv3_hub_Wi | 3_5_place_dp | 3.1 | last meaningful line 0.2 h ago (135/135 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (276/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 3.4 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | pathcensus-kv3_hg_v1__r8dffc461a-1013908 | pathcensus-kv3_hg_v1__r8dffc461a | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | pathcensus-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1017697 | pathcensus-kv3_pc_v1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-hd_turn_b__8a94d734-i1-830365 | hd_turn_b__8a94d734-i1 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (229/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 3434.74 last 3434.74 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-glue-290441 | glue | 3_3_place_gp | 0.5 | overflow best 0.5602 last 0.6638 rows 138 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-3812138 | hd_lep0N | 4_2_tapbal_grt | 1.4 | last meaningful line 0.2 h ago (48/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3859222 | sle_ctl | 3_3_place_gp | 1.3 | overflow best 0.0996 last 0.0996 rows 85 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | 5_1_grt | 4.2 | last meaningful line 0.5 h ago (1321/2870 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | 5_1_grt | 4.2 | last meaningful line 0.4 h ago (1281/2841 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | 5_1_grt | 4.2 | last meaningful line 0.4 h ago (1280/2770 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (6184/6184 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t12-3753863 | slice_station__t12 | abstract_exact | 1.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3760394 | slice_station__t24 | 5_1_grt | 1.5 | repair_TNS best 229557 last 229557 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t45-3771291 | slice_station__t45 | 5_1_grt | 1.4 | repair_TNS best 112268 last 112268 rows 8 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (9155/9155 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3307413 | slw_fe_v1 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (8433/8433 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (5733/5733 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 2.0 | repair_TNS best 498910 last 498910 rows 1114 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (8567/8567 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | tt_setup_repair | 1.6 | repair_TNS best 7656.02 last 7656.02 rows 47 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | defectrn-hc3pvfd | defectrn-hc3pvfd | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q00__cl1b5a6458-2941058 | cbf_q00 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8415/8415 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-hd_host_n-2928956 | hd_host_n | 5_2_route | 0.9 | drt_violations best 4033 last 4033 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-hd_spn_wshim_tx-2931435 | hd_spn_wshim_tx | abstract_exact | 0.9 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_st_str-2933272 | hd_st_str | 5_2_route | 0.9 | last meaningful line 0.0 h ago (245/246 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 15.4 | last meaningful line 3.1 h ago (4/4 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t21-2499986 | slice_station__t21 | 5_2_route | 1.4 | drt_violations best 8699 last 8699 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | lecr4-ten-5f0a6e959a94 | lecr4-ten-5f0a6e959a94 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc2 | otc-3843674-14253 | 3843674 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1-3730230 | eco_20261129_200512_2214452-i1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-3345299 | cbf_q11 | tt_setup_repair_grt | 2.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | pregrt_ff_hold | 0.9 | repair_TNS best 3976.01 last 3976.01 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_st_n3_turn-829954 | hd_st_n3_turn | 5_2_route | 0.9 | last meaningful line 0.0 h ago (229/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-814963 | kv3_sys_c | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | tt_setup_repair | 1.8 | repair_TNS best 779.086 last 779.086 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 13.7 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (8586/8586 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | pregrt_ff_hold | 3.4 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | tt_setup_repair_grt | 4.2 | repair_Remaining best 364009 last 364009 rows 112 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (6758/6758 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | hat_gate_after_TT | 2.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (2166/2215 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (265/1270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | 5_2_route | 2.6 | last meaningful line 0.0 h ago (257/258 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (174/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (10097/10097 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cl6bcaba89-146832 | slw_hc2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (5056/5056 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5133/5133 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (5497/5497 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | tt_setup_repair | 1.6 | last meaningful line 0.0 h ago (476/476 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | tt_setup_repair | 1.6 | repair_TNS best 3.992 last 3.992 rows 416 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | tt_setup_repair | 1.4 | repair_TNS best 16096.8 last 16096.8 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_su_l1__clcc9d0155-1793191 | slw_su_l1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | lecr4-ten-c716aae84b6e | lecr4-ten-c716aae84b6e | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-1782447-7303 | 1782447 | signoff | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | pathcensus-kv3_pv_v2-1983521 | pathcensus-kv3_pv_v2 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | pathcensus-kv3_pv_v6e-1973440 | pathcensus-kv3_pv_v6e | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | pathcensus-kv3_pv_v6n-1984877 | pathcensus-kv3_pv_v6n | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_1982219_ff_94286 | so_1982219_ff_94286 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_1982219_tt_94286 | so_1982219_tt_94286 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | compassionate_curie | compassionate_curie | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (9350/9350 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (5250/5250 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (5937/5937 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | hat_gate_before_FF | 2.5 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | postcts_gate_FF | 2.9 | last meaningful line -0.0 h ago (25941/25941 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | tt_setup_repair | 2.0 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t24__cleece78ec-3586552 | slice_station__t24 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-3572308 | slice_station__t7 | postcts_gate_FF | 1.3 | last meaningful line -0.0 h ago (7641/7641 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (6669/6669 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (5369/5369 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (8261/8261 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (6338/6338 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | lecr4-ten-9ff25e313432 | lecr4-ten-9ff25e313432 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1818176-16742 | 1818176 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1828627-26149 | 1828627 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 3.4 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | 5_1_grt | 2.2 | repair_Remaining best 112967 last 112967 rows 240 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | tt_setup_repair | 1.3 | repair_TNS best 242.057 last 242.057 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | tt_setup_repair_grt | 2.7 | repair_Violations best 92 last 296 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | tt_setup_repair | 1.3 | repair_TNS best 1829.23 last 1829.23 rows 212 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_2_tapbal_grt | 2.4 | last meaningful line 1.3 h ago (58/61 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_st_n3_transit-2118170 | hd_st_n3_transit | 5_2_route | 0.9 | last meaningful line 0.1 h ago (237/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-2749544 | kv3_pv | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-796724 | kv3_pv_v4e | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (10233/10233 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-2781880 | kv3_pv_v6ne | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6038 last 0.6038 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-476362 | kv3_pv_v6ne | tt_setup_repair | 2.3 | repair_TNS best 363866 last 363866 rows 106 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-492635 | kv3_pv_v6ne | tt_setup_repair | 2.3 | repair_TNS best 423336 last 423336 rows 93 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl38badc56-2981848 | sle_hc0 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | pregrt_ff_hold | 2.2 | repair_TNS best 5157.48 last 5157.48 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slice_station__t17-1595606 | slice_station__t17 | 5_3_fillcell | 1.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t7__cl503f4913-1624422 | slice_station__t7 | 5_2_route | 1.4 | drt_violations best 4458 last 4458 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | tt_setup_repair | 2.6 | repair_TNS best 62203.3 last 62203.3 rows 1816 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | hat_gate_before_FF | 1.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (9448/9448 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-3090417 | slw_su_l1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | lecr4-ten-160e7f2877d1 | lecr4-ten-160e7f2877d1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | pathcensus-kv3_hgi_v3-3306241 | pathcensus-kv3_hgi_v3 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | pathcensus-kv3_pv_v2n-3295333 | pathcensus-kv3_pv_v2n | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | pathcensus-kv3_pv_v4-3293444 | pathcensus-kv3_pv_v4 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | pathcensus-kv3_pv_v5-3306553 | pathcensus-kv3_pv_v5 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | pathcensus-kv3_pv_v5ne-3296419 | pathcensus-kv3_pv_v5ne | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (2424/2430 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 4016.9 last 4016.9 rows 86 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | 5_2_route | 3.2 | drt_violations best 15092 last 15092 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_2_tapbal_grt | 3.4 | last meaningful line 1.5 h ago (48/53 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_2_tapbal_grt | 3.4 | last meaningful line 1.5 h ago (48/51 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 4_2_tapbal_grt | 2.0 | last meaningful line 0.3 h ago (48/51 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | tt_setup_repair | 2.0 | repair_Remaining best 248780 last 248780 rows 51 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (5623/5623 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (5159/5159 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (5420/5420 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | pregrt_ff_hold | 2.2 | repair_TNS best 1986.62 last 1986.62 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 4.2 | drt_violations best 95599 last 95599 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slw_hc0__cl1bc59e1c-3366672 | slw_hc0 | reg_fanout | 0.3 |  | NO-DATA: empty log |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.3 h ago (287/1297 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 1.6 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 1.6 |  | NO-DATA: no log found |  |
| intel1 | otc-329329-18552 | 329329 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | otc-343449-30769 | 343449 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | pathcensus-kv3_hg_v1p4-598684 | pathcensus-kv3_hg_v1p4 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | pathcensus-kv3_pc_v1__cl7f648944__r8e7d31598-581834 | pathcensus-kv3_pc_v1 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | pathcensus-kv3_pv_v7-592396 | pathcensus-kv3_pv_v7 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 14.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | pathcensus-kv3_hub_Wi-2221219 | pathcensus-kv3_hub_Wi | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-kv3_pv_v12e-2218442 | pathcensus-kv3_pv_v12e | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-kv3_pv_v1e-2219905 | pathcensus-kv3_pv_v1e | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-kv3_pv_v3-2214494 | pathcensus-kv3_pv_v3 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-kv3_pv_v3n-2212366 | pathcensus-kv3_pv_v3n | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-kv3_pv_v3ne-2207868 | pathcensus-kv3_pv_v3ne | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-kv3_pv_v5e-2216504 | pathcensus-kv3_pv_v5e | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-eco_20261129_171615_1858701-i2-148428 | eco_20261129_171615_1858701-i2 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1t-3142033 | eco_20261129_202441_1118725-i1t | 5_2_route | 2.3 | drt_violations best 455 last 455 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_1_grt | 3.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 14.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | 5_2_route | 4.2 | drt_violations best 0 last 0 rows 15 | PROGRESS: drt_violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 14.6 | drt_violations best 875 last 935 rows 29 | before-window best 3591, window best 875 | PROGRESS: drt_violations improved 75.6 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 14.6 | drt_violations best 850 last 3767 rows 34 | before-window best 1573, window best 850 | PROGRESS: drt_violations improved 46.0 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 15.4 | drt_violations best 3343 last 3343 rows 15 | before-window best 67249, window best 3343 | PROGRESS: drt_violations improved 95.0 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 15.3 | drt_violations best 2 last 2 rows 50 | before-window best 36125, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | 5_2_route | 3.5 | drt_violations best 0 last 0 rows 30 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | tt_setup_repair | 2.6 | repair_TNS best 0 last 0 rows 1386 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | tt_setup_repair | 2.4 | repair_TNS best 0 last 0 rows 443 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | 5_1_grt | 1.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 17.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 18.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | pregrt_ff_hold | 2.2 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slice_station__t30__cl1653104c-1617803 | slice_station__t30 | 5_2_route | 1.4 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | 5_1_grt | 0.9 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 14.6 | drt_violations best 958 last 958 rows 11 | before-window best 225516, window best 958 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 14.6 | drt_violations best 1 last 1 rows 39 | before-window best 212885, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
