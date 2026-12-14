# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 20, 'NO-DATA': 30, 'KEEP': 9, 'PROGRESS': 21}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 45.4 | last meaningful line 21.9 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.9 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 20.6 | last meaningful line 19.8 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | WOULD-CANCEL (report mode) |
| epyc8 | otc-2467822-30324 | 2467822 | run | 35.9 | repair_TNS best 603747 last 603747 rows 2 | before-window best 604986, window best 603747 | NO-PROGRESS: repair_TNS best 603747 vs 604986 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 17.0 | last meaningful line 17.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 106.4 | last meaningful line 21.1 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-widen1_rs__t3-490378 | widen1_rs__t3 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:35317 -> 10:22553 | GRT-LABEL: DESIGN-FAIL: overflow 22553 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | abstract_exact | 10.9 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-2383313-31269 | 2383313 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2509348-31666 | 2509348 | reduce | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1539627_pg_95638 | so_1539627_pg_95638 | pg_check | 0.5 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2515446_pg_ed2e26d738 | so_2515446_pg_ed2e26d738 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | acl-2858351 | acl | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | abstract_exact | 16.7 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (1480/1497 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r8dffc461a-1671012 | s2eco-dp_kv3_hg_v1__r8dffc461a | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1274899-20841 | 1274899 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1354991-25072 | 1354991 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1580609-23414 | 1580609 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1626784-324 | 1626784 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2481411-13716 | 2481411 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-2503047-20261 | 2503047 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3932351-28646 | 3932351 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-3952616-14731 | 3952616 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_pve-171266 | s2eco-dp_kv3_pve | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_72812_ff_81135 | so_72812_ff_81135 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_72812_tt_81135 | so_72812_tt_81135 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 11.9 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2364993-0-digest | ot-rb-2364993-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3313234-22427 | 3313234 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-1065733 | s2eco-dp_kv3_pc_v1 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3661539 | s2eco-dp_kv3_pv_v12 | s2close.queue | 5.8 | last meaningful line 5.8 h ago (1/1 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-118083 | s2eco-dp_ot_s81sl_leaf__t39 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3461770 | kv3_pc | abstract_exact | 4.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1577684 | kv3_pc_v1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (7140/7140 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 6.0 | last meaningful line 3.3 h ago (1285/2300 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-3591829-23852 | 3591829 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3601028-26753 | 3601028 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3648868-23201 | 3648868 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2420279 | s2eco-dp_hd_lep0N | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1552497 | s2eco-dp_kv3_pc_v3 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2173321 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2795369 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-1311267 | s2eco-dp_ot_s81sl_leaf__t3 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2398536 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 6.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 4.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-427897 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | so_908235_ff_30733 | so_908235_ff_30733 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_908235_tt_30733 | so_908235_tt_30733 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | stage1 | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3660299-14118 | 3660299 | stage1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3682706-24254 | 3682706 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 8.0 | overflow best 0.218 last 0.3608 rows 732 | before-window best 0.3014, window best 0.218 | PROGRESS: overflow improved 27.7 % in window |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 27.7 | grt_hold_TNS best 722071 last 722071 rows 90 | before-window best 970668, window best 722071 | PROGRESS: grt_hold_TNS improved 25.6 % in window |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 11.9 | last meaningful line 11.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.78 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 38.4 | grt_hold_TNS best 46489.5 last 46489.5 rows 86 | before-window best 138254, window best 46489.5 | PROGRESS: grt_hold_TNS improved 66.4 % in window |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 13.1 | drt_violations best 21 last 40 rows 42 | before-window best 126759, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 11.9 | last meaningful line 11.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.78 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 38.4 | grt_hold_TNS best 365819 last 365819 rows 76 | before-window best 490686, window best 365819 | PROGRESS: grt_hold_TNS improved 25.4 % in window |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 7.8 | last meaningful line 7.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 25.6 | last meaningful line 0.0 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 9.6 | last meaningful line 9.5 h ago (18/18 lines) | PROGRESS: computing (1 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 11.8 | last meaningful line 11.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.77 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 9.3 | last meaningful line 9.3 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
