# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'YOUNG': 61, 'NO-DATA': 33, 'KEEP': 61, 'PROGRESS': 4, 'PAUSED': 72}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 17.5 | overflow best 0.2268 last 0.4256 rows 1674 | before-window best 0.2268, window best 0.3841 | NO-PROGRESS: overflow best 0.3841 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 30.2 | last meaningful line 28.7 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 28.7 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-759825 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:65651 -> 10:2181 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-1292515 | kv3_hg_v1__r8dffc461a | 5_1_grt | 3.7 | grt rounds 2 overflow 5:63261 -> 10:1774 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:2740 -> 10:945 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 3.5 | last meaningful line 1.5 h ago (77/78 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 7.3 | drt_violations best 99 last 123 rows 26 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2622874 | kv3_pc_v1 | 5_2_route | 4.5 | drt_violations best 89060 last 89060 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t46-3897627 | ot_s81sl_leaf__t46 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (319/1332 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1085360-7257 | 1085360 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1132768-20934 | 1132768 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (11/11 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-441464 | s2eco-dp_kv3_pc | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t2-203900 | s2eco-dp_ot_s81sl_leaf__t2 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-3504510 | s2eco-dp_ot_s81sl_leaf__t26 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3955922 | s2eco-dp_ot_s81sl_leaf__t47 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-858993 | s2eco-dp_ot_s81sl_leaf__t62 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1114523_ff_49821 | so_1114523_ff_49821 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1114523_tt_49821 | so_1114523_tt_49821 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1143296_ff_70639 | so_1143296_ff_70639 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1143296_tt_70639 | so_1143296_tt_70639 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4099784 | kv3_pc_v1 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (1464/1470 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3322798 | kv3_pc_v1 | 5_2_route | 1.8 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | generate_abstract | 22.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1573556-6393 | 1573556 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3260928-22664 | 3260928 | session | 1.9 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-4110075 | s2eco-dp_kv3_pc_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-3080439 | s2eco-dp_ot_s81sl_leaf__t25 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-2998813 | s2eco-dp_ot_s81sl_leaf__t38 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | so_724080_short_e71944cf96 | so_724080_short_e71944cf96 | generate_abstract | 0.7 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_921786_ff_46844 | so_921786_ff_46844 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_921786_tt_46844 | so_921786_tt_46844 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 41.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-125574-2830 | 125574 | drt | 5.0 | last meaningful line 0.3 h ago (344/344 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t58-4106994 | s2eco-dp_ot_s81sl_leaf__t58 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t59-3357773 | s2eco-dp_ot_s81sl_leaf__t59 | route | 0.8 | last meaningful line 0.1 h ago (570/570 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | codex_seam1212_full7_staged_merge | codex_seam1212_full7_staged_merge | route | 1.8 | last meaningful line 0.1 h ago (319/319 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-484228 | kv3_pv | 3_3_place_gp | 1.1 | overflow best 0.1427 last 0.1427 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1-985137 | kv3_pv_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.1905 last 0.1905 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12-1143970 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.2182 last 0.2182 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 2_2_floorplan_macro | 0.6 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 3_3_place_gp | 0.9 | overflow best 0.5884 last 0.5884 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-2315044 | kv3_pv_v2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | abstract_exact | 29.7 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2n-2706902 | kv3_pv_v2n | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | abstract_exact | 29.8 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-515151 | kv3_pv_v6e | 3_3_place_gp | 1.1 | overflow best 0.4567 last 0.4567 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6ne-531640 | kv3_pv_v6ne | 3_3_place_gp | 1.1 | overflow best 0.5127 last 0.5127 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8-542174 | kv3_pv_v8 | 3_3_place_gp | 1.1 | overflow best 0.1322 last 0.1322 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-555144 | kv3_pv_v8e | 3_3_place_gp | 1.1 | overflow best 0.1975 last 0.1975 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pve-564169 | kv3_pve | 3_3_place_gp | 1.1 | overflow best 0.2704 last 0.2704 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t36-67845 | ot_s81sl_leaf__t36 | 5_1_grt | 1.2 | last meaningful line 0.7 h ago (319/1336 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_1_grt | 7.9 | last meaningful line 1.0 h ago (376/1391 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2710764-7387 | 2710764 | run | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3189075-13290 | 3189075 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3450674-30408 | 3450674 | reader_trial | 0.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3746020-10351 | 3746020 | inspect | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-1030791 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2700060_pg_47857 | so_2700060_pg_47857 | pg_check | 0.6 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2876821_pg_80028 | so_2876821_pg_80028 | pg_check | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | acl-1124407 | acl | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | acl-687036 | acl | s2close.queue | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4n-3472468 | kv3_pv_v4n | 3_3_place_gp | 1.2 | overflow best 0.2363 last 0.2363 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | 3_3_place_gp | 1.3 | overflow best 0.3929 last 0.3929 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v5-3526159 | kv3_pv_v5 | 3_3_place_gp | 1.2 | overflow best 0.2437 last 0.2437 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | 3_3_place_gp | 1.2 | overflow best 0.4329 last 0.4329 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | 3_3_place_gp | 1.2 | overflow best 0.4072 last 0.4477 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | 3_3_place_gp | 1.1 | overflow best 0.6052 last 0.6052 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v6-3736161 | kv3_pv_v6 | 3_3_place_gp | 1.1 | overflow best 0.4188 last 0.4188 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 5.6 | last meaningful line 5.5 h ago (8/8 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-628659 | s2eco-dp_ot_s81sl_leaf__t51 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_225540_pg_57051 | so_225540_pg_57051 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_558262_ff_97312 | so_558262_ff_97312 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_558262_tt_97312 | so_558262_tt_97312 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_855922_pg_44315 | so_855922_pg_44315 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3640719 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2656604-2566 | 2656604 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 11.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3704308-10281 | 3704308 | view | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-612296 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 12.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-3313578 | s2eco-dp_ot_s81sl_leaf__t41 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3493535 | s2eco-dp_ot_s81sl_leaf__t73 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3645598_ff_77230 | so_3645598_ff_77230 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3645598_tt_77230 | so_3645598_tt_77230 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_633393_short_e1c3eaf9b8 | so_633393_short_e1c3eaf9b8 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 4.5 | last meaningful line 0.5 h ago (428/429 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3492917 | kv3_hg_v1__r889141819 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 3.2 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 3.5 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 3.2 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3463222-10526 | 3463222 | s81.t.ot_s81sl_leaf__t62 | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2300165-22150 | 2300165 | def | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv799da6f8-3593051 | s2eco-col_h10_r1__t1 | - | 2.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pvce76611c-3604765 | s2eco-col_h10_r1__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1311022-26136 | 1311022 | winroute | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1580145-18139 | 1580145 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1580146-32556 | 1580146 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv0713a75a-1630000 | s2eco-col_h10_r1__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p1__t1__pvb49c16c8-1986944 | s2eco-col_h9_r0_p1__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-2300356 | s2eco-col_h9_r0_p2__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1912008 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-145579 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14-3962618 | s2eco-dp_col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1354568_short_7e6edf9eeb | so_1354568_short_7e6edf9eeb | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r0_p4__t1__pvcc166a6d-545584 | s2eco-col_h10_r0_p4__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1466350 | s2eco-col_h10_r2__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-399979 | col_h10_r0_p4__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-395862 | col_h10_r0_p4__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-731079 | s2eco-col_h9_r0_p2__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-1990625 | s2eco-col_h9_r0_p3__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3228588_ff_997 | so_3228588_ff_997 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3228588_tt_997 | so_3228588_tt_997 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2583869-22039 | 2583869 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p1__t1__pvb3e2a60a-3724712 | s2eco-col_h9_r0_p1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3384383 | s2eco-col_h9_r0_p4__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p5__t1__pvf71da13a-3376372 | s2eco-col_h9_r0_p5__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2675876 | col_h10_r0_p4__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1815625-16660 | 1815625 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3686883-555 | 3686883 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r0_p4__t1__pv07945c1e-2620005 | s2eco-col_h10_r0_p4__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r2__t1__clac068e56-2588751 | s2eco-col_h10_r2__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3119293_pg_43719 | so_3119293_pg_43719 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1897451 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc7 | otc-1158383-20436 | 1158383 | scan | 7.4 | last meaningful line 7.1 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 7.1 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 5_2_route | 29.8 | drt_violations best 36 last 50 rows 59 | before-window best 104018, window best 36 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 9.8 | overflow best 0.2186 last 0.4791 rows 470 | before-window best 0.2976, window best 0.2186 | PROGRESS: overflow improved 26.5 % in window |  |
| intel2 | dpkit-ot_s81sl_leaf__t15-3461746 | ot_s81sl_leaf__t15 | 5_1_grt | 0.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 33.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 41.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 53.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv74ebbc00-4023329 | s2eco-col_h10_r1__t1 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-3485318 | s2eco-col_h10_r1__t1 | - | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-1346980 | s2eco-dp_kv3_pc_v1 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-1155712 | s2eco-dp_ot_s81sl_leaf__t28 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 10.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 15.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 21.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 40.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 40.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 4_1_cts | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 14.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 18.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 17.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | stage1 | 30.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 19.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 14.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 34.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 15.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 35.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 29.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 98.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 97.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 35.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 9.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 55.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 55.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 36.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 39.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 29.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 32.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 40.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 40.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 54.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 7.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 7.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 4_1_cts | 17.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 74.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-323258-26962 | 323258 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-1914176 | s2eco-dp_col_h9_r0_p1__t1 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1786512 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t45-3287653 | s2eco-dp_ot_s81sl_leaf__t45 | - | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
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
