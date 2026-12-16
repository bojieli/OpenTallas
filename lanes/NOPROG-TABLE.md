# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 18:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'YOUNG': 22, 'NO-DATA': 15, 'KEEP': 6, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 24.5 | overflow best 0.217 last 0.5245 rows 4676 | before-window best 0.217, window best 0.386 | NO-PROGRESS: overflow best 0.386 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 24.6 | overflow best 0.2268 last 0.4409 rows 3552 | before-window best 0.2268, window best 0.374 | NO-PROGRESS: overflow best 0.374 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | modest_hermann | modest_hermann | stats_before | 24.3 | last meaningful line 20.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 23.9 | last meaningful line 20.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 24.7 | last meaningful line 20.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 41.6 | last meaningful line 21.2 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.2 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 49.0 | last meaningful line 20.1 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 12.1 | last meaningful line 12.0 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-c1x_t5-3452668 | c1x_t5 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-lepe_nh_mus_t1-3512767 | lepe_nh_mus_t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-rs__t3-3511010 | rs__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8354 last 0.8354 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-3447445 | s2eco-dp_kv3_hub_Wo | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-586446 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.5 | overflow best 0.1989 last 0.1989 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-603502 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.4 | overflow best 0.4999 last 0.4999 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-909279 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 2_1_floorplan | 0.1 | repair_Viol best 9474 last 9474 rows 276 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-461978 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-c1x_t7-2294758 | c1x_t7 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-247850-14560 | 247850 | stats_before | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 43.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-312890 | s2eco-dp_kv3_pv | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3328749 | s2eco-dp_kv3_pv_v12 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1561310 | s2eco-dp_kv3_pv_v4 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2751874_short_ce236b2b84 | so_2751874_short_ce236b2b84 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3423082_short_26e0ef0941 | so_3423082_short_26e0ef0941 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_398747_ff_1073 | so_398747_ff_1073 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_398747_tt_1073 | so_398747_tt_1073 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3929230 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3929234 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (315/316 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-4050066 | rs__t6 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6309 last 0.6309 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-3788810-0-digest | ot-rb-3788810-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2828765-14556 | 2828765 | stats_before | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2579622 | s2eco-dp_kv3_pc | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3409491 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3787996_short_83da8c7d6e | so_3787996_short_83da8c7d6e | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1321545-1574 | 1321545 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 8.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t3-3072343 | s2eco-dp_serdes__t3 | - | 1.3 |  | NO-DATA: no log found |  |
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
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 15.5 | last meaningful line 7.0 h ago (1306/2321 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 70.4 | grt_hold_TNS best 17921.1 last 17921.1 rows 116 | before-window best 77382.9, window best 17921.1 | PROGRESS: grt_hold_TNS improved 76.8 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 67.9 | grt_hold_TNS best 243348 last 243348 rows 84 | before-window best 311362, window best 243348 | PROGRESS: grt_hold_TNS improved 21.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
