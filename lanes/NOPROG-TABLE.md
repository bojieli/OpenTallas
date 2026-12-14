# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 21:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 67, 'NO-DATA': 30, 'KEEP': 13, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 32.4 | last meaningful line 20.8 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 25.4 | repair_TNS best 667297 last 667297 rows 5 | before-window best 672837, window best 667297 | NO-PROGRESS: repair_TNS best 667297 vs 672837 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 19.9 | drt_violations best 1415 last 1415 rows 10 | before-window best 125889, window best 1415 | R5 iteration 5 report: 1317 o | DRT-BOX-STALL: iteration 5 report: 1317 of 1550 markers inside one 100 um box at x550 y750 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | otc-2467822-30324 | 2467822 | run | 22.9 | repair_TNS best 822774 last 822774 rows 6 | before-window best 833220, window best 822774 | NO-PROGRESS: repair_TNS best 822774 vs 833220 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 14.6 | last meaningful line 14.5 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 13.9 | last meaningful line 13.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 93.4 | last meaningful line 20.9 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_1_grt | 3.7 | grt rounds 1 overflow 5:53415 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | acl-2933295 | acl | s2close.queue | 0.0 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-2430034 | kv3_hub_Eo | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-2930835 | kv3_pv_v1e | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_pv_v7e-2096609 | kv3_pv_v7e | 6_report | 0.8 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-359215 | ot_s81sl_leaf__t3 | 3_3_place_gp | 2.3 | overflow best 0.298 last 0.449 rows 300 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | ot-rb-2631118-0-digest | ot-rb-2631118-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2631239-0-digest | ot-rb-2631239-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2631290-0-digest | ot-rb-2631290-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396699-27068 | 2396699 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2745249-31412 | 2745249 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2908646-10011 | 2908646 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2924759-19697 | 2924759 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2941451-11620 | 2941451 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2980940-6764 | 2980940 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2980941-126 | 2980941 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-4122736 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2631049_short_92236583bd | so_2631049_short_92236583bd | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2631118_ff_35750 | so_2631118_ff_35750 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2631118_tt_35750 | so_2631118_tt_35750 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2631167_ff_9072 | so_2631167_ff_9072 | s2close.queue | 0.2 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2631167_tt_9072 | so_2631167_tt_9072 | s2close.queue | 0.2 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2631290_ff_83041 | so_2631290_ff_83041 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2631290_tt_83041 | so_2631290_tt_83041 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3871726-5943 | 3871726 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2546239 | s2eco-dp_kv3_pc_v1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-2670139 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.8106 last 0.8106 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | generate_abstract | 12.8 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | generate_abstract | 14.7 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | abstract_exact | 22.6 | last meaningful line 2.1 h ago (9/9 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 3.6 | drt_violations best 220388 last 220388 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (352/1361 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2952511-2418 | 2952511 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | so_3456336_short_023767de79 | so_3456336_short_023767de79 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3461004_short_1c4ad10f23 | so_3461004_short_1c4ad10f23 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3211747 | dsdv_slice_c1x_C__t9 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (1243/1243 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7482 last 0.7482 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v3-2179123 | kv3_hg_v3 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | 5_2_route | 3.9 | drt_violations best 55455 last 55455 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 3.7 | drt_violations best 116124 last 116124 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-3064277 | kv3_pv_v3e | 2_4_floorplan_pdn | 2.4 | last meaningful line 1.8 h ago (454/454 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2069175 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.2 | overflow best 0.1972 last 0.1972 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | kvlane_pg_pv_v6e | kvlane_pg_pv_v6e | pg_conn | 2.7 | last meaningful line 1.6 h ago (10/10 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-378563-11715 | 378563 | merged_1 | 1.4 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5-1204500 | s2eco-dp_kv3_pv_v5 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 7.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3199675 | s2eco-dp_kv3_pve | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2825053_ff_27453 | so_2825053_ff_27453 | s2close.queue | 2.6 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | so_2825053_tt_27453 | so_2825053_tt_27453 | s2close.queue | 2.6 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | so_3424635_pg_1521 | so_3424635_pg_1521 | pg_check | 1.0 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_598864_short_d46c968ebf | so_598864_short_d46c968ebf | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 3.9 | last meaningful line 3.8 h ago (71/71 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | abstract_exact | 19.1 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | abstract_exact | 19.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 19.7 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 12.7 | last meaningful line 0.3 h ago (336/336 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | ot-rb-2865093-0-digest | ot-rb-2865093-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1795681-28092 | 1795681 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-2385893-18674 | 2385893 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 4.5 | last meaningful line 4.3 h ago (8/8 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-3449861 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-559074 | s2eco-dp_slw_su_c | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2126111_pg_54950 | so_2126111_pg_54950 | abstract_exact | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_2277020_ff_94395 | so_2277020_ff_94395 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2277020_tt_94395 | so_2277020_tt_94395 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 3_4_place_resized | 3.1 | last meaningful line 0.1 h ago (455/455 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 5_2_route | 3.8 | drt_violations best 55150 last 55150 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-1319973 | kv3_pv_v3e | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_2_route | 4.0 | drt_violations best 54616 last 54616 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.1 | last meaningful line 3.0 h ago (71/71 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | kvpvtrim_pg_pv_v6n | kvpvtrim_pg_pv_v6n | pg_conn | 3.0 | last meaningful line 1.4 h ago (10/10 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-1303094-15300 | 1303094 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 4.0 | last meaningful line 4.0 h ago (203/203 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 3.7 | last meaningful line 3.5 h ago (10/10 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-3141816-25800 | 3141816 | s2close.queue | 1.5 | last meaningful line 1.3 h ago (216/216 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3304066-26503 | 3304066 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3415828-9181 | 3415828 | drc_after | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-3569067 | s2eco-dp_hd_lep0N | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 10.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068240 | s2eco-dp_ot_s81sl_leaf__t43 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-2418558 | s2eco-eng__t1 | route | 1.8 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | so_3102123_ff_50686 | so_3102123_ff_50686 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3102123_tt_50686 | so_3102123_tt_50686 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | acl-2363223 | acl | s2close.queue | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | acl-3278517 | acl | s2close.queue | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 2.5 | last meaningful line 1.7 h ago (1289/2298 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-102287 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1645195 | col_h9_r2__t1 | 5_2_route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | abstract_exact | 13.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-212894-20202 | 212894 | macros_only_18 | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2927033-17241 | 2927033 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3083027-9733 | 3083027 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 14.7 | grt_hold_TNS best 1.3414e+06 last 1.3414e+06 rows 40 | before-window best 2.19515e+06, window best 1.3414e+06 | PROGRESS: grt_hold_TNS improved 38.9 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 10.7 | last meaningful line 0.4 h ago (521/521 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 9.6 | last meaningful line 9.5 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 9.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 25.4 | grt_hold_TNS best 238596 last 238596 rows 63 | before-window best 367723, window best 238596 | PROGRESS: grt_hold_TNS improved 35.1 % in window |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 7.6 | last meaningful line 7.5 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | abstract_exact | 10.3 | last meaningful line 2.3 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 13.6 | drt_violations best 7477 last 7477 rows 3 | before-window best 117916, window best 7477 | PROGRESS: drt_violations improved 93.7 % in window |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 19.9 | drt_violations best 54 last 54 rows 55 | before-window best 99868, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 8.3 | last meaningful line 6.0 h ago (303/1318 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 17.1 | drt_violations best 12859 last 12859 rows 2 | before-window best 84057, window best 12859 | PROGRESS: drt_violations improved 84.7 % in window |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 2.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 42.7 | last meaningful line 7.9 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.87 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 7.6 | last meaningful line 6.0 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
