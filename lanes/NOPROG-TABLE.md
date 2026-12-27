# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 50, 'NO-DATA': 8, 'KEEP': 6, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 27.7 | last meaningful line 21.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 21.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 13.3 | drt_violations best 1335 last 1335 rows 11 | before-window best 303241, window best 1335 | R5 iteration 10 report: 1300  | DRT-BOX-STALL: iteration 10 report: 1300 of 1335 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2247076 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.996 last 0.996 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | so_2522081_ff_80850 | so_2522081_ff_80850 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2522081_tt_80850 | so_2522081_tt_80850 | s2close.queue | 6.2 | last meaningful line 6.1 h ago (2/2 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3134210 | dsdv_slice_c1x_C__t4 | abstract_exact | 11.0 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-406027 | dsdv_slice_c3x_C__t1 | stage1 | 16.7 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-3783517 | gunit__t1 | generate_abstract | 2.9 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1158687 | slw_su_c | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (10328/10328 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1591083 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 4.8 | repair_Remaining best 227801 last 227801 rows 1779 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 135.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2751492_short_98eb002734 | so_2751492_short_98eb002734 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 5.8 | drt_violations best 326377 last 326377 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1033840 | kv3_pv_v1n | 5_1_grt | 2.9 | last meaningful line 0.5 h ago (576/1585 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-2322764 | kv3_sys_c | 5_2_route | 6.1 | drt_violations best 66812 last 66812 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | kqc-l3_t2-2349679-lec | l3_t2 | lec | 1.4 | LEC last write 0.0 h ago | YOUNG: evidence 1.4 h < 6 h |  |
| epyc14 | kqc-l5_t2-3321628 | l5_t2 | 5_2_route | 0.4 | drt_violations best 40618 last 40618 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | kqc-l5_t2-3321628-lec | l5_t2 | lec | 0.3 | LEC last write 0.0 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 134.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1434026-18267 | 1434026 | short | 2.5 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-2880728-1362 | 2880728 | deck | 0.8 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3169692-11558 | 3169692 | deck | 0.5 | last meaningful line 0.3 h ago (217/217 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3212567-5780 | 3212567 | deck | 0.5 | last meaningful line 0.2 h ago (217/217 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3416635-4858 | 3416635 | deck | 4.9 | last meaningful line 2.0 h ago (670/670 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-3513098-7995 | 3513098 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3560384-25134 | 3560384 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2117159 | cbf_q01_s2 | 5_2_route | 5.5 | drt_violations best 140 last 140 rows 15 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | qrbA-q00m1v1 | qrbA-q00m1v1 | gds | 4.1 | last meaningful line 2.8 h ago (2/2 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | sfkvhub-s6-kv3_io_cor_v1 | sfkvhub-s6-kv3_io_cor_v1 | gds | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | so_523283_short_8290fdf25d | so_523283_short_8290fdf25d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3197206 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 3.3 | drt_violations best 300804 last 300804 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-1866250 | sle_su_c | generate_abstract | 11.1 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-285164 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 5.7 | overflow best 0.0996 last 0.0996 rows 44 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3836944 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.3 | last meaningful line 0.3 h ago (52408/52408 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3343984 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.2 | overflow best 0.5702 last 0.5727 rows 10 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | prd-eco_retry_1798390229470987839-i1t-1687504 | eco_retry_1798390229470987839-i1t | 5_3_fillcell | 0.9 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-1007439 | dsdv_slice_lepe_mu_C__t1 | generate_abstract | 7.0 | last meaningful line 0.2 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 37.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | gds | 4.6 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-1281621-7332 | 1281621 | ctl | 2.1 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2942855-27526 | 2942855 | check | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2948667-11115 | 2948667 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2948669-15750 | 2948669 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3894918-9469 | 3894918 | m1rr | 3.9 |  | NO-DATA: empty log |  |
| epyc9 | so_2411767_ff_36927 | so_2411767_ff_36927 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_2411767_tt_36927 | so_2411767_tt_36927 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_2666055_short_ad310b31ca | so_2666055_short_ad310b31ca | generate_abstract | 0.4 | last meaningful line 0.2 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-4094904 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 3.8 | overflow best 0.6977 last 0.7074 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 3.9 | last meaningful line 0.7 h ago (529/530 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | otc-3751620-28737 | 3751620 | deck | 1.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-536583-14381 | 536583 | deck | 0.4 | last meaningful line 0.0 h ago (364/364 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 5.9 | drt_violations best 320539 last 320539 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2277858 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (491/1510 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2716349 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (1522/1522 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-3466148 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6443 last 0.6443 rows 14 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs_w__t1-234174 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.1 | last meaningful line 0.3 h ago (178/178 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 135.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2582257-6667 | 2582257 | gds | 6.2 | last meaningful line 6.1 h ago (2/2 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel3 | otc-3226862-20446 | 3226862 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2641955-22383 | 2641955 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2643170-19178 | 2643170 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81col-c3-pv89bf360c-1659749-3 | s81col-c3-pv89bf360c-1659749 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv37074264-3501877-2 | s81col-c3-pv37074264-3501877 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-1 | s81col-c3-pv0713a75a-1029543 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv22267ca0-2604371-1 | s81col-c3-pv22267ca0-2604371 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 7.8 | drt_violations best 1022 last 1022 rows 11 | before-window best 336209, window best 1022 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-gunit__t1-452347 | gunit__t1 | 5_2_route | 10.6 | drt_violations best 68 last 68 rows 10 | before-window best 106545, window best 68 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_2_route | 12.2 | drt_violations best 388409 last 388409 rows 1 | before-window best 388409, window best 388409 | PROGRESS: drt_violations: active iteration at 75101 < best completed total 388409 (in-iter |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 14.1 | last meaningful line 7.0 h ago (57999/57999 lines) | PROGRESS: computing (2.31 cores), quiet 7.01 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-1926853-19800 | 1926853 | deck | 14.6 | last meaningful line 10.5 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 10.5 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 10.9 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-2370391-6460 | 2370391 | gds | 6.4 | last meaningful line 6.3 h ago (7/7 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
