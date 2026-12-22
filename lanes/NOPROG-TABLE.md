# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 125, 'NO-DATA': 39, 'KEEP': 15, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 15.5 | last meaningful line 15.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 15.5 | last meaningful line 15.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 10.5 | last meaningful line 10.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 16.4 | last meaningful line 16.3 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 72.1 | last meaningful line 28.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 3_3_place_gp | 0.8 | overflow best 0.1955 last 0.1955 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.8 | last meaningful line 2.0 h ago (73/73 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.8 | last meaningful line 0.3 h ago (85/85 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.0 | last meaningful line 1.5 h ago (97/97 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.6 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 58.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2887331-14171 | 2887331 | check | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2958754-18278 | 2958754 | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2997746-1473 | 2997746 | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3070485-8754 | 3070485 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3070746-4986 | 3070746 | route | 0.0 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-530420-22072 | 530420 | route | 1.9 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 7.4 |  | NO-DATA: no log found |  |
| epyc10 | tender_gould | tender_gould | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | selrange | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | selrange | 1.6 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_pv_v1n-1072220 | kv3_pv_v1n | 1_synth | 1.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.8 | last meaningful line 0.8 h ago (87/87 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | keen_sammet | keen_sammet | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 11.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1254197-2007 | 1254197 | route | 1.1 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1764709-28927 | 1764709 | check | 0.8 | last meaningful line 0.7 h ago (114/114 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1942610-20738 | 1942610 | base.drc | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2513931-9736 | 2513931 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2593360-13818 | 2593360 | check | 0.3 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2766553-20164 | 2766553 | regrid2 | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2896068-30362 | 2896068 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2917842-20171 | 2917842 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2933279-27890 | 2933279 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3001719-27710 | 3001719 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3035413-27719 | 3035413 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3038575-17899 | 3038575 | regrid | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3047105-2090 | 3047105 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3822305-19706 | 3822305 | route | 2.2 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-495938-4834 | 495938 | route | 1.6 | last meaningful line 0.1 h ago (446/446 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-994287-4050 | 994287 | route | 1.3 | last meaningful line 0.1 h ago (476/476 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | pipe_2635464_15294 | pipe_2635464_15294 | grt | 0.3 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_2f291a7927 | seamrev_2f291a7927 | check | 0.8 | last meaningful line 0.7 h ago (126/126 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | seamrev_86b7dedb5d | seamrev_86b7dedb5d | check | 0.8 | last meaningful line 0.5 h ago (126/126 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | tiles_tile1_tiles_t1_20 | tiles_tile1_tiles_t1_20 | drt | 1.1 | last meaningful line 0.0 h ago (659/659 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | trk-check-2341632 | trk-check | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | trk-check-2720317 | trk-check | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | trk-check-2806066 | trk-check | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | trk-geo-1940328 | trk-geo | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | trk-geo-2203499 | trk-geo | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 6.0 | last meaningful line 2.5 h ago (385/1402 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 5.8 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.4 | last meaningful line 0.0 h ago (1073/1073 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-2337159 | slw_su_l0 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.9 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.7 | overflow best 0.1981 last 0.1981 rows 48 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.5 | overflow best 0.2938 last 0.3218 rows 1476 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.9 | last meaningful line 4.8 h ago (81/81 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.8 | last meaningful line 1.0 h ago (71/71 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.3 h ago (99/99 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.8 | last meaningful line 4.3 h ago (85/85 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.8 | last meaningful line 4.0 h ago (85/85 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | headlep0n_facts1 | headlep0n_facts1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 10.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 1.8 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1038076-12430 | 1038076 | route | 1.8 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1039409-29979 | 1039409 | route | 1.8 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 1.7 | last meaningful line 0.3 h ago (271/271 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 1.6 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-1351522-32155 | 1351522 | route | 1.4 | last meaningful line 0.1 h ago (474/474 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 1.3 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 0.9 | last meaningful line 0.3 h ago (142/142 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1693777-12590 | 1693777 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 0.8 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1820976-3108 | 1820976 | check | 0.7 | last meaningful line 0.5 h ago (117/117 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2131455-22838 | 2131455 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2337304-7248 | 2337304 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2361768-22506 | 2361768 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 3.1 | last meaningful line 0.2 h ago (467/467 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | trk-check-2340420 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | trk-check-2345189 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | trk-check-2350347 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dtrial-grt-3173144 | dtrial-grt | grt | 0.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M11 | kvhgiwide-probe-cl141_M11 | probe | 0.7 | last meaningful line 0.1 h ago (68/69 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl141_M9 | kvhgiwide-probe-cl141_M9 | probe | 0.7 | last meaningful line 0.1 h ago (68/69 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | kvhgiwide-probe-cl42_M11 | kvhgiwide-probe-cl42_M11 | probe | 0.7 | last meaningful line 0.1 h ago (68/69 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1083493-27427 | 1083493 | route | 1.2 | last meaningful line 0.1 h ago (509/509 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 1.1 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1363080-16185 | 1363080 | route | 1.0 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 0.9 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 0.9 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 0.8 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2468491-5774 | 2468491 | check | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2652401-30872 | 2652401 | check | 0.3 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2670112-20192 | 2670112 | pg | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2826870-15361 | 2826870 | check | 0.2 | last meaningful line 0.2 h ago (106/106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2830524-19140 | 2830524 | check | 0.2 | last meaningful line 0.2 h ago (106/106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-285243-11214 | 285243 | route | 1.6 | last meaningful line 0.2 h ago (287/287 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3128228-12895 | 3128228 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3159216-24162 | 3159216 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3176171-3003 | 3176171 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3179546-29220 | 3179546 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3834241-5947 | 3834241 | route | 1.9 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | shorts | 3.2 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 0.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 0.3 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2114602_short_eba689b6b4 | so_2114602_short_eba689b6b4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_DIE-S81_tiles_notrack_t540_plan | tiles_DIE-S81_tiles_notrack_t540_plan | plan | 0.2 | last meaningful line 0.0 h ago (1050/1050 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t5_5 | tiles_tiles_a3_r03_03_t5_5 | drt | 0.4 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t5_6 | tiles_tiles_a3_r03_03_t5_6 | drt | 0.4 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t5_7 | tiles_tiles_a3_r03_03_t5_7 | drt | 0.4 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_tiles_a3_r03_03_t6_5 | tiles_tiles_a3_r03_03_t6_5 | drt | 0.4 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | trk-check-3117453 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | trk-check-3122567 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | trk-check-3144490 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | trk-check-3179571 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.6913 last 0.6913 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | ot-rb-3220179-2-check_digest | ot-rb-3220179-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3768098-0-check | ot-rb-3768098-0-check | check | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-773504-0-check | ot-rb-773504-0-check | check | 1.5 | last meaningful line 0.0 h ago (11523/11524 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 2.3 | last meaningful line 0.1 h ago (455/455 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 2.0 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 1.1 | last meaningful line 0.2 h ago (481/481 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3397671-23919 | 3397671 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 1.8 | last meaningful line 0.1 h ago (452/452 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-3700669-17206 | 3700669 | route | 1.7 | last meaningful line 0.2 h ago (498/498 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-3731003-30167 | 3731003 | check | 0.1 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-380605-19103 | 380605 | check | 0.8 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-4140351-9421 | 4140351 | route | 1.7 | last meaningful line 0.1 h ago (446/446 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-439098-15503 | 439098 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-58194-12173 | 58194 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 2.3 | last meaningful line 0.1 h ago (495/495 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v3-2502141-ins | s2eco-dp_kv3_hgi_v3-2502141-ins | s2close_sk | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2248190_ff_83799 | so_2248190_ff_83799 | s2close_sk | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2248190_tt_83799 | so_2248190_tt_83799 | s2close_sk | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 1.5 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 1_2_yosys | 2.4 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 1_2_yosys | 2.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 9.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 3.9 | last meaningful line 0.8 h ago (110/110 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | ot-rb-646878-0-check | ot-rb-646878-0-check | check | 0.7 | last meaningful line 0.2 h ago (10427/10427 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1029820-16056 | 1029820 | check | 0.3 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1183942-21916 | 1183942 | check | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-279849-2024 | 279849 | route | 1.1 | last meaningful line 0.3 h ago (276/276 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 1.0 | last meaningful line 0.1 h ago (479/479 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 2.0 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 2.0 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3916491-18647 | 3916491 | route | 1.6 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 1.5 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 1.4 | last meaningful line 0.3 h ago (272/272 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 0.9 | last meaningful line 0.3 h ago (145/145 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-624548-10378 | 624548 | check | 0.7 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-819794-27120 | 819794 | check | 0.5 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-933325-8544 | 933325 | check | 0.4 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_3a38055e05 | seamrev_3a38055e05 | check | 0.5 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | seamrev_4aaa4e035f | seamrev_4aaa4e035f | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_974499_ff_15359 | so_974499_ff_15359 | sta | 0.4 | last meaningful line 0.0 h ago (1191/1191 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_974499_tt_15359 | so_974499_tt_15359 | sta | 0.4 | last meaningful line 0.0 h ago (1335/1335 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | trk-check-1355124 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | trk-check-1367368 | trk-check | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-873183-23888 | 873183 | macros_only.clip | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-169097 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177-ins | s2eco-dp_col_h9_r1__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659 | s2eco-dp_col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 31.0 | last meaningful line 2.5 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 11.3 | last meaningful line 0.8 h ago (23/23 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 12.1 | drt_violations best 785 last 785 rows 14 | before-window best 226404, window best 785 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
