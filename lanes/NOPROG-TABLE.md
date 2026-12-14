# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'YOUNG': 77, 'NO-DATA': 27, 'KEEP': 12, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 33.4 | last meaningful line 20.9 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3405756-725 | 3405756 | run | 26.4 | repair_TNS best 223582 last 223582 rows 6 | before-window best 227563, window best 223582 | NO-PROGRESS: repair_TNS best 223582 vs 227563 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc7 | otc-2471289-27039 | 2471289 | run | 26.4 | repair_TNS best 640619 last 640619 rows 8 | before-window best 650318, window best 640619 | NO-PROGRESS: repair_TNS best 640619 vs 650318 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | otc-2467822-30324 | 2467822 | run | 23.9 | repair_TNS best 797379 last 797379 rows 5 | before-window best 805082, window best 797379 | NO-PROGRESS: repair_TNS best 797379 vs 805082 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 15.6 | last meaningful line 15.5 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 14.9 | last meaningful line 14.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 94.4 | last meaningful line 20.9 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | acl-3887503 | acl | s2close.queue | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-2430034 | kv3_hub_Eo | 3_1_place_gp_skip_io | 1.3 | overflow best 0.4365 last 0.4717 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 3_3_place_gp | 3.5 | overflow best 0.0989 last 0.0989 rows 46 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-905219 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-2930835 | kv3_pv_v1e | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.8 h ago (398/398 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-2096609 | kv3_pv_v7e | abstract_exact | 1.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-359215 | ot_s81sl_leaf__t3 | 3_3_place_gp | 3.3 | overflow best 0.298 last 0.522 rows 517 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1004327-16875 | 1004327 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (27/27 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1045088-11613 | 1045088 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1098583-4928 | 1098583 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1492055-20179 | 1492055 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1564935-14969 | 1564935 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1565243-26480 | 1565243 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-767170-2493 | 767170 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-768442-747 | 768442 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2938524 | s2eco-dp_kv3_pc_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-4122736 | s2eco-dp_kv3_pc_v1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3438369 | s2eco-dp_kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_1124868_ff_34918 | so_1124868_ff_34918 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (26/26 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1124868_tt_34918 | so_1124868_tt_34918 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (26/26 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_809136_short_d57583fe0f | so_809136_short_d57583fe0f | abstract_exact | 0.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-401064 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-573032-21213 | 573032 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-598034-15500 | 598034 | reduce | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4056994_pg_14444 | so_4056994_pg_14444 | pg_check | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | stage1 | 13.8 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 15.7 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (436/437 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 4.6 | drt_violations best 220388 last 220388 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (352/1369 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-2952511-2418 | 2952511 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3970016-8356 | 3970016 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3998402-3628 | 3998402 | stage1 | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_4044713_ff_92331 | so_4044713_ff_92331 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_4044713_tt_92331 | so_4044713_tt_92331 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | acl-2293395 | acl | s2close.queue | 1.0 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2595286 | cbf_q00_s2 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (21/21 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3211747 | dsdv_slice_c1x_C__t9 | 5_1_grt | 3.4 | last meaningful line 0.8 h ago (1377/2384 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (460/460 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2179123 | kv3_hg_v3 | 5_1_grt | 4.1 | last meaningful line 0.5 h ago (422/1429 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | 6_report | 4.9 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 4.7 | drt_violations best 116124 last 116124 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2408416 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 0.9 | overflow best 0.8215 last 0.8215 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3168575-31624 | 3168575 | stats_before | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5-1204500 | s2eco-dp_kv3_pv_v5 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 8.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3199675 | s2eco-dp_kv3_pve | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2825053_ff_27453 | so_2825053_ff_27453 | s2close.queue | 3.6 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | so_2825053_tt_27453 | so_2825053_tt_27453 | s2close.queue | 3.6 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 4.9 | last meaningful line 4.8 h ago (71/71 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | s2close.queue | 20.1 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | s2close.queue | 20.1 | last meaningful line 1.6 h ago (3/3 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | generate_abstract | 20.9 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 20.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 13.7 | last meaningful line 1.3 h ago (336/336 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-103696-15642 | 103696 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-164389-14502 | 164389 | winroute | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 5.5 | last meaningful line 5.3 h ago (8/8 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-3449861 | s2eco-dp_ot_s81sl_leaf__t32 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-559074 | s2eco-dp_slw_su_c | - | 3.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2126111_pg_54950 | so_2126111_pg_54950 | abstract_exact | 1.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | so_3735132_ff_72873 | so_3735132_ff_72873 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (268/268 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3735132_tt_72873 | so_3735132_tt_72873 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (268/268 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3742587_ff_74530 | so_3742587_ff_74530 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3742587_tt_74530 | so_3742587_tt_74530 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_41670_short_11e94ec798 | so_41670_short_11e94ec798 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_49902_ff_15734 | so_49902_ff_15734 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_49902_tt_15734 | so_49902_tt_15734 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3840345 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.8 | last meaningful line 0.8 h ago (146/146 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 6_report | 18.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 5_2_route | 4.8 | drt_violations best 4727 last 4727 rows 2 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 3.8 | last meaningful line 0.8 h ago (409/413 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_2_route | 5.0 | drt_violations best 54616 last 54616 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.1 | last meaningful line 4.0 h ago (71/71 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | kvpvtrim_pg_pv_v6n | kvpvtrim_pg_pv_v6n | pg_conn | 4.0 | last meaningful line 2.4 h ago (10/10 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 5.0 | last meaningful line 5.0 h ago (203/203 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 4.7 | last meaningful line 4.5 h ago (10/10 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-3304066-26503 | 3304066 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3415828-9181 | 3415828 | drc_after | 1.0 | last meaningful line 0.8 h ago (198/198 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-778429-20269 | 778429 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-3569067 | s2eco-dp_hd_lep0N | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 11.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-190551 | s2eco-dp_ot_s81sl_leaf__t69 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-2418558 | s2eco-eng__t1 | route | 2.8 | last meaningful line 0.2 h ago (459/459 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | so_783981_ff_71366 | so_783981_ff_71366 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_783981_tt_71366 | so_783981_tt_71366 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 3.5 | last meaningful line 2.7 h ago (1289/2300 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | otc-4142571-26832 | 4142571 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-102287 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1645195 | col_h9_r2__t1 | abstract_exact | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3229615-8090 | 3229615 | abstract_exact | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-212894-20202 | 212894 | shorts | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-4099281-15514 | 4099281 | stage1x.ot | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-375416-24563 | 375416 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 15.7 | grt_hold_TNS best 1.26753e+06 last 1.26753e+06 rows 44 | before-window best 2.00162e+06, window best 1.26753e+06 | PROGRESS: grt_hold_TNS improved 36.7 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 11.7 | drt_violations best 115972 last 115972 rows 1 | before-window best 115972, window best 115972 | PROGRESS: drt_violations: active iteration at 19265 < best completed total 115972 (in-iter |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 10.6 | last meaningful line 10.5 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 10.51 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 8.6 | last meaningful line 8.5 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | abstract_exact | 11.3 | last meaningful line 0.2 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 14.6 | drt_violations best 39 last 39 rows 50 | before-window best 117916, window best 39 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 9.3 | last meaningful line 7.0 h ago (303/1318 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 43.7 | last meaningful line 8.9 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.87 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 8.6 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (15.98 cores), quiet 6.95 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
