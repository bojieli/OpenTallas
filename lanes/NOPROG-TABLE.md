# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 10:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 38, 'NO-DATA': 7, 'KEEP': 6, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 28.4 | last meaningful line 21.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 21.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 14.1 | drt_violations best 1277 last 1277 rows 12 | before-window best 74369, window best 1277 | R5 iteration 10 report: 1300 o | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.4886 last 0.4886 rows 30 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | ot-rb-2522081-0-digest | ot-rb-2522081-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-406027 | dsdv_slice_c3x_C__t1 | abstract_exact | 17.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-3783517 | gunit__t1 | abstract_exact | 3.7 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (10491/10491 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1591083 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.6 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 135.9 |  | NO-DATA: no log found |  |
| epyc13 | so_3479591_tt_67798 | so_3479591_tt_67798 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1033840 | kv3_pv_v1n | 5_1_grt | 3.7 | last meaningful line 1.3 h ago (576/1589 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | 5_2_route | 6.9 | drt_violations best 66812 last 66812 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | kqc-l5_t2-3321628-lec | l5_t2 | lec | 1.1 | LEC last write 0.0 h ago | YOUNG: evidence 1.1 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 135.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3875517-1-check | ot-rb-3875517-1-check | check | 0.1 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 3.2 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 1.3 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 1.2 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-3513098-7995 | 3513098 | deck | 0.8 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3560384-25134 | 3560384 | deck | 0.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3870934-25548 | 3870934 | deck | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3903254-20720 | 3903254 | deck | 0.3 | last meaningful line 0.2 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2117159 | cbf_q01_s2 | abstract_exact | 6.3 | last meaningful line 1.6 h ago (4/4 lines) | YOUNG: evidence 6.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 4.1 | drt_violations best 300804 last 300804 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-1866250 | sle_su_c | abstract_exact | 11.8 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-285164 | svc_lo_dsdv_svc_rs__t5 | 3_4_place_resized | 6.5 | repair_Remaining best 389879 last 389879 rows 1564 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 3.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-1007439 | dsdv_slice_lepe_mu_C__t1 | abstract_exact_cuts | 7.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 37.8 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 5.3 | last meaningful line 5.1 h ago (5/5 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 2.8 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-3178049-30642 | 3178049 | abstract_exact_cuts | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 4.5 | last meaningful line 0.2 h ago (119/119 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 4.7 | last meaningful line 1.0 h ago (531/532 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-1030115-3334 | 1030115 | deck | 0.7 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2277858 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.7 | last meaningful line 0.3 h ago (1615/1634 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (1547/1547 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_2_place_iop | 1.3 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.9 | overflow best 0.6368 last 0.6368 rows 23 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 135.9 |  | NO-DATA: no log found |  |
| intel3 | otc-3226862-20446 | 3226862 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-3 | s81col-c3-pv89bf360c-1659749 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1443843-20999 | 1443843 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1444095-27130 | 1444095 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3536268-20713 | 3536268 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-1 | s81col-c3-pv0713a75a-1029543 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv22267ca0-2604371-scan1 | s81col-c3-pv22267ca0-2604371-scan1 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 8.6 | drt_violations best 870 last 870 rows 13 | before-window best 336209, window best 870 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-gunit__t1-452347 | gunit__t1 | 5_2_route | 11.3 | drt_violations best 0 last 0 rows 15 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 12.9 | drt_violations best 53872 last 53872 rows 2 | before-window best 388409, window best 53872 | PROGRESS: drt_violations improved 86.1 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 6.5 | drt_violations best 326377 last 326377 rows 1 | before-window best 326377, window best 326377 | PROGRESS: drt_violations: active iteration at 83068 < best completed total 326377 (in-iter |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 14.8 | last meaningful line 7.8 h ago (57999/57999 lines) | PROGRESS: computing (1.75 cores), quiet 7.75 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 15.4 | last meaningful line 11.3 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 11.25 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 6.7 | drt_violations best 320539 last 320539 rows 1 | before-window best 320539, window best 320539 | PROGRESS: drt_violations: active iteration at 125835 < best completed total 320539 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 11.7 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-2370391-6460 | 2370391 | gds | 7.2 | last meaningful line 7.0 h ago (7/7 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2582257-6667 | 2582257 | gds | 6.9 | last meaningful line 6.8 h ago (2/2 lines) | PROGRESS: computing (1.01 cores), quiet 6.82 h < 12 h: silence is not a stall while the CP |  |
