# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 6, 'YOUNG': 95, 'NO-DATA': 36, 'KEEP': 44, 'PROGRESS': 19, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3405756-725 | 3405756 | run | 12.4 | repair_TNS best 517775 last 517775 rows 2 | before-window best 519350, window best 517775 | NO-PROGRESS: repair_TNS best 517775 vs 519350 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc7 | otc-2471289-27039 | 2471289 | run | 12.4 | repair_TNS best 1.01022e+06 last 1.01022e+06 rows 5 | before-window best 1.0173e+06, window best 1.01022e+06 | NO-PROGRESS: repair_TNS best 1.01022e+06 vs 1.0173e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 43.5 | overflow best 0.2268 last 0.4905 rows 4132 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 9.9 | repair_TNS best 1.07628e+06 last 1.07628e+06 rows 3 | before-window best 1.07989e+06, window best 1.07628e+06 | NO-PROGRESS: repair_TNS best 1.07628e+06 vs 1.07989e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 35.8 | overflow best 0.2186 last 0.4341 rows 2612 | before-window best 0.2186, window best 0.3695 | NO-PROGRESS: overflow best 0.3695 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 58.4 | overflow best 0.2979 last 0.395 rows 381 | before-window best 0.302, window best 0.2979 | NO-PROGRESS: overflow best 0.2979 vs 0.302 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 80.4 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_1_grt | 3.6 | grt rounds 2 overflow 5:2686 -> 10:1271 | GRT-LABEL: DESIGN-FAIL: overflow 1271 at round 10 > 1000 |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:58059 -> 10:19768 | GRT-LABEL: DESIGN-FAIL: overflow 19768 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_1_grt | 1.7 | grt rounds 2 overflow 5:63261 -> 10:1774 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-3160705-12738 | 3160705 | 5_1_grt | 1.8 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-3162626-31979 | 3162626 | 5_1_grt | 1.8 | grt rounds 1 overflow 5:64941 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:31901 -> 10:2990 | GRT-LABEL: DESIGN-FAIL: overflow 2990 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 3.6 | last meaningful line 1.5 h ago (133/133 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6-2155202 | kv3_pv_v6 | 3_3_place_gp | 1.6 | overflow best 0.0995 last 0.0995 rows 41 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 8.3 | last meaningful line 0.8 h ago (381/382 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-3554417 | ot_s81sl_leaf__t13 | 3_3_place_gp | 3.6 | overflow best 0.3009 last 0.3042 rows 387 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-285053 | ot_s81sl_leaf__t15 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3584/3584 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 3.5 | last meaningful line 0.5 h ago (304/305 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-257129 | ot_s81sl_leaf__t29 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5354/5354 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-288216 | ot_s81sl_leaf__t6 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-4076792 | ot_s81sl_leaf__t72 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9132 last 0.9314 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 3.6 | overflow best 0.2512 last 0.5695 rows 313 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 3.5 | overflow best 0.1885 last 0.1885 rows 43 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 3.6 | overflow best 0.3026 last 0.5189 rows 117 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-283313-28154 | 283313 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2962053-17548 | 2962053 | run | 1.1 | last meaningful line 0.1 h ago (1393/1394 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-323558-540 | 323558 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3544785-24463 | 3544785 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (1784/1784 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-356286-13458 | 356286 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3567704-31607 | 3567704 | run | 3.6 | repair_TNS best 1.17214e+06 last 1.17214e+06 rows 5 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 5_1_grt | 8.5 | last meaningful line 2.0 h ago (363/1378 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 9.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2136372_pg_89103 | so_2136372_pg_89103 | pg_check | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 4_1_cts | 7.9 | last meaningful line 0.1 h ago (6571/6571 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_2_route | 6.7 | drt_violations best 136376 last 136376 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 1.8 | repair_Violations best 16452 last 16695 rows 151 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1318593 | s2eco-dp_kv3_pc_v1 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 14.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3616974 | s2eco-dp_ot_s81sl_leaf__t38 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3203453_pg_67026 | so_3203453_pg_67026 | pg_check | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3312660_ff_17751 | so_3312660_ff_17751 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_3312660_tt_17751 | so_3312660_tt_17751 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 27.5 | last meaningful line 1.1 h ago (7/7 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 9.6 | drt_violations best 120327 last 120327 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-111304 | kv3_sys_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 4.5 | overflow best 0.0989 last 0.1618 rows 879 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 7.9 | drt_violations best 234712 last 234712 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 7.2 | last meaningful line 0.5 h ago (321/322 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-2451591-27442 | 2451591 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (193/193 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 60.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3142965-27221 | 3142965 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (8680/8680 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-3162443-9521 | 3162443 | grt | 1.8 | last meaningful line 0.1 h ago (1321/1321 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-3957832-12559 | 3957832 | stage1 | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-4019804-26869 | 4019804 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-571162-7843 | 571162 | route | 5.4 | last meaningful line 0.2 h ago (355/355 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-4095095 | s2eco-dp_slw_hc2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_4131723_short_f1baf867f1 | so_4131723_short_f1baf867f1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 6.3 | last meaningful line 0.3 h ago (389/390 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1649478 | kv3_pv_v1n | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (280/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 6_report | 13.7 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | abstract_exact | 13.1 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 6_report | 13.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-363009 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | overflow best 0.297 last 0.3329 rows 90 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-491628-25797 | 491628 | session | 1.6 | last meaningful line 0.1 h ago (869/869 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | priceless_davinci | priceless_davinci | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1961082_short_24ba68ee11 | so_1961082_short_24ba68ee11 | abstract_exact | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3612504_pg_4773 | so_3612504_pg_4773 | pg_check | 1.1 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_3741972_pg_84483 | so_3741972_pg_84483 | pg_check | 1.0 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | acl-1642526 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 6_report | 9.7 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 6.1 | last meaningful line 0.7 h ago (378/379 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (351/351 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 6.1 | last meaningful line 0.2 h ago (382/383 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 6.9 | last meaningful line 0.5 h ago (377/378 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 6.9 | last meaningful line 0.3 h ago (382/382 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 6.7 | last meaningful line 0.7 h ago (388/389 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 8.3 | drt_violations best 91866 last 91866 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2410798_ff_63267 | so_2410798_ff_63267 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (183/183 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2410798_tt_63267 | so_2410798_tt_63267 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (183/183 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t10_22 | tiles_chainSb_tiles_t10_22 | drt | 1.0 | last meaningful line 0.1 h ago (683/683 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 4.1 | last meaningful line 0.8 h ago (315/316 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 4.1 | last meaningful line 0.5 h ago (340/341 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3802026 | svc_hi_dsdv_svc_rs__t2_att | 1_synth | 0.2 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.0 | overflow best 0.3532 last 0.3532 rows 36 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (147/147 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2468958-9479 | 2468958 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2656681-27925 | 2656681 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (175/175 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3009093-7537 | 3009093 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3231448-23904 | 3231448 | route | 0.6 | last meaningful line 0.3 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4082286-5012 | 4082286 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-4095349-31784 | 4095349 | run | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4170631-20696 | 4170631 | route | 0.0 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4171489-4370 | 4171489 | run | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-130567 | s2eco-dp_hd_ctl | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1018384 | s2eco-eng__t1 | route | 4.7 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | so_3959373_ff_27988 | so_3959373_ff_27988 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3959373_tt_27988 | so_3959373_tt_27988 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 9.9 | last meaningful line 1.3 h ago (8259/8259 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 9.9 | last meaningful line 5.0 h ago (49/49 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | s2close.queue | 29.2 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 29.5 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | s2close.queue | 29.2 | last meaningful line 2.2 h ago (3/3 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 29.7 | last meaningful line 1.8 h ago (5/5 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 8.6 | last meaningful line 4.5 h ago (85/85 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.6 | last meaningful line 4.8 h ago (98/98 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | otc-1264755-23826 | 1264755 | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1347934-10968 | 1347934 | s2close.queue | 2.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-1555459-10697 | 1555459 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | 5_1_grt | 8.1 | last meaningful line 2.7 h ago (362/1379 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-1822085-30923 | 1822085 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3206492-7177 | 3206492 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 3.0 | repair_Violations best 5830 last 6142 rows 104 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | 5_1_grt | 8.7 | last meaningful line 3.0 h ago (363/1382 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | otc-462077-28593 | 462077 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 4.6 | repair_Violations best 2.65823e+06 last 2.65824e+06 rows 39 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | otc-996356-29534 | 996356 | s2close.queue | 2.4 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | so_1037766_ff_70417 | so_1037766_ff_70417 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_1037766_tt_70417 | so_1037766_tt_70417 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_289734_ff_70284 | so_289734_ff_70284 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_289734_tt_70284 | so_289734_tt_70284 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_642732_ff_45747 | so_642732_ff_45747 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_642732_tt_45747 | so_642732_tt_45747 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3348726-24293 | 3348726 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3717679-2697 | 3717679 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3598514_short_f0294ac363 | so_3598514_short_f0294ac363 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3695787_ff_18093 | so_3695787_ff_18093 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3695787_tt_18093 | so_3695787_tt_18093 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3247003-27671 | 3247003 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 17.2 | last meaningful line 1.3 h ago (445/446 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 9.0 | last meaningful line 8.8 h ago (7/7 lines) | PROGRESS: computing (3.87 cores), quiet 8.78 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 9.0 | last meaningful line 9.0 h ago (17/17 lines) | PROGRESS: computing (6.72 cores), quiet 9 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 13.5 | last meaningful line 5.5 h ago (330/1339 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 12.4 | last meaningful line 6.7 h ago (1516/2526 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 1.7 | grt_overflow best 0 last 413 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 6.2 | last meaningful line 0.1 h ago (723/723 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 19.4 | last meaningful line 11.2 h ago (12/12 lines) | PROGRESS: computing (0.98 cores), quiet 11.24 h < 12 h: silence is not a stall while the C |  |
| epyc14 | otc-2996714-25686 | 2996714 | runG | 7.7 | last meaningful line 0.2 h ago (13721/13722 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 14.2 | drt_violations best 111 last 111 rows 35 | before-window best 116185, window best 111 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 14.2 | drt_violations best 12144 last 12144 rows 3 | before-window best 143829, window best 12144 | PROGRESS: drt_violations improved 91.6 % in window |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 13.1 | drt_violations best 68 last 79 rows 21 | before-window best 99806, window best 68 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 13.7 | drt_violations best 36 last 36 rows 54 | before-window best 84083, window best 36 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 13.4 | drt_violations best 80973 last 80973 rows 1 | before-window best 80973, window best 80973 | PROGRESS: drt_violations: active iteration at 20062 < best completed total 80973 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 8.3 | drt_violations best 58072 last 58072 rows 1 | before-window best 58072, window best 58072 | PROGRESS: drt_violations: active iteration at 17896 < best completed total 58072 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 9.7 | drt_violations best 14472 last 14472 rows 3 | before-window best 257165, window best 14472 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 9.9 | last meaningful line 0.2 h ago (486/486 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 30.5 | last meaningful line 0.2 h ago (10/10 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 8.6 | last meaningful line 6.5 h ago (72/72 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 36.6 |  | PAUSED: container cgroup is frozen |  |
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
