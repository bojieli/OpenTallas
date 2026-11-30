# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 7, 'YOUNG': 24, 'NO-DATA': 3, 'KEEP': 2, 'PROGRESS': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 9.1 | grt rounds 8 overflow 15:1800 -> 20:1930 -> 25:456 -> 30:154 -> 35:19 -> 40:11 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 9.1 | grt rounds 9 overflow 20:1979 -> 25:604 -> 30:220 -> 35:22 -> 40:12 -> 45:4 | GRT-LABEL: DESIGN-FAIL: overflow 5398 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 9.1 | grt rounds 9 overflow 20:1945 -> 25:597 -> 30:259 -> 35:21 -> 40:7 -> 45:2 | GRT-LABEL: DESIGN-FAIL: overflow 5032 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 8.9 | grt rounds 7 overflow 10:5310 -> 15:1902 -> 20:1999 -> 25:584 -> 30:198 -> 35:26 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 8.9 | grt rounds 8 overflow 15:1825 -> 20:1790 -> 25:630 -> 30:160 -> 35:27 -> 40:14 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 8.9 | grt rounds 6 overflow 5:105048 -> 10:5041 -> 15:1797 -> 20:1710 -> 25:619 -> 30:244 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 5_1_grt | 9.1 | grt rounds 10 overflow 25:33 -> 30:13 -> 35:14 -> 40:13 -> 45:17 -> 50:18 | GRT-LABEL: DESIGN-FAIL: overflow rising at round 50: 17 -> 18 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 926 last 926 rows 19 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 948 last 948 rows 19 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 2572 last 2572 rows 12 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 1249 last 1249 rows 15 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_2_route | 9.9 | drt_violations best 161639 last 161639 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 9.9 | drt_violations best 49674 last 49674 rows 3 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | abstract_exact | 9.9 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | generate_abstract | 9.9 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_2_route | 9.9 | drt_violations best 70 last 70 rows 14 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | postcts_gate_TT | 8.8 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 9.8 | drt_violations best 819 last 819 rows 7 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | abstract_exact | 9.2 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 5_2_route | 8.2 | drt_violations best 159050 last 159050 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 8.8 | last meaningful line 2.0 h ago (274/1325 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3988474-12991 | 3988474 | signoff | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 10.2 | drt_violations best 728 last 728 rows 17 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 15.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 9.1 | drt_violations best 3 last 3 rows 49 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 9.0 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 1183 last 1183 rows 13 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 5_2_route | 9.2 | drt_violations best 92762 last 92762 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 9.1 | drt_violations best 225516 last 225516 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_2_route | 9.1 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 9.1 | drt_violations best 212885 last 212885 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_4078543_ff_77131 | so_4078543_ff_77131 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel2 | so_4078543_tt_77131 | so_4078543_tt_77131 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 13.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 9.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 9.5 | drt_violations best 3113 last 5079 rows 20 | before-window best 152531, window best 3113 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 12.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 13.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
