# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 39, 'NO-DATA': 9, 'KEEP': 6, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 28.2 | last meaningful line 21.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 21.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 13.8 | drt_violations best 1335 last 1335 rows 11 | before-window best 74369, window best 1335 | R5 iteration 10 report: 1300 o | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6193 last 0.6246 rows 19 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | so_2522081_ff_80850 | so_2522081_ff_80850 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3134210 | dsdv_slice_c1x_C__t4 | abstract_exact | 11.5 | last meaningful line 0.7 h ago (10/10 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-406027 | dsdv_slice_c3x_C__t1 | stage1 | 17.2 | last meaningful line 1.2 h ago (4/4 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-3783517 | gunit__t1 | stage1 | 3.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (10436/10436 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1591083 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.3 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 135.7 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-1033840 | kv3_pv_v1n | 5_1_grt | 3.4 | last meaningful line 1.0 h ago (576/1589 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | 5_2_route | 6.6 | drt_violations best 66812 last 66812 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | kqc-l5_t2-3321628 | l5_t2 | generate_abstract | 0.9 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | kqc-l5_t2-3321628-lec | l5_t2 | lec | 0.8 | LEC last write 0.0 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 135.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3875517-0-check | ot-rb-3875517-0-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 3.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 1.0 | last meaningful line 0.2 h ago (250/250 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 1.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3513098-7995 | 3513098 | deck | 0.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3560384-25134 | 3560384 | deck | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3870934-25548 | 3870934 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3903254-20720 | 3903254 | deck | 0.1 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2117159 | cbf_q01_s2 | 6_report | 6.0 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 3.8 | drt_violations best 300804 last 300804 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-1866250 | sle_su_c | abstract_exact | 11.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-285164 | svc_lo_dsdv_svc_rs__t5 | 3_4_place_resized | 6.2 | repair_Remaining best 952879 last 952879 rows 1001 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2904654 | svc_lo_dsdv_svc_rs__t6 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.7 | overflow best 0.2491 last 0.2491 rows 33 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-1007439 | dsdv_slice_lepe_mu_C__t1 | kit_views | 7.5 |  | NO-DATA: empty log |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 37.5 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 5.1 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 2.6 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-3178049-30642 | 3178049 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3207521-15843 | 3207521 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2943445_ff_2614 | so_2943445_ff_2614 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_2943445_tt_2614 | so_2943445_tt_2614 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 4.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 4.4 | last meaningful line 0.8 h ago (531/532 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | otc-1030115-3334 | 1030115 | deck | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-536583-14381 | 536583 | deck | 0.9 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2277858 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (1615/1621 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (1528/1528 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.4509 last 0.4509 rows 31 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.6 | overflow best 0.8068 last 0.8068 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 135.7 |  | NO-DATA: no log found |  |
| intel3 | otc-3226862-20446 | 3226862 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-3 | s81col-c3-pv89bf360c-1659749 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1086327-1178 | 1086327 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3208656-27501 | 3208656 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv37074264-3501877-2 | s81col-c3-pv37074264-3501877 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-1 | s81col-c3-pv0713a75a-1029543 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv22267ca0-2604371-1 | s81col-c3-pv22267ca0-2604371 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 8.3 | drt_violations best 870 last 870 rows 13 | before-window best 336209, window best 870 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-gunit__t1-452347 | gunit__t1 | 5_2_route | 11.1 | drt_violations best 67 last 67 rows 11 | before-window best 106545, window best 67 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 12.7 | drt_violations best 53872 last 53872 rows 2 | before-window best 388409, window best 53872 | PROGRESS: drt_violations improved 86.1 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 6.3 | drt_violations best 326377 last 326377 rows 1 | before-window best 326377, window best 326377 | PROGRESS: drt_violations: active iteration at 118219 < best completed total 326377 (in-ite |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 14.6 | last meaningful line 7.5 h ago (57999/57999 lines) | PROGRESS: computing (2.22 cores), quiet 7.51 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 15.1 | last meaningful line 11.0 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 11 h < 12 h: silence is not a stall while the CPU wor |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 6.4 | drt_violations best 320539 last 320539 rows 1 | before-window best 320539, window best 320539 | PROGRESS: drt_violations: active iteration at 125835 < best completed total 320539 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 11.4 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-2370391-6460 | 2370391 | gds | 6.9 | last meaningful line 6.8 h ago (7/7 lines) | PROGRESS: computing (0.78 cores), quiet 6.77 h < 12 h: silence is not a stall while the CP |  |
| intel3 | otc-2582257-6667 | 2582257 | gds | 6.7 | last meaningful line 6.6 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.57 h < 12 h: silence is not a stall while the CPU w |  |
