# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 08:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 158, 'NO-DATA': 25, 'KEEP': 16, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 18.2 | last meaningful line 18.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 18.2 | last meaningful line 18.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 74.8 | last meaningful line 28.8 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (400/401 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.5 | last meaningful line 3.0 h ago (85/85 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 5.8 | last meaningful line 1.0 h ago (392/1405 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 61.2 |  | NO-DATA: no log found |  |
| epyc10 | m11hi-dpl10-dflt | m11hi-dpl10-dflt | otrun | 1.1 | repair_Violations best 50104 last 50104 rows 49 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-dia160 | m11hi-dpl10-dia160 | otrun | 1.1 | last meaningful line 0.8 h ago (100/100 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-diawin | m11hi-dpl10-diawin | 3_5_place_dp | 1.1 | last meaningful line 0.8 h ago (97/97 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | m11hi-gp01 | m11hi-gp01 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (603/603 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2406130-2-check_digest | ot-rb-2406130-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2671437-0-check | ot-rb-2671437-0-check | check | 0.7 | last meaningful line 0.1 h ago (11298/11298 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1629347-5129 | 1629347 | route | 1.3 | last meaningful line 0.1 h ago (404/404 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-3724613-28661 | 3724613 | diag | 0.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbx_q10__cl89936551-3417603-ins | s2eco-dp_cbx_q10 | drv | 0.3 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3821398-ins | s2eco-dp_kv3_pc | s2close.queue | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 10.2 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_172575d016 | seamrev_172575d016 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | seamrev_2168913bfd | seamrev_2168913bfd | check | 0.6 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | seamrev_47e4516c24 | seamrev_47e4516c24 | check | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_6501f53710 | seamrev_6501f53710 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_663bfda0d9 | seamrev_663bfda0d9 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | seamrev_68002fc489 | seamrev_68002fc489 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_8c6a2a38af | seamrev_8c6a2a38af | check | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_8d4377b12e | seamrev_8d4377b12e | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_ba5f31f9fa | seamrev_ba5f31f9fa | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2188803_ff_40366 | so_2188803_ff_40366 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2188803_tt_40366 | so_2188803_tt_40366 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2319247_ff_31704 | so_2319247_ff_31704 | sta | 0.9 | last meaningful line 0.2 h ago (38741/38741 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | so_2319247_tt_31704 | so_2319247_tt_31704 | sta | 0.9 | last meaningful line 0.2 h ago (38757/38757 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (442/442 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (87/87 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.5 | last meaningful line 2.8 h ago (71/71 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | gallant_shockley | gallant_shockley | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | great_pike | great_pike | rip | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 13.9 |  | NO-DATA: no log found |  |
| epyc13 | m11hi-gp01-pvso_t2 | m11hi-gp01-pvso_t2 | 3_3_place_gp | 0.4 | overflow best 0.6905 last 0.6905 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | otc-2069107-26430 | 2069107 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2170432-16706 | 2170432 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3255546-24927 | 3255546 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3281283-777 | 3281283 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3309177-9253 | 3309177 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3426235-14543 | 3426235 | regrid2 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3456230-23895 | 3456230 | core_qfd_dv_s5_sc2_leaf | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-4155495 | s2eco-sle_su_l0 | route | 1.7 | last meaningful line 0.2 h ago (458/458 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-2777511-ins | s2eco-slw_su_l0 | drv | 0.5 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | seamrev_024e8c54b3 | seamrev_024e8c54b3 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | seamrev_107448742c | seamrev_107448742c | check | 0.5 | last meaningful line 0.4 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | seamrev_479a5af4c1 | seamrev_479a5af4c1 | check | 0.3 | last meaningful line 0.2 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_4c29dee752 | seamrev_4c29dee752 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_4ed07b24f4 | seamrev_4ed07b24f4 | check | 0.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_5c9004dca8 | seamrev_5c9004dca8 | check | 0.5 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | seamrev_614043a9d4 | seamrev_614043a9d4 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_786a0a4dc8 | seamrev_786a0a4dc8 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | seamrev_87c7c9f2f6 | seamrev_87c7c9f2f6 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_a19bfe6f7c | seamrev_a19bfe6f7c | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_abea1e381d | seamrev_abea1e381d | check | 0.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_ad40d12e5c | seamrev_ad40d12e5c | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | seamrev_c4fd0f7337 | seamrev_c4fd0f7337 | check | 0.3 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_d12d3c06de | seamrev_d12d3c06de | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | seamrev_dda1e9d902 | seamrev_dda1e9d902 | check | 0.5 | last meaningful line 0.4 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | seamrev_f1a850ad30 | seamrev_f1a850ad30 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_206472_ff_6106 | so_206472_ff_6106 | s2close_sk | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_206472_tt_6106 | so_206472_tt_6106 | s2close_sk | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_863616_ff_66984 | so_863616_ff_66984 | sta | 1.5 | last meaningful line 0.4 h ago (73131/73131 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_863616_tt_66984 | so_863616_tt_66984 | sta | 1.5 | last meaningful line 0.4 h ago (73196/73196 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-52402 | hd_lep0N | 3_3_place_gp | 0.7 | overflow best 0.5024 last 0.5024 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-hd_lep0N-60316 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.4941 last 0.4941 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-3022272 | slw_su_l0 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (336/337 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.5 | last meaningful line 1.8 h ago (87/87 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.6 | last meaningful line 3.8 h ago (71/71 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.6 | last meaningful line 3.0 h ago (99/99 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.6 | last meaningful line 2.8 h ago (87/87 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 13.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 4.5 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 4.4 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 4.1 | last meaningful line 0.2 h ago (494/494 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 3.6 | last meaningful line 0.2 h ago (411/411 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 3.6 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | seamrev_1c94ccb057 | seamrev_1c94ccb057 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_3204a9ab4b | seamrev_3204a9ab4b | check | 0.6 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_347c72db04 | seamrev_347c72db04 | check | 0.9 | last meaningful line 0.8 h ago (122/122 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | seamrev_48b79e02fd | seamrev_48b79e02fd | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_64e4bd451a | seamrev_64e4bd451a | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_6ae9fc1e0d | seamrev_6ae9fc1e0d | regrid2 | 0.6 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_6f1d7ae239 | seamrev_6f1d7ae239 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_80a3bb8438 | seamrev_80a3bb8438 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_8f3afa8c20 | seamrev_8f3afa8c20 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_99a4fa367d | seamrev_99a4fa367d | check | 0.1 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_a441790627 | seamrev_a441790627 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_a6faa12511 | seamrev_a6faa12511 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_a7bf08940d | seamrev_a7bf08940d | check | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_a9081142e4 | seamrev_a9081142e4 | check | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_a99f50d9ff | seamrev_a99f50d9ff | check | 0.1 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_aa862efa8a | seamrev_aa862efa8a | regrid2 | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_c5266b80e8 | seamrev_c5266b80e8 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_3230718_ff_3653 | so_3230718_ff_3653 | sta | 1.8 | last meaningful line -0.0 h ago (36009/36009 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_3230718_tt_3653 | so_3230718_tt_3653 | sta | 1.8 | last meaningful line -0.0 h ago (43839/43839 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_328310_short_f0a5a3d8c5 | so_328310_short_f0a5a3d8c5 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_367165_ff_49214 | so_367165_ff_49214 | sta | 0.3 | last meaningful line 0.0 h ago (1161/1161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_367165_tt_49214 | so_367165_tt_49214 | sta | 0.3 | last meaningful line 0.0 h ago (1185/1185 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 3.8 | last meaningful line 0.4 h ago (482/482 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 3.6 | last meaningful line 0.4 h ago (428/428 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 3.6 | last meaningful line 0.2 h ago (421/421 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 3.6 | last meaningful line 0.2 h ago (411/411 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-3507890-4759 | 3507890 | drt3 | 0.5 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3509851-7792 | 3509851 | drt3 | 0.5 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-406922-9049 | 406922 | m13chk | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-617458-26111 | 617458 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | pipe_real1_t18_1 | pipe_real1_t18_1 | drt | 0.5 | last meaningful line 0.0 h ago (593/593 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 3.0 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 3.0 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | seamrev_2d1db8aa3e | seamrev_2d1db8aa3e | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_499f3ac857 | seamrev_499f3ac857 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_6fe7eab748 | seamrev_6fe7eab748 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_7f3f7d2cd0 | seamrev_7f3f7d2cd0 | check | 0.6 | last meaningful line 0.5 h ago (164/164 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_8d578d9397 | seamrev_8d578d9397 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_9454912182 | seamrev_9454912182 | check | 0.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_af10ff7b82 | seamrev_af10ff7b82 | check | 0.6 | last meaningful line 0.5 h ago (163/163 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_fc489944b6 | seamrev_fc489944b6 | check | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t3_14 | tiles_chain_tiles_t3_14 | drt | 1.4 | last meaningful line 0.0 h ago (575/575 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t3_2 | tiles_chain_tiles_t3_2 | drt | 1.4 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t4_20 | tiles_chain_tiles_t4_20 | drt | 1.4 | last meaningful line 0.0 h ago (511/511 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 4.9 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-2383746-0-check | ot-rb-2383746-0-check | check | 1.5 | last meaningful line 0.1 h ago (6176/6176 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1557624-17880 | 1557624 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1662726-7838 | 1662726 | netdiff2.json | 1.9 | last meaningful line 0.9 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 4.8 | last meaningful line 0.4 h ago (473/473 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | otc-2676898-2039 | 2676898 | truth | 1.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 3.8 | last meaningful line 0.2 h ago (550/550 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 4.5 | last meaningful line 0.2 h ago (513/513 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | pensive_bohr | pensive_bohr | s0 | 0.3 | last meaningful line 0.1 h ago (5993/5993 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | pipe_real1_t15_1 | pipe_real1_t15_1 | drt | 0.5 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | pipe_real1_t20_1 | pipe_real1_t20_1 | drt | 0.5 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_101d2f4fa6 | seamrev_101d2f4fa6 | check | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_1ead996146 | seamrev_1ead996146 | check | 0.6 | last meaningful line 0.6 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | seamrev_231c4a027e | seamrev_231c4a027e | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | seamrev_2ea8e00f4b | seamrev_2ea8e00f4b | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_37970a5094 | seamrev_37970a5094 | check | 0.8 | last meaningful line 0.8 h ago (117/117 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | seamrev_4418f4cd96 | seamrev_4418f4cd96 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_59aec192b2 | seamrev_59aec192b2 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_5d6d4ea98d | seamrev_5d6d4ea98d | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_74a7d55ddf | seamrev_74a7d55ddf | check | 0.1 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_84717a7241 | seamrev_84717a7241 | check | 0.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_86fa7cda7d | seamrev_86fa7cda7d | check | 0.1 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_a54c08168c | seamrev_a54c08168c | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_cdba292da4 | seamrev_cdba292da4 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_e98e41ff77 | seamrev_e98e41ff77 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_218019_short_f2ffd03484 | so_218019_short_f2ffd03484 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2248190_pg_83799 | so_2248190_pg_83799 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2758187_short_f3f45e00ec | so_2758187_short_f3f45e00ec | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3417166_ff_14369 | so_3417166_ff_14369 | sta | 0.8 | last meaningful line 0.2 h ago (1593/1593 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_3417166_tt_14369 | so_3417166_tt_14369 | sta | 0.8 | last meaningful line 0.2 h ago (1754/1754 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 4.3 | last meaningful line 4.3 h ago (6/6 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | admiring_shamir | admiring_shamir | z9 | 0.9 | last meaningful line 0.2 h ago (10431/10431 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 4_1_cts | 5.2 | last meaningful line 0.0 h ago (7274/7274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 4.9 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2160689-6926 | 2160689 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2671768-16960 | 2671768 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-279849-2024 | 279849 | route | 3.8 | last meaningful line 0.2 h ago (465/465 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 3.8 | last meaningful line 0.6 h ago (495/495 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 4.3 | last meaningful line 0.4 h ago (463/463 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 4.2 | last meaningful line 0.2 h ago (470/470 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 3.6 | last meaningful line 0.2 h ago (421/421 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_1779eaaca5 | seamrev_1779eaaca5 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_4dc6f5cc64 | seamrev_4dc6f5cc64 | check | 0.6 | last meaningful line 0.5 h ago (164/164 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_7e831824a3 | seamrev_7e831824a3 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_88b6ea27b3 | seamrev_88b6ea27b3 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_9faa0c958c | seamrev_9faa0c958c | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_add2f93273 | seamrev_add2f93273 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | seamrev_b9f766d17f | seamrev_b9f766d17f | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_c9b8de9150 | seamrev_c9b8de9150 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_d3029ebf34 | seamrev_d3029ebf34 | check | 0.6 | last meaningful line 0.5 h ago (164/164 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_e4487a392e | seamrev_e4487a392e | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_e983900a1c | seamrev_e983900a1c | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_ec117bc553 | seamrev_ec117bc553 | check | 1.3 | last meaningful line 1.2 h ago (121/121 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1532921-29571 | 1532921 | merged.clip | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3433530-4406 | 3433530 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-3842714 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177 | s2eco-dp_col_h9_r1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2606910-15224 | 2606910 | otrun | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3779609 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-phy_bridge__8_12-2121917 | phy_bridge__8_12 | 5_1_grt | 1.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 8.5 | drt_violations best 18332 last 18332 rows 3 | before-window best 197275, window best 18332 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 7.1 | last meaningful line 0.1 h ago (1272/1272 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 14.9 | drt_violations best 776 last 776 rows 16 | before-window best 46083, window best 776 | PROGRESS: drt_violations improved 98.3 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
