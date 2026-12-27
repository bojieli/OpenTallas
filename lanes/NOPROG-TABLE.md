# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 13:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 3, 'YOUNG': 31, 'NO-DATA': 6, 'KEEP': 3, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 31.4 | last meaningful line 22.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 9.5 | drt_violations best 995 last 995 rows 14 | before-window best 326377, window best 995 | R5 iteration 10 report: 1100 of  | DRT-BOX-STALL: iteration 10 report: 1100 of 1106 markers inside one 100 um box at x1200 y450 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 18.4 | last meaningful line 14.3 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: sibling healthy: otc-2723042-427,otc- |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 17.1 | drt_violations best 1064 last 1064 rows 14 | before-window best 9207, window best 1064 | R5 iteration 10 report: 1300 of | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 9.7 | drt_violations best 7473 last 7473 rows 6 | before-window best 320539, window best 7473 | R5 iteration 5 report: 4691 of | DRT-BOX-STALL: iteration 5 report: 4691 of 7473 markers inside one 100 um box at x700 y650 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_4_place_resized | 3.9 | repair_Remaining best 807201 last 807201 rows 1344 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-3671757 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | generate_abstract | 15.9 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-491255 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (60604/60604 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 138.9 |  | NO-DATA: no log found |  |
| epyc13 | so_127743_ff_16002 | so_127743_ff_16002 | s2close.queue | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | so_127743_tt_16002 | so_127743_tt_16002 | s2close.queue | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | so_2163034_short_74737cfa65 | so_2163034_short_74737cfa65 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | abstract_exact | 9.9 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 138.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2671050-0-check | ot-rb-2671050-0-check | check | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2096767-10143 | 2096767 | short | 0.7 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2382601-14766 | 2382601 | deck | 0.4 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2493791-25966 | 2493791 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2508072-27229 | 2508072 | deck | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2576438-20028 | 2576438 | deck | 0.2 | last meaningful line 0.1 h ago (205/205 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2596917-13439 | 2596917 | gds | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2723042-427 | 2723042 | deck | 0.0 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_3_fillcell | 7.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-899960 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 40.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 5.8 | last meaningful line 5.5 h ago (86/86 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 4.4 | last meaningful line 4.3 h ago (2/2 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 3.7 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 3.7 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | so_722685_ff_64729 | so_722685_ff_64729 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_722685_tt_64729 | so_722685_tt_64729 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 4_1_cts | 7.5 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1526874-30752 | 1526874 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 5.2 | last meaningful line 0.5 h ago (1668/2677 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 4.3 | repair_Remaining best 619286 last 619286 rows 1126 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.9 | last meaningful line 0.2 h ago (154/154 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 138.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1624614-29911 | 1624614 | run | 1.3 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-415853-21566 | 415853 | gds | 2.9 | last meaningful line 2.8 h ago (2/2 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-516840-9787 | 516840 | gds | 2.8 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-5 | s81col-c3-pv89bf360c-1659749 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1580440-19215 | 1580440 | rail_before | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-2 | s81col-c3-pv0713a75a-1029543 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 11.6 | drt_violations best 750 last 5836 rows 18 | before-window best 73562, window best 750 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_2_tapbal_grt | 5.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 17.8 | last meaningful line 10.8 h ago (57999/57999 lines) | PROGRESS: computing (2.62 cores), quiet 10.75 h < 12 h: silence is not a stall while the C |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 3.3 | grt_overflow best 0 last 22 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 8.3 | last meaningful line 8.1 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.06 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 7.7 | last meaningful line 1.0 h ago (539/540 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 14.7 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (66673/66673 lines) | PROGRESS: log still growing |  |
