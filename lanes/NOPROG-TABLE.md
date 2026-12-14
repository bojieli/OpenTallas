# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 08:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'YOUNG': 31, 'NO-DATA': 29, 'KEEP': 8, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 42.6 | last meaningful line 21.7 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.7 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 17.8 | last meaningful line 17.8 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 17.8 h | WOULD-CANCEL (report mode) |
| epyc8 | otc-2467822-30324 | 2467822 | run | 33.2 | repair_TNS best 629664 last 629664 rows 7 | before-window best 638337, window best 629664 | NO-PROGRESS: repair_TNS best 629664 vs 638337 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 24.8 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 14.3 | last meaningful line 14.2 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 14.2 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 24.2 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 103.7 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | generate_abstract | 8.1 | last meaningful line 0.2 h ago (63/63 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3156076-32074 | 3156076 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3263897-25268 | 3263897 | stage1_reroute.ot | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3629677-2703 | 3629677 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | compassionate_easley | compassionate_easley | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 5.2 | overflow best 0.218 last 0.3616 rows 438 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | otc-207813-26697 | 207813 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-219179-21309 | 219179 | winroute | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc13 | s81lane-arm1v3-h0 | s81lane-arm1v3-h0 | run2_hook0 | 0.7 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | s81lane-arm1v3-h1 | s81lane-arm1v3-h1 | run2_hook0 | 0.7 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | stage1 | 14.0 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | ot-rb-809122-0-digest | ot-rb-809122-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-681351-5601 | 681351 | stage1 | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | so_908252_ff_25347 | so_908252_ff_25347 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_908252_tt_25347 | so_908252_tt_25347 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 10.3 | drt_violations best 126759 last 126759 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | stage1 | 6.5 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | ot-rb-1171543-0-digest | ot-rb-1171543-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1637989-10537 | 1637989 | ot | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 5.0 | last meaningful line 5.0 h ago (5/5 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-707730 | s2eco-dp_kv3_pve | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 9.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1068721-14651 | 1068721 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-122298-10346 | 122298 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-729464 | s2eco-dp_kv3_pv | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | abstract_exact | 3.1 | last meaningful line 2.1 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | s2close.queue | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1337314 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | so_208064_ff_76947 | so_208064_ff_76947 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (343/343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_208064_tt_76947 | so_208064_tt_76947 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (343/343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_4070560_ff_4344 | so_4070560_ff_4344 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | so_4070560_tt_4344 | so_4070560_tt_4344 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3461770 | kv3_pc | 5_2_route | 1.4 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1577684 | kv3_pc_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (380/380 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | abstract_exact | 9.9 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (1285/1289 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2400893-7381 | 2400893 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (11/11 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2420279 | s2eco-dp_hd_lep0N | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-1589959 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3726966 | s2eco-dp_ot_s81sl_leaf__t43 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-832738 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_1182327_ff_36858 | so_1182327_ff_36858 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_1182327_tt_36858 | so_1182327_tt_36858 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_3895057_ff_87454 | so_3895057_ff_87454 | abstract_exact | 1.2 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_3895057_tt_87454 | so_3895057_tt_87454 | abstract_exact | 1.2 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_941063_ff_80305 | so_941063_ff_80305 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_941063_tt_80305 | so_941063_tt_80305 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-427928-18453 | 427928 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 3.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 7.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 24.9 | grt_hold_TNS best 824788 last 824788 rows 79 | before-window best 1.09036e+06, window best 824788 | PROGRESS: grt_hold_TNS improved 24.4 % in window |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 9.2 | last meaningful line 9.0 h ago (5/5 lines) | PROGRESS: computing (1.01 cores), quiet 9.03 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 35.6 | grt_hold_TNS best 80893.5 last 80893.5 rows 82 | before-window best 178827, window best 80893.5 | PROGRESS: grt_hold_TNS improved 54.8 % in window |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 9.2 | last meaningful line 9.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 9.03 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 35.6 | grt_hold_TNS best 407397 last 407397 rows 72 | before-window best 562751, window best 407397 | PROGRESS: grt_hold_TNS improved 27.6 % in window |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 23.8 | last meaningful line 2.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.9 | last meaningful line 0.0 h ago (1156/1156 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 6.8 | last meaningful line 6.8 h ago (18/18 lines) | PROGRESS: computing (1 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 9.1 | last meaningful line 9.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 9.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 6.6 | last meaningful line 6.5 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
