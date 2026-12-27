# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 12:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 34, 'NO-DATA': 10, 'KEEP': 4, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 29.9 | last meaningful line 22.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 16.9 | last meaningful line 12.8 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: sibling healthy: otc-3903254-20720,ot |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 15.6 | drt_violations best 1066 last 1066 rows 13 | before-window best 58923, window best 1066 | R5 iteration 10 report: 1300 o | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.4 | overflow best 0.6012 last 0.6012 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-3671757 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | so_685681_ff_57680 | so_685681_ff_57680 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_685681_tt_57680 | so_685681_tt_57680 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-491255 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 137.4 |  | NO-DATA: no log found |  |
| epyc13 | so_127743_ff_16002 | so_127743_ff_16002 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_127743_tt_16002 | so_127743_tt_16002 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_3479591_ff_67798 | so_3479591_ff_67798 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | so_3479591_tt_67798 | so_3479591_tt_67798 | s2close.queue | 1.5 | last meaningful line 1.5 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | 6_report | 8.4 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kqc-l6_t2-570308 | l6_t2 | sta_FF | 0.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l6_t2-570308-lec | l6_t2 | lec | 0.7 | LEC last write 0.0 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc14 | kqc-l7_t2-1214523 | l7_t2 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (259/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kqc-l7_t2-1214523-lec | l7_t2 | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 136.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1306212-0-check | ot-rb-1306212-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1033909-28165 | 1033909 | deck | 0.3 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 2.8 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 2.7 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-3903254-20720 | 3903254 | deck | 1.8 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-785386-21486 | 785386 | deck | 0.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 5.6 | drt_violations best 58057 last 58057 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-285164 | svc_lo_dsdv_svc_rs__t5 | postplace_setup | 8.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (1543/1543 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-1007439 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 9.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 39.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 4.3 | last meaningful line 4.0 h ago (86/86 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (2/2 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 6.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 6.2 | last meaningful line 1.2 h ago (535/536 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | otc-3530992-14377 | 3530992 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (62310/62310 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 3.7 | last meaningful line 1.5 h ago (1547/1547 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.8 | overflow best 0.5045 last 0.5045 rows 20 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 6.4 | repair_Remaining best 346728 last 346728 rows 1531 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 137.4 |  | NO-DATA: no log found |  |
| intel3 | otc-3226862-20446 | 3226862 | - | 7.7 |  | NO-DATA: no log found |  |
| intel3 | otc-415853-21566 | 415853 | gds | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | gds | 1.3 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-4 | s81col-c3-pv89bf360c-1659749 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-scan1 | s81col-c3-pv0713a75a-1029543-scan1 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv22267ca0-2604371-2 | s81col-c3-pv22267ca0-2604371 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 10.1 | drt_violations best 807 last 807 rows 16 | before-window best 336209, window best 807 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_2_tapbal_grt | 3.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 14.4 | drt_violations best 160 last 160 rows 8 | before-window best 388409, window best 160 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 8.0 | drt_violations best 6593 last 6593 rows 4 | before-window best 326377, window best 6593 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 16.3 | last meaningful line 9.3 h ago (57999/57999 lines) | PROGRESS: computing (2.57 cores), quiet 9.26 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 6.8 | last meaningful line 6.6 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.56 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 8.2 | drt_violations best 70254 last 70254 rows 3 | before-window best 320539, window best 70254 | PROGRESS: drt_violations improved 78.1 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 13.2 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
