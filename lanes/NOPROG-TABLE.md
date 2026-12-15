# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 14:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'NO-DATA': 13, 'YOUNG': 15, 'KEEP': 6, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 20.2 | overflow best 0.217 last 0.4341 rows 3705 | before-window best 0.217, window best 0.385 | NO-PROGRESS: overflow best 0.385 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 20.3 | overflow best 0.2268 last 0.4577 rows 2818 | before-window best 0.2268, window best 0.3737 | NO-PROGRESS: overflow best 0.3737 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | modest_hermann | modest_hermann | stats_before | 20.1 | last meaningful line 20.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 19.7 | last meaningful line 19.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 39.7 | last meaningful line 23.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 20.5 | last meaningful line 20.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 37.3 | last meaningful line 21.0 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 39.6 | last meaningful line 23.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 44.8 | last meaningful line 20.1 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3089482 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 11.3 | grt rounds 2 overflow 5:46959 -> 10:39413 | GRT-LABEL: DESIGN-FAIL: overflow 39413 at round 10 > 1000 |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-3447445 | s2eco-dp_kv3_hub_Wo | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 11.2 | last meaningful line 2.7 h ago (1306/2315 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hg_v1p2-2932978 | s2eco-dp_kv3_hg_v1p2 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | so_456163_ff_68448 | so_456163_ff_68448 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_456163_tt_68448 | so_456163_tt_68448 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 39.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1575186-21345 | 1575186 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (98/98 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-315295-29433 | 315295 | s2close.queue | 2.7 | last meaningful line 2.5 h ago (67/67 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-645400-29292 | 645400 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-645401-29478 | 645401 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3328749 | s2eco-dp_kv3_pv_v12 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-1198819 | s2eco-dp_kv3_pv_v5e | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-298065 | s2eco-dp_kv3_pv_v6ne | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3114132 | kv3_pc | 5_2_route | 1.0 | last meaningful line 0.1 h ago (290/291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-380683-11116 | 380683 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1358/1358 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-380684-5607 | 380684 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1358/1358 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2240262 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | so_53827_ff_85710 | so_53827_ff_85710 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1800/1800 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_53827_tt_85710 | so_53827_tt_85710 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1800/1800 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3710124-29499 | 3710124 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 3.8 |  | NO-DATA: no log found |  |
| intel2 | so_3699230_ff_55115 | so_3699230_ff_55115 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3699230_tt_55115 | so_3699230_tt_55115 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 66.1 | grt_hold_TNS best 51192.1 last 51192.1 rows 110 | before-window best 119395, window best 51192.1 | PROGRESS: grt_hold_TNS improved 57.1 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 63.7 | grt_hold_TNS best 282081 last 282081 rows 80 | before-window best 353135, window best 282081 | PROGRESS: grt_hold_TNS improved 20.1 % in window |  |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (32/32 lines) | PROGRESS: computing (1 cores), quiet 7.75 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
