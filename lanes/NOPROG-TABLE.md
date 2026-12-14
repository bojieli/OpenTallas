# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 32, 'NO-DATA': 29, 'KEEP': 8, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 39.9 | last meaningful line 21.4 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 15.1 | last meaningful line 15.0 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 32.9 | repair_TNS best 477621 last 477621 rows 4 | before-window best 481052, window best 477621 | NO-PROGRESS: repair_TNS best 477621 vs 481052 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 22.1 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 21.4 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 100.9 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_hg_v3-2069427 | kv3_hg_v3 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:42042 -> 10:4327 | GRT-LABEL: DESIGN-FAIL: overflow 4327 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | 5_1_grt | 7.4 | last meaningful line 0.8 h ago (370/1376 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | abstract_exact | 7.6 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 5_2_route | 5.4 | drt_violations best 138 last 140 rows 26 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-4191395 | ot_s81sl_leaf__t3 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (285/287 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kit-343691 | kit | generate_abstract | 2.2 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1537751 | kv3_hub_C | 5_2_route | 5.4 | last meaningful line 0.2 h ago (400/401 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4126652 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 2.7 | last meaningful line 2.5 h ago (294/1313 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.5 | overflow best 0.3014 last 0.3372 rows 150 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-2359718-11492 | 2359718 | reduce | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2365183_short_7c81bb5b46 | so_2365183_short_7c81bb5b46 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-3187256 | s2eco-dp_ot_s81sl_leaf__t44 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 7.6 | last meaningful line 0.5 h ago (448/449 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3445227 | kv3_pc | 5_2_route | 1.6 | drt_violations best 63112 last 63112 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | 5_2_route | 3.7 | drt_violations best 77426 last 77426 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 2.3 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 4.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-707730 | s2eco-dp_kv3_pve | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 6.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | s2close.queue | 21.1 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 27.4 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | ot-rb-3378418-0-digest | ot-rb-3378418-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 4.1 | last meaningful line 4.0 h ago (18/18 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-324295-24104 | 324295 | apply | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-3898020 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | s2close.queue | 4.8 | last meaningful line 4.8 h ago (1/1 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1650924 | s2eco-dp_kv3_pv_v6ne | - | 4.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-788479 | s2eco-dp_ot_s81sl_leaf__t39 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | so_2990891_short_fcec1e5ed1 | so_2990891_short_fcec1e5ed1 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_561583_ff_57352 | so_561583_ff_57352 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_561583_tt_57352 | so_561583_tt_57352 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3144572 | kv3_pc | abstract_exact | 1.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 5_2_route | 7.2 | drt_violations best 92163 last 92163 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (8565/8565 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 3.8 | last meaningful line 3.8 h ago (11/11 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-331337-7414 | 331337 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3467154-22058 | 3467154 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1341872 | s2eco-dp_kv3_pc | abstract_exact | 3.4 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 6.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 17.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2578165 | s2eco-dp_ot_s81sl_leaf__t43 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1943450 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 3.6 | last meaningful line 3.6 h ago (1/1 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1195593 | s2eco-dp_ot_s81sl_leaf__t73 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1294596_ff_41319 | so_1294596_ff_41319 | sta | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1294596_tt_41319 | so_1294596_tt_41319 | sta | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_651418_ff_75563 | so_651418_ff_75563 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_651418_tt_75563 | so_651418_tt_75563 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_819144_ff_84916 | so_819144_ff_84916 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_819144_tt_84916 | so_819144_tt_84916 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 6.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 4.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 22.2 | grt_hold_TNS best 943958 last 943958 rows 69 | before-window best 1.23823e+06, window best 943958 | PROGRESS: grt_hold_TNS improved 23.8 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | abstract_exact | 20.3 | last meaningful line 2.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 22.2 | last meaningful line 2.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 11.2 | drt_violations best 21 last 26 rows 58 | before-window best 120023, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 11.1 | drt_violations best 652 last 652 rows 23 | before-window best 64454, window best 652 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 6.4 | last meaningful line 6.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 32.9 | repair_TNS best 126444 last 126444 rows 6 | before-window best 129431, window best 126444 | PROGRESS: repair_TNS improved 2.3 % in window |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 6.4 | last meaningful line 6.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 27.2 | last meaningful line 5.0 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.1 | last meaningful line 0.0 h ago (955/955 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 30.4 | grt_hold_TNS best 665213 last 665213 rows 44 | before-window best 792066, window best 665213 | PROGRESS: grt_hold_TNS improved 16.0 % in window |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 6.3 | last meaningful line 6.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 11.5 | last meaningful line 11.5 h ago (203/203 lines) | PROGRESS: computing (1 cores), quiet 11.5 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
