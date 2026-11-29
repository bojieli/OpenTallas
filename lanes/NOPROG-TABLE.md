# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'NO-PROGRESS': 4, 'GRT-LABEL': 7, 'YOUNG': 52, 'NO-DATA': 3, 'KEEP': 3, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | tt_setup_repair_grt | 6.1 | repair_Violations best 1823 last 1903 rows 109 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -1546.59 ps (< -300, gate TT >= -42); j | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | pregrt_ff_hold | 5.3 | repair_TNS best 2.37002e+06 last 2.37002e+06 rows 1 | before-window best 2.37002e+06, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 7.5 | repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best 152654 | NO-PROGRESS: repair_TNS best 152654 vs 152654 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 8.8 | repair_TNS best 188478 last 188478 rows 1 | before-window best 188478, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (TOOL-CLKSKEW decides; n |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | tt_setup_repair_grt | 5.7 | repair_Violations best 1284 last 1293 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -1615.98 ps (< -300, gate TT >= -42); j | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 156717 last 156717 rows 1 | before-window best 156717, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc7 | dpkit-coll_core-410397 | coll_core | 5_1_grt | 5.1 | grt rounds 2 overflow 5:19491 -> 10:3487 | GRT-LABEL: DESIGN-FAIL: overflow 3487 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-1797004 | kv3_pv | 5_1_grt | 3.3 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv-2948667 | kv3_pv | 5_1_grt | 2.8 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1140364 | sle_ctl | 5_1_grt | 1.9 | grt rounds 2 overflow 5:64728 -> 10:66497 | GRT-LABEL: DESIGN-FAIL: overflow 66497 at round 10 > 1000 |  |
| epyc8 | dpkit-hd_lep0N-2914756 | hd_lep0N | 5_1_grt | 2.7 | grt rounds 1 overflow 5:65780 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | 5_1_grt | 5.0 | grt rounds 2 overflow 5:53753 -> 10:43553 | GRT-LABEL: DESIGN-FAIL: overflow 43553 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | 5_1_grt | 4.9 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-3417018 | glue | 5_2_route | 5.3 | drt_violations best 45151 last 45151 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (2069/2069 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 4.9 | repair_Viol best 449 last 449 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 10.6 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 206772 last 206772 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 5241.51 last 5241.51 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 3752.9 last 3752.9 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 4444.58 last 4444.58 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 142457 last 142457 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 4.6 | drt_violations best 100318 last 100318 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | 5_2_route | 5.4 | drt_violations best 59391 last 59391 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | postcts_gate_TT | 5.4 | last meaningful line -0.0 h ago (92121/92121 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 5.4 | last meaningful line 0.2 h ago (261/262 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | 5_3_fillcell | 5.4 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | abstract_exact | 4.6 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_2_route | 5.4 | drt_violations best 47546 last 47546 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_2_route | 5.4 | last meaningful line 0.2 h ago (270/271 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | tt_setup_repair_grt | 5.4 | repair_Viol best 1 last 1 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | pregrt_ff_hold | 4.3 | repair_Violations best 72986 last 72986 rows 16 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 5.3 | last meaningful line 0.1 h ago (270/271 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | prd-eco_20261129_121508_3734529-i1-2638167 | eco_20261129_121508_3734529-i1 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-3901376 | hd_lep0N | 4_2_tapbal_grt | 2.5 | last meaningful line 1.3 h ago (48/52 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 5_2_route | 4.7 | last meaningful line 0.0 h ago (1271/1271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (251/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 5.0 | drt_violations best 11065 last 11065 rows 4 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | postcts_gate_TT | 4.8 | last meaningful line 0.0 h ago (2000/2000 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_2_route | 10.0 | drt_violations best 583 last 583 rows 10 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | postcts_gate_TT | 4.5 | last meaningful line 0.1 h ago (383/383 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | 5_2_route | 4.5 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | 5_2_route | 4.5 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_2_route | 5.7 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 11.5 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 11.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1934225 | hd_lep0N | 4_2_tapbal_grt | 2.9 | last meaningful line 1.0 h ago (48/51 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | abstract_exact | 5.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | 5_2_route | 5.1 | last meaningful line 0.1 h ago (268/269 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (272/273 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_1_grt | 4.5 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (264/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-458936 | kv3_hub_Eo | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (10053/10053 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-676743 | kv3_hub_Eo | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (10043/10043 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 5_1_grt | 4.7 | last meaningful line 0.1 h ago (1013/1030 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | postcts_gate_TT | 4.6 | last meaningful line 0.1 h ago (2146/2146 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | 5_2_route | 4.6 | drt_violations best 5955 last 5955 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (263/1267 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | postcts_gate_TT | 4.6 | last meaningful line 0.1 h ago (2181/2181 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (1005/1011 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 8.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_2_route | 8.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | pregrt_ff_hold | 4.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-hd_lep0N-1500591 | hd_lep0N | 4_2_tapbal_grt | 3.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-hd_lep0N-3421610 | hd_lep0N | 4_2_tapbal_grt | 3.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | 5_1_grt | 6.0 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
