# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 11, 'NO-DATA': 4, 'YOUNG': 36, 'KEEP': 3, 'PROGRESS': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1140364 | sle_ctl | 5_1_grt | 3.4 | grt rounds 2 overflow 5:64728 -> 10:66497 | UNSIGNABLE: GRT overflow flat: overflow 64728 at iteration 5 -> 66497 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 9.0 | repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 10.3 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:102668 -> 10:4989 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 6.1 | grt rounds 4 overflow 5:103756 -> 10:5398 -> 15:1977 -> 20:1979 | GRT-LABEL: DESIGN-FAIL: overflow 5398 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 6.1 | grt rounds 4 overflow 5:103419 -> 10:5032 -> 15:1893 -> 20:1945 | GRT-LABEL: DESIGN-FAIL: overflow 5032 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:104814 -> 10:5310 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:107027 -> 10:5575 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | 5_1_grt | 4.8 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | 5_1_grt | 4.3 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 5.8 | grt rounds 8 overflow 15:218 -> 20:123 -> 25:98 -> 30:98 -> 35:75 -> 40:124 | GRT-LABEL: DESIGN-FAIL: overflow rising at round 40: 75 -> 124 |  |
| epyc8 | dpkit-hd_lep0N-2914756 | hd_lep0N | 5_1_grt | 4.2 | grt rounds 2 overflow 5:65780 -> 10:61481 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | 5_1_grt | 6.5 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | 5_1_grt | 6.4 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 12.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2952368_ff_88483 | so_2952368_ff_88483 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_2952368_tt_88483 | so_2952368_tt_88483 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 111173 last 111173 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 25336 last 25336 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 113515 last 113515 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 109343 last 109343 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 24466 last 24466 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | abstract_exact | 6.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | abstract_exact | 6.1 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_2_route | 6.9 | drt_violations best 6136 last 6136 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_2_route | 6.9 | drt_violations best 91391 last 91391 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (264/265 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 5_1_grt | 5.8 | last meaningful line 0.8 h ago (262/1271 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | prd-eco_20261129_121508_3734529-i1-2638167 | eco_20261129_121508_3734529-i1 | 5_2_route | 2.0 | drt_violations best 37836 last 37836 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 5_2_route | 6.2 | drt_violations best 120322 last 120322 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | postcts_gate_TT | 5.2 | last meaningful line 0.0 h ago (1969/1969 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 6.5 | drt_violations best 4441 last 4441 rows 13 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 5_2_route | 6.0 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3629512-26239 | 3629512 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3749054-24628 | 3749054 | signoff | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 7.2 | drt_violations best 177817 last 177817 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 12.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-4158894 | sle_su_l0 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | abstract_exact | 7.2 | last meaningful line 2.1 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | 5_2_route | 6.6 | drt_violations best 9157 last 9157 rows 2 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 5_1_grt | 6.1 | last meaningful line 0.5 h ago (270/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 6.1 | drt_violations best 103532 last 103532 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 5_2_route | 6.1 | drt_violations best 93116 last 93116 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 6.1 | drt_violations best 99038 last 99038 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | postcts_gate_FF | 6.2 | last meaningful line 0.0 h ago (718/718 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | postcts_gate_FF | 6.1 | last meaningful line 0.2 h ago (73608/73608 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | abstract_exact | 6.1 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (1533/1533 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 10.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 9.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | pregrt_ff_hold | 6.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
