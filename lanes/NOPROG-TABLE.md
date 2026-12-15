# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 16:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 11, 'YOUNG': 19, 'NO-DATA': 9, 'KEEP': 7, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 13.7 | overflow best 0.218 last 0.3096 rows 1481 | before-window best 0.218, window best 0.2975 | NO-PROGRESS: overflow best 0.2975 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 33.4 | repair_TNS best 513856 last 513856 rows 5 | before-window best 517066, window best 513856 | NO-PROGRESS: repair_TNS best 513856 vs 517066 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LANE decides; never |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 17.7 | last meaningful line 17.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 26.3 | last meaningful line 20.5 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 17.7 | last meaningful line 17.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 13.5 | last meaningful line 13.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 15.3 | last meaningful line 15.3 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 17.6 | last meaningful line 17.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 22.8 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 112.2 | last meaningful line 21.4 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | otc-2483117-5605 | 2483117 | reduce | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | 6_report | 7.0 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r88f4bfb40-660092 | s2eco-dp_kv3_hg_v1__r88f4bfb40 | s2close.queue | 1.8 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r8dffc461a-723725 | s2eco-dp_kv3_hg_v1__r8dffc461a | s2close.queue | 1.7 | last meaningful line 0.2 h ago (23/23 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | so_1498006_ff_49642 | so_1498006_ff_49642 | s2close.queue | 0.7 | last meaningful line 0.3 h ago (39/39 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_1498006_tt_49642 | so_1498006_tt_49642 | s2close.queue | 0.7 | last meaningful line 0.3 h ago (39/39 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | abstract_exact | 18.8 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-552045 | s2eco-dp_kv3_pc | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-376971 | s2eco-dp_kv3_pv_v8e | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 17.7 |  | NO-DATA: no log found |  |
| epyc8 | so_1628313_ff_69425 | so_1628313_ff_69425 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1628313_tt_69425 | so_1628313_tt_69425 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1628353_ff_22382 | so_1628353_ff_22382 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1628353_tt_22382 | so_1628353_tt_22382 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1628382_ff_14811 | so_1628382_ff_14811 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1628382_tt_14811 | so_1628382_tt_14811 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (29/29 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2071951 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1855628 | s2eco-dp_kv3_pc_v3 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2237903 | s2eco-dp_ot_s81sl_leaf__t3 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3597772_ff_56042 | so_3597772_ff_56042 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (297/297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3597772_tt_56042 | so_3597772_tt_56042 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (297/297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 2.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1207965 | s2eco-col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 44.1 | grt_hold_TNS best 7984.49 last 7984.49 rows 95 | before-window best 52142.5, window best 7984.49 | PROGRESS: grt_hold_TNS improved 84.7 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 44.1 | grt_hold_TNS best 288488 last 288488 rows 84 | before-window best 372118, window best 288488 | PROGRESS: grt_hold_TNS improved 22.5 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 41.7 | grt_hold_TNS best 529995 last 529995 rows 57 | before-window best 616628, window best 529995 | PROGRESS: grt_hold_TNS improved 14.0 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
