# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'YOUNG': 22, 'NO-DATA': 16, 'KEEP': 7, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 12.0 | overflow best 0.218 last 0.342 rows 1249 | before-window best 0.218, window best 0.3037 | NO-PROGRESS: overflow best 0.3037 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 15.9 | last meaningful line 15.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 24.6 | last meaningful line 20.3 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 15.9 | last meaningful line 15.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 13.6 | last meaningful line 13.5 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 15.8 | last meaningful line 15.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 21.0 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 110.4 | last meaningful line 21.4 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-widen1_rs__t3-490378 | widen1_rs__t3 | 5_1_grt | 6.6 | last meaningful line 4.0 h ago (1487/2497 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-1211866-30250 | 1211866 | winroute | 0.0 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | 5_2_route | 5.3 | drt_violations best 25416 last 25416 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | otc-723762-15320 | 723762 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r88f4bfb40-660092 | s2eco-dp_kv3_hg_v1__r88f4bfb40 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_c__cl92142dac-2689423 | s2eco-dp_slw_su_c | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | so_796594_ff_89565 | so_796594_ff_89565 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_796594_tt_89565 | so_796594_tt_89565 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | stage1 | 17.1 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-3952648 | kv3_pv_v12e | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2748543-13627 | 2748543 | stage1 | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-2158968 | s2eco-dp_kv3_pc | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | so_2912006_short_6ae6a3f173 | so_2912006_short_6ae6a3f173 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3473397_ff_60232 | so_3473397_ff_60232 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | so_3473397_tt_60232 | so_3473397_tt_60232 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 15.9 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2845581-0-digest | ot-rb-2845581-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2847491-0-digest | ot-rb-2847491-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2848828-0-digest | ot-rb-2848828-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_2846246_ff_48458 | so_2846246_ff_48458 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2846246_tt_48458 | so_2846246_tt_48458 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_3767035_short_abb07221c5 | so_3767035_short_abb07221c5 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-526063-1-seed.drc | ot-rb-526063-1-seed.drc | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-911477-0-digest | ot-rb-911477-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1856222-29728 | 1856222 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | so_911519_ff_6005 | so_911519_ff_6005 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_911519_tt_6005 | so_911519_tt_6005 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_911561_ff_87476 | so_911561_ff_87476 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_911561_tt_87476 | so_911561_tt_87476 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_911782_short_83da8c7d6e | so_911782_short_83da8c7d6e | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_911957_tt_9953 | so_911957_tt_9953 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-427897 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 6.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 1.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1211511-1497 | 1211511 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 31.7 | grt_hold_TNS best 570500 last 570500 rows 105 | before-window best 804154, window best 570500 | PROGRESS: grt_hold_TNS improved 29.1 % in window |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 42.4 | grt_hold_TNS best 16289.8 last 16289.8 rows 93 | before-window best 73708.9, window best 16289.8 | PROGRESS: grt_hold_TNS improved 77.9 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 42.4 | grt_hold_TNS best 309942 last 309942 rows 81 | before-window best 393793, window best 309942 | PROGRESS: grt_hold_TNS improved 21.3 % in window |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 11.8 | last meaningful line 11.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 39.9 | grt_hold_TNS best 552345 last 552345 rows 54 | before-window best 627671, window best 552345 | PROGRESS: grt_hold_TNS improved 12.0 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
