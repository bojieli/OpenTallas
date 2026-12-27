# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 33, 'NO-DATA': 7, 'KEEP': 3, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 30.7 | last meaningful line 22.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 17.6 | last meaningful line 13.5 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: sibling healthy: otc-3903254-20720,ot |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 16.3 | drt_violations best 1064 last 1064 rows 14 | before-window best 58923, window best 1064 | R5 iteration 10 report: 1300 o | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.1 | overflow best 0.2747 last 0.2747 rows 35 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-3671757 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 6_report | 15.2 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-491255 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (187/187 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 138.2 |  | NO-DATA: no log found |  |
| epyc13 | so_127743_ff_16002 | so_127743_ff_16002 | s2close.queue | 1.5 | last meaningful line 1.4 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_127743_tt_16002 | so_127743_tt_16002 | s2close.queue | 1.5 | last meaningful line 1.4 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_3479591_ff_67798 | so_3479591_ff_67798 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3479591_tt_67798 | so_3479591_tt_67798 | s2close.queue | 2.3 | last meaningful line 2.3 h ago (2/2 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | abstract_exact_cuts | 9.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kqc-l7_t2-1214523-lec | l7_t2 | lec | 0.8 | LEC last write 0.0 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 137.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 5.5 | last meaningful line 0.3 h ago (82/82 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-1542011-10485 | 1542011 | deck | 0.5 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1623356-9426 | 1623356 | deck | 0.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1916962-4295 | 1916962 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2030751-12051 | 2030751 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 3.5 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 3.5 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-3903254-20720 | 3903254 | deck | 2.6 | last meaningful line 1.5 h ago (670/670 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-899960 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (1649/1665 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | postplace_setup | 6.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 40.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 5.1 | last meaningful line 4.8 h ago (86/86 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 3.7 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 3.0 | last meaningful line 2.9 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 3.0 | last meaningful line 2.9 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | so_722685_ff_64729 | so_722685_ff_64729 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_722685_tt_64729 | so_722685_tt_64729 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 6.8 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-4140473-17217 | 4140473 | deck | 0.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (64479/64479 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 3.6 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.1 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 138.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1624614-29911 | 1624614 | run | 0.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-415853-21566 | 415853 | gds | 2.1 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | gds | 2.0 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-4 | s81col-c3-pv89bf360c-1659749 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-584121-10140 | 584121 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-2 | s81col-c3-pv0713a75a-1029543 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 10.8 | drt_violations best 750 last 5836 rows 18 | before-window best 336209, window best 750 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_2_tapbal_grt | 4.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 8.8 | drt_violations best 1543 last 1543 rows 9 | before-window best 326377, window best 1543 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 17.1 | last meaningful line 10.0 h ago (57999/57999 lines) | PROGRESS: computing (2.61 cores), quiet 10 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 6.3 | drt_violations best 586 last 586 rows 6 | before-window best 300804, window best 586 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 7.6 | last meaningful line 7.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.31 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 6.9 | last meaningful line 1.2 h ago (537/538 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 8.9 | drt_violations best 14058 last 14058 rows 4 | before-window best 320539, window best 14058 | PROGRESS: drt_violations improved 95.6 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 13.9 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 4.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
