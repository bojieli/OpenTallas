# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 33, 'NO-DATA': 11, 'KEEP': 2, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 30.2 | last meaningful line 22.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 17.1 | last meaningful line 13.0 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: sibling healthy: otc-3903254-20720,ot |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 15.8 | drt_violations best 1066 last 1066 rows 13 | before-window best 58923, window best 1066 | R5 iteration 10 report: 1300 o | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.6 | overflow best 0.5088 last 0.5103 rows 12 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-3671757 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_685681_short_c7542e3a11 | so_685681_short_c7542e3a11 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-491255 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 0.6 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 137.7 |  | NO-DATA: no log found |  |
| epyc13 | so_127743_ff_16002 | so_127743_ff_16002 | s2close.queue | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_127743_tt_16002 | so_127743_tt_16002 | s2close.queue | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_3479591_ff_67798 | so_3479591_ff_67798 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | so_3479591_tt_67798 | so_3479591_tt_67798 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | generate_abstract | 8.6 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l7_t2-1214523 | l7_t2 | 5_2_route | 0.4 | drt_violations best 15 last 15 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | kqc-l7_t2-1214523-lec | l7_t2 | lec | 0.3 | LEC last write 0.0 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 137.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1033909-28165 | 1033909 | deck | 0.5 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 5.0 | last meaningful line 0.5 h ago (79/79 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | otc-1542011-10485 | 1542011 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 3.0 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 3.0 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-3903254-20720 | 3903254 | deck | 2.1 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-785386-21486 | 785386 | deck | 0.8 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_1563259_ff_48565 | so_1563259_ff_48565 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | so_1563259_tt_48565 | so_1563259_tt_48565 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 5.8 | drt_violations best 42126 last 42126 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (1543/1543 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.7 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 39.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 4.6 | last meaningful line 4.3 h ago (86/86 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-725706-25285 | 725706 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-725707-28779 | 725707 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 3.2 | last meaningful line 3.1 h ago (2/2 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 2.5 | last meaningful line 2.4 h ago (2/2 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 2.5 | last meaningful line 2.4 h ago (2/2 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 6.3 | repair_Remaining best 185525 last 185525 rows 559 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | otc-4140473-17217 | 4140473 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | s81col-c3-pv0713a75a-1029543-fit1 | s81col-c3-pv0713a75a-1029543-fit1 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (62553/62553 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 4.0 | last meaningful line 1.8 h ago (1547/1547 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.1 | overflow best 0.3672 last 0.3672 rows 31 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 6.6 | repair_Remaining best 101728 last 101728 rows 1776 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 137.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1624614-29911 | 1624614 | run | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-415853-21566 | 415853 | gds | 1.6 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | gds | 1.5 | last meaningful line 1.4 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-4 | s81col-c3-pv89bf360c-1659749 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv22267ca0-2604371-2 | s81col-c3-pv22267ca0-2604371 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 10.3 | drt_violations best 807 last 807 rows 16 | before-window best 336209, window best 807 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_2_tapbal_grt | 4.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 14.7 | drt_violations best 0 last 0 rows 14 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 8.3 | drt_violations best 2215 last 2215 rows 6 | before-window best 326377, window best 2215 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 16.6 | last meaningful line 9.5 h ago (57999/57999 lines) | PROGRESS: computing (2.53 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 7.1 | last meaningful line 6.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.81 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 6.4 | last meaningful line 1.5 h ago (535/536 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 8.4 | drt_violations best 70254 last 70254 rows 3 | before-window best 320539, window best 70254 | PROGRESS: drt_violations improved 78.1 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 13.4 | repair_Violations best 271 last 271 rows 1 | PROGRESS: one repair_Violations row and no baseline a window old: not a measurement of pro |  |
