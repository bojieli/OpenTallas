# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 15:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 2, 'YOUNG': 19, 'NO-DATA': 6, 'KEEP': 3, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 33.2 | last meaningful line 22.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 19.6 | last meaningful line 12.5 h ago (57999/57999 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (SVC-LO-A-T291 decides;  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 20.1 | last meaningful line 16.0 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: sibling healthy: otc-2723042-427,otc- |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 18.8 | drt_violations best 1042 last 1042 rows 15 | before-window best 1662, window best 1042 | R5 iteration 10 report: 1300 of | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 11.4 | drt_violations best 5191 last 5191 rows 10 | before-window best 320539, window best 5191 | R5 iteration 5 report: 4691 o | DRT-BOX-STALL: iteration 5 report: 4691 of 7473 markers inside one 100 um box at x700 y650 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-3892268 | acl | s2close.queue | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_5_place_dp | 5.6 | last meaningful line 0.1 h ago (180/180 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-2637673 | slw_su_c | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1429/2453 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | generate_abstract | 17.7 | last meaningful line 1.0 h ago (73/73 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 140.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | so_127743_ff_16002 | so_127743_ff_16002 | s2close.queue | 4.0 | last meaningful line 3.9 h ago (2/2 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | so_127743_tt_16002 | so_127743_tt_16002 | s2close.queue | 4.0 | last meaningful line 3.9 h ago (2/2 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 140.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2096767-10143 | 2096767 | short | 2.5 | last meaningful line 0.5 h ago (58/58 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-2382601-14766 | 2382601 | deck | 2.2 | last meaningful line 1.3 h ago (670/670 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-2576438-20028 | 2576438 | deck | 1.9 | last meaningful line 0.3 h ago (358/358 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2723042-427 | 2723042 | deck | 1.8 | last meaningful line 1.3 h ago (670/670 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-3619909-32211 | 3619909 | deck | 0.8 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3860815-13227 | 3860815 | deck | 0.5 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | stage1 | 8.8 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 42.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361-ins | s2eco-dp_dsdv_slice_kv512_C__t1-2793361-ins | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_722685_ff_64729 | so_722685_ff_64729 | s2close.queue | 3.0 | last meaningful line 2.9 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | so_722685_tt_64729 | so_722685_tt_64729 | s2close.queue | 3.0 | last meaningful line 2.9 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.1 | last meaningful line 0.1 h ago (109/109 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 140.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1624614-29911 | 1624614 | run | 3.1 | last meaningful line 3.0 h ago (10/10 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | gds | 4.5 | last meaningful line 4.4 h ago (2/2 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-3194084-21662 | 3194084 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3194272-3091 | 3194272 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-3 | s81col-c3-pv0713a75a-1029543 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 13.3 | drt_violations best 750 last 5836 rows 18 | before-window best 1238, window best 750 | PROGRESS: drt_violations improved 39.4 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 11.3 | drt_violations best 916 last 3852 rows 18 | before-window best 326377, window best 916 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 10.1 | last meaningful line 9.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 9.81 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 7.6 | last meaningful line 7.3 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 7.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 5_1_grt | 9.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 9.4 | drt_violations best 332331 last 332331 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 16.4 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 8.1 | last meaningful line 1.5 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (2784/2788 lines) | PROGRESS: log still growing |  |
