# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'YOUNG': 17, 'NO-DATA': 38, 'KEEP': 8, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 44.4 | last meaningful line 21.8 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.8 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3405756-725 | 3405756 | run | 37.4 | repair_TNS best 57956.9 last 57956.9 rows 4 | before-window best 58965.2, window best 57956.9 | NO-PROGRESS: repair_TNS best 57956.9 vs 58965.2 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 19.6 | last meaningful line 19.5 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 37.4 | repair_TNS best 379753 last 379753 rows 4 | before-window best 382890, window best 379753 | NO-PROGRESS: repair_TNS best 379753 vs 382890 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 16.0 | last meaningful line 16.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 25.9 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 105.4 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | abstract_exact | 9.9 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-3156076-32074 | 3156076 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | compassionate_easley | compassionate_easley | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-widen1_rs__t3-490378 | widen1_rs__t3 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1723097-18006 | 1723097 | winroute | 0.1 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-595684-16708 | 595684 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | so_1539627_ff_95638 | so_1539627_ff_95638 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1539627_tt_95638 | so_1539627_tt_95638 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | abstract_exact | 15.7 | last meaningful line 1.9 h ago (7/7 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r88f4bfb40-1601847 | s2eco-dp_kv3_hg_v1__r88f4bfb40 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r8dffc461a-1671012 | s2eco-dp_kv3_hg_v1__r8dffc461a | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_2224167_ff_53997 | so_2224167_ff_53997 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_2224167_tt_53997 | so_2224167_tt_53997 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-171797-17266 | 171797 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2481411-13716 | 2481411 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-2503047-20261 | 2503047 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3932351-28646 | 3932351 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-3952616-14731 | 3952616 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-2432296 | s2eco-dp_kv3_pc | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | so_72812_ff_81135 | so_72812_ff_81135 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_72812_tt_81135 | so_72812_tt_81135 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 10.9 |  | NO-DATA: no log found |  |
| epyc8 | acl-2008818 | acl | s2close.queue | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-1065733 | s2eco-dp_kv3_pc_v1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-729464 | s2eco-dp_kv3_pv | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | abstract_exact | 4.8 | last meaningful line 3.9 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | s2close.queue | 4.6 | last meaningful line 4.6 h ago (1/1 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-118083 | s2eco-dp_ot_s81sl_leaf__t39 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2249687_ff_78617 | so_2249687_ff_78617 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2249687_tt_78617 | so_2249687_tt_78617 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2364993_ff_54886 | so_2364993_ff_54886 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (358/358 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2364993_tt_54886 | so_2364993_tt_54886 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (358/358 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3461770 | kv3_pc | 5_2_route | 3.2 | drt_violations best 6676 last 6676 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1577684 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 5.0 | last meaningful line 2.3 h ago (1285/2296 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2420279 | s2eco-dp_hd_lep0N | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1552497 | s2eco-dp_kv3_pc_v3 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-1589959 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2173321 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-1311267 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2398536 | s2eco-dp_ot_s81sl_leaf__t43 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-832738 | s2eco-dp_ot_s81sl_leaf__t56 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2137036_ff_12943 | so_2137036_ff_12943 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2137036_tt_12943 | so_2137036_tt_12943 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 5.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-427897 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 9.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 15.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.0 | overflow best 0.218 last 0.439 rows 614 | before-window best 0.6537, window best 0.218 | PROGRESS: overflow improved 66.7 % in window |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 26.7 | grt_hold_TNS best 760011 last 760011 rows 86 | before-window best 1.01569e+06, window best 760011 | PROGRESS: grt_hold_TNS improved 25.2 % in window |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 10.9 | last meaningful line 10.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.78 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 12.1 | drt_violations best 7105 last 7105 rows 3 | before-window best 126759, window best 7105 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | abstract_exact | 8.2 | last meaningful line 1.7 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 10.9 | last meaningful line 10.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.78 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 6.8 | last meaningful line 6.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 25.6 | last meaningful line 4.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 24.6 | last meaningful line 0.1 h ago (1169/1169 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 34.9 | grt_hold_TNS best 613967 last 613967 rows 49 | before-window best 700252, window best 613967 | PROGRESS: grt_hold_TNS improved 12.3 % in window |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 8.6 | last meaningful line 8.5 h ago (18/18 lines) | PROGRESS: computing (1 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 10.8 | last meaningful line 10.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.77 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 8.3 | last meaningful line 8.3 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
