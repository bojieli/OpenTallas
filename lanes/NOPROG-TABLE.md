# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'NO-DATA': 7, 'YOUNG': 12, 'KEEP': 13, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 22.9 | last meaningful line 20.0 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 16.7 | overflow best 0.2228 last 0.4342 rows 2234 | before-window best 0.2228, window best 0.3897 | NO-PROGRESS: overflow best 0.3897 vs 0.2228 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 52.1 | last meaningful line 26.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 26.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 29.7 | last meaningful line 21.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 22.1 | last meaningful line 20.0 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 22.3 | overflow best 0.3003 last 0.4244 rows 2226 | before-window best 0.3003, window best 0.3613 | NO-PROGRESS: overflow best 0.3613 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 17.4 | last meaningful line 17.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 42.3 | grt rounds 1 overflow 5:68761 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2278665 | s2eco-dp_kv3_hub_Wo | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3206114 | s2eco-dp_kv3_pc_v1 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3565716 | s2eco-dp_kv3_pv_v6n | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 2_1_floorplan | 22.6 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3557832-4919 | 3557832 | drv | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2054302 | s2eco-dp_kv3_pc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v1n-709710 | kv3_pv_v1n | 4_1_cts | 2.5 | last meaningful line 0.5 h ago (113/113 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 3.3 | last meaningful line 0.1 h ago (386/387 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1213928 | s2eco-dp_kv3_pv_v6n | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | so_1019016_short_3cb3ee81a0 | so_1019016_short_3cb3ee81a0 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 2.9 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | so_1735065_ff_46001 | so_1735065_ff_46001 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1735065_tt_46001 | so_1735065_tt_46001 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (2456/2456 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv8c197f8e-2243010 | s2eco-dp_col_h9_r0_p1__t1 | s2close.queue | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3432139_ff_77905 | so_3432139_ff_77905 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3432139_tt_77905 | so_3432139_tt_77905 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2655920 | col_h10_r0_p1__t1 | 6_report | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 26.4 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 47.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 47.2 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 18.4 | last meaningful line 6.3 h ago (15371/15371 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 11.5 | drt_violations best 13 last 13 rows 51 | before-window best 153977, window best 13 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 17.5 | drt_violations best 14 last 14 rows 54 | before-window best 184919, window best 14 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 9.5 | last meaningful line 0.5 h ago (13830/13830 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 20.9 | drt_violations best 16 last 16 rows 55 | before-window best 4745, window best 16 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc9 | otc-2854641-1255 | 2854641 | s2close.queue | 6.7 | last meaningful line 6.5 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 25.6 | last meaningful line 20.0 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
