# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 97, 'NO-DATA': 36, 'KEEP': 61, 'PROGRESS': 6, 'PAUSED': 82}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 19.5 | overflow best 0.2268 last 0.4789 rows 1888 | before-window best 0.2268, window best 0.3789 | NO-PROGRESS: overflow best 0.3789 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| intel2 | dpkit-kv3_hg_v1__r889141819-3492917 | kv3_hg_v1__r889141819 | 5_1_grt | 2.5 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 5.5 | last meaningful line 0.1 h ago (302/302 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2622874 | kv3_pc_v1 | 5_2_route | 6.5 | drt_violations best 10665 last 10665 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 5_1_grt | 43.0 | last meaningful line 0.2 h ago (291/1300 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-16099-30402 | 16099 | verify | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 5.3 | last meaningful line 5.3 h ago (11/11 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-22073-18161 | 22073 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4157829-474 | 4157829 | winroute | 0.1 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-4188282-2917 | 4188282 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-441464 | s2eco-dp_kv3_pc | - | 5.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-1346980 | s2eco-dp_kv3_pc_v1 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-1155712 | s2eco-dp_ot_s81sl_leaf__t28 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-858993 | s2eco-dp_ot_s81sl_leaf__t62 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-2267015 | s2eco-dp_ot_s81sl_leaf__t71 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3728885_pg_24732 | so_3728885_pg_24732 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t1_13 | tiles_chainSb_tiles_t1_13 | drt | 0.5 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t1_18 | tiles_chainSb_tiles_t1_18 | drt | 0.3 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t1_20 | tiles_chainSb_tiles_t1_20 | drt | 0.1 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_serdes-3495263 | hd_serdes | 5_1_grt | 0.5 | last meaningful line -0.0 h ago (1337/1337 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4099784 | kv3_pc_v1 | 5_2_route | 3.3 | last meaningful line 0.1 h ago (296/297 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3322798 | kv3_pc_v1 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | abstract_exact | 24.8 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-3735247-7221 | 3735247 | place | 0.3 | last meaningful line 0.0 h ago (90/91 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3739838-6380 | 3739838 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3890134-5963 | 3890134 | view | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3925797-27612 | 3925797 | shifted | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3978285-20502 | 3978285 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-4110075 | s2eco-dp_kv3_pc_v1 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2527868 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kit-2510217 | kit | 5_2_route | 0.3 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1661756 | sle_ctl | 5_1_grt | 1.1 | last meaningful line 0.2 h ago (302/1308 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_su_c__cl92142dac-2737463 | s2eco-dp_slw_su_c | s2close.queue | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | acl-1168752 | acl | s2close.queue | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | codex_seam1212_full7_staged_merge | codex_seam1212_full7_staged_merge | route | 3.8 | last meaningful line 0.2 h ago (385/385 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 3_4_place_resized | 2.6 | last meaningful line 0.2 h ago (404/404 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 3_3_place_gp | 2.9 | overflow best 0.526 last 0.5811 rows 14 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | abstract_exact | 31.8 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-583555 | kv3_pv_v3n | 3_3_place_gp | 1.5 | overflow best 0.0989 last 0.0989 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4-621724 | kv3_pv_v4 | 3_5_place_dp | 1.4 | repair_Remaining best 417372 last 417372 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4e-669783 | kv3_pv_v4e | 3_3_place_gp | 1.4 | overflow best 0.0994 last 0.0994 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 9.9 | last meaningful line 0.2 h ago (378/379 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2209869-13911 | 2209869 | base | 0.7 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2652098-4814 | 2652098 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3161275-5821 | 3161275 | reroute | 0.2 | last meaningful line 0.0 h ago (1323/1323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3225590-1186 | 3225590 | scan | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3230052-15138 | 3230052 | base | 0.2 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3307192-9899 | 3307192 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3414010-18766 | 3414010 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3419212-14363 | 3419212 | trial | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3425788-32320 | 3425788 | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3431401-20311 | 3431401 | inspect | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3439904-10523 | 3439904 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3451523-5011 | 3451523 | inspect | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3456421-27476 | 3456421 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3467484-15545 | 3467484 | FF | 0.1 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3484412-15835 | 3484412 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3488890-32637 | 3488890 | base | 0.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3540705-8724 | 3540705 | west | 0.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3542044-8191 | 3542044 | boxes | 0.0 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3543521-27414 | 3543521 | added | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3601519-15165 | 3601519 | stage | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-3610072-20495 | 3610072 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3612886-3585 | 3612886 | stream | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3612965-15139 | 3612965 | added | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-2940210 | s2eco-dp_kv3_pc_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2579489 | s2eco-dp_kv3_pc_v1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2831831_short_f26c39ce91 | so_2831831_short_f26c39ce91 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3033900_short_5d085c2346 | so_3033900_short_5d085c2346 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3034175_short_a4a4ef47d1 | so_3034175_short_a4a4ef47d1 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3095741_short_603bdb1b76 | so_3095741_short_603bdb1b76 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3619553_short_d6c6ee205b | so_3619553_short_d6c6ee205b | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | acl-1124407 | acl | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | acl-687036 | acl | s2close.queue | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-715168 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-866362 | kit | 5_2_route | 0.2 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1022228-14916 | 1022228 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1481855-18076 | 1481855 | base | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1635872-7615 | 1635872 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1725968-23172 | 1725968 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1774963-16390 | 1774963 | added | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1775465-25745 | 1775465 | change | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1781282-32274 | 1781282 | added | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-239438-23739 | 239438 | base | 0.3 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3257285-1636 | 3257285 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3437768-2650 | 3437768 | base | 0.5 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-4064547-12336 | 4064547 | reroute | 0.4 | last meaningful line 0.1 h ago (1821/1821 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-422144-23560 | 422144 | base | 0.3 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-731818-23401 | 731818 | reroute | 0.2 | last meaningful line 0.0 h ago (1312/1312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t9-377628 | s2eco-dp_ot_s81sl_leaf__t9 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2373820_short_7ada60c334 | so_2373820_short_7ada60c334 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2889001_ff_6716 | so_2889001_ff_6716 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (21/21 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2889001_tt_6716 | so_2889001_tt_6716 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (21/21 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3238703_short_c11e68d1f1 | so_3238703_short_c11e68d1f1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t1_15 | tiles_chainSb_tiles_t1_15 | drt | 0.3 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t1_16 | tiles_chainSb_tiles_t1_16 | drt | 0.3 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t1_25 | tiles_chainSb_tiles_t1_25 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t1_26 | tiles_chainSb_tiles_t1_26 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t1_7 | tiles_chainSb_tiles_t1_7 | drt | 0.4 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t1_8 | tiles_chainSb_tiles_t1_8 | drt | 0.5 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3640719 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 2.0 | drt_violations best 41540 last 41540 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kit-2851217 | kit | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5751/5751 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | abstract_exact | 31.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2367960-32048 | 2367960 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2551308-9644 | 2551308 | reroute | 0.3 | last meaningful line 0.0 h ago (1287/1287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2583970-20031 | 2583970 | shifted | 0.3 | last meaningful line 0.1 h ago (89/90 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2594015-29080 | 2594015 | place | 0.3 | last meaningful line 0.1 h ago (87/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2656604-2566 | 2656604 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2985089-4585 | 2985089 | trial | 0.1 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3000340-22302 | 3000340 | place | 0.1 | last meaningful line 0.0 h ago (84/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 13.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3084857-21772 | 3084857 | eco.full | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-904264-26856 | 904264 | placed | 1.2 | last meaningful line 0.3 h ago (108/108 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 14.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-326987 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-906701 | s2eco-dp_ot_s81sl_leaf__t41 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-23051 | s2eco-dp_slw_su_c | s2close.queue | 1.7 | last meaningful line 1.5 h ago (124/124 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | so_1083164_ff_12665 | so_1083164_ff_12665 | sta | 1.1 | last meaningful line 0.2 h ago (74335/74335 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | so_1083164_tt_12665 | so_1083164_tt_12665 | sta | 1.1 | last meaningful line 0.1 h ago (74403/74403 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_plan | tiles_chainSb_tiles_plan | plan | 1.5 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_10 | tiles_chainSb_tiles_t1_10 | drt | 0.3 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_5 | tiles_chainSb_tiles_t1_5 | drt | 0.4 | last meaningful line 0.0 h ago (735/735 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_9 | tiles_chainSb_tiles_t1_9 | drt | 0.5 | last meaningful line 0.0 h ago (631/631 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 6.5 | last meaningful line 0.7 h ago (434/435 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 5.2 | last meaningful line 0.5 h ago (439/440 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 5.5 | last meaningful line 1.0 h ago (437/438 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 5.2 | last meaningful line 0.5 h ago (440/441 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 5.7 | last meaningful line 0.7 h ago (437/438 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 5_1_grt | 19.1 | last meaningful line 0.0 h ago (280/281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2336157_short_4af8bb74e2 | so_2336157_short_4af8bb74e2 | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3244833-17720 | 3244833 | winroute | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3914003-12761 | 3914003 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv0713a75a-1630000 | s2eco-col_h10_r1__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p1__t1__pv8c197f8e-1757155 | s2eco-col_h9_r0_p1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p1__t1__pvb49c16c8-1986944 | s2eco-col_h9_r0_p1__t1 | - | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-2300356 | s2eco-col_h9_r0_p2__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-145579 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14-3962618 | s2eco-dp_col_h9_r1__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r0_p4__t1__pvcc166a6d-545584 | s2eco-col_h10_r0_p4__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1632034 | s2eco-col_h10_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-399979 | col_h10_r0_p4__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-395862 | col_h10_r0_p4__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-4032417-22663 | 4032417 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-610023 | s2eco-col_h9_r0_p2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-1990625 | s2eco-col_h9_r0_p3__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1096156-409 | 1096156 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p1__t1__pva2e3974f-2581011 | s2eco-col_h9_r0_p1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p1__t1__pvb3e2a60a-3724712 | s2eco-col_h9_r0_p1__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_256244_ff_2851 | so_256244_ff_2851 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_256244_tt_2851 | so_256244_tt_2851 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2675876 | col_h10_r0_p4__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1815625-16660 | 1815625 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2988129-26240 | 2988129 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2991316-20301 | 2991316 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r2__t1__clac068e56-818005 | s2eco-col_h10_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2925942_ff_618 | so_2925942_ff_618 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2925942_tt_618 | so_2925942_tt_618 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3128755_short_b162a9693e | so_3128755_short_b162a9693e | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-23693-8078 | 23693 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3567280 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2925621_short_0fb028b371 | so_2925621_short_0fb028b371 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3286806_pg_6809 | so_3286806_pg_6809 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 9.3 | drt_violations best 79 last 109 rows 39 | before-window best 7660, window best 79 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc14 | otc-125574-2830 | 125574 | drt | 7.0 | last meaningful line 2.3 h ago (344/344 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1158383-20436 | 1158383 | merge | 9.4 | last meaningful line 9.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 7.6 | last meaningful line 7.5 h ago (8/8 lines) | PROGRESS: computing (0.95 cores), quiet 7.51 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 11.8 | overflow best 0.2186 last 0.4248 rows 652 | before-window best 0.2976, window best 0.2186 | PROGRESS: overflow improved 26.5 % in window |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 76.7 | last meaningful line 75.8 h ago (327/1386 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 35.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 55.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv799da6f8-3593051 | s2eco-col_h10_r1__t1 | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2248918 | s2eco-col_h10_r1__t1 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pvce76611c-3604765 | s2eco-col_h10_r1__t1 | - | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t2-203900 | s2eco-dp_ot_s81sl_leaf__t2 | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3418448 | s2eco-dp_ot_s81sl_leaf__t47 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-2039652 | s2eco-dp_ot_s81sl_leaf__t54 | - | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 12.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 17.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 23.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 18.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 4_1_cts | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 21.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 16.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 20.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | stage1 | 32.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 24.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 21.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 16.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 36.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t58-2006238 | s2eco-dp_ot_s81sl_leaf__t58 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t59-1792749 | s2eco-dp_ot_s81sl_leaf__t59 | route | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 17.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 37.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv-484228 | kv3_pv | 4_1_cts | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1-985137 | kv3_pv_v1 | 4_1_cts | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12-1143970 | kv3_pv_v12 | 4_1_cts | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 4_1_cts | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-2315044 | kv3_pv_v2 | 3_5_place_dp | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-2706902 | kv3_pv_v2n | 3_5_place_dp | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 3_5_place_dp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6e-515151 | kv3_pv_v6e | 3_5_place_dp | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6ne-531640 | kv3_pv_v6ne | postplace_setup | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8-542174 | kv3_pv_v8 | postplace_setup | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8e-555144 | kv3_pv_v8e | postplace_setup | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pve-564169 | kv3_pve | 3_5_place_dp | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 11.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 57.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 15.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | 3_5_place_dp | 3.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5-3526159 | kv3_pv_v5 | 3_5_place_dp | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | 3_5_place_dp | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | 3_5_place_dp | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | 3_5_place_dp | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 57.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | postplace_setup | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 38.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 41.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 31.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 34.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 42.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 42.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 56.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2539221 | s2eco-dp_ot_s81sl_leaf__t73 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 9.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 9.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 6.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
