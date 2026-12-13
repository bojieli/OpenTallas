# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 4, 'YOUNG': 97, 'NO-DATA': 41, 'KEEP': 43, 'PROGRESS': 22, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | otc-2471289-27039 | 2471289 | run | 11.9 | repair_TNS best 1.0224e+06 last 1.0224e+06 rows 5 | before-window best 1.02951e+06, window best 1.0224e+06 | NO-PROGRESS: repair_TNS best 1.0224e+06 vs 1.02951e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 43.0 | overflow best 0.2268 last 0.4595 rows 4078 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 9.4 | repair_TNS best 1.08873e+06 last 1.08873e+06 rows 3 | before-window best 1.09218e+06, window best 1.08873e+06 | NO-PROGRESS: repair_TNS best 1.08873e+06 vs 1.09218e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 35.3 | overflow best 0.2186 last 0.4601 rows 2573 | before-window best 0.2186, window best 0.3695 | NO-PROGRESS: overflow best 0.3695 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 79.9 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 30.0 | last meaningful line 14.8 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 30.0 | last meaningful line 14.8 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:62892 -> 10:45595 | GRT-LABEL: DESIGN-FAIL: overflow 45595 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_1_grt | 1.2 | grt rounds 2 overflow 5:63261 -> 10:1774 | GRT-LABEL: DESIGN-FAIL: overflow 1774 at round 10 > 1000 |  |
| epyc14 | otc-2990869-28425 | 2990869 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:53950 -> 10:1377 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-2996714-25686 | 2996714 | 5_1_grt | 7.2 | grt rounds 1 overflow 5:36087 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 3.1 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (7446/7446 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6-2155202 | kv3_pv_v6 | 3_2_place_iop | 1.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 7.8 | last meaningful line 0.8 h ago (379/380 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-3554417 | ot_s81sl_leaf__t13 | 3_3_place_gp | 3.1 | overflow best 0.3009 last 0.5635 rows 292 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 3.0 | last meaningful line 0.1 h ago (302/303 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-1856729 | ot_s81sl_leaf__t7 | 5_1_grt | 1.3 | last meaningful line 0.7 h ago (283/1300 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 3.1 | overflow best 0.2635 last 0.5552 rows 209 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 3.0 | overflow best 0.492 last 0.492 rows 36 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 3.1 | overflow best 0.3071 last 0.5887 rows 84 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2962053-17548 | 2962053 | run | 0.6 | last meaningful line 0.0 h ago (370/371 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 3.1 | repair_Viol best 1179 last 1179 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | 5_1_grt | 3.1 | grt_hold_TNS best 1.18282e+06 last 1.18282e+06 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-3799836-25591 | 3799836 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3803287-19867 | 3803287 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3807723-5654 | 3807723 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3811572-30123 | 3811572 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2136372_ff_89103 | so_2136372_ff_89103 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2136372_tt_89103 | so_2136372_tt_89103 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | tiles_chainSb_tiles_t12_20 | tiles_chainSb_tiles_t12_20 | drt | 0.9 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t18_21 | tiles_chainSb_tiles_t18_21 | drt | 0.6 | last meaningful line 0.0 h ago (680/680 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 4_1_cts | 7.4 | last meaningful line 0.1 h ago (6426/6426 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.1 | last meaningful line 2.8 h ago (342/1352 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_2_route | 6.2 | drt_violations best 136376 last 136376 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 13.0 | last meaningful line 5.0 h ago (330/1339 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 1.3 | repair_Violations best 16904 last 17020 rows 128 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 1.2 | last meaningful line 0.9 h ago (2498/3505 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 5.7 | last meaningful line 0.1 h ago (717/717 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1318593 | s2eco-dp_kv3_pc_v1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 13.8 |  | NO-DATA: no log found |  |
| epyc13 | so_2917046_short_8215c7645d | so_2917046_short_8215c7645d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3203453_ff_67026 | so_3203453_ff_67026 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3203453_tt_67026 | so_3203453_tt_67026 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3312660_ff_17751 | so_3312660_ff_17751 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3312660_tt_17751 | so_3312660_tt_17751 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t10_12 | tiles_chainSb_tiles_t10_12 | drt | 0.4 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_2_route | 2.2 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 27.0 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 9.1 | drt_violations best 120327 last 120327 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 4.0 | overflow best 0.1615 last 0.4038 rows 765 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 7.4 | drt_violations best 234712 last 234712 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 6.7 | last meaningful line 0.2 h ago (319/320 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-2451591-27442 | 2451591 | signal | 2.3 | repair_Remaining best 132753 last 132753 rows 124 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 59.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3132970-9239 | 3132970 | run | 1.4 | last meaningful line 0.0 h ago (5355/5355 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-3142965-27221 | 3142965 | run | 1.3 | last meaningful line 0.0 h ago (8549/8550 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3160705-12738 | 3160705 | grt | 1.3 | last meaningful line 0.1 h ago (1449/1449 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3162443-9521 | 3162443 | grt | 1.3 | last meaningful line 0.1 h ago (1315/1316 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3162626-31979 | 3162626 | grt | 1.3 | last meaningful line 0.0 h ago (1446/1446 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3192957-17879 | 3192957 | matched | 1.3 | last meaningful line 0.1 h ago (480/480 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3957832-12559 | 3957832 | stage1 | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-4019804-26869 | 4019804 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-4095273-6831 | 4095273 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4132307-23277 | 4132307 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-571162-7843 | 571162 | route | 4.9 | last meaningful line 0.2 h ago (310/310 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | so_3966504_ff_77728 | so_3966504_ff_77728 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3966504_tt_77728 | so_3966504_tt_77728 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_4131723_ff_5027 | so_4131723_ff_5027 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | so_4131723_tt_5027 | so_4131723_tt_5027 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | awesome_mccarthy | awesome_mccarthy | route | 1.0 | last meaningful line 0.1 h ago (508/508 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 5.8 | last meaningful line 0.5 h ago (385/386 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1649478 | kv3_pv_v1n | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | generate_abstract | 12.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-363009 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.2 | overflow best 0.297 last 0.3138 rows 54 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-491628-25797 | 491628 | session | 1.1 | last meaningful line 0.1 h ago (859/859 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_1608615_short_611c10790a | so_1608615_short_611c10790a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_1961082_short_24ba68ee11 | so_1961082_short_24ba68ee11 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3612504_pg_4773 | so_3612504_pg_4773 | pg_check | 0.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3741972_pg_84483 | so_3741972_pg_84483 | pg_check | 0.5 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 5_1_grt | 8.9 | last meaningful line 3.0 h ago (420/1439 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3019315 | kv3_hub_Wi | 5_1_grt | 3.9 | last meaningful line 2.7 h ago (385/1404 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 5.6 | last meaningful line 0.7 h ago (376/377 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9612 last 0.9612 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 5.6 | last meaningful line 1.0 h ago (378/379 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 6.4 | last meaningful line 0.5 h ago (375/376 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 6.4 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 6.2 | last meaningful line 1.0 h ago (386/387 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 7.8 | drt_violations best 91866 last 91866 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc8 | so_15935_short_a65893b3bd | so_15935_short_a65893b3bd | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t10_22 | tiles_chainSb_tiles_t10_22 | drt | 0.5 | last meaningful line 0.0 h ago (614/614 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 3.6 | last meaningful line 1.0 h ago (313/314 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 3.6 | last meaningful line 0.5 h ago (338/339 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 1.5 | overflow best 0.6352 last 0.6352 rows 28 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (147/147 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2468958-9479 | 2468958 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2656681-27925 | 2656681 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (175/175 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3009093-7537 | 3009093 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 6.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3231448-23904 | 3231448 | route | 0.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-130567 | s2eco-dp_hd_ctl | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 12.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1018384 | s2eco-eng__t1 | route | 4.2 | last meaningful line 0.2 h ago (460/460 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | acl-3185422 | acl | s2close.queue | 0.9 | last meaningful line 0.8 h ago (8/8 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-bk_sel__t2-2071938 | bk_sel__t2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 9.4 | last meaningful line 0.8 h ago (8259/8259 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 9.4 | last meaningful line 4.5 h ago (49/49 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | s2close.queue | 28.7 | last meaningful line 1.5 h ago (3/3 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 29.0 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | s2close.queue | 28.7 | last meaningful line 1.7 h ago (3/3 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 29.2 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | s2close.queue | 9.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 8.1 | last meaningful line 4.0 h ago (85/85 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.1 | last meaningful line 4.3 h ago (98/98 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | otc-1347934-10968 | 1347934 | s2close.queue | 1.7 | last meaningful line 0.7 h ago (3/3 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | 5_1_grt | 7.6 | last meaningful line 2.2 h ago (362/1377 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3206492-7177 | 3206492 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 2.5 | repair_Violations best 9873 last 9877 rows 81 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | 5_1_grt | 8.2 | last meaningful line 2.5 h ago (363/1380 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-462077-28593 | 462077 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 4.1 | repair_Violations best 2.65823e+06 last 2.65824e+06 rows 39 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-996356-29534 | 996356 | s2close.queue | 1.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | so_1037766_ff_70417 | so_1037766_ff_70417 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1037766_tt_70417 | so_1037766_tt_70417 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1591718_short_2953740b98 | so_1591718_short_2953740b98 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_289734_ff_70284 | so_289734_ff_70284 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_289734_tt_70284 | so_289734_tt_70284 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_642732_ff_45747 | so_642732_ff_45747 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_642732_tt_45747 | so_642732_tt_45747 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3810945 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3805658 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3006304-15869 | 3006304 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3247003-27671 | 3247003 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 16.7 | last meaningful line 2.0 h ago (443/444 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-631856-13730 | 631856 | ctsgrt | 8.0 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 8.5 | last meaningful line 8.3 h ago (7/7 lines) | PROGRESS: computing (3.8 cores), quiet 8.29 h < 12 h: silence is not a stall while the CPU |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 8.5 | last meaningful line 8.5 h ago (17/17 lines) | PROGRESS: computing (5.28 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 11.9 | last meaningful line 6.3 h ago (1516/2526 lines) | PROGRESS: computing (1.02 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 18.9 | last meaningful line 10.7 h ago (12/12 lines) | PROGRESS: computing (1 cores), quiet 10.74 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 11.9 | grt_hold_TNS best 537833 last 537833 rows 36 | before-window best 738130, window best 537833 | PROGRESS: grt_hold_TNS improved 27.1 % in window |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 13.7 | drt_violations best 146 last 146 rows 28 | before-window best 116185, window best 146 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 13.7 | drt_violations best 21175 last 21175 rows 2 | before-window best 143829, window best 21175 | PROGRESS: drt_violations improved 85.3 % in window |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 12.6 | drt_violations best 6088 last 6088 rows 3 | before-window best 99806, window best 6088 | PROGRESS: drt_violations improved 93.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 13.2 | drt_violations best 36 last 36 rows 42 | before-window best 84083, window best 36 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 13.2 | drt_violations best 39 last 39 rows 54 | before-window best 75118, window best 39 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 12.6 | drt_violations best 4531 last 4531 rows 3 | before-window best 76578, window best 4531 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 12.9 | drt_violations best 80973 last 80973 rows 1 | before-window best 80973, window best 80973 | PROGRESS: drt_violations: active iteration at 30548 < best completed total 80973 (in-itera |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 9.2 | drt_violations best 101 last 588 rows 18 | before-window best 134073, window best 101 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 7.8 | drt_violations best 58072 last 58072 rows 1 | before-window best 58072, window best 58072 | PROGRESS: drt_violations: active iteration at 22242 < best completed total 58072 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 9.2 | drt_violations best 22450 last 22450 rows 2 | before-window best 257165, window best 22450 | PROGRESS: drt_violations improved 91.3 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 9.4 | last meaningful line 0.4 h ago (484/484 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 57.9 | overflow best 0.2979 last 0.5434 rows 343 | before-window best 0.3075, window best 0.2979 | PROGRESS: overflow improved 3.1 % in window |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 9.9 | last meaningful line 7.8 h ago (50/50 lines) | PROGRESS: computing (1 cores), quiet 7.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 30.0 | last meaningful line 3.0 h ago (8/8 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 8.1 | last meaningful line 6.0 h ago (72/72 lines) | PROGRESS: computing (1 cores), quiet 6.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 36.1 |  | PAUSED: container cgroup is frozen |  |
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
