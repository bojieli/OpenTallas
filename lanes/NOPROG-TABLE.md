# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 06:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'YOUNG': 30, 'NO-DATA': 21, 'KEEP': 8, 'PROGRESS': 21}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 41.1 | last meaningful line 21.5 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 16.3 | last meaningful line 16.3 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | WOULD-CANCEL (report mode) |
| epyc8 | otc-2467822-30324 | 2467822 | run | 31.7 | repair_TNS best 644386 last 644386 rows 4 | before-window best 648586, window best 644386 | NO-PROGRESS: repair_TNS best 644386 vs 648586 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 23.3 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 12.8 | last meaningful line 12.7 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 12.7 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 22.7 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 102.2 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | 5_1_grt | 8.7 | last meaningful line 2.0 h ago (370/1380 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | ot-rb-1312698-0-digest | ot-rb-1312698-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.7 | overflow best 0.218 last 0.3321 rows 276 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-3258409-25859 | 3258409 | winroute | 0.0 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | abstract_exact | 12.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | so_224740_short_d5ae5850a5 | so_224740_short_d5ae5850a5 | abstract_exact | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_238571_short_4598fb511d | so_238571_short_4598fb511d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 8.8 | drt_violations best 126759 last 126759 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3445227 | kv3_pc | abstract_exact | 2.8 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | abstract_exact | 5.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | otc-194260-25299 | 194260 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 3.5 | last meaningful line 3.5 h ago (5/5 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-707730 | s2eco-dp_kv3_pve | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | so_4087094_short_02fa937a0b | so_4087094_short_02fa937a0b | abstract_exact | 0.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 7.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 22.3 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | otc-2757747-29702 | 2757747 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 5.3 | last meaningful line 5.3 h ago (18/18 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-3898020 | s2eco-dp_kv3_pc_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-729464 | s2eco-dp_kv3_pv | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | abstract_exact | 1.6 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | s2close.queue | 6.1 | last meaningful line 6.1 h ago (1/1 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1337314 | s2eco-dp_ot_s81sl_leaf__t32 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_1208855_ff_16455 | so_1208855_ff_16455 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (328/328 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_1208855_tt_16455 | so_1208855_tt_16455 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (328/328 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | acl-2998402 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | generate_abstract | 8.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 1.7 | last meaningful line 1.2 h ago (8565/8565 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1593359-26120 | 1593359 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (13/13 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 5.1 | last meaningful line 5.0 h ago (11/11 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-2400893-7381 | 2400893 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3350058-30705 | 3350058 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2420279 | s2eco-dp_hd_lep0N | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 8.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 19.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1195593 | s2eco-dp_ot_s81sl_leaf__t73 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2256431_short_f43b04d269 | so_2256431_short_f43b04d269 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3245895_short_0bc45d3340 | so_3245895_short_0bc45d3340 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3933601-4662 | 3933601 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 7.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 5.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 5_2_route | 6.6 | drt_violations best 90 last 90 rows 50 | before-window best 89049, window best 90 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 23.4 | grt_hold_TNS best 889543 last 889543 rows 74 | before-window best 1.16232e+06, window best 889543 | PROGRESS: grt_hold_TNS improved 23.5 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | abstract_exact | 21.6 | last meaningful line 3.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 23.4 | last meaningful line 3.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 12.4 | drt_violations best 468 last 2742 rows 26 | before-window best 4444, window best 468 | PROGRESS: drt_violations improved 89.5 % in window |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 7.7 | last meaningful line 7.5 h ago (5/5 lines) | PROGRESS: computing (1.01 cores), quiet 7.53 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 34.1 | grt_hold_TNS best 104046 last 104046 rows 79 | before-window best 202765, window best 104046 | PROGRESS: grt_hold_TNS improved 48.7 % in window |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 7.7 | last meaningful line 7.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 34.1 | grt_hold_TNS best 445519 last 445519 rows 69 | before-window best 593258, window best 445519 | PROGRESS: grt_hold_TNS improved 24.9 % in window |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 28.6 | last meaningful line 2.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 21.4 | last meaningful line 0.1 h ago (1119/1119 lines) | PROGRESS: log still growing |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 7.6 | last meaningful line 7.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
