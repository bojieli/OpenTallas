# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 08:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 140, 'NO-DATA': 19, 'KEEP': 12, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 17.7 | last meaningful line 17.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 17.6 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 17.7 | last meaningful line 17.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 17.6 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 74.3 | last meaningful line 28.8 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (396/397 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.0 | last meaningful line 2.5 h ago (85/85 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 5.3 | last meaningful line 0.5 h ago (392/1401 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | ecstatic_bouman | ecstatic_bouman | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 60.7 |  | NO-DATA: no log found |  |
| epyc10 | m11hi-dpl10-dflt | m11hi-dpl10-dflt | 3_5_place_dp | 0.6 | repair_Violations best 94851 last 94851 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | m11hi-dpl10-dia160 | m11hi-dpl10-dia160 | otrun | 0.6 | last meaningful line 0.3 h ago (100/100 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-diawin | m11hi-dpl10-diawin | 3_5_place_dp | 0.6 | last meaningful line 0.3 h ago (97/97 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | m11hi-gp01 | m11hi-gp01 | 3_3_place_gp | 0.6 | overflow best 0.2109 last 0.2109 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | ot-rb-1623055-0-digest | ot-rb-1623055-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2406130-0-check | ot-rb-2406130-0-check | check | 0.4 | last meaningful line 0.0 h ago (4209/4209 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | ot-rb-2671437-0-check | ot-rb-2671437-0-check | check | 0.2 | last meaningful line 0.0 h ago (11175/11175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1629347-5129 | 1629347 | route | 0.8 | last meaningful line 0.2 h ago (396/396 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2034802-6378 | 2034802 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-2680488-32746 | 2680488 | drc_truth | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2947737-29394 | 2947737 | check | 0.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 9.7 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_0135521b19 | seamrev_0135521b19 | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_172575d016 | seamrev_172575d016 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_1db3566033 | seamrev_1db3566033 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_2168913bfd | seamrev_2168913bfd | check | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_4ee2fcae1d | seamrev_4ee2fcae1d | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_663bfda0d9 | seamrev_663bfda0d9 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_82d2dd9401 | seamrev_82d2dd9401 | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_8d4377b12e | seamrev_8d4377b12e | check | 0.3 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_fd831fed05 | seamrev_fd831fed05 | check | 0.2 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_ff9d2f97bb | seamrev_ff9d2f97bb | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2188803_ff_40366 | so_2188803_ff_40366 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_2188803_tt_40366 | so_2188803_tt_40366 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_2319247_ff_31704 | so_2319247_ff_31704 | sta | 0.4 | last meaningful line 0.1 h ago (3022/3022 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_2319247_tt_31704 | so_2319247_tt_31704 | sta | 0.4 | last meaningful line 0.1 h ago (3038/3038 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_2376879_short_19bd416723 | so_2376879_short_19bd416723 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-52402 | hd_lep0N | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-60316 | hd_lep0N | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-3022272 | slw_su_l0 | 5_2_route | 1.5 | last meaningful line 0.2 h ago (330/331 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.0 | last meaningful line 1.3 h ago (87/87 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.1 | last meaningful line 3.3 h ago (71/71 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.1 | last meaningful line 2.5 h ago (99/99 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.1 | last meaningful line 2.3 h ago (87/87 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 12.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 4.1 | last meaningful line 0.1 h ago (479/479 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 4.0 | last meaningful line 0.0 h ago (462/462 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 3.9 | last meaningful line 0.2 h ago (466/466 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 3.6 | last meaningful line 0.2 h ago (490/490 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 3.1 | last meaningful line 0.2 h ago (407/407 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 3.1 | last meaningful line 0.2 h ago (408/408 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-3407788-4568 | 3407788 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_0753962264 | seamrev_0753962264 | check | 0.2 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_14c4068716 | seamrev_14c4068716 | check | 0.2 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_191ec89da4 | seamrev_191ec89da4 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_3204a9ab4b | seamrev_3204a9ab4b | check | 0.1 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_347c72db04 | seamrev_347c72db04 | check | 0.4 | last meaningful line 0.3 h ago (122/122 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_4bfad20fcf | seamrev_4bfad20fcf | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_5bbeb3664a | seamrev_5bbeb3664a | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_6ae9fc1e0d | seamrev_6ae9fc1e0d | check | 0.1 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_794d14bd8f | seamrev_794d14bd8f | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_973020afba | seamrev_973020afba | check | 0.4 | last meaningful line 0.4 h ago (116/116 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_a221565c55 | seamrev_a221565c55 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3230718_ff_3653 | so_3230718_ff_3653 | sta | 1.3 | last meaningful line 0.2 h ago (2922/2922 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_3230718_tt_3653 | so_3230718_tt_3653 | sta | 1.3 | last meaningful line 0.2 h ago (3510/3510 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 3.3 | last meaningful line 1.0 h ago (480/480 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 3.1 | last meaningful line 0.6 h ago (426/426 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 3.1 | last meaningful line 0.2 h ago (419/419 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 3.1 | last meaningful line 0.4 h ago (409/409 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-2652401-30872 | 2652401 | check | 2.5 | last meaningful line 2.5 h ago (120/120 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3166355-17388 | 3166355 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3277163-8424 | 3277163 | g | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3383845-24140 | 3383845 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3501053-6943 | 3501053 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3507890-4759 | 3507890 | drt3 | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3509851-7792 | 3509851 | drt3 | 0.0 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3571459-29057 | 3571459 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 2.5 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 2.5 | last meaningful line 0.2 h ago (267/267 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | seamrev_34b38d5bf5 | seamrev_34b38d5bf5 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_42f8c27388 | seamrev_42f8c27388 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_48760d1c72 | seamrev_48760d1c72 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_65765dd639 | seamrev_65765dd639 | check | 0.7 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | seamrev_7d21015bba | seamrev_7d21015bba | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_7f3f7d2cd0 | seamrev_7f3f7d2cd0 | check | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_807b34aed7 | seamrev_807b34aed7 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_a2e19e429f | seamrev_a2e19e429f | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_af10ff7b82 | seamrev_af10ff7b82 | check | 0.1 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_bd152214e2 | seamrev_bd152214e2 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_d1c513a707 | seamrev_d1c513a707 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_fc489944b6 | seamrev_fc489944b6 | check | 0.7 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_plan | tiles_chain_tiles_plan | plan | 1.3 | last meaningful line 0.0 h ago (870/870 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t0_20 | tiles_chain_tiles_t0_20 | drt | 0.9 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t2_10 | tiles_chain_tiles_t2_10 | drt | 0.9 | last meaningful line 0.0 h ago (699/699 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t3_14 | tiles_chain_tiles_t3_14 | drt | 0.9 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t3_2 | tiles_chain_tiles_t3_2 | drt | 0.9 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t4_20 | tiles_chain_tiles_t4_20 | drt | 0.9 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | trk-check-254623 | trk-check | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 4.4 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-1827490-2-check_digest | ot-rb-1827490-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-2383746-0-check | ot-rb-2383746-0-check | check | 1.0 | last meaningful line 0.0 h ago (6168/6168 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | ot-rb-2758187-0-digest | ot-rb-2758187-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1557624-17880 | 1557624 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1662726-7838 | 1662726 | netdiff2.json | 1.4 | last meaningful line 1.4 h ago (4/4 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 4.3 | last meaningful line 0.4 h ago (471/471 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-2676898-2039 | 2676898 | truth | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 3.3 | last meaningful line 0.1 h ago (548/548 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 4.0 | last meaningful line 0.2 h ago (509/509 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | otc-3665199-19274 | 3665199 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3704676-21461 | 3704676 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3916447-10844 | 3916447 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3973787-14048 | 3973787 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_036bdbd7f0 | seamrev_036bdbd7f0 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_0753962264 | seamrev_0753962264 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_0f3800c6b2 | seamrev_0f3800c6b2 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_1ead996146 | seamrev_1ead996146 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_231c4a027e | seamrev_231c4a027e | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_2d1db8aa3e | seamrev_2d1db8aa3e | check | 0.2 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_37970a5094 | seamrev_37970a5094 | check | 0.3 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_4f4e610f22 | seamrev_4f4e610f22 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_5bdda227b0 | seamrev_5bdda227b0 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_61136c47a7 | seamrev_61136c47a7 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_8394de612f | seamrev_8394de612f | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_8462ca058d | seamrev_8462ca058d | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_8f767e732d | seamrev_8f767e732d | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_9512f2bd41 | seamrev_9512f2bd41 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_bc251c52d8 | seamrev_bc251c52d8 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_e9a52fdc47 | seamrev_e9a52fdc47 | regrid2 | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_f6ff10e4e3 | seamrev_f6ff10e4e3 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2248190_pg_83799 | so_2248190_pg_83799 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3417166_ff_14369 | so_3417166_ff_14369 | sta | 0.3 | last meaningful line 0.1 h ago (666/666 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3417166_tt_14369 | so_3417166_tt_14369 | sta | 0.3 | last meaningful line 0.1 h ago (686/686 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 3.8 | last meaningful line 3.8 h ago (6/6 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | admiring_shamir | admiring_shamir | z9 | 0.4 | last meaningful line 0.1 h ago (10427/10427 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 4.4 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2064503-13796 | 2064503 | check | 0.1 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-279849-2024 | 279849 | route | 3.3 | last meaningful line 0.1 h ago (424/424 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 3.3 | last meaningful line 0.1 h ago (495/495 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 3.8 | last meaningful line 0.2 h ago (461/461 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 3.7 | last meaningful line 0.2 h ago (466/466 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 3.1 | last meaningful line 0.2 h ago (419/419 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-760407-5966 | 760407 | base.drc | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_1158698b44 | seamrev_1158698b44 | check | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_1299d0a714 | seamrev_1299d0a714 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_1779eaaca5 | seamrev_1779eaaca5 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_3646eb9126 | seamrev_3646eb9126 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | seamrev_4dc6f5cc64 | seamrev_4dc6f5cc64 | check | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_5bdda227b0 | seamrev_5bdda227b0 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_5c68a56ef8 | seamrev_5c68a56ef8 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_5db3125747 | seamrev_5db3125747 | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_61136c47a7 | seamrev_61136c47a7 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_add2f93273 | seamrev_add2f93273 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_d3029ebf34 | seamrev_d3029ebf34 | check | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_d72dba2eff | seamrev_d72dba2eff | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_ec117bc553 | seamrev_ec117bc553 | check | 0.8 | last meaningful line 0.7 h ago (121/121 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_2063515_ff_94844 | so_2063515_ff_94844 | sta | 0.1 | last meaningful line 0.0 h ago (358/358 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2063515_tt_94844 | so_2063515_tt_94844 | sta | 0.1 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2925739-27084 | 2925739 | g | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3779609 | s2eco-dp_col_h10_r0_p1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-phy_bridge__8_12-2121917 | phy_bridge__8_12 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 8.0 | drt_violations best 33177 last 33177 rows 2 | before-window best 197275, window best 33177 | PROGRESS: drt_violations improved 83.2 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.6 | last meaningful line 0.0 h ago (1240/1240 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 14.4 | drt_violations best 776 last 776 rows 16 | before-window best 57590, window best 776 | PROGRESS: drt_violations improved 98.7 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
