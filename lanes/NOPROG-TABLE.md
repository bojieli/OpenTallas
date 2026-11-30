# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 8, 'YOUNG': 25, 'NO-DATA': 7, 'KEEP': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 11.0 | repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 12.3 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 8.1 | grt rounds 7 overflow 10:4989 -> 15:1800 -> 20:1930 -> 25:456 -> 30:154 -> 35:19 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 8.1 | grt rounds 8 overflow 15:1977 -> 20:1979 -> 25:604 -> 30:220 -> 35:22 -> 40:12 | GRT-LABEL: DESIGN-FAIL: overflow 5398 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 8.1 | grt rounds 8 overflow 15:1893 -> 20:1945 -> 25:597 -> 30:259 -> 35:21 -> 40:7 | GRT-LABEL: DESIGN-FAIL: overflow 5032 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 7.9 | grt rounds 6 overflow 5:104814 -> 10:5310 -> 15:1902 -> 20:1999 -> 25:584 -> 30:198 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 7.9 | grt rounds 6 overflow 5:107027 -> 10:5575 -> 15:1825 -> 20:1790 -> 25:630 -> 30:160 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 7.9 | grt rounds 4 overflow 5:105048 -> 10:5041 -> 15:1797 -> 20:1710 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:68644 -> 10:68975 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 5_1_grt | 8.1 | grt rounds 10 overflow 25:33 -> 30:13 -> 35:14 -> 40:13 -> 45:17 -> 50:18 | GRT-LABEL: DESIGN-FAIL: overflow rising at round 50: 17 -> 18 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 1162 last 1162 rows 13 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 1321 last 1321 rows 14 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 5148 last 5148 rows 9 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 2304 last 2304 rows 11 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_2_route | 8.9 | drt_violations best 161639 last 161639 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 8.9 | drt_violations best 241760 last 241760 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | abstract_exact | 8.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_2_route | 8.9 | drt_violations best 399 last 399 rows 11 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_2_route | 8.9 | drt_violations best 19155 last 19155 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 8.8 | drt_violations best 52032 last 52032 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc2 | prd-eco_20261129_121508_3734529-i2-1377937 | eco_20261129_121508_3734529-i2 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | so_1640390_ff_49014 | so_1640390_ff_49014 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc2 | so_1640390_tt_49014 | so_1640390_tt_49014 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | abstract_exact | 8.2 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 5_2_route | 7.2 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 8.5 | drt_violations best 3113 last 15427 rows 18 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 7.8 | last meaningful line 1.0 h ago (274/1309 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_3167510_ff_75250 | so_3167510_ff_75250 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | so_3167510_tt_75250 | so_3167510_tt_75250 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 9.2 | drt_violations best 2980 last 2980 rows 10 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 14.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 8.1 | drt_violations best 226 last 226 rows 9 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 5_2_route | 8.1 | drt_violations best 2 last 2 rows 48 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 8.0 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 1586 last 1586 rows 8 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 5_2_route | 8.2 | drt_violations best 92762 last 92762 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_2_route | 8.1 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 8.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2277031_ff_22735 | so_2277031_ff_22735 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_2277031_tt_22735 | so_2277031_tt_22735 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 12.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 11.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 8.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
