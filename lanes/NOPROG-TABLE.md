# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 139, 'NO-DATA': 21, 'KEEP': 18, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 19.5 | last meaningful line 19.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 19.5 | last meaningful line 19.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 76.1 | last meaningful line 29.0 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (408/409 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 4_1_cts | 6.8 | last meaningful line 0.1 h ago (12093/12093 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 7.0 | last meaningful line 2.3 h ago (392/1411 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 62.4 |  | NO-DATA: no log found |  |
| epyc10 | m11hi-dpl10-dflt | m11hi-dpl10-dflt | 3_5_place_dp | 2.4 | repair_Violations best 25063 last 25063 rows 125 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-dia160 | m11hi-dpl10-dia160 | otrun | 2.4 | last meaningful line 2.0 h ago (100/100 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | m11hi-dpl10-diawin | m11hi-dpl10-diawin | 3_5_place_dp | 2.4 | last meaningful line 2.0 h ago (97/97 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | m11hi-gp01 | m11hi-gp01 | 3_5_place_dp | 2.3 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | m11hi-i35-rs_t3 | m11hi-i35-rs_t3 | otrun | 0.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1194139-7708 | 1194139 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1602929-32357 | 1602929 | wires | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1616668-13872 | 1616668 | diag2 | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbx_q10__cl89936551-3417603 | s2eco-dp_cbx_q10 | route | 1.2 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3821398 | s2eco-dp_kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 11.4 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_0e9716a172 | seamrev_0e9716a172 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_23ac2a5f22 | seamrev_23ac2a5f22 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_3ac98e3515 | seamrev_3ac98e3515 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_7238f69048 | seamrev_7238f69048 | check | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_76d8c1356f | seamrev_76d8c1356f | check | 0.1 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_7b7e20802e | seamrev_7b7e20802e | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_9c886bf9af | seamrev_9c886bf9af | check | 0.8 | last meaningful line 0.8 h ago (154/154 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_9ef3e74d33 | seamrev_9ef3e74d33 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5b_r03_03_t5_5 | tiles_DIE-S81_tiles_a5b_r03_03_t5_5 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5b_r03_03_t5_6 | tiles_DIE-S81_tiles_a5b_r03_03_t5_6 | drt | 0.1 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5b_r03_03_t5_7 | tiles_DIE-S81_tiles_a5b_r03_03_t5_7 | drt | 0.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5b_r03_03_t6_5 | tiles_DIE-S81_tiles_a5b_r03_03_t6_5 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5b_r03_03_t6_6 | tiles_DIE-S81_tiles_a5b_r03_03_t6_6 | drt | 0.1 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.5 | last meaningful line 1.0 h ago (61/61 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 5.6 | last meaningful line 1.0 h ago (72/72 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.9 | overflow best 0.6247 last 0.6777 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.8 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.8 | last meaningful line 4.0 h ago (71/71 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 15.2 |  | NO-DATA: no log found |  |
| epyc13 | m11hi-gp01-pvso_t2 | m11hi-gp01-pvso_t2 | otrun | 1.7 | last meaningful line 0.1 h ago (347/347 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | m11hi-gp01-rs_t5_att | m11hi-gp01-rs_t5_att | otrun | 0.5 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | m11hi-gp01-t5 | m11hi-gp01-t5 | 3_3_place_gp | 0.4 | overflow best 0.6562 last 0.6562 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | otc-1013220-24553 | 1013220 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1070671-11745 | 1070671 | regrid2 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1105503-1762 | 1105503 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1169017-7170 | 1169017 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-234354-25517 | 234354 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-309488-29470 | 309488 | regrid2 | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-317909-1613 | 317909 | regrid2 | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3456230-23895 | 3456230 | macros_only_0 | 1.3 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3658774-10955 | 3658774 | deck_pin | 1.2 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-379129-14992 | 379129 | regrid2 | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3838744-12224 | 3838744 | merged.clip | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-555334-14435 | 555334 | route | 0.4 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-697176-20617 | 697176 | regrid2 | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-862431-19973 | 862431 | regrid2 | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-2777511 | s2eco-slw_su_l0 | route | 1.1 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | seamrev_1882b0a67d | seamrev_1882b0a67d | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_2e70710b71 | seamrev_2e70710b71 | check | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_3b534d6c3f | seamrev_3b534d6c3f | check | 0.6 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | seamrev_6b35c53170 | seamrev_6b35c53170 | check | 0.3 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_756f71ca8b | seamrev_756f71ca8b | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_8bcf36fcb7 | seamrev_8bcf36fcb7 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_98a6ec0ea8 | seamrev_98a6ec0ea8 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | seamrev_a8c5e6bf21 | seamrev_a8c5e6bf21 | check | 0.6 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | seamrev_c2d2ab1eb9 | seamrev_c2d2ab1eb9 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | seamrev_cc38f4dd78 | seamrev_cc38f4dd78 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | seamrev_d76c018ca5 | seamrev_d76c018ca5 | check | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_206472_ff_6106 | so_206472_ff_6106 | s2close_sk | 3.2 | last meaningful line 3.2 h ago (1/1 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | so_206472_tt_6106 | so_206472_tt_6106 | s2close_sk | 3.2 | last meaningful line 3.2 h ago (1/1 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | so_863616_short_d756502a5b | so_863616_short_d756502a5b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-1439670 | hd_lep0N | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 8.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-3022272 | slw_su_l0 | 6_report | 3.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 6.7 | last meaningful line 3.0 h ago (87/87 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.8 | last meaningful line 5.0 h ago (71/71 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 6.9 | last meaningful line 4.0 h ago (87/87 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 14.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 5.3 | last meaningful line 0.2 h ago (549/549 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | otc-1404341-29067 | 1404341 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1594441-25374 | 1594441 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 4.9 | last meaningful line 0.2 h ago (419/419 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 4.8 | last meaningful line 0.2 h ago (463/463 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | seamrev_0bd1f12800 | seamrev_0bd1f12800 | regrid2 | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | seamrev_1e37fe78ea | seamrev_1e37fe78ea | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_447b5dc6f1 | seamrev_447b5dc6f1 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_52dbf57a1d | seamrev_52dbf57a1d | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_5f604aeeb0 | seamrev_5f604aeeb0 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_69275d835f | seamrev_69275d835f | regrid2 | 0.8 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | seamrev_bee8edecbb | seamrev_bee8edecbb | check | 0.1 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_c467bfce63 | seamrev_c467bfce63 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_f4d15e448e | seamrev_f4d15e448e | check | 0.8 | last meaningful line 0.7 h ago (173/173 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_1313343_ff_60760 | so_1313343_ff_60760 | sta | 0.4 | last meaningful line 0.1 h ago (879/879 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_1313343_tt_60760 | so_1313343_tt_60760 | sta | 0.4 | last meaningful line 0.1 h ago (886/886 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_1451489_ff_88119 | so_1451489_ff_88119 | sta | 0.2 | last meaningful line 0.0 h ago (1048/1048 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1451489_tt_88119 | so_1451489_tt_88119 | sta | 0.2 | last meaningful line 0.0 h ago (1048/1048 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1522814_short_a71fc358dc | so_1522814_short_a71fc358dc | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1594899_ff_59525 | so_1594899_ff_59525 | sta | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1594899_tt_59525 | so_1594899_tt_59525 | sta | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | infallible_dewdney | infallible_dewdney | z9 | 0.7 | last meaningful line 0.1 h ago (6003/6003 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 5.1 | last meaningful line 0.1 h ago (490/490 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 4.9 | last meaningful line 0.2 h ago (477/477 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 4.9 | last meaningful line 0.2 h ago (468/468 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 4.8 | last meaningful line 0.2 h ago (419/419 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-1675085-15368 | 1675085 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3249500-24219 | 3249500 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3254693-14009 | 3254693 | ctree_ta_FF | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3257515-11376 | 3257515 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 4.3 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 4.3 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | seamrev_59d778c7b8 | seamrev_59d778c7b8 | check | 0.4 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_5ad23a6956 | seamrev_5ad23a6956 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_c1113529ab | seamrev_c1113529ab | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_1858180_short_dd1ff9c161 | so_1858180_short_dd1ff9c161 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2670123_ff_98395 | so_2670123_ff_98395 | sta | 0.2 | last meaningful line 0.0 h ago (1297/1297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2670123_tt_98395 | so_2670123_tt_98395 | sta | 0.2 | last meaningful line 0.0 h ago (1551/1551 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2672247_ff_81350 | so_2672247_ff_81350 | sta | 0.2 | last meaningful line 0.0 h ago (989/989 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2672247_tt_81350 | so_2672247_tt_81350 | sta | 0.2 | last meaningful line 0.0 h ago (991/991 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_runs_trial1_tiles_plan | tiles_runs_trial1_tiles_plan | plan | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__2-1335898 | phy_bridge__2 | 5_1_grt | 0.8 | last meaningful line 0.3 h ago (273/277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__8_12-1036998 | phy_bridge__8_12 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1094387-0-check | ot-rb-1094387-0-check | check | 0.9 | last meaningful line 0.0 h ago (6241/6241 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1057067-5779 | 1057067 | route | 1.0 | last meaningful line 0.1 h ago (415/415 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1662726-7838 | 1662726 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1748891-5823 | 1748891 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 6.0 | last meaningful line 0.1 h ago (485/485 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | otc-2875095-3470 | 2875095 | route | 5.1 | last meaningful line 0.1 h ago (564/564 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-752549-22861 | 752549 | route | 1.2 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-840432 | s2eco-dp_cbf_q01_s2 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-1934313-ins | s2eco-dp_kv3_pc_v1 | s2close_sk | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_05858869e6 | seamrev_05858869e6 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_67de8a6fdf | seamrev_67de8a6fdf | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_794b2cb62b | seamrev_794b2cb62b | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_7ac8f7ab40 | seamrev_7ac8f7ab40 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_7bcb559567 | seamrev_7bcb559567 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | seamrev_b77a3dbe15 | seamrev_b77a3dbe15 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_cae3909868 | seamrev_cae3909868 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 5.5 | last meaningful line 5.5 h ago (6/6 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 5_1_grt | 6.4 | last meaningful line 0.3 h ago (367/1374 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | m11hi-un4 | m11hi-un4 | otrun | 0.5 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2160689-6926 | 2160689 | h_merged | 1.8 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-279849-2024 | 279849 | route | 5.1 | last meaningful line 0.2 h ago (477/477 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 5.0 | last meaningful line 0.2 h ago (550/550 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 5.5 | last meaningful line 0.2 h ago (471/471 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 5.4 | last meaningful line 0.1 h ago (482/482 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | otc-4167984-25414 | 4167984 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-479720-26751 | 479720 | route | 4.9 | last meaningful line 0.4 h ago (427/427 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dn_cbn5cc-3611825 | s2eco-dn_cbn5cc | route | 0.1 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_437ac3adeb | seamrev_437ac3adeb | check | 0.6 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_72016b80c8 | seamrev_72016b80c8 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_b5603a6ec3 | seamrev_b5603a6ec3 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_dec4f25a63 | seamrev_dec4f25a63 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_f85eb5c241 | seamrev_f85eb5c241 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3021520_pg_64987 | so_3021520_pg_64987 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3218702_short_420f9def42 | so_3218702_short_420f9def42 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3814113_pg_95448 | so_3814113_pg_95448 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1532921-29571 | 1532921 | macros_only_12 | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-3842714 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177 | s2eco-dp_col_h9_r1__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_716399_ff_58089 | so_716399_ff_58089 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_716399_tt_58089 | so_716399_tt_58089 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1624931-3199 | 1624931 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-pass2-col_h9_r1__t1__cl49d7a23e__pva2370bfd | s2eco-pass2-col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4087752-21855 | 4087752 | otrun | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3779609 | s2eco-dp_col_h10_r0_p1__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 9.8 | drt_violations best 41 last 41 rows 16 | before-window best 197275, window best 41 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 16.1 | drt_violations best 754 last 2818 rows 18 | before-window best 945, window best 754 | PROGRESS: drt_violations improved 20.2 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
