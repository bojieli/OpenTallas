# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 133, 'NO-DATA': 29, 'KEEP': 15, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 15.2 | last meaningful line 15.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 15.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 15.2 | last meaningful line 15.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 15.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 10.3 | last meaningful line 10.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 16.2 | last meaningful line 16.0 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 71.8 | last meaningful line 28.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6459 last 0.6588 rows 12 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.6 | last meaningful line 1.8 h ago (73/73 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.5 | last meaningful line 0.2 h ago (85/85 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.8 | last meaningful line 1.3 h ago (97/97 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.3 | last meaningful line 0.2 h ago (110/110 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 58.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2270970-12704 | 2270970 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2701190-10911 | 2701190 | check | 0.1 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2758026-6957 | 2758026 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3333-4149 | 3333 | route | 2.0 | last meaningful line 0.1 h ago (502/502 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-530420-22072 | 530420 | route | 1.6 | last meaningful line 0.1 h ago (430/430 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | tiles_tiles_sp_t1_20_plan | tiles_tiles_sp_t1_20_plan | plan | 0.1 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_tiles_sp_t1_21_plan | tiles_tiles_sp_t1_21_plan | plan | 0.1 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t2-295-2523563 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t2-295 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-1072220 | kv3_pv_v1n | 1_2_yosys | 1.0 | last meaningful line 0.2 h ago (323/323 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (87/87 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 10.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1254197-2007 | 1254197 | route | 0.9 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1406520-10888 | 1406520 | route | 0.8 | last meaningful line 0.1 h ago (547/547 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1486293-11647 | 1486293 | dump | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1764709-28927 | 1764709 | check | 0.6 | last meaningful line 0.5 h ago (114/114 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1813801-23569 | 1813801 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1942610-20738 | 1942610 | base.drc | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2239101-1967 | 2239101 | geo | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2401645-16497 | 2401645 | geo | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2404335-24946 | 2404335 | wirediff | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2513931-9736 | 2513931 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2593360-13818 | 2593360 | check | 0.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2612405-18325 | 2612405 | check | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2618754-6286 | 2618754 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3822305-19706 | 3822305 | route | 1.9 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-386597-19470 | 386597 | route | 1.5 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-495938-4834 | 495938 | route | 1.4 | last meaningful line 0.0 h ago (438/438 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-994287-4050 | 994287 | route | 1.1 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | pipe_2635464_15294 | pipe_2635464_15294 | grt | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | seamrev_2f291a7927 | seamrev_2f291a7927 | check | 0.6 | last meaningful line 0.5 h ago (126/126 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | seamrev_86b7dedb5d | seamrev_86b7dedb5d | check | 0.5 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_tile1_tiles_t1_20 | tiles_tile1_tiles_t1_20 | drt | 0.8 | last meaningful line 0.0 h ago (541/541 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | trk-check-1940328 | trk-check | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | trk-check-2341632 | trk-check | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | trk-geo-1822647 | trk-geo | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | trk-geo-2203499 | trk-geo | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | upbeat_almeida | upbeat_almeida | rip | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 5.8 | last meaningful line 2.3 h ago (385/1400 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 5.5 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.1 | last meaningful line 0.0 h ago (1054/1054 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.6 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.5 | overflow best 0.6092 last 0.6092 rows 32 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.3 | overflow best 0.2938 last 0.3256 rows 1425 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.6 | last meaningful line 4.5 h ago (81/81 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (71/71 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.6 | last meaningful line 4.0 h ago (85/85 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.6 | last meaningful line 3.8 h ago (85/85 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | headlep0n_facts1 | headlep0n_facts1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 10.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1560646-0-check | ot-rb-1560646-0-check | check | 0.8 | last meaningful line 0.0 h ago (3091/3091 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 1.6 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-1038076-12430 | 1038076 | route | 1.6 | last meaningful line 0.2 h ago (275/275 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-1039409-29979 | 1039409 | route | 1.6 | last meaningful line 0.1 h ago (408/408 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 1.5 | last meaningful line 0.2 h ago (270/270 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 1.4 | last meaningful line 0.2 h ago (272/272 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-1351522-32155 | 1351522 | route | 1.1 | last meaningful line 0.3 h ago (468/468 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 1.1 | last meaningful line 0.2 h ago (328/328 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 0.6 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1693777-12590 | 1693777 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 0.6 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1718450-2844 | 1718450 | check | 0.6 | last meaningful line 0.5 h ago (152/152 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1729621-25509 | 1729621 | check | 0.6 | last meaningful line 0.5 h ago (152/152 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1803511-569 | 1803511 | check | 0.5 | last meaningful line 0.3 h ago (114/114 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1820976-3108 | 1820976 | check | 0.5 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1836996-5726 | 1836996 | check | 0.4 | last meaningful line 0.3 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2131455-22838 | 2131455 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-402506-4756 | 402506 | route | 2.4 | last meaningful line 0.1 h ago (473/473 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 2.8 | last meaningful line 0.1 h ago (465/465 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M11 | kvhgiwide-probe-cl141_M11 | probe | 0.5 | last meaningful line 0.1 h ago (64/65 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M9 | kvhgiwide-probe-cl141_M9 | probe | 0.5 | last meaningful line 0.1 h ago (64/65 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl42_M11 | kvhgiwide-probe-cl42_M11 | probe | 0.4 | last meaningful line 0.1 h ago (64/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1083493-27427 | 1083493 | route | 0.9 | last meaningful line 0.1 h ago (507/507 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 0.8 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1363080-16185 | 1363080 | route | 0.7 | last meaningful line 0.3 h ago (232/232 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 0.6 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 0.6 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 0.6 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2468491-5774 | 2468491 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2474076-905 | 2474076 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2488400-21369 | 2488400 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2488436-179 | 2488436 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2493608-26740 | 2493608 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2544011-14984 | 2544011 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2575204-29834 | 2575204 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2595825-24695 | 2595825 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2652401-30872 | 2652401 | check | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2661965-32015 | 2661965 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2670112-20192 | 2670112 | pg | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2684793-23446 | 2684793 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2696361-24531 | 2696361 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-285243-11214 | 285243 | route | 1.4 | last meaningful line 0.1 h ago (284/284 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3834241-5947 | 3834241 | route | 1.7 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | deck_pin | 3.0 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_1802949_short_0e9ee978fd | so_1802949_short_0e9ee978fd | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2114602_ff_92772 | so_2114602_ff_92772 | sta | 0.3 | last meaningful line 0.1 h ago (989/989 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2114602_tt_92772 | so_2114602_tt_92772 | sta | 0.3 | last meaningful line -0.0 h ago (2672/2672 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t5_5 | tiles_tiles_a3_r03_03_t5_5 | drt | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t5_6 | tiles_tiles_a3_r03_03_t5_6 | drt | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t5_7 | tiles_tiles_a3_r03_03_t5_7 | drt | 0.2 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t6_5 | tiles_tiles_a3_r03_03_t6_5 | drt | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.9347 last 0.9347 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | ot-rb-3220179-0-check | ot-rb-3220179-0-check | check | 0.8 | last meaningful line 0.0 h ago (2988/2988 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-773504-0-check | ot-rb-773504-0-check | check | 1.2 | last meaningful line 0.1 h ago (11455/11455 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 2.0 | last meaningful line 0.1 h ago (449/449 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 1.8 | last meaningful line 0.4 h ago (414/414 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-254975-31164 | 254975 | check | 0.5 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 0.8 | last meaningful line 0.0 h ago (473/473 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2965673-6623 | 2965673 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 1.5 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3700669-17206 | 3700669 | route | 1.5 | last meaningful line 0.1 h ago (496/496 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-380605-19103 | 380605 | check | 0.5 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-4140351-9421 | 4140351 | route | 1.4 | last meaningful line 0.1 h ago (401/401 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-439098-15503 | 439098 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-673629-17377 | 673629 | route | 2.1 | last meaningful line 0.2 h ago (491/491 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-850552-3043 | 850552 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v3-2502141-ins | s2eco-dp_kv3_hgi_v3-2502141-ins | s2close_sk | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2248190_ff_83799 | so_2248190_ff_83799 | s2close_sk | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2248190_tt_83799 | so_2248190_tt_83799 | s2close_sk | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | selrange | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.7 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 8.8 | last meaningful line 0.1 h ago (969/969 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 3.6 | last meaningful line 0.5 h ago (110/110 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | ot-rb-646878-0-check | ot-rb-646878-0-check | check | 0.4 | last meaningful line 0.1 h ago (10425/10425 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1029820-16056 | 1029820 | check | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1036183-10070 | 1036183 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-279849-2024 | 279849 | route | 0.8 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 0.8 | last meaningful line 0.2 h ago (327/327 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 1.8 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 1.8 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-3916491-18647 | 3916491 | route | 1.4 | last meaningful line 0.3 h ago (263/263 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 1.3 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 1.2 | last meaningful line 0.3 h ago (271/271 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 0.6 | last meaningful line 0.3 h ago (144/144 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-624548-10378 | 624548 | check | 0.4 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-819794-27120 | 819794 | check | 0.3 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-933325-8544 | 933325 | check | 0.1 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_3a38055e05 | seamrev_3a38055e05 | check | 0.3 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_4aaa4e035f | seamrev_4aaa4e035f | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_974499_ff_15359 | so_974499_ff_15359 | sta | 0.1 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_974499_tt_15359 | so_974499_tt_15359 | sta | 0.1 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-873183-23888 | 873183 | macros_only.clip | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-169097 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177-ins | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1827381_short_5aeee1ae5e | so_1827381_short_5aeee1ae5e | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 30.8 | last meaningful line 2.3 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 11.1 | last meaningful line 0.5 h ago (23/23 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 11.9 | drt_violations best 785 last 785 rows 14 | before-window best 226404, window best 785 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
