# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 07:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'YOUNG': 37, 'NO-DATA': 30, 'KEEP': 8, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 42.1 | last meaningful line 21.6 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.6 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 17.3 | last meaningful line 17.3 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | WOULD-CANCEL (report mode) |
| epyc8 | otc-2467822-30324 | 2467822 | run | 32.7 | repair_TNS best 634178 last 634178 rows 4 | before-window best 638337, window best 634178 | NO-PROGRESS: repair_TNS best 634178 vs 638337 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 24.3 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 13.8 | last meaningful line 13.7 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 13.7 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 23.7 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 103.2 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 6_report | 7.6 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2934818-6203 | 2934818 | drc_final | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2935043-21412 | 2935043 | drc_final | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2935190-14464 | 2935190 | drc_final | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2935225-12593 | 2935225 | drc_final | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2935405-22485 | 2935405 | drc_final | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1312698_short_044bb9c7b7 | so_1312698_short_044bb9c7b7 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.7 | overflow best 0.218 last 0.4145 rows 395 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | goofy_proskuriakova | goofy_proskuriakova | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3971516-828 | 3971516 | winroute | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc13 | s81lane-arm1v3-h0 | s81lane-arm1v3-h0 | run2_hook0 | 0.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | s81lane-arm1v3-h1 | s81lane-arm1v3-h1 | run2_hook0 | 0.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3924604_short_7c81bb5b46 | so_3924604_short_7c81bb5b46 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | stage1 | 13.5 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-681351-5601 | 681351 | stage1 | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 2.4 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-485169 | s2eco-dp_ot_s81sl_leaf__t44 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_809122_ff_64718 | so_809122_ff_64718 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_809122_tt_64718 | so_809122_tt_64718 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_908252_ff_25347 | so_908252_ff_25347 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_908252_tt_25347 | so_908252_tt_25347 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 9.8 | drt_violations best 126759 last 126759 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | abstract_exact | 6.0 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-1320847-32000 | 1320847 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1334301-13202 | 1334301 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1337316-20831 | 1337316 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 4.5 | last meaningful line 4.5 h ago (5/5 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | otc-499085-27180 | 499085 | abstract_exact | 0.8 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-707730 | s2eco-dp_kv3_pve | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | priceless_euler | priceless_euler | digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_1171543_ff_25080 | so_1171543_ff_25080 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_1171543_tt_25080 | so_1171543_tt_25080 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 8.7 |  | NO-DATA: no log found |  |
| epyc8 | agitated_shirley | agitated_shirley | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-3898020 | s2eco-dp_kv3_pc_v1 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-729464 | s2eco-dp_kv3_pv | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | abstract_exact | 2.6 | last meaningful line 1.6 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1337314 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | so_3970427_short_94aa69b3b3 | so_3970427_short_94aa69b3b3 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_4070560_ff_4344 | so_4070560_ff_4344 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_4070560_tt_4344 | so_4070560_tt_4344 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3461770 | kv3_pc | 5_2_route | 0.9 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | abstract_exact | 9.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (1285/1287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 6.1 | last meaningful line 6.0 h ago (11/11 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | otc-2400893-7381 | 2400893 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (11/11 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2420279 | s2eco-dp_hd_lep0N | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-1589959 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 9.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 20.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3726966 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_3763630_short_ace51e4f6d | so_3763630_short_ace51e4f6d | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3895057_ff_87454 | so_3895057_ff_87454 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_3895057_tt_87454 | so_3895057_tt_87454 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-427928-18453 | 427928 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 2.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 6.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 24.4 | grt_hold_TNS best 842968 last 842968 rows 78 | before-window best 1.10204e+06, window best 842968 | PROGRESS: grt_hold_TNS improved 23.5 % in window |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 8.7 | last meaningful line 8.5 h ago (5/5 lines) | PROGRESS: computing (1.01 cores), quiet 8.53 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 35.1 | repair_TNS best 87923.9 last 87923.9 rows 8 | before-window best 91185.6, window best 87923.9 | PROGRESS: repair_TNS improved 3.6 % in window |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 8.7 | last meaningful line 8.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 35.1 | grt_hold_TNS best 418765 last 418765 rows 71 | before-window best 572721, window best 418765 | PROGRESS: grt_hold_TNS improved 26.9 % in window |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 23.3 | last meaningful line 2.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 29.6 | last meaningful line 3.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.4 | last meaningful line 0.0 h ago (1136/1136 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 6.3 | last meaningful line 6.3 h ago (18/18 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 8.6 | last meaningful line 8.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
