# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'YOUNG': 23, 'NO-DATA': 16, 'KEEP': 7, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 10.5 | overflow best 0.218 last 0.3974 rows 1048 | before-window best 0.218, window best 0.3019 | NO-PROGRESS: overflow best 0.3019 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 14.4 | last meaningful line 14.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 47.9 | last meaningful line 22.3 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 22.3 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 23.1 | last meaningful line 20.2 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 14.4 | last meaningful line 14.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 12.1 | last meaningful line 12.0 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 14.3 | last meaningful line 14.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 19.5 | last meaningful line 19.5 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 108.9 | last meaningful line 21.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-widen1_rs__t3-490378 | widen1_rs__t3 | 5_1_grt | 5.1 | last meaningful line 2.5 h ago (1487/2495 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-121276-20132 | 121276 | winroute | 0.0 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | 5_2_route | 3.8 | drt_violations best 138574 last 138574 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r88f4bfb40-3621779 | s2eco-dp_kv3_hg_v1__r88f4bfb40 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_hg_v1__r8dffc461a-3700634 | s2eco-dp_kv3_hg_v1__r8dffc461a | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | abstract_exact | 15.6 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1861232-22294 | 1861232 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2253426-20180 | 2253426 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-2158968 | s2eco-dp_kv3_pc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1626761 | s2eco-dp_kv3_pv_v8e | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-171266 | s2eco-dp_kv3_pve | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1669436_short_8ab4362a15 | so_1669436_short_8ab4362a15 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_72812_tt_81135 | so_72812_tt_81135 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 14.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | s2close.queue | 2.7 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | so_1601380_ff_12293 | so_1601380_ff_12293 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (18/18 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1601380_tt_12293 | so_1601380_tt_12293 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (18/18 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1602006_ff_7118 | so_1602006_ff_7118 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1602006_tt_7118 | so_1602006_tt_7118 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1602768_ff_17764 | so_1602768_ff_17764 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1602768_tt_17764 | so_1602768_tt_17764 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_256988_ff_55815 | so_256988_ff_55815 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_256988_tt_55815 | so_256988_tt_55815 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_3044853_short_30754190ef | so_3044853_short_30754190ef | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3767035_pg_94652 | so_3767035_pg_94652 | pg_check | 0.8 | last meaningful line 0.5 h ago (18/18 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1856222-29728 | 1856222 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-3601018 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-1311267 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3591828 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1432978 | s2eco-dp_ot_s81sl_leaf__t56 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | otc-390409-17032 | 390409 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-390411-12399 | 390411 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-427897 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 4.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | abstract_exact | 19.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 30.2 | grt_hold_TNS best 622680 last 622680 rows 100 | before-window best 858768, window best 622680 | PROGRESS: grt_hold_TNS improved 27.5 % in window |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | abstract_exact | 19.2 | last meaningful line 2.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 40.9 | grt_hold_TNS best 25284.7 last 25284.7 rows 90 | before-window best 91185.6, window best 25284.7 | PROGRESS: grt_hold_TNS improved 72.3 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 40.9 | grt_hold_TNS best 329182 last 329182 rows 80 | before-window best 428082, window best 329182 | PROGRESS: grt_hold_TNS improved 23.1 % in window |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 10.3 | last meaningful line 10.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 38.4 | grt_hold_TNS best 572055 last 572055 rows 52 | before-window best 638337, window best 572055 | PROGRESS: grt_hold_TNS improved 10.4 % in window |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 8.5 | last meaningful line 5.8 h ago (1285/2304 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 11.8 | last meaningful line 11.8 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
