# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 155, 'NO-DATA': 20, 'KEEP': 16, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 18.5 | last meaningful line 18.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 18.5 | last meaningful line 18.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 75.1 | last meaningful line 28.8 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 3.8 | last meaningful line 0.3 h ago (402/403 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-phy_bridge__8_12-2121917 | phy_bridge__8_12 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (306/1321 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.8 | last meaningful line 3.3 h ago (85/85 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 6.0 | last meaningful line 1.3 h ago (392/1407 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 61.4 |  | NO-DATA: no log found |  |
| epyc10 | m11hi-dpl10-dflt | m11hi-dpl10-dflt | 3_5_place_dp | 1.4 | repair_Violations best 40710 last 40710 rows 64 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-dia160 | m11hi-dpl10-dia160 | otrun | 1.4 | last meaningful line 1.0 h ago (100/100 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-diawin | m11hi-dpl10-diawin | 3_5_place_dp | 1.4 | last meaningful line 1.0 h ago (97/97 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | m11hi-gp01 | m11hi-gp01 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-2671437-0-check | ot-rb-2671437-0-check | check | 0.9 | last meaningful line 0.0 h ago (11304/11304 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-12352-18926 | 12352 | abs | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1629347-5129 | 1629347 | route | 1.6 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-4138985-16999 | 4138985 | ctree_ta_FF | 0.1 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-9862-23038 | 9862 | check | 0.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbx_q10__cl89936551-3417603 | s2eco-dp_cbx_q10 | route | 0.2 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3821398-ins | s2eco-dp_kv3_pc | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 10.4 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_2168913bfd | seamrev_2168913bfd | check | 0.8 | last meaningful line 0.7 h ago (120/120 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_3483c384fa | seamrev_3483c384fa | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_3cfbcfc31e | seamrev_3cfbcfc31e | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_47e4516c24 | seamrev_47e4516c24 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | seamrev_659ae32eb3 | seamrev_659ae32eb3 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_68002fc489 | seamrev_68002fc489 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_ba5f31f9fa | seamrev_ba5f31f9fa | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_bc87f45065 | seamrev_bc87f45065 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_dc078db479 | seamrev_dc078db479 | check | 0.0 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_12332_ff_91331 | so_12332_ff_91331 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_12332_tt_91331 | so_12332_tt_91331 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2188803_ff_40366 | so_2188803_ff_40366 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2188803_tt_40366 | so_2188803_tt_40366 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2319247_short_0ef759332d | so_2319247_short_0ef759332d | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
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
| epyc14 | dpkit-hd_lep0N-52402 | hd_lep0N | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-60316 | hd_lep0N | 3_3_place_gp | 0.9 | overflow best 0.1853 last 0.1853 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-3022272 | slw_su_l0 | 5_2_route | 2.2 | drt_violations best 34118 last 34118 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.7 | last meaningful line 2.0 h ago (87/87 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.8 | last meaningful line 4.0 h ago (71/71 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.9 | last meaningful line 3.3 h ago (99/99 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.9 | last meaningful line 3.0 h ago (87/87 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 13.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 4.7 | last meaningful line 0.3 h ago (468/468 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 4.6 | last meaningful line 0.2 h ago (472/472 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 4.3 | last meaningful line 0.1 h ago (496/496 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 3.9 | last meaningful line 0.2 h ago (413/413 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 3.8 | last meaningful line 0.1 h ago (414/414 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | seamrev_1c94ccb057 | seamrev_1c94ccb057 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_347c72db04 | seamrev_347c72db04 | check | 1.2 | last meaningful line 1.0 h ago (122/122 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | seamrev_35e1eab6d7 | seamrev_35e1eab6d7 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_3b88bfb06a | seamrev_3b88bfb06a | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_48b79e02fd | seamrev_48b79e02fd | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_64e4bd451a | seamrev_64e4bd451a | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_6ae9fc1e0d | seamrev_6ae9fc1e0d | check | 0.8 | last meaningful line 0.7 h ago (117/117 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | seamrev_6f1d7ae239 | seamrev_6f1d7ae239 | check | 0.3 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_80a3bb8438 | seamrev_80a3bb8438 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_87dbbe9755 | seamrev_87dbbe9755 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_8f3afa8c20 | seamrev_8f3afa8c20 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_a441790627 | seamrev_a441790627 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_a99f50d9ff | seamrev_a99f50d9ff | check | 0.4 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_aa862efa8a | seamrev_aa862efa8a | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_f7b3ccc49a | seamrev_f7b3ccc49a | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3230718_ff_3653 | so_3230718_ff_3653 | sta | 2.0 | last meaningful line 0.1 h ago (137095/137095 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | so_3230718_tt_3653 | so_3230718_tt_3653 | sta | 2.0 | last meaningful line 0.1 h ago (137683/137683 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | so_367165_short_9d13c03eed | so_367165_short_9d13c03eed | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_794686_ff_51822 | so_794686_ff_51822 | sta | 0.1 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_794686_tt_51822 | so_794686_tt_51822 | sta | 0.1 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1093742-6478 | 1093742 | otrun7 | 0.1 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 4.1 | last meaningful line 0.2 h ago (484/484 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 3.9 | last meaningful line 0.1 h ago (430/430 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 3.9 | last meaningful line 0.4 h ago (421/421 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 3.8 | last meaningful line 0.4 h ago (411/411 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-3507890-4759 | 3507890 | drt3 | 0.8 | last meaningful line 0.1 h ago (441/441 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | pipe_res_t4_1 | pipe_res_t4_1 | drt2 | 0.1 | last meaningful line 0.0 h ago (522/522 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 3.3 | last meaningful line 0.3 h ago (389/389 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 3.3 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | seamrev_2d1db8aa3e | seamrev_2d1db8aa3e | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_499f3ac857 | seamrev_499f3ac857 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_6fe7eab748 | seamrev_6fe7eab748 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_7f3f7d2cd0 | seamrev_7f3f7d2cd0 | check | 0.8 | last meaningful line 0.8 h ago (164/164 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | seamrev_8d578d9397 | seamrev_8d578d9397 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_9454912182 | seamrev_9454912182 | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_af10ff7b82 | seamrev_af10ff7b82 | check | 0.8 | last meaningful line 0.8 h ago (163/163 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | seamrev_fc489944b6 | seamrev_fc489944b6 | check | 0.6 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t3_14 | tiles_chain_tiles_t3_14 | drt | 1.6 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t3_2 | tiles_chain_tiles_t3_2 | drt | 1.6 | last meaningful line 0.0 h ago (939/939 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | tiles_chain_tiles_t4_20 | tiles_chain_tiles_t4_20 | drt | 1.6 | last meaningful line 0.0 h ago (768/768 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.1 | last meaningful line 0.2 h ago (195/195 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | ot-rb-2383746-0-check | ot-rb-2383746-0-check | check | 1.7 | last meaningful line 0.1 h ago (6180/6180 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-1662726-7838 | 1662726 | netdiff2.json | 2.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 5.0 | last meaningful line 0.2 h ago (475/475 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 4.1 | last meaningful line 0.1 h ago (554/554 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-752549-22861 | 752549 | route | 0.2 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-842272-18128 | 842272 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | pensive_bohr | pensive_bohr | s0 | 0.5 | last meaningful line 0.0 h ago (6001/6001 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-840432-ins | s2eco-dp_cbf_q01_s2-840432-ins | s2close.queue | 0.1 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_101d2f4fa6 | seamrev_101d2f4fa6 | check | 0.3 | last meaningful line 0.3 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_1ead996146 | seamrev_1ead996146 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | seamrev_231c4a027e | seamrev_231c4a027e | regrid2 | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | seamrev_33486222a6 | seamrev_33486222a6 | check | 0.2 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_4418f4cd96 | seamrev_4418f4cd96 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_59aec192b2 | seamrev_59aec192b2 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_5d6d4ea98d | seamrev_5d6d4ea98d | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_84717a7241 | seamrev_84717a7241 | check | 0.4 | last meaningful line 0.3 h ago (114/114 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_86fa7cda7d | seamrev_86fa7cda7d | check | 0.4 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_a54c08168c | seamrev_a54c08168c | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_cdba292da4 | seamrev_cdba292da4 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_e9378a40b8 | seamrev_e9378a40b8 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1020395_ff_50647 | so_1020395_ff_50647 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1020395_tt_50647 | so_1020395_tt_50647 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2248190_pg_83799 | so_2248190_pg_83799 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 4.5 | last meaningful line 4.5 h ago (6/6 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | admiring_shamir | admiring_shamir | z9 | 1.1 | last meaningful line 0.1 h ago (10435/10435 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 5.2 | last meaningful line 1.0 h ago (50/50 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2160689-6926 | 2160689 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-279849-2024 | 279849 | route | 4.1 | last meaningful line 0.1 h ago (469/469 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 4.0 | last meaningful line 0.2 h ago (497/497 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 4.5 | last meaningful line 0.2 h ago (465/465 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 4.4 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 3.9 | last meaningful line 0.4 h ago (421/421 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_479f382cd3 | seamrev_479f382cd3 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_8220c1a34c | seamrev_8220c1a34c | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_88b6ea27b3 | seamrev_88b6ea27b3 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_9faa0c958c | seamrev_9faa0c958c | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_ab76355c86 | seamrev_ab76355c86 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_b9f766d17f | seamrev_b9f766d17f | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_e4487a392e | seamrev_e4487a392e | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_e983900a1c | seamrev_e983900a1c | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_ec117bc553 | seamrev_ec117bc553 | check | 1.5 | last meaningful line 1.5 h ago (121/121 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | so_2829489_ff_88027 | so_2829489_ff_88027 | sta | 0.1 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2829489_tt_88027 | so_2829489_tt_88027 | sta | 0.1 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1532921-29571 | 1532921 | merged.clip | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3433530-4406 | 3433530 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-3842714 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177 | s2eco-dp_col_h9_r1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2920556-27669 | 2920556 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2943514-7162 | 2943514 | otrun | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3779609 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 8.8 | drt_violations best 18332 last 18332 rows 3 | before-window best 197275, window best 18332 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 7.4 | last meaningful line 0.0 h ago (1281/1281 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 15.1 | drt_violations best 776 last 776 rows 16 | before-window best 2488, window best 776 | PROGRESS: drt_violations improved 68.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
