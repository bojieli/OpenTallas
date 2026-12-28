# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 24, 'NO-DATA': 18, 'KEEP': 1, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 35.7 | last meaningful line 22.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 21.3 | drt_violations best 989 last 3958 rows 18 | before-window best 1066, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 13.9 | drt_violations best 4402 last 4402 rows 12 | before-window best 86872, window best 4402 | R5 iteration 10 report: 2982 o | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-3892268 | acl | s2close.queue | 3.1 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-3106180-13506 | 3106180 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3240342-30682 | 3240342 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3268562-17677 | 3268562 | short | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | charming_davinci | charming_davinci | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 20.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 143.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2412377-21139 | 2412377 | short | 0.0 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2447628-9297 | 2447628 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 142.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2174964-0-check | ot-rb-2174964-0-check | check | 0.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 0.3 | last meaningful line 0.1 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2576438-20028 | 2576438 | deck | 4.4 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 2.2 | last meaningful line 0.8 h ago (358/358 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 2.2 | last meaningful line 0.8 h ago (358/358 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1263302-1114 | 1263302 | rd | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1281222-5181 | 1281222 | rd | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1297945-4199 | 1297945 | a2 | 0.1 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1385717-29822 | 1385717 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1395212-7774 | 1395212 | job4 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1411207-1290 | 1411207 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1416167-7059 | 1416167 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | svcrtl_hrow_new_1383423 | svcrtl_hrow_new_1383423 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 45.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 12.6 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 1.6 | last meaningful line 0.3 h ago (580/581 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-2742955-8178 | 2742955 | s | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1366344 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-1344778 | svc_lo_dsdv_svc_rs__t4 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 143.2 |  | NO-DATA: no log found |  |
| intel3 | svcrtl_hrow_old_1448367 | svcrtl_hrow_old_1448367 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | s81col-c3-pv0713a75a-1029543-scan3 | s81col-c3-pv0713a75a-1029543-scan3 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 15.8 | drt_violations best 750 last 2336 rows 20 | before-window best 833, window best 750 | PROGRESS: drt_violations improved 10.0 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 13.8 | drt_violations best 749 last 749 rows 21 | before-window best 51443, window best 749 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 22.1 | last meaningful line 2.3 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 10.1 | last meaningful line 9.8 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 9.75 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 11.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 234200 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 18.9 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 10.6 | last meaningful line 4.0 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
