# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 2, 'GRT-LABEL': 8, 'YOUNG': 42, 'NO-DATA': 2, 'KEEP': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 7400.23 last 7400.23 rows 1 | before-window best 7400.23, window best 7400.23 | NO-PROGRESS: repair_TNS best 7400.23 vs 7400.23 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-hd_lep0N-3901376 | hd_lep0N | 4_2_tapbal_grt | 3.5 | repair_Violations best 0 last 0 rows 1 | UNSIGNABLE: 4_1_cts.json latest setup WNS -478.01 ps (< -300, gate TT >= -42); job age 3.5 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 8.5 | repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 9.8 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| intel1 | dpkit-hd_lep0N-1934225 | hd_lep0N | 4_2_tapbal_grt | 3.9 | last meaningful line 2.0 h ago (48/53 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -406.15 ps (< -300, gate TT >= -42); job age 3.9 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 5.6 | grt rounds 3 overflow 5:103756 -> 10:5398 -> 15:1977 | GRT-LABEL: DESIGN-FAIL: overflow 5398 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 5.6 | grt rounds 3 overflow 5:103419 -> 10:5032 -> 15:1893 | GRT-LABEL: DESIGN-FAIL: overflow 5032 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | 5_1_grt | 4.3 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | 5_1_grt | 3.8 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1140364 | sle_ctl | 5_1_grt | 2.9 | grt rounds 2 overflow 5:64728 -> 10:66497 | GRT-LABEL: DESIGN-FAIL: overflow 66497 at round 10 > 1000 |  |
| epyc8 | dpkit-hd_lep0N-2914756 | hd_lep0N | 5_1_grt | 3.7 | grt rounds 1 overflow 5:65780 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | 5_1_grt | 6.0 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | 5_1_grt | 5.9 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-3417018 | glue | generate_abstract | 6.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 11.6 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (269/270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 5.4 | last meaningful line 0.2 h ago (267/1271 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 5.6 | drt_violations best 111173 last 111173 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 5.6 | drt_violations best 100318 last 100318 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 5.6 | drt_violations best 113515 last 113515 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 5.6 | drt_violations best 109343 last 109343 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | 5_2_route | 5.6 | drt_violations best 99975 last 99975 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | 6_report | 6.4 | last meaningful line 0.2 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | postcts_gate_FF | 6.4 | last meaningful line -0.0 h ago (93791/93791 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | abstract_exact | 5.6 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_2_route | 6.4 | drt_violations best 47546 last 47546 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_2_route | 6.4 | drt_violations best 91391 last 91391 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_2_route | 6.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 5_1_grt | 5.3 | last meaningful line 0.3 h ago (262/1268 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | prd-eco_20261129_121508_3734529-i1-2638167 | eco_20261129_121508_3734529-i1 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 5_2_route | 5.7 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 6.0 | drt_violations best 4934 last 4934 rows 12 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 5.3 | last meaningful line 1.0 h ago (273/1304 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_2_route | 11.0 | drt_violations best 458 last 458 rows 42 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 5_2_route | 5.5 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | generate_abstract | 5.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | 6_report | 5.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 6.7 | drt_violations best 177817 last 177817 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 12.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | postcts_gate_TT | 7.0 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | abstract_exact | 6.7 | last meaningful line 1.6 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | 5_2_route | 6.1 | drt_violations best 89724 last 89724 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 5.6 | last meaningful line 0.3 h ago (281/282 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 5_2_route | 5.6 | drt_violations best 93116 last 93116 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_1_grt | 5.5 | repair_Remaining best 202441 last 202441 rows 49 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 5.6 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | postcts_gate_TT | 5.7 | last meaningful line 0.1 h ago (722/722 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | postcts_gate_FF | 5.6 | last meaningful line 0.1 h ago (2145/2145 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | abstract_exact | 5.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | postcts_gate_TT | 5.6 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | postcts_gate_FF | 5.6 | last meaningful line 0.2 h ago (2186/2186 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | postcts_gate_TT | 5.6 | last meaningful line 0.1 h ago (721/721 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 9.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 9.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | pregrt_ff_hold | 5.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
