# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 00:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 8, 'GRT-LABEL': 2, 'YOUNG': 65, 'NO-DATA': 31, 'KEEP': 9, 'PROGRESS': 21}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 6.4 | drt_violations best 4444 last 4444 rows 6 | R5 iteration 5 report: 2649 of 4444 markers inside one 100 um box at x850 y3 | DRT-BOX-STALL: iteration 5 report: 2649 of 4444 markers inside one 100 um box at x850 y300 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 12.4 | last meaningful line 12.3 h ago (10/10 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 35.1 | last meaningful line 21.0 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 28.1 | repair_TNS best 589511 last 589511 rows 4 | before-window best 593258, window best 589511 | NO-PROGRESS: repair_TNS best 589511 vs 593258 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | otc-2467822-30324 | 2467822 | run | 25.7 | repair_TNS best 760418 last 760418 rows 5 | before-window best 767484, window best 760418 | NO-PROGRESS: repair_TNS best 760418 vs 767484 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 17.3 | last meaningful line 17.2 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 17.2 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 16.7 | last meaningful line 16.5 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 96.2 | last meaningful line 20.9 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:5813 -> 10:1444 | GRT-LABEL: DESIGN-FAIL: overflow 1444 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 5_1_grt | 5.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (6980/6980 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-2430034 | kv3_hub_Eo | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 3_5_place_dp | 5.3 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-905219 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 5_2_route | 0.6 | last meaningful line 0.1 h ago (375/376 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-2096609 | kv3_pv_v7e | s2close.queue | 3.5 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-3878115-24358 | 3878115 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3438369 | s2eco-dp_kv3_pc_v1 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2006650_pg_86321 | so_2006650_pg_86321 | pg_check | 0.2 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3679240_ff_10914 | so_3679240_ff_10914 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3679240_tt_10914 | so_3679240_tt_10914 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1264496 | kv3_pv_v4ne | 3_3_place_gp | 1.0 | overflow best 0.0992 last 0.0992 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1342747 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (294/298 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-914702 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 1.4 | overflow best 0.8709 last 0.8709 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | otc-2059380-9276 | 2059380 | reduce | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-376130 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | abstract_exact | 15.6 | last meaningful line 1.2 h ago (7/7 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 17.4 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (450/451 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | ot-rb-4044713-0-digest | ot-rb-4044713-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | s81lane-bksel-fin | s81lane-bksel-fin | 6_report | 1.5 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | acl-2293395 | acl | s2close.queue | 2.7 | last meaningful line 2.5 h ago (7/7 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2408416 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (96/96 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3164045-7470 | 3164045 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3168575-31624 | 3168575 | stats_before | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3209301-32561 | 3209301 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3319869 | s2eco-dp_kv3_pve | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2926136_ff_217 | so_2926136_ff_217 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2926136_tt_217 | so_2926136_tt_217 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2995176_ff_5826 | so_2995176_ff_5826 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2995176_tt_5826 | so_2995176_tt_5826 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3161208_short_8e630de200 | so_3161208_short_8e630de200 | stage1_trim | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | so_3174526_short_3a6988874c | so_3174526_short_3a6988874c | stage1_trim | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | zen_mendel | zen_mendel | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 16.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | abstract_exact | 21.8 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | s2close.queue | 22.6 | last meaningful line 0.9 h ago (3/3 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | s2close.queue | 22.5 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.4 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-1386022-22017 | 1386022 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1663547-24288 | 1663547 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2313212-13679 | 2313212 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2366669-23234 | 2366669 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3530591-5814 | 3530591 | winroute | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-100263 | s2eco-dp_kv3_pv | s2close.queue | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1187095 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | so_1620331_ff_20203 | so_1620331_ff_20203 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (283/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_1620331_tt_20203 | so_1620331_tt_20203 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (283/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_1781050_short_8e510da747 | so_1781050_short_8e510da747 | abstract_exact | 0.4 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3069116_ff_73105 | so_3069116_ff_73105 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3069116_tt_73105 | so_3069116_tt_73105 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3707124_ff_99220 | so_3707124_ff_99220 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3707124_tt_99220 | so_3707124_tt_99220 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_658171_short_5e221e0b59 | so_658171_short_5e221e0b59 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3840345 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.6 | overflow best 0.1989 last 0.1989 rows 39 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-2427970 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | abstract_exact | 19.8 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | abstract_exact | 6.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 3_5_place_dp | 2.4 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 5.5 | last meaningful line 2.5 h ago (409/1420 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-1164874 | kv3_pv_v3e | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (406/1417 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | s2close.queue | 6.7 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 1.6 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-137211-3946 | 137211 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2091788-24013 | 2091788 | drc_before | 1.3 | last meaningful line 1.0 h ago (198/198 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2578277-4619 | 2578277 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3296205-19940 | 3296205 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-53151-32691 | 53151 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-3569067 | s2eco-dp_hd_lep0N | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 13.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-190551 | s2eco-dp_ot_s81sl_leaf__t69 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | so_27166_ff_20843 | so_27166_ff_20843 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_27166_tt_20843 | so_27166_tt_20843 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3065229_short_d080f94b0a | so_3065229_short_d080f94b0a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3471003_ff_45597 | so_3471003_ff_45597 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3471003_tt_45597 | so_3471003_tt_45597 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3692678_ff_9176 | so_3692678_ff_9176 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3692678_tt_9176 | so_3692678_tt_9176 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_4030862_short_999661e59e | so_4030862_short_999661e59e | stage1_trim | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | so_4112706_ff_18086 | so_4112706_ff_18086 | sta | 0.2 | last meaningful line 0.0 h ago (919/919 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_4112706_tt_18086 | so_4112706_tt_18086 | sta | 0.2 | last meaningful line 0.0 h ago (916/916 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 5.2 | last meaningful line 4.5 h ago (1289/2304 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-102287 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 1.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3676454 | col_h9_r2__t1 | 5_2_route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-kv3_hub_C-1537751 | kv3_hub_C | 5_1_grt | 0.6 | grt_overflow best 0 last 135 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 17.4 | grt_hold_TNS best 1.16113e+06 last 1.16113e+06 rows 51 | before-window best 1.66494e+06, window best 1.16113e+06 | PROGRESS: grt_hold_TNS improved 30.3 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 13.5 | drt_violations best 21 last 39 rows 41 | before-window best 115972, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 28.1 | repair_TNS best 197826 last 197826 rows 8 | before-window best 202765, window best 197826 | PROGRESS: repair_TNS improved 2.4 % in window |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 10.3 | last meaningful line 10.3 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 6.6 | last meaningful line 6.5 h ago (71/71 lines) | PROGRESS: computing (1 cores), quiet 6.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 11.1 | last meaningful line 8.8 h ago (303/1322 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 7.2 | last meaningful line 7.0 h ago (8/8 lines) | PROGRESS: computing (0.99 cores), quiet 7.03 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 7.9 | last meaningful line 5.8 h ago (71/71 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 6.8 | last meaningful line 6.7 h ago (203/203 lines) | PROGRESS: computing (0.99 cores), quiet 6.75 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (10/10 lines) | PROGRESS: computing (0.98 cores), quiet 6.27 h < 12 h: silence is not a stall while the CP |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | s2close.queue | 10.3 | last meaningful line 10.3 h ago (1/1 lines) | PROGRESS: computing (15.96 cores), quiet 10.31 h < 12 h: silence is not a stall while the  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
