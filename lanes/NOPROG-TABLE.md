# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 9, 'NO-DATA': 8, 'KEEP': 1, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 35.2 | last meaningful line 22.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 22.1 | last meaningful line 18.0 h ago (670/670 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: sibling healthy: otc-414378-8591,otc- |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 20.8 | drt_violations best 989 last 989 rows 17 | before-window best 1277, window best 989 | R5 iteration 15 report: 1002 of 10 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 13.4 | drt_violations best 4402 last 4402 rows 12 | before-window best 86872, window best 4402 | R5 iteration 10 report: 2982 o | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-3892268 | acl | s2close.queue | 2.6 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact_cuts | 19.7 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 142.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100-ins | s2eco-dp_dsdv_slice_c3x_C__t1-1675100-ins | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 142.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1444777-27903 | 1444777 | deck | 0.5 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2576438-20028 | 2576438 | deck | 3.9 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 1.7 | last meaningful line 0.3 h ago (358/358 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 1.7 | last meaningful line 0.3 h ago (358/358 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | abstract_exact | 10.8 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 44.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 1.1 | last meaningful line 0.3 h ago (577/577 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 142.7 |  | NO-DATA: no log found |  |
| intel2 | s81col-c3-pv0713a75a-1029543-3 | s81col-c3-pv0713a75a-1029543 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 15.3 | drt_violations best 750 last 2882 rows 19 | before-window best 860, window best 750 | PROGRESS: drt_violations improved 12.8 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 13.3 | drt_violations best 916 last 996 rows 20 | before-window best 72183, window best 916 | PROGRESS: drt_violations improved 98.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 21.6 | last meaningful line 1.8 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 12.1 | last meaningful line 11.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.81 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 9.6 | last meaningful line 9.3 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 9.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 11.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 234200 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 18.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 10.1 | last meaningful line 3.5 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
