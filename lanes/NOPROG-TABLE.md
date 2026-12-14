# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 12:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 11, 'GRT-LABEL': 1, 'YOUNG': 19, 'NO-DATA': 23, 'KEEP': 7, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 9.2 | overflow best 0.218 last 0.4126 rows 886 | before-window best 0.218, window best 0.2317 | NO-PROGRESS: overflow best 0.2317 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 28.9 | repair_TNS best 670373 last 670373 rows 4 | before-window best 673145, window best 670373 | NO-PROGRESS: repair_TNS best 670373 vs 673145 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LANE decides; never |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 13.2 | last meaningful line 13.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 46.6 | last meaningful line 22.0 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 22.0 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 21.8 | last meaningful line 19.9 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 19.9 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 13.2 | last meaningful line 13.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2467822-30324 | 2467822 | run | 37.2 | repair_TNS best 588941 last 588941 rows 4 | before-window best 593104, window best 588941 | NO-PROGRESS: repair_TNS best 588941 vs 593104 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 13.1 | last meaningful line 13.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 18.3 | last meaningful line 18.2 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 18.2 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 107.7 | last meaningful line 21.1 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-widen1_rs__t3-490378 | widen1_rs__t3 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:35317 -> 10:22553 | GRT-LABEL: DESIGN-FAIL: overflow 22553 at round 10 > 1000 |  |
| epyc13 | otc-3395538-4886 | 3395538 | winroute | 0.0 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | acl-2938065 | acl | s2close.queue | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | abstract_exact | 18.0 | last meaningful line 1.6 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | 5_2_route | 2.5 | last meaningful line 0.2 h ago (392/393 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-3554065-5977 | 3554065 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3554066-16039 | 3554066 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_3_fillcell | 14.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-563458-21984 | 563458 | run | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-687183-27230 | 687183 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-1575198 | s2eco-dp_kv3_pc | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1626761 | s2eco-dp_kv3_pv_v8e | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-171266 | s2eco-dp_kv3_pve | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | so_72812_ff_81135 | so_72812_ff_81135 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc7 | so_72812_tt_81135 | so_72812_tt_81135 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 13.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-552642-32174 | 552642 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-3381861 | s2eco-dp_kv3_pv_v5e | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-3273368 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | so_4192736_ff_3850 | so_4192736_ff_3850 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (373/373 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_4192736_tt_3850 | so_4192736_tt_3850 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (373/373 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | acl-1137466 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-616016 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 7.2 | last meaningful line 4.5 h ago (1285/2302 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-930359-1699 | 930359 | abstract_exact | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-3601018 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2173321 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2795369 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-1311267 | s2eco-dp_ot_s81sl_leaf__t3 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3591828 | s2eco-dp_ot_s81sl_leaf__t43 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1211340_ff_42859 | so_1211340_ff_42859 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1211340_tt_42859 | so_1211340_tt_42859 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1239714_ff_68689 | so_1239714_ff_68689 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1239714_tt_68689 | so_1239714_tt_68689 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3878949_short_26bc851a97 | so_3878949_short_26bc851a97 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-3933590 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 5.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-427897 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | so_908235_pg_30733 | so_908235_pg_30733 | pg_check | 0.2 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | stage1 | 17.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 39.6 | grt_hold_TNS best 34680.5 last 34680.5 rows 88 | before-window best 119940, window best 34680.5 | PROGRESS: grt_hold_TNS improved 71.1 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 39.6 | grt_hold_TNS best 347352 last 347352 rows 78 | before-window best 460593, window best 347352 | PROGRESS: grt_hold_TNS improved 24.6 % in window |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 9.0 | last meaningful line 9.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 26.9 | last meaningful line 1.3 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 10.8 | last meaningful line 10.8 h ago (18/18 lines) | PROGRESS: computing (1 cores), quiet 10.75 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 10.6 | last meaningful line 10.5 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 10.51 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
