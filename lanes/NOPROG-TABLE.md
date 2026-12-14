# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'YOUNG': 29, 'NO-DATA': 23, 'KEEP': 8, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 41.9 | last meaningful line 21.6 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.6 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 17.1 | last meaningful line 17.0 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 34.9 | repair_TNS best 425687 last 425687 rows 3 | before-window best 428082, window best 425687 | NO-PROGRESS: repair_TNS best 425687 vs 428082 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | otc-2467822-30324 | 2467822 | run | 32.4 | repair_TNS best 637045 last 637045 rows 2 | before-window best 638337, window best 637045 | NO-PROGRESS: repair_TNS best 637045 vs 638337 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 24.1 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 13.5 | last meaningful line 13.5 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 23.4 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 102.9 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 6_report | 7.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1312698_pg_16362 | so_1312698_pg_16362 | flow_resume_launch | 0.3 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.5 | overflow best 0.218 last 0.2843 rows 367 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | otc-3777550-6178 | 3777550 | apply | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 7.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | stage1 | 13.2 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-681351-5601 | 681351 | stage1 | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-485169 | s2eco-dp_ot_s81sl_leaf__t44 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_809122_ff_64718 | so_809122_ff_64718 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_809122_tt_64718 | so_809122_tt_64718 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 9.6 | drt_violations best 126759 last 126759 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | abstract_exact | 5.7 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 4.3 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-499085-27180 | 499085 | abstract_exact | 0.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-773928-5340 | 773928 | abstract_exact | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-707730 | s2eco-dp_kv3_pve | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 8.4 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1208855-0-digest | ot-rb-1208855-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-3898020 | s2eco-dp_kv3_pc_v1 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-729464 | s2eco-dp_kv3_pv | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | abstract_exact | 2.3 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1337314 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3970427_short_94aa69b3b3 | so_3970427_short_94aa69b3b3 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4070560_ff_4344 | so_4070560_ff_4344 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_4070560_tt_4344 | so_4070560_tt_4344 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3461770 | kv3_pc | 5_2_route | 0.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | abstract_exact | 9.2 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (1191/1191 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1593359-26120 | 1593359 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (13/13 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 5.8 | last meaningful line 5.8 h ago (11/11 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-2400893-7381 | 2400893 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (11/11 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2420279 | s2eco-dp_hd_lep0N | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 19.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3726966 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3494338_short_7a15b68c53 | so_3494338_short_7a15b68c53 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3763630_short_ace51e4f6d | so_3763630_short_ace51e4f6d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3895057_ff_87454 | so_3895057_ff_87454 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3895057_tt_87454 | so_3895057_tt_87454 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-427928-18453 | 427928 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 6.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 24.2 | grt_hold_TNS best 854693 last 854693 rows 77 | before-window best 1.12178e+06, window best 854693 | PROGRESS: grt_hold_TNS improved 23.8 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 24.2 | last meaningful line 4.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 8.4 | last meaningful line 8.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 34.9 | repair_TNS best 91367.3 last 91367.3 rows 20 | before-window best 100552, window best 91367.3 | PROGRESS: repair_TNS improved 9.1 % in window |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 8.4 | last meaningful line 8.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 23.1 | last meaningful line 2.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 29.4 | last meaningful line 3.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.1 | last meaningful line 0.1 h ago (1129/1129 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 6.1 | last meaningful line 6.0 h ago (18/18 lines) | PROGRESS: computing (1 cores), quiet 6 h < 12 h: silence is not a stall while the CPU work |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 8.3 | last meaningful line 8.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
