# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'GRT-LABEL': 1, 'YOUNG': 24, 'NO-DATA': 11, 'KEEP': 9, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 12.5 | overflow best 0.217 last 0.4589 rows 1973 | before-window best 0.217, window best 0.3664 | NO-PROGRESS: overflow best 0.3664 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 12.6 | overflow best 0.2268 last 0.4522 rows 1544 | before-window best 0.2268, window best 0.3774 | NO-PROGRESS: overflow best 0.3774 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | modest_hermann | modest_hermann | stats_before | 12.3 | last meaningful line 12.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 31.9 | last meaningful line 22.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 12.7 | last meaningful line 12.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 29.6 | last meaningful line 20.5 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 31.8 | last meaningful line 22.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 37.0 | last meaningful line 20.1 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-2838480 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:55659 -> 10:48401 | GRT-LABEL: DESIGN-FAIL: overflow 48401 at round 10 > 1000 |  |
| epyc10 | so_3569906_short_7aae2f0c0f | so_3569906_short_7aae2f0c0f | s2close.queue | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3570782_ff_46532 | so_3570782_ff_46532 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3570782_tt_46532 | so_3570782_tt_46532 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 5_1_grt | 12.8 | last meaningful line 1.3 h ago (1449/2456 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-658455 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3089482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 3.5 | last meaningful line 0.8 h ago (147/147 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 12.6 | last meaningful line 1.0 h ago (1401/2408 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-510004-7343 | 510004 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3558495_tt_72683 | so_3558495_tt_72683 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 31.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-2815898 | s2eco-dp_kv3_pv | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-1746051 | s2eco-dp_kv3_pv_v12 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2822105 | s2eco-dp_kv3_pv_v4 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-4114703 | s2eco-dp_kv3_pv_v6ne | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_serdes__t1__clfe1f0815-3746715 | s2eco-dp_serdes__t1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_710356_ff_51974 | so_710356_ff_51974 | abstract_exact | 1.4 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_710356_tt_51974 | so_710356_tt_51974 | abstract_exact | 1.4 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3794834-16131 | 3794834 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (841/841 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3794837-2960 | 3794837 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (841/841 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3070066 | s2eco-dp_kv3_pc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2546317 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_3653419_ff_91069 | so_3653419_ff_91069 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (957/957 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3653419_tt_91069 | so_3653419_tt_91069 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (957/957 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3653602_ff_58358 | so_3653602_ff_58358 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1305/1305 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3653602_tt_58358 | so_3653602_tt_58358 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1305/1305 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_2_route | 12.1 | drt_violations best 96720 last 96720 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-2095632-336 | 2095632 | route | 0.0 | last meaningful line 0.0 h ago (2006/2006 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_4075271_short_435c4c181d | so_4075271_short_435c4c181d | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3745157-4696 | 3745157 | parent_only.clip | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-713311-5250 | 713311 | witness | 0.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__clb8d86cd5__pv982ec12c-1156962 | s2eco-col_h9_r2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 11.9 | last meaningful line 11.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.79 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 58.4 | grt_hold_TNS best 132437 last 132437 rows 101 | before-window best 202168, window best 132437 | PROGRESS: grt_hold_TNS improved 34.5 % in window |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | abstract_exact | 12.2 | last meaningful line 1.1 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | abstract_exact | 12.2 | last meaningful line 1.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 55.9 | grt_hold_TNS best 363948 last 363948 rows 73 | before-window best 440749, window best 363948 | PROGRESS: grt_hold_TNS improved 17.4 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
