# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 10:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 43, 'NO-DATA': 10, 'KEEP': 6, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 27.9 | last meaningful line 21.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 21.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 13.6 | drt_violations best 1335 last 1335 rows 11 | before-window best 303241, window best 1335 | R5 iteration 10 report: 1300  | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7054 last 0.7054 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | so_2522081_ff_80850 | so_2522081_ff_80850 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3134210 | dsdv_slice_c1x_C__t4 | abstract_exact | 11.2 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-406027 | dsdv_slice_c3x_C__t1 | stage1 | 17.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-3783517 | gunit__t1 | abstract_exact_cuts | 3.2 | last meaningful line 0.9 h ago (4/4 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (10382/10382 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1591083 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 135.4 |  | NO-DATA: no log found |  |
| epyc13 | so_2751492_short_98eb002734 | so_2751492_short_98eb002734 | abstract_exact_cuts | 0.3 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 6.0 | drt_violations best 326377 last 326377 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1033840 | kv3_pv_v1n | 5_1_grt | 3.2 | last meaningful line 0.8 h ago (576/1587 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | 5_2_route | 6.4 | drt_violations best 66812 last 66812 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | kqc-l3_t2-2349679-lec | l3_t2 | lec | 1.6 | LEC last write 0.0 h ago | YOUNG: evidence 1.6 h < 6 h |  |
| epyc14 | kqc-l5_t2-3321628 | l5_t2 | lec | 0.6 | LEC last write 0.0 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc14 | kqc-l5_t2-3321628-lec | l5_t2 | lec | 0.6 | LEC last write 0.0 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 134.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 2.7 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-2880728-1362 | 2880728 | deck | 1.0 | last meaningful line 0.2 h ago (82/82 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 0.8 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 0.7 | last meaningful line 0.3 h ago (217/217 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3416635-4858 | 3416635 | deck | 5.2 | last meaningful line 2.3 h ago (670/670 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | otc-3513098-7995 | 3513098 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3560384-25134 | 3560384 | deck | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2117159 | cbf_q01_s2 | 5_2_route | 5.8 | drt_violations best 56 last 56 rows 18 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | qrbA-q00m1v1 | qrbA-q00m1v1 | dt.run | 4.4 | last meaningful line 2.7 h ago (8/8 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 3.3 | drt_violations best 300804 last 300804 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-1866250 | sle_su_c | generate_abstract | 11.1 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-285164 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 5.7 | overflow best 0.0996 last 0.0996 rows 44 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3836944 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.3 | last meaningful line 0.3 h ago (52408/52408 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.2 | overflow best 0.5702 last 0.5727 rows 10 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | prd-eco_retry_1798390229470987839-i1t-1687504 | eco_retry_1798390229470987839-i1t | 5_3_fillcell | 0.9 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-1007439 | dsdv_slice_lepe_mu_C__t1 | kit_views | 7.2 |  | NO-DATA: empty log |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 37.3 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 4.8 | last meaningful line 4.6 h ago (5/5 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 2.3 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-3075177-6522 | 3075177 | kit_views | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-3894918-9469 | 3894918 | m1rr | 4.2 |  | NO-DATA: empty log |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 4.0 | overflow best 0.3828 last 0.3828 rows 37 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 4.2 | last meaningful line 1.0 h ago (529/530 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | otc-1030115-3334 | 1030115 | deck | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-536583-14381 | 536583 | deck | 0.6 | last meaningful line 0.1 h ago (379/379 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 6.2 | drt_violations best 320539 last 320539 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2277858 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (1544/1586 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (1525/1525 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.5975 last 0.5975 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.4 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 135.4 |  | NO-DATA: no log found |  |
| intel3 | otc-3226862-20446 | 3226862 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-3 | s81col-c3-pv89bf360c-1659749 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1086327-1178 | 1086327 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2942855-27526 | 2942855 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv37074264-3501877-2 | s81col-c3-pv37074264-3501877 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-1 | s81col-c3-pv0713a75a-1029543 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv22267ca0-2604371-1 | s81col-c3-pv22267ca0-2604371 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 8.1 | drt_violations best 892 last 892 rows 12 | before-window best 336209, window best 892 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-gunit__t1-452347 | gunit__t1 | 5_2_route | 10.8 | drt_violations best 67 last 67 rows 11 | before-window best 106545, window best 67 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | so_2522081_tt_80850 | so_2522081_tt_80850 | s2close.queue | 6.5 | last meaningful line 6.4 h ago (2/2 lines) | PROGRESS: computing (0.85 cores), quiet 6.36 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 12.4 | drt_violations best 53872 last 53872 rows 2 | before-window best 388409, window best 53872 | PROGRESS: drt_violations improved 86.1 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 14.3 | last meaningful line 7.3 h ago (57999/57999 lines) | PROGRESS: computing (2.42 cores), quiet 7.25 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 14.9 | last meaningful line 10.8 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 10.75 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 11.2 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-2370391-6460 | 2370391 | gds | 6.7 | last meaningful line 6.5 h ago (7/7 lines) | PROGRESS: computing (1.94 cores), quiet 6.52 h < 12 h: silence is not a stall while the CP |  |
| intel3 | otc-2582257-6667 | 2582257 | gds | 6.4 | last meaningful line 6.3 h ago (2/2 lines) | PROGRESS: computing (2 cores), quiet 6.32 h < 12 h: silence is not a stall while the CPU w |  |
