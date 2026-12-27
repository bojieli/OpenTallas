# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 35, 'NO-DATA': 13, 'KEEP': 3, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 28.7 | last meaningful line 21.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 21.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 14.3 | drt_violations best 1277 last 1277 rows 12 | before-window best 74369, window best 1277 | R5 iteration 10 report: 1300 o | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-gunit__t1-452347 | gunit__t1 | 6_report | 11.6 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.3722 last 0.3722 rows 40 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | ot-rb-2522081-0-digest | ot-rb-2522081-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-406027 | dsdv_slice_c3x_C__t1 | abstract_exact | 17.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (10572/10572 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1591083 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.8 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 136.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3479591_ff_67798 | so_3479591_ff_67798 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3479591_tt_67798 | so_3479591_tt_67798 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | 5_2_route | 7.1 | drt_violations best 66812 last 66812 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 135.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3875517-2-check | ot-rb-3875517-2-check | check | 0.2 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-4140642-2-check_gaps | ot-rb-4140642-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 3.5 | last meaningful line 0.2 h ago (55/55 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 1.5 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 1.5 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-3560384-25134 | 3560384 | deck | 1.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3870934-25548 | 3870934 | deck | 0.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3903254-20720 | 3903254 | deck | 0.6 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_1790689_ff_63604 | so_1790689_ff_63604 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_1790689_tt_63604 | so_1790689_tt_63604 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 4.3 | drt_violations best 300804 last 300804 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-285164 | svc_lo_dsdv_svc_rs__t5 | 3_4_place_resized | 6.7 | last meaningful line 0.1 h ago (2044/2044 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (1505/1505 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.2 | repair_Remaining best 1.68321e+06 last 1.68321e+06 rows 137 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | so_3466697_ff_10 | so_3466697_ff_10 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_3466697_tt_10 | so_3466697_tt_10 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-1007439 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 8.0 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 38.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 5.6 | last meaningful line 5.3 h ago (5/5 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 3.1 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-3178049-30642 | 3178049 | abstract_exact | 0.7 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 4.8 | last meaningful line 0.3 h ago (119/119 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 4.9 | last meaningful line 0.5 h ago (533/534 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | otc-2107548-18384 | 2107548 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2210806-11835 | 2210806 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (1547/1547 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.1 | overflow best 0.0997 last 0.0997 rows 43 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 136.2 |  | NO-DATA: no log found |  |
| intel3 | otc-3226862-20446 | 3226862 | - | 6.5 |  | NO-DATA: no log found |  |
| intel3 | otc-415853-21566 | 415853 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-3 | s81col-c3-pv89bf360c-1659749 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3733763-1431 | 3733763 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-1 | s81col-c3-pv0713a75a-1029543 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 8.8 | drt_violations best 860 last 860 rows 14 | before-window best 336209, window best 860 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 13.2 | drt_violations best 53872 last 53872 rows 2 | before-window best 388409, window best 53872 | PROGRESS: drt_violations improved 86.1 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 6.8 | drt_violations best 72183 last 72183 rows 2 | before-window best 326377, window best 72183 | PROGRESS: drt_violations improved 77.9 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 15.1 | last meaningful line 8.0 h ago (57999/57999 lines) | PROGRESS: computing (2.54 cores), quiet 8 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 15.6 | last meaningful line 11.5 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 11.5 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 6.9 | drt_violations best 320539 last 320539 rows 1 | before-window best 320539, window best 320539 | PROGRESS: drt_violations: active iteration at 91230 < best completed total 320539 (in-iter |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 11.9 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
