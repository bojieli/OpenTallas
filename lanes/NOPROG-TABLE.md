# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 3, 'YOUNG': 23, 'NO-DATA': 7, 'KEEP': 3, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 32.2 | last meaningful line 22.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 10.3 | drt_violations best 977 last 977 rows 15 | before-window best 326377, window best 977 | R5 iteration 10 report: 1100 of  | DRT-BOX-STALL: iteration 10 report: 1100 of 1106 markers inside one 100 um box at x1200 y450 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 19.1 | last meaningful line 15.0 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: sibling healthy: otc-2723042-427,otc- |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 17.8 | drt_violations best 1042 last 1042 rows 15 | before-window best 3316, window best 1042 | R5 iteration 10 report: 1300 of | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 10.4 | drt_violations best 5881 last 5881 rows 8 | before-window best 320539, window best 5881 | R5 iteration 5 report: 4691 of | DRT-BOX-STALL: iteration 5 report: 4691 of 7473 markers inside one 100 um box at x700 y650 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_5_place_dp | 4.6 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-3671757 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | stage1 | 16.7 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 139.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645-ins | s2eco-dp_dsdv_slice_c1x_C__t4-2970645-ins | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_127743_ff_16002 | so_127743_ff_16002 | s2close.queue | 3.0 | last meaningful line 2.9 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | so_127743_tt_16002 | so_127743_tt_16002 | s2close.queue | 3.0 | last meaningful line 2.9 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | abstract_exact | 10.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 139.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3357146-0-check | ot-rb-3357146-0-check | check | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2096767-10143 | 2096767 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2382601-14766 | 2382601 | deck | 1.2 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2576438-20028 | 2576438 | deck | 0.9 | last meaningful line 0.3 h ago (268/268 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2723042-427 | 2723042 | deck | 0.8 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2938867-23935 | 2938867 | deck | 0.6 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | generate_abstract | 7.8 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-899960 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (60056/60056 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | so_2419561_short_7008d2ed03 | so_2419561_short_7008d2ed03 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 41.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2411767-0-digest | ot-rb-2411767-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 4.5 | last meaningful line 4.4 h ago (2/2 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | so_722685_ff_64729 | so_722685_ff_64729 | s2close.queue | 2.0 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | so_722685_tt_64729 | so_722685_tt_64729 | s2close.queue | 2.0 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 5_1_grt | 8.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 6.0 | last meaningful line 1.2 h ago (1668/2691 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 5.1 | last meaningful line 0.1 h ago (1836/1836 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 139.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1624614-29911 | 1624614 | run | 2.1 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | otc-415853-21566 | 415853 | gds | 3.6 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | gds | 3.5 | last meaningful line 3.4 h ago (2/2 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-5 | s81col-c3-pv89bf360c-1659749 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2510588-32141 | 2510588 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-2 | s81col-c3-pv0713a75a-1029543 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 12.3 | drt_violations best 750 last 5836 rows 18 | before-window best 56730, window best 750 | PROGRESS: drt_violations improved 98.7 % in window |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-2637673 | slw_su_c | tt_setup_repair | 0.6 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 18.6 | last meaningful line 11.5 h ago (57999/57999 lines) | PROGRESS: computing (2.56 cores), quiet 11.5 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 9.1 | last meaningful line 8.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.81 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 6.6 | last meaningful line 6.3 h ago (86/86 lines) | PROGRESS: computing (6.8 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 8.4 | last meaningful line 1.2 h ago (541/542 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 15.4 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 7.1 | last meaningful line 0.5 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
