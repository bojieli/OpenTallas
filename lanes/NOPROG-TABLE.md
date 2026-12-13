# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 07:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 4, 'YOUNG': 116, 'NO-DATA': 48, 'KEEP': 42, 'PROGRESS': 22, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 28.8 | last meaningful line 12.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 41.8 | overflow best 0.2268 last 0.4514 rows 3982 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 8.2 | repair_TNS best 1.10582e+06 last 1.10582e+06 rows 7 | before-window best 1.11657e+06, window best 1.10582e+06 | NO-PROGRESS: repair_TNS best 1.10582e+06 vs 1.11657e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 34.1 | overflow best 0.2186 last 0.4109 rows 2471 | before-window best 0.2186, window best 0.3656 | NO-PROGRESS: overflow best 0.3656 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 78.7 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 28.8 | last meaningful line 13.6 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 13.6 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 28.8 | last meaningful line 13.6 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 13.6 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 28.8 | last meaningful line 13.6 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 13.6 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc14 | otc-2989129-11467 | 2989129 | 5_1_grt | 5.9 | grt rounds 1 overflow 5:54247 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-2990869-28425 | 2990869 | 5_1_grt | 5.9 | grt rounds 1 overflow 5:53950 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-2996714-25686 | 2996714 | 5_1_grt | 5.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_1_grt | 5.1 | grt rounds 2 overflow 5:17706 -> 10:1063 | GRT-LABEL: DESIGN-FAIL: overflow 1063 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 6_report | 15.4 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6-1855528 | kv3_pv_v6 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 6.5 | last meaningful line 0.2 h ago (375/376 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-3554417 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.8 | overflow best 0.3038 last 0.587 rows 61 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-3492298 | ot_s81sl_leaf__t15 | 3_3_place_gp | 1.8 | overflow best 0.2813 last 0.2813 rows 183 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (293/293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-3490951 | ot_s81sl_leaf__t6 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-1856729 | ot_s81sl_leaf__t7 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 1.8 | last meaningful line 0.0 h ago (402/402 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.7416 last 0.7416 rows 29 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 1.8 | overflow best 0.6458 last 0.6458 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | otc-1767578-5505 | 1767578 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1818323-6792 | 1818323 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1840554-13927 | 1840554 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1842970-5991 | 1842970 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1850800-27005 | 1850800 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1891482-32391 | 1891482 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1903476-17370 | 1903476 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2251623-3150 | 2251623 | s2close.queue | 2.7 | last meaningful line 2.5 h ago (12/12 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 1.8 | repair_Remaining best 138465 last 138465 rows 71 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | run | 1.8 | last meaningful line 0.0 h ago (8470/8470 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1121557_pg_51333 | so_1121557_pg_51333 | pg_check | 1.8 | last meaningful line 1.0 h ago (36/36 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t13_25 | tiles_chainSb_tiles_t13_25 | drt | 1.0 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t17_14 | tiles_chainSb_tiles_t17_14 | drt | 0.0 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t21_8 | tiles_chainSb_tiles_t21_8 | drt | 0.1 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t25_27 | tiles_chainSb_tiles_t25_27 | drt | 0.2 | last meaningful line 0.0 h ago (992/992 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | acl-1936455 | acl | s2close.queue | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 4_1_cts | 6.2 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 5_1_grt | 7.6 | last meaningful line 1.8 h ago (375/1383 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.9 | last meaningful line 1.5 h ago (342/1349 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_2_route | 4.9 | last meaningful line 0.5 h ago (299/300 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.8 | last meaningful line 3.8 h ago (330/1337 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 10.7 | last meaningful line 5.0 h ago (1516/2525 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1294965-32245 | 1294965 | abstract_exact | 1.1 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 4.4 | last meaningful line 0.2 h ago (707/707 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1318593 | s2eco-dp_kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 12.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3184806 | s2eco-dp_ot_s81sl_leaf__t38 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2447463 | s2eco-dp_ot_s81sl_leaf__t65 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1895409_ff_33000 | so_1895409_ff_33000 | flow_resume_launch | 0.4 | last meaningful line 0.3 h ago (54/54 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_1895409_tt_33000 | so_1895409_tt_33000 | flow_resume_launch | 0.4 | last meaningful line 0.3 h ago (54/54 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t11_26 | tiles_chainSb_tiles_t11_26 | drt | 0.0 | last meaningful line 0.0 h ago (686/686 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t18_9 | tiles_chainSb_tiles_t18_9 | drt | 0.6 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t19_15 | tiles_chainSb_tiles_t19_15 | drt | 0.9 | last meaningful line 0.1 h ago (586/586 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_26 | tiles_chainSb_tiles_t20_26 | drt | 0.1 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t21_20 | tiles_chainSb_tiles_t21_20 | drt | 0.3 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t8_10 | tiles_chainSb_tiles_t8_10 | drt | 0.2 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1399/1414 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 6_report | 9.0 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 38.9 | drt_violations best 33 last 33 rows 7 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 25.8 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 7.9 | last meaningful line 0.3 h ago (386/387 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 2.7 | overflow best 0.2285 last 0.3314 rows 419 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 6.1 | last meaningful line 0.3 h ago (319/320 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 5.5 | last meaningful line 0.5 h ago (313/314 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-2451591-27442 | 2451591 | signal | 1.1 | repair_Remaining best 190753 last 190753 rows 66 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-274210-22208 | 274210 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 58.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3132970-9239 | 3132970 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3142965-27221 | 3142965 | run | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3149409-23989 | 3149409 | winroute | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3160705-12738 | 3160705 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3162443-9521 | 3162443 | grt | 0.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3162626-31979 | 3162626 | grt | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3172095-3944 | 3172095 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3192957-17879 | 3192957 | matched | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3199009-20306 | 3199009 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-571162-7843 | 571162 | route | 3.6 | last meaningful line 0.2 h ago (304/304 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-862084 | s2eco-dp_ot_s81sl_leaf__t44 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-1371649 | s2eco-dp_slw_hc2 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc14 | so_2089829_pg_9028 | so_2089829_pg_9028 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 4.5 | last meaningful line 0.5 h ago (377/378 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2694261 | kv3_pv_v1n | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (280/280 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-212453-2722 | 212453 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3612504_ff_4773 | so_3612504_ff_4773 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_3612504_tt_4773 | so_3612504_tt_4773 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_3741972_ff_84483 | so_3741972_ff_84483 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | so_3741972_tt_84483 | so_3741972_tt_84483 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 5_1_grt | 7.7 | last meaningful line 1.8 h ago (420/1433 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3019315 | kv3_hub_Wi | 5_1_grt | 2.7 | last meaningful line 1.5 h ago (385/1398 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 4.3 | last meaningful line 0.5 h ago (372/373 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 4.3 | last meaningful line 0.8 h ago (374/375 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 5.1 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 5.0 | last meaningful line 0.8 h ago (382/383 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 6.5 | drt_violations best 58072 last 58072 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 6.5 | last meaningful line 0.5 h ago (321/322 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | so_15935_pg_50157 | so_15935_pg_50157 | pg_check | 1.4 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_24 | tiles_chainSb_tiles_t16_24 | drt | 0.5 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_3 | tiles_chainSb_tiles_t16_3 | drt | 0.4 | last meaningful line 0.0 h ago (1019/1019 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t18_13 | tiles_chainSb_tiles_t18_13 | drt | 0.8 | last meaningful line 0.1 h ago (453/453 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_23 | tiles_chainSb_tiles_t19_23 | drt | 0.8 | last meaningful line 0.1 h ago (521/521 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t6_28 | tiles_chainSb_tiles_t6_28 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_17 | tiles_chainSb_tiles_t9_17 | drt | 0.4 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 2.3 | last meaningful line 1.0 h ago (309/310 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-487547 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9337 last 0.9337 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | otc-1676385-2697 | 1676385 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1682075-6243 | 1682075 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1731372-16969 | 1731372 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1933729-16572 | 1933729 | winroute | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1966260-23977 | 1966260 | span | 0.0 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1968286-14086 | 1968286 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1968289-12227 | 1968289 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3774741-17148 | 3774741 | 5_1_grt | 2.3 | last meaningful line 1.5 h ago (313/1330 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3953195-32140 | 3953195 | 3_3_place_gp | 2.1 | overflow best 0.8446 last 0.8446 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-503258-17465 | 503258 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-786731-23598 | 786731 | final.truth | 1.2 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-130567 | s2eco-dp_hd_ctl | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 11.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1018384 | s2eco-eng__t1 | route | 2.9 | last meaningful line 0.2 h ago (411/411 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | so_1627013_ff_40537 | so_1627013_ff_40537 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1627013_tt_40537 | so_1627013_tt_40537 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3940360_pg_14906 | so_3940360_pg_14906 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_519570_short_df485747e2 | so_519570_short_df485747e2 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t10_20 | tiles_chainSb_tiles_t10_20 | drt | 0.1 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t15_16 | tiles_chainSb_tiles_t15_16 | drt | 0.5 | last meaningful line 0.0 h ago (865/865 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t18_17 | tiles_chainSb_tiles_t18_17 | drt | 0.8 | last meaningful line 0.1 h ago (712/712 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t19_9 | tiles_chainSb_tiles_t19_9 | drt | 0.1 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t24_15 | tiles_chainSb_tiles_t24_15 | drt | 0.0 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t4_5 | tiles_chainSb_tiles_t4_5 | drt | 0.0 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-bk_sel__t2-2071938 | bk_sel__t2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 8.1 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 8.2 | last meaningful line 3.3 h ago (49/49 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 27.5 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 27.7 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 27.5 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 28.0 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | abstract_exact | 8.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.9 | last meaningful line 2.8 h ago (85/85 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.9 | last meaningful line 3.0 h ago (98/98 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.9 | last meaningful line 4.8 h ago (72/72 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | otc-1347934-10968 | 1347934 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1611094-29668 | 1611094 | 5_1_grt | 6.3 | last meaningful line 1.0 h ago (362/1373 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-1621565-23426 | 1621565 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2375191-24462 | 2375191 | xfdpl | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2541596-1297 | 2541596 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | 5_1_grt | 7.0 | last meaningful line 1.2 h ago (363/1374 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 2.8 | repair_Violations best 2.65823e+06 last 2.65824e+06 rows 39 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | otc-996356-29534 | 996356 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_1152707_short_a880334283 | so_1152707_short_a880334283 | abstract_exact | 0.6 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1591718_ff_34551 | so_1591718_ff_34551 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1591718_tt_34551 | so_1591718_tt_34551 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_3979277_pg_72488 | so_3979277_pg_72488 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 30.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 4_2_tapbal_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2154995-24069 | 2154995 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3268345 | s2eco-col_h9_r2__t1 | - | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3159472-24323 | 3159472 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 15.4 | last meaningful line 3.0 h ago (441/442 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-631856-13730 | 631856 | ctsgrt | 6.7 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 7.2 | last meaningful line 7.0 h ago (7/7 lines) | PROGRESS: computing (4.89 cores), quiet 7.03 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 7.3 | last meaningful line 7.2 h ago (17/17 lines) | PROGRESS: computing (4.78 cores), quiet 7.25 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 8.1 | last meaningful line 0.0 h ago (2537/2537 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 17.6 | last meaningful line 9.5 h ago (12/12 lines) | PROGRESS: computing (1 cores), quiet 9.49 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 10.6 | repair_TNS best 585085 last 585085 rows 1 | PROGRESS: one repair_TNS row and no baseline a window old: not a measurement of progress |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 12.5 | drt_violations best 9474 last 9474 rows 3 | before-window best 116185, window best 9474 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 12.5 | drt_violations best 143829 last 143829 rows 1 | before-window best 143829, window best 143829 | PROGRESS: drt_violations: active iteration at 51650 < best completed total 143829 (in-iter |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 11.4 | drt_violations best 99806 last 99806 rows 1 | before-window best 99806, window best 99806 | PROGRESS: drt_violations: active iteration at 27496 < best completed total 99806 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 11.9 | drt_violations best 84083 last 84083 rows 1 | before-window best 84083, window best 84083 | PROGRESS: drt_violations: active iteration at 15928 < best completed total 84083 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 11.9 | drt_violations best 5189 last 5189 rows 3 | before-window best 75118, window best 5189 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 11.4 | drt_violations best 8993 last 8993 rows 2 | before-window best 73573, window best 8993 | PROGRESS: drt_violations improved 87.8 % in window |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 11.4 | drt_violations best 76578 last 76578 rows 1 | before-window best 76578, window best 76578 | PROGRESS: drt_violations: active iteration at 24716 < best completed total 76578 (in-itera |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 11.7 | drt_violations best 80973 last 80973 rows 1 | before-window best 80973, window best 80973 | PROGRESS: drt_violations: active iteration at 52771 < best completed total 80973 (in-itera |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 10.6 | grt_hold_TNS best 1.05542e+06 last 1.05542e+06 rows 15 | before-window best 1.2135e+06, window best 1.05542e+06 | PROGRESS: grt_hold_TNS improved 13.0 % in window |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 7.9 | drt_violations best 571 last 571 rows 11 | before-window best 134073, window best 571 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 7.9 | drt_violations best 257165 last 257165 rows 1 | before-window best 257165, window best 257165 | PROGRESS: drt_violations: active iteration at 38699 < best completed total 257165 (in-iter |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 8.1 | last meaningful line 0.4 h ago (441/441 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 56.6 | overflow best 0.2979 last 0.3811 rows 280 | before-window best 0.3373, window best 0.2979 | PROGRESS: overflow improved 11.7 % in window |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 8.6 | last meaningful line 6.5 h ago (50/50 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 28.7 | last meaningful line 3.2 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 34.9 |  | PAUSED: container cgroup is frozen |  |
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
