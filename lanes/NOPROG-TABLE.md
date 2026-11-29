# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 15:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 8, 'YOUNG': 31, 'NO-DATA': 1, 'KEEP': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | tt_setup_repair_grt | 6.0 | repair_Violations best 1470 last 1483 rows 10 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -528.74 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 10.3 | repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 11.6 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 7.3 | grt rounds 5 overflow 5:102668 -> 10:4989 -> 15:1800 -> 20:1930 -> 25:456 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 7.3 | grt rounds 6 overflow 5:103756 -> 10:5398 -> 15:1977 -> 20:1979 -> 25:604 -> 30:220 | GRT-LABEL: DESIGN-FAIL: overflow 5398 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 7.3 | grt rounds 6 overflow 5:103419 -> 10:5032 -> 15:1893 -> 20:1945 -> 25:597 -> 30:259 | GRT-LABEL: DESIGN-FAIL: overflow 5032 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 7.1 | grt rounds 4 overflow 5:104814 -> 10:5310 -> 15:1902 -> 20:1999 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 7.2 | grt rounds 5 overflow 5:107027 -> 10:5575 -> 15:1825 -> 20:1790 -> 25:630 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 7.1 | grt rounds 3 overflow 5:105048 -> 10:5041 -> 15:1797 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:68644 -> 10:68975 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | 5_1_grt | 5.6 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 2429 last 2429 rows 8 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 1738 last 1738 rows 11 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 9102 last 9102 rows 4 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 4319 last 4319 rows 6 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 1205 last 1205 rows 13 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | abstract_exact | 8.1 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_2_route | 8.1 | last meaningful line 0.1 h ago (282/283 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 8.1 | drt_violations best 241760 last 241760 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | abstract_exact | 8.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_2_route | 8.1 | drt_violations best 4927 last 4927 rows 4 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_2_route | 8.2 | drt_violations best 120608 last 120608 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 8.1 | drt_violations best 213952 last 213952 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 6_report | 7.4 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | postcts_gate_FF | 6.5 | last meaningful line 0.1 h ago (110660/110660 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 7.8 | drt_violations best 3113 last 15427 rows 18 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 7.1 | last meaningful line 0.2 h ago (274/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 6_report | 7.3 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3749054-24628 | 3749054 | signoff | 1.3 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 8.4 | drt_violations best 7235 last 7235 rows 4 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 14.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | abstract_exact | 7.8 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 5_1_grt | 7.4 | last meaningful line 1.7 h ago (270/1314 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 7.4 | drt_violations best 22534 last 22534 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 5_2_route | 7.3 | drt_violations best 912 last 912 rows 4 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | postcts_gate_TT | 7.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 22910 last 22910 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 5_2_route | 7.4 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 7.4 | last meaningful line 0.3 h ago (266/267 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | abstract_exact | 7.3 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | postcts_gate_FF | 7.4 | last meaningful line 0.0 h ago (97694/97694 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 7.4 | last meaningful line 0.3 h ago (273/274 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | postcts_gate_FF | 7.4 | last meaningful line 0.1 h ago (1501/1501 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 11.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 10.9 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | pregrt_ff_hold | 7.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
