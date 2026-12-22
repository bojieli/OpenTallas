# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'YOUNG': 144, 'NO-DATA': 22, 'KEEP': 20, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3637790-13888 | 3637790 | run | 30.5 | last meaningful line 13.0 h ago (2/2 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 15.0 | last meaningful line 14.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 15.0 | last meaningful line 14.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 10.0 | last meaningful line 9.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 15.9 | last meaningful line 15.8 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 71.6 | last meaningful line 28.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.3 | last meaningful line 1.5 h ago (73/73 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.5 | last meaningful line 1.0 h ago (97/97 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 57.9 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1914793-0-check | ot-rb-1914793-0-check | check | 0.4 | last meaningful line 0.1 h ago (6729/6729 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1932043-7844 | 1932043 | check | 0.4 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2270970-12704 | 2270970 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2285256-22610 | 2285256 | check | 0.1 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2374022-31972 | 2374022 | base.drc | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3333-4149 | 3333 | route | 1.8 | last meaningful line 0.1 h ago (496/496 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-3955122-19144 | 3955122 | route | 1.9 | last meaningful line 0.1 h ago (492/492 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-530420-22072 | 530420 | route | 1.4 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 6.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-1072220 | kv3_pv_v1n | 1_2_yosys | 0.5 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 2.1 | overflow best 0.1923 last 0.1923 rows 44 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 1.0 | overflow best 0.5628 last 0.5709 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.0 | last meaningful line 0.2 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 10.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1139223-26376 | 1139223 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1234279-2529 | 1234279 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1254197-2007 | 1254197 | route | 0.4 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1272417-6260 | 1272417 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1297396-6900 | 1297396 | dump | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1345480-12425 | 1345480 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1406520-10888 | 1406520 | route | 0.3 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1416499-17505 | 1416499 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1456332-16919 | 1456332 | pg | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1486293-11647 | 1486293 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1567076-1281 | 1567076 | dump | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1604055-25205 | 1604055 | check | 0.2 | last meaningful line 0.2 h ago (110/110 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1638304-22623 | 1638304 | geo | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1647234-64 | 1647234 | check | 0.1 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1680433-32724 | 1680433 | check | 0.1 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1764709-28927 | 1764709 | check | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1786664-12690 | 1786664 | check | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1813801-23569 | 1813801 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3822305-19706 | 3822305 | route | 1.4 | last meaningful line 0.0 h ago (402/402 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-386597-19470 | 386597 | route | 1.0 | last meaningful line 0.0 h ago (427/427 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-440333-4930 | 440333 | route | 0.9 | last meaningful line 0.0 h ago (423/423 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-453718-22103 | 453718 | route | 0.9 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-459390-12986 | 459390 | route | 0.9 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-494383-8160 | 494383 | route | 0.9 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-495938-4834 | 495938 | route | 0.9 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-510060-28690 | 510060 | route | 0.9 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-994287-4050 | 994287 | route | 0.6 | last meaningful line 0.1 h ago (408/408 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | seamrev_2f291a7927 | seamrev_2f291a7927 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_86b7dedb5d | seamrev_86b7dedb5d | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1740820_ff_32785 | so_1740820_ff_32785 | sta | 0.1 | last meaningful line -0.0 h ago (351/351 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1740820_tt_32785 | so_1740820_tt_32785 | sta | 0.1 | last meaningful line 0.0 h ago (341/341 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_tile1_tiles_t1_20 | tiles_tile1_tiles_t1_20 | drt | 0.3 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | trk-check-1822647 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 5.5 | last meaningful line 2.0 h ago (385/1400 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 5.3 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.9 | last meaningful line 0.0 h ago (1033/1033 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.4 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.2 | overflow best 0.643 last 0.643 rows 24 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.0 | overflow best 0.2938 last 0.3444 rows 1374 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.4 | last meaningful line 4.3 h ago (81/81 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.3 | last meaningful line 0.5 h ago (71/71 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.3 | last meaningful line 3.8 h ago (85/85 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_4_place_resized | 2.4 | repair_Remaining best 383626 last 383626 rows 61 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.3 | last meaningful line 3.5 h ago (85/85 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | headlep0n_facts1 | headlep0n_facts1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 71.8 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 10.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1560646-0-check | ot-rb-1560646-0-check | check | 0.5 | last meaningful line 0.1 h ago (3083/3083 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 1.3 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-1038076-12430 | 1038076 | route | 1.3 | last meaningful line 0.2 h ago (274/274 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-1039409-29979 | 1039409 | route | 1.3 | last meaningful line 0.1 h ago (402/402 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 1.2 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 1.1 | last meaningful line 0.2 h ago (271/271 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1351522-32155 | 1351522 | route | 0.9 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 0.8 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 0.4 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1693777-12590 | 1693777 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 0.3 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1718450-2844 | 1718450 | check | 0.3 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1729621-25509 | 1729621 | check | 0.3 | last meaningful line 0.2 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1803511-569 | 1803511 | check | 0.2 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1820976-3108 | 1820976 | check | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1836996-5726 | 1836996 | check | 0.2 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-254359-32024 | 254359 | route | 2.3 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-402506-4756 | 402506 | route | 2.1 | last meaningful line 0.1 h ago (469/469 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 2.6 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dtrial-psm-2175398 | dtrial-psm | psm | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M11 | kvhgiwide-probe-cl141_M11 | probe | 0.2 | last meaningful line 0.0 h ago (60/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M9 | kvhgiwide-probe-cl141_M9 | probe | 0.2 | last meaningful line 0.0 h ago (60/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl42_M11 | kvhgiwide-probe-cl42_M11 | probe | 0.2 | last meaningful line 0.0 h ago (60/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1975747-0-check | ot-rb-1975747-0-check | check | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1083493-27427 | 1083493 | route | 0.7 | last meaningful line 0.1 h ago (503/503 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1103169-21512 | 1103169 | check | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 0.6 | last meaningful line 0.2 h ago (177/177 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1363080-16185 | 1363080 | route | 0.5 | last meaningful line 0.2 h ago (231/231 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 0.4 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 0.4 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 0.3 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2060881-10895 | 2060881 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2150466-5817 | 2150466 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2158577-6995 | 2158577 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2170784-30796 | 2170784 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2175661-3972 | 2175661 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2214961-22727 | 2214961 | wires | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-285243-11214 | 285243 | route | 1.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3066775-24088 | 3066775 | route | 1.8 | last meaningful line 0.1 h ago (532/532 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-3834241-5947 | 3834241 | route | 1.4 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-4143907-9761 | 4143907 | check | 1.3 | last meaningful line 1.2 h ago (184/184 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | parent_only_24 | 2.7 | last meaningful line -0.0 h ago (965/965 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_1802949_ff_27297 | so_1802949_ff_27297 | sta | 0.2 | last meaningful line 0.0 h ago (1297/1297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_1802949_tt_27297 | so_1802949_tt_27297 | sta | 0.2 | last meaningful line 0.0 h ago (1551/1551 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2114602_ff_92772 | so_2114602_ff_92772 | sta | 0.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2114602_tt_92772 | so_2114602_tt_92772 | sta | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-3220179-0-check | ot-rb-3220179-0-check | check | 0.5 | last meaningful line 0.1 h ago (2980/2980 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ot-rb-773504-0-check | ot-rb-773504-0-check | check | 1.0 | last meaningful line 0.1 h ago (11449/11449 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 1.8 | last meaningful line 0.1 h ago (404/404 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1543864-11142 | 1543864 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1689973-5696 | 1689973 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1700035-30587 | 1700035 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1700429-27484 | 1700429 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1702763-30195 | 1702763 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 1.5 | last meaningful line 0.1 h ago (414/414 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-254975-31164 | 254975 | check | 0.3 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 0.6 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 1.3 | last meaningful line 0.2 h ago (444/444 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3668683-743 | 3668683 | run | 0.4 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3670038-31747 | 3670038 | run | 0.4 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3700669-17206 | 3700669 | route | 1.2 | last meaningful line 0.2 h ago (492/492 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-380605-19103 | 380605 | check | 0.3 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3917982-6172 | 3917982 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-4140351-9421 | 4140351 | route | 1.2 | last meaningful line 0.1 h ago (395/395 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-439098-15503 | 439098 | run | 0.2 | last meaningful line 0.2 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 1.8 | last meaningful line 0.2 h ago (489/489 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-850552-3043 | 850552 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v3-3276371 | s2eco-dp_kv3_hgi_v3 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 1.0 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.8 h ago (134/134 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 8.5 | repair_Remaining best 676429 last 676429 rows 194 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 3.4 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | ot-rb-646878-0-check | ot-rb-646878-0-check | check | 0.2 | last meaningful line 0.0 h ago (10417/10417 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-270066-32455 | 270066 | check | 0.6 | last meaningful line 0.5 h ago (117/117 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-272759-31961 | 272759 | check | 0.6 | last meaningful line 0.5 h ago (154/154 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-279849-2024 | 279849 | route | 0.6 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 0.5 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 1.5 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 1.5 | last meaningful line 0.1 h ago (402/402 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3916491-18647 | 3916491 | route | 1.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 1.0 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-4063442-8052 | 4063442 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 0.9 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 0.4 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-624548-10378 | 624548 | check | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-786351-29066 | 786351 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-819794-27120 | 819794 | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_3a38055e05 | seamrev_3a38055e05 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-873183-23888 | 873183 | merged.clip | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-169097 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177-ins | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659 | s2eco-dp_col_h9_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2123040-28272 | 2123040 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2206631-11032 | 2206631 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1669138-28220 | 1669138 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1670147-30455 | 1670147 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-716675-28998 | 716675 | - | 0.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | otc-735613-4468 | 735613 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 8.5 | last meaningful line 8.5 h ago (6/6 lines) | PROGRESS: computing (2.55 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 10.8 | last meaningful line 0.7 h ago (22/22 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 11.6 | drt_violations best 791 last 791 rows 13 | before-window best 226404, window best 791 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
