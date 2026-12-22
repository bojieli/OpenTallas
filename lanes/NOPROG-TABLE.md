# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 129, 'NO-DATA': 36, 'KEEP': 15, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3637790-13888 | 3637790 | run2 | 32.0 | last meaningful line 31.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 31.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 16.5 | last meaningful line 16.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 16.5 | last meaningful line 16.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 73.1 | last meaningful line 28.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (407/1418 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.8 | last meaningful line 3.0 h ago (73/73 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.8 | last meaningful line 1.3 h ago (85/85 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (9947/9948 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 4.6 | last meaningful line 1.3 h ago (110/110 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 59.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-265455-6990 | 265455 | spot | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-266766-30207 | 266766 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3070746-4986 | 3070746 | route | 1.0 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3517574-23317 | 3517574 | route | 0.7 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3961662-17440 | 3961662 | base.drc | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 8.4 |  | NO-DATA: no log found |  |
| epyc10 | tiles_tiles_a3_r03_03_t5_7 | tiles_tiles_a3_r03_03_t5_7 | drt | 0.6 | last meaningful line 0.0 h ago (508/508 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | tiles_tiles_a3_r03_03_t6_5 | tiles_tiles_a3_r03_03_t6_5 | drt | 0.6 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | tiles_tiles_lpo_t1_20_plan | tiles_tiles_lpo_t1_20_plan | plan | 0.2 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 2.5 | overflow best 0.1981 last 0.1981 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.1979 last 0.1979 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.8 | last meaningful line 0.8 h ago (87/87 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.8 | last meaningful line 1.0 h ago (71/71 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 3.8 | last meaningful line 1.8 h ago (87/87 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | intelligent_kilby | intelligent_kilby | nopa | 0.0 | last meaningful line 0.0 h ago (10182/10182 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 12.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-122214-24376 | 122214 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-263492-15957 | 263492 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-303576-7191 | 303576 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3831183-17017 | 3831183 | route | 0.5 | last meaningful line 0.1 h ago (213/213 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-386723-26608 | 386723 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3970791-105 | 3970791 | route | 0.4 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-4156297-27433 | 4156297 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-473881-6689 | 473881 | spot | 0.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-475691-12095 | 475691 | spot | 0.0 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-477267-31701 | 477267 | spot | 0.0 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-478369-3091 | 478369 | spot | 0.0 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-478803-15785 | 478803 | spot | 0.0 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-479077-31615 | 479077 | spot | 0.0 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-489712-13908 | 489712 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-4155495-ins | s2eco-sle_su_l0 | drv | 0.4 | last meaningful line 0.2 h ago (20/20 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_206472_ff_6106 | so_206472_ff_6106 | s2close_sk | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_206472_tt_6106 | so_206472_tt_6106 | s2close_sk | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 7.0 | last meaningful line 3.5 h ago (385/1404 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-3241914 | hd_lep0N | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.4 | last meaningful line 0.0 h ago (1151/1151 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-3022272 | slw_su_l0 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.9 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.7 | last meaningful line 0.2 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.9 | last meaningful line 5.8 h ago (81/81 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.8 | last meaningful line 2.0 h ago (71/71 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.9 | last meaningful line 1.3 h ago (99/99 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.8 | last meaningful line 5.3 h ago (85/85 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.9 | last meaningful line 1.0 h ago (87/87 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 6.8 | last meaningful line 5.0 h ago (85/85 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 11.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 2.8 | last meaningful line 0.2 h ago (465/465 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-1038076-12430 | 1038076 | route | 2.8 | last meaningful line 0.1 h ago (463/463 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-1039409-29979 | 1039409 | route | 2.8 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 2.7 | last meaningful line 0.2 h ago (409/409 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 2.6 | last meaningful line 0.2 h ago (415/415 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-1351522-32155 | 1351522 | route | 2.4 | last meaningful line 0.1 h ago (531/531 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 2.3 | last meaningful line 0.2 h ago (484/484 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 1.9 | last meaningful line 0.0 h ago (401/401 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 1.8 | last meaningful line 0.2 h ago (400/400 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-2582008-14208 | 2582008 | check | 0.8 | last meaningful line 0.5 h ago (152/152 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3123234-7860 | 3123234 | spot | 0.1 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3124434-21161 | 3124434 | spot | 0.1 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3156295-25982 | 3156295 | spot | 0.1 | last meaningful line 0.0 h ago (470/470 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3157060-26149 | 3157060 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3225817-24665 | 3225817 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3228873-2679 | 3228873 | spot | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3133909_pg_25107f6a1e | so_3133909_pg_25107f6a1e | pg_check | 0.1 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3230718_ff_3653 | so_3230718_ff_3653 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3230718_tt_3653 | so_3230718_tt_3653 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | trk-check-2837720 | trk-check | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | trk-check-2955192 | trk-check | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | trk-check-3165300 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | trk-check-3165390 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | kvhgiwide-probe-cl141_M11 | kvhgiwide-probe-cl141_M11 | probe | 1.7 | last meaningful line 0.1 h ago (70/71 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M9 | kvhgiwide-probe-cl141_M9 | probe | 1.7 | last meaningful line 0.1 h ago (70/71 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl42_M11 | kvhgiwide-probe-cl42_M11 | probe | 1.7 | last meaningful line 0.1 h ago (70/71 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 2.1 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-1363080-16185 | 1363080 | route | 2.0 | last meaningful line 0.2 h ago (358/358 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-139161-2187 | 139161 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-139446-28909 | 139446 | run_b3 | 0.4 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 1.9 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 1.9 | last meaningful line 0.2 h ago (411/411 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 1.8 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-2652401-30872 | 2652401 | check | 1.3 | last meaningful line 1.2 h ago (120/120 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2670112-20192 | 2670112 | pg | 1.3 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-285243-11214 | 285243 | route | 2.6 | last meaningful line 1.0 h ago (288/288 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-330250-28033 | 330250 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-341838-29378 | 341838 | spot | 0.3 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3419721-8573 | 3419721 | check | 0.9 | last meaningful line 0.8 h ago (114/114 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3834241-5947 | 3834241 | route | 2.9 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-3983451-21514 | 3983451 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-468648-22315 | 468648 | run_b3 | 0.2 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-469187-22645 | 469187 | run_b3 | 0.2 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-473397-31816 | 473397 | spot | 0.2 | last meaningful line 0.0 h ago (517/517 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-660697-6951 | 660697 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-748838-2224 | 748838 | spot | 0.1 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-755550-12596 | 755550 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-848938-13559 | 848938 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 1.3 | last meaningful line 0.3 h ago (140/140 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 1.3 | last meaningful line 0.2 h ago (140/140 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | so_561025_ff_29342 | so_561025_ff_29342 | sta | 0.2 | last meaningful line 0.0 h ago (1147/1147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_561025_tt_29342 | so_561025_tt_29342 | sta | 0.2 | last meaningful line 0.0 h ago (1030/1030 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_plan | tiles_chain_tiles_plan | plan | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t5_3 | tiles_chain_tiles_t5_3 | drt | 0.4 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | trk-check-195037 | trk-check | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | trk-check-254623 | trk-check | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | trk-check-4148010 | trk-check | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.1 | overflow best 0.1982 last 0.1982 rows 42 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | ot-rb-1827490-0-check | ot-rb-1827490-0-check | check | 0.1 | last meaningful line 0.0 h ago (2864/2864 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1524350-30098 | 1524350 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-1557624-17880 | 1557624 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1662726-7838 | 1662726 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1840401-14800 | 1840401 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 3.0 | last meaningful line 0.2 h ago (426/426 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 2.1 | last meaningful line 0.3 h ago (491/491 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 2.8 | last meaningful line 0.2 h ago (499/499 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-3700669-17206 | 3700669 | route | 2.7 | last meaningful line 0.2 h ago (508/508 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-638135-16658 | 638135 | check | 0.8 | last meaningful line 0.7 h ago (118/118 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 3.3 | last meaningful line 0.2 h ago (550/550 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v3-1143210 | s2eco-dp_kv3_hgi_v3 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_f49bbb9b47 | seamrev_f49bbb9b47 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | silly_rubin | silly_rubin | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2248190_ff_83799 | so_2248190_ff_83799 | s2close_sk | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_2248190_tt_83799 | so_2248190_tt_83799 | s2close_sk | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_tiles_a3_r03_03_t6_7 | tiles_tiles_a3_r03_03_t6_7 | drt | 0.6 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_tiles_a3_r03_03_t7_5 | tiles_tiles_a3_r03_03_t7_5 | drt | 0.4 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_tiles_a3_r03_03_t7_6 | tiles_tiles_a3_r03_03_t7_6 | drt | 0.4 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_tiles_a3_r03_03_t7_7 | tiles_tiles_a3_r03_03_t7_7 | drt | 0.6 | last meaningful line 0.1 h ago (307/307 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | trk-check-1775616 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | trk-check-1784558 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | trk-check-1787888 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | trk-check-1791089 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | trk-check-1796530 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 2.5 | last meaningful line 2.5 h ago (6/6 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.4 | overflow best 0.7011 last 0.7413 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.2 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 10.0 | last meaningful line 0.5 h ago (111/111 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 4.9 | last meaningful line 1.8 h ago (110/110 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-18651-5140 | 18651 | spot | 0.3 | last meaningful line 0.0 h ago (807/807 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2716653-19592 | 2716653 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-279849-2024 | 279849 | route | 2.1 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 2.0 | last meaningful line 0.2 h ago (487/487 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 3.0 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 3.0 | last meaningful line 0.0 h ago (593/593 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-3689165-23844 | 3689165 | spot | 0.4 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3916491-18647 | 3916491 | route | 2.6 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 2.5 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 2.4 | last meaningful line 0.2 h ago (415/415 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 1.9 | last meaningful line 0.1 h ago (413/413 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-712979-17533 | 712979 | spot | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-720785-18927 | 720785 | spot | 0.0 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-721388-7565 | 721388 | spot | 0.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-726672-28693 | 726672 | spot | 0.0 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-743339-8642 | 743339 | spot | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_99c847ba7b | seamrev_99c847ba7b | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_612949_short_bfd909d09b | so_612949_short_bfd909d09b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | trk-check-3949957 | trk-check | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-321468-13622 | 321468 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-3842714 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177-ins | s2eco-dp_col_h9_r1__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659 | s2eco-dp_col_h9_r1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3779609-ins | s2eco-dp_col_h10_r0_p1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 6.8 | drt_violations best 33177 last 33177 rows 2 | before-window best 197275, window best 33177 | PROGRESS: drt_violations improved 83.2 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.5 | overflow best 0.2938 last 0.3385 rows 1674 | before-window best 0.3028, window best 0.2938 | PROGRESS: overflow improved 3.0 % in window |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 12.3 | last meaningful line 0.8 h ago (25/25 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 13.1 | drt_violations best 784 last 784 rows 15 | before-window best 226404, window best 784 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
