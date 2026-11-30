# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 18:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 6, 'YOUNG': 19, 'NO-DATA': 5, 'KEEP': 1, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 9.8 | grt rounds 9 overflow 20:1930 -> 25:456 -> 30:154 -> 35:19 -> 40:11 -> 45:6 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 9.8 | grt rounds 10 overflow 25:604 -> 30:220 -> 35:22 -> 40:12 -> 45:4 -> 50:8 | GRT-LABEL: DESIGN-FAIL: overflow 5398 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 9.8 | grt rounds 10 overflow 25:597 -> 30:259 -> 35:21 -> 40:7 -> 45:2 -> 50:6 | GRT-LABEL: DESIGN-FAIL: overflow 5032 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 9.6 | grt rounds 8 overflow 15:1902 -> 20:1999 -> 25:584 -> 30:198 -> 35:26 -> 40:8 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 9.7 | grt rounds 9 overflow 20:1790 -> 25:630 -> 30:160 -> 35:27 -> 40:14 -> 45:6 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 9.6 | grt rounds 8 overflow 15:1797 -> 20:1710 -> 25:619 -> 30:244 -> 35:18 -> 40:9 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 1568 last 1568 rows 15 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_2_route | 10.6 | drt_violations best 26651 last 26651 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 10.6 | drt_violations best 11290 last 11290 rows 5 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | abstract_exact | 10.6 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_2_route | 10.7 | drt_violations best 7 last 7 rows 26 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 10.6 | drt_violations best 39 last 39 rows 16 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc2 | so_3256862_ff_55706 | so_3256862_ff_55706 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_3256862_tt_55706 | so_3256862_tt_55706 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 5_2_route | 9.0 | drt_violations best 37045 last 37045 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | so_1618987_ff_21940 | so_1618987_ff_21940 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | so_1618987_tt_21940 | so_1618987_tt_21940 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 9.6 | last meaningful line 0.1 h ago (2592/2617 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 10.9 | drt_violations best 636 last 636 rows 25 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 16.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 9.9 | drt_violations best 3 last 11 rows 53 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 9.7 | last meaningful line 0.1 h ago (288/289 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 1158 last 1158 rows 15 | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 5_2_route | 9.9 | drt_violations best 63 last 63 rows 5 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 9.9 | drt_violations best 225516 last 225516 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_2_route | 9.9 | drt_violations best 123686 last 123686 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 9.9 | drt_violations best 212885 last 212885 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 9.9 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 9.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 856 last 856 rows 22 | before-window best 100318, window best 856 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 1208 last 1593 rows 18 | before-window best 109343, window best 1208 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 10.3 | drt_violations best 3113 last 4310 rows 22 | before-window best 152531, window best 3113 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 12.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 14.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
