# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 10:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'YOUNG': 88, 'NO-DATA': 37, 'KEEP': 44, 'PROGRESS': 17, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 20.6 | last meaningful line 12.5 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORTED (cancel next pass) |
| epyc14 | otc-3405756-725 | 3405756 | run | 13.6 | repair_TNS best 475452 last 475452 rows 6 | before-window best 483428, window best 475452 | NO-PROGRESS: repair_TNS best 475452 vs 483428 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 44.8 | overflow best 0.2268 last 0.5586 rows 4252 | before-window best 0.2268, window best 0.3878 | NO-PROGRESS: overflow best 0.3878 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 11.2 | repair_TNS best 1.05363e+06 last 1.05363e+06 rows 2 | before-window best 1.05526e+06, window best 1.05363e+06 | NO-PROGRESS: repair_TNS best 1.05363e+06 vs 1.05526e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 37.1 | overflow best 0.2186 last 0.5013 rows 2714 | before-window best 0.2186, window best 0.359 | NO-PROGRESS: overflow best 0.359 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 59.6 | overflow best 0.2979 last 0.3293 rows 441 | before-window best 0.2979, window best 0.3098 | NO-PROGRESS: overflow best 0.3098 vs 0.2979 before window: < 2 % in 6 h | CANCELLED |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 81.7 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 1.1 | grt rounds 1 overflow 5:56711 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_1_grt | 2.9 | grt rounds 1 overflow 5:55981 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 4.8 | overflow best 0.7262 last 0.7629 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 4.8 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 9.5 | last meaningful line 0.5 h ago (387/388 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 4.8 | drt_violations best 35239 last 35239 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-257129 | ot_s81sl_leaf__t29 | 5_1_grt | 1.3 | last meaningful line 0.5 h ago (279/1294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-288216 | ot_s81sl_leaf__t6 | 5_1_grt | 1.3 | last meaningful line 0.3 h ago (281/1292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-1936184 | ot_s81sl_leaf__t7 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8754 last 0.8978 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-4076792 | ot_s81sl_leaf__t72 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 4.8 | overflow best 0.1717 last 0.3639 rows 629 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.5 h ago (99/99 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 4.8 | overflow best 0.2979 last 0.6971 rows 203 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | otc-1974844-12588 | 1974844 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1979997-23777 | 1979997 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1994046-15218 | 1994046 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1995513-5002 | 1995513 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2962053-17548 | 2962053 | run | 2.4 | last meaningful line 1.0 h ago (1400/1400 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 4.8 | repair_TNS best 947229 last 947229 rows 6 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | 5_1_grt | 4.8 | grt_hold_TNS best 1.14224e+06 last 1.14224e+06 rows 6 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | so_1317113_ff_37828 | so_1317113_ff_37828 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_1317113_tt_37828 | so_1317113_tt_37828 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_2136372_pg_89103 | so_2136372_pg_89103 | pg_check | 1.3 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 5_1_grt | 9.2 | last meaningful line 0.0 h ago (386/387 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 6_report | 7.9 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 3.1 | repair_Violations best 16452 last 16695 rows 151 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 2.9 | repair_Remaining best 272662 last 272662 rows 244 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-33532-19404 | 33532 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-338490-23680 | 338490 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4013929-12944 | 4013929 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3616974 | s2eco-dp_ot_s81sl_leaf__t38 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_2_route | 4.0 | drt_violations best 84025 last 84025 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 28.8 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 5.7 | overflow best 0.0989 last 0.1241 rows 1078 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 61.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3160705-12738 | 3160705 | grt | 3.1 | last meaningful line 0.3 h ago (1460/1461 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-3162626-31979 | 3162626 | grt | 3.1 | last meaningful line 0.0 h ago (1468/1468 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-328504-27514 | 328504 | route | 1.2 | last meaningful line 0.2 h ago (310/310 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-330165-5749 | 330165 | route | 1.2 | last meaningful line 0.2 h ago (294/294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-330752-19647 | 330752 | route | 1.2 | last meaningful line 0.2 h ago (310/310 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-320536 | s2eco-dp_ot_s81sl_leaf__t44 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-4095095 | s2eco-dp_slw_hc2 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hg_v1p2-3870931 | kv3_hg_v1p2 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 7.3 | drt_violations best 101859 last 101859 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1649478 | kv3_pv_v1n | 5_1_grt | 1.7 | last meaningful line 0.3 h ago (409/413 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | generate_abstract | 14.7 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | abstract_exact | 14.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | abstract_exact | 14.1 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | abstract_exact | 14.1 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-363009 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.7 | overflow best 0.297 last 0.3077 rows 201 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-3043973-30923 | 3043973 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3770328-4342 | 3770328 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3775842-6005 | 3775842 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3856082-30027 | 3856082 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3863786-15249 | 3863786 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-491628-25797 | 491628 | session | 2.6 | last meaningful line 0.1 h ago (937/937 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | so_3722895_short_654b47f09f | so_3722895_short_654b47f09f | generate_abstract | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | acl-1642526 | acl | s2close.queue | 1.5 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | abstract_exact | 10.9 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3112242 | kv3_hg_v3 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 7.3 | drt_violations best 77211 last 77211 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 7.3 | last meaningful line 0.8 h ago (386/387 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 8.1 | last meaningful line 0.5 h ago (383/384 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 8.1 | last meaningful line 0.8 h ago (387/388 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 8.0 | last meaningful line 0.8 h ago (392/393 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.3 h ago (359/359 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2268874-3925 | 2268874 | abstract_exact | 0.4 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc8 | so_2373469_ff_40510 | so_2373469_ff_40510 | signoff_stage2_20261213_173415 | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_2373469_tt_40510 | so_2373469_tt_40510 | signoff_stage2_20261213_173415 | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_2410798_ff_63267 | so_2410798_ff_63267 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (183/183 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_2410798_tt_63267 | so_2410798_tt_63267 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (183/183 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 5.3 | last meaningful line 0.8 h ago (319/320 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 5.3 | last meaningful line 0.8 h ago (344/345 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-2511466 | ot_s81sl_leaf__t69 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.3 | overflow best 0.302 last 0.302 rows 108 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-1028646-4162 | 1028646 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-1437805-14455 | 1437805 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 0.3 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2017846-25241 | 2017846 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 2.8 | last meaningful line 2.7 h ago (147/147 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (175/175 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-2899562-23020 | 2899562 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-4171489-4370 | 4171489 | run | 1.3 | last meaningful line 0.1 h ago (11463/11464 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-705692-20285 | 705692 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-902751-25997 | 902751 | route | 0.8 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-907127-16704 | 907127 | route | 0.8 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-1238754 | s2eco-dp_hd_ctl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 5.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1139492_short_cbc56ec4f2 | so_1139492_short_cbc56ec4f2 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2430386_ff_35176 | so_2430386_ff_35176 | sta | 0.2 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2430386_tt_35176 | so_2430386_tt_35176 | sta | 0.2 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 11.1 | last meaningful line 2.5 h ago (8259/8259 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 30.5 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 30.7 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | s2close.queue | 30.5 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 6.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | s2close.queue | 31.0 | last meaningful line 1.6 h ago (3/3 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 9.9 | last meaningful line 5.8 h ago (85/85 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel2 | ot-rb-642732-0-digest | ot-rb-642732-0-digest | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1264755-23826 | 1264755 | ctsgrt | 1.7 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 3.1 | repair_Violations best 6608 last 6849 rows 65 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 4.3 | repair_Violations best 6394 last 6394 rows 5 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | otc-418096-19125 | 418096 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-462077-28593 | 462077 | s2close.queue | 2.0 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 5.8 | repair_Violations best 1.03505e+06 last 1.03505e+06 rows 41 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-1820595 | s2eco-dp_kv3_hg | s2close.queue | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3750394 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2556280_ff_91318 | so_2556280_ff_91318 | abstract_exact | 1.0 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_2556280_tt_91318 | so_2556280_tt_91318 | abstract_exact | 1.0 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_3758536_ff_36880 | so_3758536_ff_36880 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3758536_tt_36880 | so_3758536_tt_36880 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3717638 | s2eco-col_h9_r2__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3879579 | s2eco-col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3348697 | s2eco-col_h9_r2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-4003640 | s2eco-col_h9_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3711624 | col_h10_r0_p1__t1 | 3_5_place_dp | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4081387 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 18.4 | last meaningful line 1.2 h ago (447/448 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-631856-13730 | 631856 | ctsgrt | 9.7 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 14.8 | last meaningful line 6.8 h ago (330/1340 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 10.9 | drt_violations best 120327 last 120327 rows 1 | before-window best 120327, window best 120327 | PROGRESS: drt_violations: active iteration at 70982 < best completed total 120327 (in-iter |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 9.1 | drt_violations best 234712 last 234712 rows 1 | before-window best 234712, window best 234712 | PROGRESS: drt_violations: active iteration at 124436 < best completed total 234712 (in-ite |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 8.5 | drt_violations best 231303 last 231303 rows 1 | before-window best 231303, window best 231303 | PROGRESS: drt_violations: active iteration at 197542 < best completed total 231303 (in-ite |  |
| epyc14 | otc-571162-7843 | 571162 | route | 6.6 | last meaningful line 0.4 h ago (361/361 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 15.2 | drt_violations best 129 last 129 rows 14 | before-window best 143829, window best 129 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 14.1 | drt_violations best 57 last 57 rows 53 | before-window best 99806, window best 57 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 14.4 | drt_violations best 4856 last 4856 rows 3 | before-window best 80973, window best 4856 | PROGRESS: drt_violations improved 94.0 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 13.4 | grt_hold_TNS best 982214 last 982214 rows 21 | before-window best 1.15197e+06, window best 982214 | PROGRESS: grt_hold_TNS improved 14.7 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 9.5 | drt_violations best 73 last 73 rows 7 | before-window best 58072, window best 73 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 9.5 | drt_violations best 91866 last 91866 rows 1 | before-window best 91866, window best 91866 | PROGRESS: drt_violations: active iteration at 58583 < best completed total 91866 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 10.9 | drt_violations best 32 last 32 rows 16 | before-window best 257165, window best 32 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 11.1 | last meaningful line 0.2 h ago (490/490 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.9 | last meaningful line 6.0 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 6.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 9.9 | last meaningful line 7.8 h ago (72/72 lines) | PROGRESS: computing (1 cores), quiet 7.78 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 37.9 |  | PAUSED: container cgroup is frozen |  |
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
