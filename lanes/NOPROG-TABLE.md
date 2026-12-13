# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'GRT-LABEL': 3, 'YOUNG': 114, 'NO-DATA': 43, 'KEEP': 44, 'PROGRESS': 21, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 28.5 | last meaningful line 12.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc14 | otc-3405756-725 | 3405756 | run | 10.4 | repair_TNS best 593098 last 593098 rows 2 | before-window best 594756, window best 593098 | NO-PROGRESS: repair_TNS best 593098 vs 594756 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 41.5 | overflow best 0.2268 last 0.4532 rows 3967 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 7.9 | repair_TNS best 1.10946e+06 last 1.10946e+06 rows 5 | before-window best 1.11657e+06, window best 1.10946e+06 | NO-PROGRESS: repair_TNS best 1.10946e+06 vs 1.11657e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 33.8 | overflow best 0.2186 last 0.4254 rows 2449 | before-window best 0.2186, window best 0.3656 | NO-PROGRESS: overflow best 0.3656 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 78.4 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 28.5 | last meaningful line 13.3 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 28.5 | last meaningful line 13.3 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 28.5 | last meaningful line 13.3 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc14 | otc-2990869-28425 | 2990869 | 5_1_grt | 5.7 | grt rounds 1 overflow 5:53950 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_1_grt | 4.9 | grt rounds 2 overflow 5:17706 -> 10:1063 | GRT-LABEL: DESIGN-FAIL: overflow 1063 at round 10 > 1000 |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:56361 -> 10:23649 | GRT-LABEL: DESIGN-FAIL: overflow 23649 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 6_report | 15.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 3_4_place_resized | 1.6 | last meaningful line 0.2 h ago (384/384 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 6.3 | last meaningful line 0.3 h ago (373/374 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-3554417 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.6 | overflow best 0.4478 last 0.4792 rows 30 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-3492298 | ot_s81sl_leaf__t15 | 3_3_place_gp | 1.6 | overflow best 0.3041 last 0.3202 rows 134 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (293/293 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-3490424 | ot_s81sl_leaf__t29 | 3_4_place_resized | 1.6 | repair_Remaining best 114468 last 114468 rows 40 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-3490951 | ot_s81sl_leaf__t6 | 3_3_place_gp | 1.6 | overflow best 0.249 last 0.249 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3491823 | ot_s81sl_leaf__t7 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_1_place_gp_skip_io | 1.6 | overflow best 0.1418 last 0.1418 rows 36 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9679 last 0.9704 rows 17 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3536198 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 1.6 | overflow best 0.8095 last 0.8095 rows 17 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | otc-2251623-3150 | 2251623 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (12/12 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 1.6 | repair_Remaining best 160465 last 160465 rows 49 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | 5_1_grt | 1.6 | repair_Remaining best 54146 last 54146 rows 158 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 5_1_grt | 6.5 | last meaningful line 0.1 h ago (363/365 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 10.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 7.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1121557_pg_51333 | so_1121557_pg_51333 | pg_check | 1.6 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t13_25 | tiles_chainSb_tiles_t13_25 | drt | 0.8 | last meaningful line 0.1 h ago (254/254 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t16_1 | tiles_chainSb_tiles_t16_1 | drt | 0.2 | last meaningful line 0.0 h ago (882/882 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t6_7 | tiles_chainSb_tiles_t6_7 | drt | 0.5 | last meaningful line 0.0 h ago (1061/1061 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t9_7 | tiles_chainSb_tiles_t9_7 | drt | 0.6 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | acl-1936455 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 5_1_grt | 7.4 | last meaningful line 1.5 h ago (375/1382 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.6 | last meaningful line 1.3 h ago (342/1349 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_2_route | 4.7 | last meaningful line 0.5 h ago (297/298 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.5 | last meaningful line 3.5 h ago (330/1337 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 10.4 | last meaningful line 4.7 h ago (1516/2524 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-1294965-32245 | 1294965 | abstract_exact | 0.9 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 4.2 | last meaningful line 0.4 h ago (656/656 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1318593 | s2eco-dp_kv3_pc_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 12.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3184806 | s2eco-dp_ot_s81sl_leaf__t38 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2447463 | s2eco-dp_ot_s81sl_leaf__t65 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | so_1895409_ff_33000 | so_1895409_ff_33000 | flow_resume_launch | 0.2 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1895409_tt_33000 | so_1895409_tt_33000 | flow_resume_launch | 0.2 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t18_9 | tiles_chainSb_tiles_t18_9 | drt | 0.3 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t19_15 | tiles_chainSb_tiles_t19_15 | drt | 0.6 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_10 | tiles_chainSb_tiles_t20_10 | drt | 0.6 | last meaningful line 0.0 h ago (702/702 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t21_20 | tiles_chainSb_tiles_t21_20 | drt | 0.0 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t21_21 | tiles_chainSb_tiles_t21_21 | drt | 0.3 | last meaningful line 0.0 h ago (601/601 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t29_5 | tiles_chainSb_tiles_t29_5 | drt | 0.0 | last meaningful line 0.0 h ago (492/492 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (284/1303 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 38.7 | drt_violations best 59 last 59 rows 6 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 25.5 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 7.6 | last meaningful line 0.2 h ago (384/385 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 2.5 | overflow best 0.2437 last 0.342 rows 353 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 5.9 | last meaningful line 0.5 h ago (317/318 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 5.2 | last meaningful line 0.7 h ago (311/312 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-2451591-27442 | 2451591 | signal | 0.8 | last meaningful line 0.0 h ago (1336/1337 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-274210-22208 | 274210 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 58.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2931651-28000 | 2931651 | apply | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2989129-11467 | 2989129 | runG | 5.7 | last meaningful line 0.2 h ago (13686/13687 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | otc-2996714-25686 | 2996714 | runG | 5.7 | last meaningful line 0.0 h ago (12678/12678 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | otc-3019187-6360 | 3019187 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-492461-13439 | 492461 | lower | 3.5 | last meaningful line 0.0 h ago (952/952 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-571162-7843 | 571162 | route | 3.4 | last meaningful line 0.2 h ago (302/302 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-862084 | s2eco-dp_ot_s81sl_leaf__t44 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-1371649 | s2eco-dp_slw_hc2 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc14 | so_2539116_ff_31265 | so_2539116_ff_31265 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 4.3 | last meaningful line 0.3 h ago (377/378 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2694261 | kv3_pv_v1n | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (279/279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3950867-26 | 3950867 | session | 0.1 | last meaningful line 0.1 h ago (1705/1705 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3989365-23380 | 3989365 | short_scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4108061-26178 | 4108061 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3612504_ff_4773 | so_3612504_ff_4773 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3612504_tt_4773 | so_3612504_tt_4773 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3741972_ff_84483 | so_3741972_ff_84483 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_3741972_tt_84483 | so_3741972_tt_84483 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 5_1_grt | 7.4 | last meaningful line 1.5 h ago (420/1433 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3019315 | kv3_hub_Wi | 5_1_grt | 2.4 | last meaningful line 1.2 h ago (385/1396 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 4.1 | last meaningful line 0.7 h ago (370/371 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 4.1 | last meaningful line 0.5 h ago (374/375 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 4.9 | last meaningful line 0.2 h ago (215/215 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 4.7 | last meaningful line 0.5 h ago (382/383 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 6.3 | drt_violations best 58072 last 58072 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (321/322 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_15935_pg_50157 | so_15935_pg_50157 | pg_check | 1.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_24 | tiles_chainSb_tiles_t16_24 | drt | 0.3 | last meaningful line 0.0 h ago (597/597 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_3 | tiles_chainSb_tiles_t16_3 | drt | 0.1 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t18_13 | tiles_chainSb_tiles_t18_13 | drt | 0.5 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_23 | tiles_chainSb_tiles_t19_23 | drt | 0.5 | last meaningful line 0.0 h ago (511/511 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t4_25 | tiles_chainSb_tiles_t4_25 | drt | 0.4 | last meaningful line 0.0 h ago (773/773 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_17 | tiles_chainSb_tiles_t9_17 | drt | 0.2 | last meaningful line 0.0 h ago (616/616 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 2.1 | last meaningful line 0.8 h ago (309/310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-487547 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 1.2 | overflow best 0.6512 last 0.6512 rows 24 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3761817 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.1 | overflow best 0.297 last 0.3227 rows 72 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-1676385-2697 | 1676385 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1681902-7115 | 1681902 | winroute | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1682075-6243 | 1682075 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1691362-5061 | 1691362 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1711484-18553 | 1711484 | TC-connected | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1728843-2938 | 1728843 | span | 0.0 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3774741-17148 | 3774741 | run | 2.1 | last meaningful line 0.2 h ago (11063/11064 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-3953195-32140 | 3953195 | place | 1.9 | last meaningful line 1.5 h ago (517/517 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-503258-17465 | 503258 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-786731-23598 | 786731 | final.truth | 1.0 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-130567 | s2eco-dp_hd_ctl | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 11.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1018384 | s2eco-eng__t1 | route | 2.7 | last meaningful line 0.2 h ago (409/409 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | so_1627013_ff_40537 | so_1627013_ff_40537 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1627013_tt_40537 | so_1627013_tt_40537 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3940360_ff_14906 | so_3940360_ff_14906 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | so_3940360_tt_14906 | so_3940360_tt_14906 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | so_519570_short_df485747e2 | so_519570_short_df485747e2 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_948964_short_dfb1ebecc3 | so_948964_short_dfb1ebecc3 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t15_16 | tiles_chainSb_tiles_t15_16 | drt | 0.2 | last meaningful line 0.0 h ago (799/799 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t18_17 | tiles_chainSb_tiles_t18_17 | drt | 0.5 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t24_19 | tiles_chainSb_tiles_t24_19 | drt | 0.3 | last meaningful line 0.0 h ago (661/661 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t26_20 | tiles_chainSb_tiles_t26_20 | drt | 0.4 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t27_4 | tiles_chainSb_tiles_t27_4 | drt | 0.0 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t6_12 | tiles_chainSb_tiles_t6_12 | drt | 0.4 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.9 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.9 | last meaningful line 3.0 h ago (49/49 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 27.2 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 27.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 27.2 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | generate_abstract | 27.7 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | abstract_exact | 8.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.6 | last meaningful line 2.5 h ago (85/85 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.6 | last meaningful line 2.8 h ago (98/98 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.6 | last meaningful line 4.5 h ago (72/72 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | otc-1347934-10968 | 1347934 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1393471-21642 | 1393471 | replay | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | 5_1_grt | 6.1 | last meaningful line 0.8 h ago (362/1371 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | otc-1621565-23426 | 1621565 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1684476-2198 | 1684476 | replay | 0.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2541596-1297 | 2541596 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | 5_1_grt | 6.7 | last meaningful line 1.0 h ago (363/1374 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 2.6 | repair_Violations best 2.65823e+06 last 2.65824e+06 rows 39 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | otc-996356-29534 | 996356 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_1152707_short_a880334283 | so_1152707_short_a880334283 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1591718_ff_34551 | so_1591718_ff_34551 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1591718_tt_34551 | so_1591718_tt_34551 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3979277_short_3b56dff434 | so_3979277_short_3b56dff434 | abstract_exact | 0.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 30.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 4_2_tapbal_grt | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1373280-31128 | 1373280 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3268345 | s2eco-col_h9_r2__t1 | - | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1770396_short_c2bc6ea0e7 | so_1770396_short_c2bc6ea0e7 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-631612 | s2eco-col_h9_r1__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col_cls_pv45d0c698 | s81col_cls_pv45d0c698 | - | 0.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 15.2 | last meaningful line 2.8 h ago (441/442 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 7.0 | last meaningful line 6.8 h ago (7/7 lines) | PROGRESS: computing (6.84 cores), quiet 6.78 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 7.0 | last meaningful line 7.0 h ago (17/17 lines) | PROGRESS: computing (5.17 cores), quiet 7 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 8.8 | drt_violations best 0 last 0 rows 16 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 7.9 | last meaningful line 0.0 h ago (2481/2481 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 17.4 | last meaningful line 9.2 h ago (12/12 lines) | PROGRESS: computing (1 cores), quiet 9.24 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 12.2 | drt_violations best 9474 last 9474 rows 3 | before-window best 116185, window best 9474 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 12.2 | drt_violations best 143829 last 143829 rows 1 | before-window best 143829, window best 143829 | PROGRESS: drt_violations: active iteration at 67308 < best completed total 143829 (in-iter |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 11.1 | drt_violations best 99806 last 99806 rows 1 | before-window best 99806, window best 99806 | PROGRESS: drt_violations: active iteration at 34553 < best completed total 99806 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 11.7 | drt_violations best 84083 last 84083 rows 1 | before-window best 84083, window best 84083 | PROGRESS: drt_violations: active iteration at 23090 < best completed total 84083 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 11.7 | drt_violations best 9221 last 9221 rows 2 | before-window best 75118, window best 9221 | PROGRESS: drt_violations improved 87.7 % in window |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 11.1 | drt_violations best 73573 last 73573 rows 1 | before-window best 73573, window best 73573 | PROGRESS: drt_violations: active iteration at 12477 < best completed total 73573 (in-itera |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 11.1 | drt_violations best 76578 last 76578 rows 1 | before-window best 76578, window best 76578 | PROGRESS: drt_violations: active iteration at 32691 < best completed total 76578 (in-itera |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 11.4 | drt_violations best 80973 last 80973 rows 1 | before-window best 80973, window best 80973 | PROGRESS: drt_violations: active iteration at 52771 < best completed total 80973 (in-itera |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 10.4 | grt_hold_TNS best 1.06271e+06 last 1.06271e+06 rows 15 | before-window best 1.22597e+06, window best 1.06271e+06 | PROGRESS: grt_hold_TNS improved 13.3 % in window |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 7.7 | drt_violations best 747 last 747 rows 10 | before-window best 134073, window best 747 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 7.7 | drt_violations best 257165 last 257165 rows 1 | before-window best 257165, window best 257165 | PROGRESS: drt_violations: active iteration at 62480 < best completed total 257165 (in-iter |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 7.9 | last meaningful line 0.2 h ago (441/441 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 56.4 | overflow best 0.2979 last 0.4231 rows 270 | before-window best 0.3373, window best 0.2979 | PROGRESS: overflow improved 11.7 % in window |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 8.4 | last meaningful line 6.3 h ago (50/50 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 28.5 | last meaningful line 3.0 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 34.6 |  | PAUSED: container cgroup is frozen |  |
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
