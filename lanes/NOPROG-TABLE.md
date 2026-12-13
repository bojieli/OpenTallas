# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 4, 'YOUNG': 96, 'NO-DATA': 32, 'KEEP': 44, 'PROGRESS': 19, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3405756-725 | 3405756 | run | 12.9 | repair_TNS best 497576 last 497576 rows 7 | before-window best 507578, window best 497576 | NO-PROGRESS: repair_TNS best 497576 vs 507578 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc7 | otc-2471289-27039 | 2471289 | run | 12.9 | repair_TNS best 996215 last 996215 rows 6 | before-window best 1.00513e+06, window best 996215 | NO-PROGRESS: repair_TNS best 996215 vs 1.00513e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 44.0 | overflow best 0.2268 last 0.4629 rows 4179 | before-window best 0.2268, window best 0.3878 | NO-PROGRESS: overflow best 0.3878 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 36.3 | overflow best 0.2186 last 0.4618 rows 2648 | before-window best 0.2186, window best 0.359 | NO-PROGRESS: overflow best 0.359 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 58.9 | overflow best 0.2979 last 0.4693 rows 421 | before-window best 0.302, window best 0.2979 | NO-PROGRESS: overflow best 0.2979 vs 0.302 before window: < 2 % in 6 h | CANCELLED |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 80.9 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_1_grt | 2.2 | grt rounds 2 overflow 5:63261 -> 10:1774 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-3160705-12738 | 3160705 | 5_1_grt | 2.3 | grt rounds 1 overflow 5:45424 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-3162626-31979 | 3162626 | 5_1_grt | 2.3 | grt rounds 1 overflow 5:64941 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | otc-459615-16413 | 459615 | 5_1_grt | 9.2 | grt rounds 2 overflow 5:53502 -> 10:22498 | GRT-LABEL: DESIGN-FAIL: overflow 22498 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | synth_odb_v | 4.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (361/1372 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6-2155202 | kv3_pv_v6 | 3_4_place_resized | 2.1 | last meaningful line 0.2 h ago (378/378 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 8.8 | last meaningful line 0.8 h ago (383/384 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-285053 | ot_s81sl_leaf__t15 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (285/1292 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 4.0 | last meaningful line 0.3 h ago (308/309 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-257129 | ot_s81sl_leaf__t29 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-288216 | ot_s81sl_leaf__t6 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-4076792 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.9 | last meaningful line 0.2 h ago (552/552 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 4.1 | overflow best 0.2091 last 0.2832 rows 425 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 4.1 | overflow best 0.2979 last 0.5137 rows 150 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-2962053-17548 | 2962053 | run | 1.6 | last meaningful line 0.3 h ago (1400/1400 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 4.1 | repair_TNS best 963037 last 963037 rows 4 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | run | 4.1 | repair_TNS best 1.15965e+06 last 1.15965e+06 rows 5 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 5_1_grt | 9.0 | last meaningful line 2.5 h ago (363/1380 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 9.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2136372_pg_89103 | so_2136372_pg_89103 | pg_check | 0.6 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 4_1_cts | 8.4 | last meaningful line 0.0 h ago (6709/6709 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_2_route | 7.2 | drt_violations best 16735 last 16735 rows 2 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 2.3 | repair_Violations best 16452 last 16695 rows 151 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 2.2 | repair_Remaining best 357662 last 357662 rows 159 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-4013929-12944 | 4013929 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4120709-3880 | 4120709 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1318593 | s2eco-dp_kv3_pc_v1 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3616974 | s2eco-dp_ot_s81sl_leaf__t38 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_3312660_tt_17751 | so_3312660_tt_17751 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_3844288_short_a7a573a8a5 | so_3844288_short_a7a573a8a5 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_2_route | 3.2 | drt_violations best 84025 last 84025 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | stage1 | 28.0 | last meaningful line 1.4 h ago (3/3 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 10.1 | drt_violations best 120327 last 120327 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 5.0 | overflow best 0.0989 last 0.1256 rows 955 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 8.4 | drt_violations best 234712 last 234712 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 7.7 | last meaningful line 0.7 h ago (323/324 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-2451591-27442 | 2451591 | signal | 3.3 | repair_TNS best 2231.01 last 2231.01 rows 14 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 60.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3142965-27221 | 3142965 | run | 2.3 | last meaningful line 0.0 h ago (8780/8780 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-328504-27514 | 328504 | route | 0.5 | last meaningful line 0.2 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-330165-5749 | 330165 | route | 0.5 | last meaningful line 0.2 h ago (162/162 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-330752-19647 | 330752 | route | 0.5 | last meaningful line 0.2 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-360035-32665 | 360035 | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-571162-7843 | 571162 | route | 5.9 | last meaningful line 0.4 h ago (357/357 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-320536 | s2eco-dp_ot_s81sl_leaf__t44 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-4095095 | s2eco-dp_slw_hc2 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 6.8 | drt_violations best 101859 last 101859 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 6_report | 14.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | generate_abstract | 14.2 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | abstract_exact | 13.6 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | abstract_exact | 13.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-363009 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.2 | overflow best 0.297 last 0.3103 rows 140 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3043973-30923 | 3043973 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-491628-25797 | 491628 | session | 2.1 | last meaningful line 0.1 h ago (923/923 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | r59hg3_3_with | r59hg3_3_with | 3_3_place_gp | 0.1 | overflow best 0.5855 last 0.5855 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | so_2967082_short_66feaea5ef | so_2967082_short_66feaea5ef | abstract_exact | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3126707_short_9cdaa736f1 | so_3126707_short_9cdaa736f1 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3612504_pg_4773 | so_3612504_pg_4773 | pg_check | 1.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_3741972_pg_84483 | so_3741972_pg_84483 | pg_check | 1.5 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | acl-1642526 | acl | s2close.queue | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | generate_abstract | 10.2 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 6.6 | last meaningful line 0.7 h ago (380/381 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6655/6655 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 3_3_place_gp | 1.1 | overflow best 0.1576 last 0.1576 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 6.6 | last meaningful line 0.5 h ago (384/385 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 7.4 | last meaningful line 0.5 h ago (379/380 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 7.4 | last meaningful line 0.2 h ago (385/386 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 7.2 | last meaningful line 0.5 h ago (390/391 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2410798_ff_63267 | so_2410798_ff_63267 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2410798_tt_63267 | so_2410798_tt_63267 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_496174_short_2ef0011cd3 | so_496174_short_2ef0011cd3 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 4.6 | last meaningful line 0.7 h ago (317/318 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 4.5 | last meaningful line 0.5 h ago (342/343 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.5 | overflow best 0.3123 last 0.4112 rows 63 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (147/147 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (175/175 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3009093-7537 | 3009093 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-4170631-20696 | 4170631 | route | 0.5 | last meaningful line 0.2 h ago (185/185 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-4171489-4370 | 4171489 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-689738-26485 | 689738 | short | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-705692-20285 | 705692 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-902751-25997 | 902751 | route | 0.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-907127-16704 | 907127 | route | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1018384 | s2eco-eng__t1 | route | 5.2 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | so_3959373_ff_27988 | so_3959373_ff_27988 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_3959373_tt_27988 | so_3959373_tt_27988 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_576754_ff_4035 | so_576754_ff_4035 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_576754_tt_4035 | so_576754_tt_4035 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | acl-2707096 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 10.4 | last meaningful line 1.8 h ago (8259/8259 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 10.4 | last meaningful line 5.5 h ago (49/49 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 29.7 | last meaningful line 0.7 h ago (7/7 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | s2close.queue | 30.0 | last meaningful line 1.1 h ago (5/5 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 29.7 | last meaningful line 0.9 h ago (7/7 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 30.2 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 9.1 | last meaningful line 5.0 h ago (85/85 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.1 | last meaningful line 5.3 h ago (98/98 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | ot-rb-1037766-0-digest | ot-rb-1037766-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1264755-23826 | 1264755 | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | 5_1_grt | 8.6 | last meaningful line 3.2 h ago (362/1381 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 2.4 | repair_Violations best 10238 last 10332 rows 56 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-3206492-7177 | 3206492 | s2close.queue | 1.9 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 3.5 | repair_Violations best 6865 last 7011 rows 58 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | otc-462077-28593 | 462077 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 5.1 | repair_Violations best 2.65823e+06 last 2.65824e+06 rows 39 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-1820595 | s2eco-dp_kv3_hg | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_2556280_ff_91318 | so_2556280_ff_91318 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2556280_tt_91318 | so_2556280_tt_91318 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_289734_ff_70284 | so_289734_ff_70284 | abstract_exact | 1.3 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_289734_tt_70284 | so_289734_tt_70284 | abstract_exact | 1.3 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_642732_ff_45747 | so_642732_ff_45747 | abstract_exact | 1.2 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_642732_tt_45747 | so_642732_tt_45747 | abstract_exact | 1.2 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3717679-2697 | 3717679 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3879845-28145 | 3879845 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4003650-23777 | 4003650 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3348697 | s2eco-col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3711624 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4081387 | col_h9_r2__t1 | 3_3_place_gp | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 17.7 | last meaningful line 1.8 h ago (445/446 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 9.5 | last meaningful line 9.3 h ago (7/7 lines) | PROGRESS: computing (4.59 cores), quiet 9.28 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 9.5 | last meaningful line 9.5 h ago (17/17 lines) | PROGRESS: computing (4.95 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 14.0 | last meaningful line 6.0 h ago (330/1340 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | dpkit-kv3_sys_c-111304 | kv3_sys_c | 3_3_place_gp | 0.8 | overflow best 0 last 0.2004 rows 57 | PROGRESS: overflow reached 0 |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 19.9 | last meaningful line 11.7 h ago (12/12 lines) | PROGRESS: computing (1 cores), quiet 11.74 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-2996714-25686 | 2996714 | runG | 8.2 | last meaningful line 0.2 h ago (13725/13726 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 14.7 | drt_violations best 111 last 111 rows 42 | before-window best 116185, window best 111 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v1n-1649478 | kv3_pv_v1n | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 14.7 | drt_violations best 244 last 244 rows 7 | before-window best 143829, window best 244 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 13.6 | drt_violations best 57 last 57 rows 43 | before-window best 99806, window best 57 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 13.9 | drt_violations best 80973 last 80973 rows 1 | before-window best 80973, window best 80973 | PROGRESS: drt_violations: active iteration at 16885 < best completed total 80973 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 8.8 | drt_violations best 8803 last 8803 rows 2 | before-window best 58072, window best 8803 | PROGRESS: drt_violations improved 84.8 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 8.8 | drt_violations best 91866 last 91866 rows 1 | before-window best 91866, window best 91866 | PROGRESS: drt_violations: active iteration at 74676 < best completed total 91866 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 10.2 | drt_violations best 14472 last 14472 rows 3 | before-window best 257165, window best 14472 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | run | 10.4 | repair_TNS best 1.0675e+06 last 1.0675e+06 rows 1 | PROGRESS: one repair_TNS row and no baseline a window old: not a measurement of progress |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 10.4 | last meaningful line 0.2 h ago (488/488 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 31.0 | last meaningful line 0.7 h ago (10/10 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 9.1 | last meaningful line 7.0 h ago (72/72 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 37.1 |  | PAUSED: container cgroup is frozen |  |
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
