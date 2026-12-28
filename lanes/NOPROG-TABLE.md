# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 21:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 147, 'NO-DATA': 22, 'KEEP': 7, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 39.7 | last meaningful line 22.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.3 | drt_violations best 989 last 3958 rows 18 | before-window best 1020, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 17.9 | drt_violations best 4107 last 4107 rows 14 | before-window best 5191, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.8 | overflow best 0.6295 last 0.98 rows 45 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.2 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 3.6 | last meaningful line 0.5 h ago (460/461 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_3_place_gp | 1.8 | overflow best 0.0984 last 0.0984 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | tt_setup_repair_grt | 3.0 | repair_Viol best 48 last 48 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 2.1 | last meaningful line 0.5 h ago (527/528 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 0.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 3.9 | last meaningful line 1.5 h ago (37/37 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 0.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-516562-25754 | 516562 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-893158-2429 | 893158 | c2 | 0.1 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 2.0 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (2152/2152 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3345217 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8284 last 0.8284 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1606/1606 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 147.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3571890-1-check_digest | ot-rb-3571890-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 1.6 | last meaningful line 0.2 h ago (334/334 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 1.6 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 1.6 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 1.6 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 1.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 1.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 3.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 0.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2937935-30525 | 2937935 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 0.6 | last meaningful line 0.3 h ago (193/193 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 3.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-3251536-14437 | 3251536 | eco | 0.3 | last meaningful line 0.0 h ago (773/773 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3582008-22351 | 3582008 | plan4 | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3627434-7122 | 3627434 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2350024 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8157 last 0.8157 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-2166073 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5336 last 0.5336 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | kqc-l6_t2-1231709-lec | l6_t2 | lec | 1.3 | LEC last write 0.0 h ago | YOUNG: evidence 1.3 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 146.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2402559-1-check_digest | ot-rb-2402559-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1572210-17093 | 1572210 | short | 1.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 4.3 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | otc-2324605-8755 | 2324605 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2381765-30454 | 2381765 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2407169-15707 | 2407169 | deck | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 3.9 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 3.9 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 3.9 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-2558480-4397 | 2558480 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2567433-29688 | 2567433 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2571524-28580 | 2571524 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2580588-8273 | 2580588 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2584077-26945 | 2584077 | tiled | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2587365-1686 | 2587365 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2625299-19747 | 2625299 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2637702-572 | 2637702 | deep | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2641089-30326 | 2641089 | rr | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 3.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 2.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | short | 3.7 | last meaningful line 0.5 h ago (61/61 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.1 | overflow best 0.6036 last 0.6036 rows 21 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | ot-rb-2906119-1-check_digest | ot-rb-2906119-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3215060-2-check_digest | ot-rb-3215060-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3354224-0-check | ot-rb-3354224-0-check | check | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3509280-0-check | ot-rb-3509280-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3535613-0-check | ot-rb-3535613-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 3.9 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 3.9 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 0.7 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 0.6 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2646756-17662 | 2646756 | deck | 0.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2773043-8400 | 2773043 | tiles | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2830821-12621 | 2830821 | deck | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2893414-17038 | 2893414 | deck | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 3.0 | last meaningful line 0.1 h ago (21/21 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 3.0 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2985162-2585 | 2985162 | deck | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3011311-12129 | 3011311 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3174352-16044 | 3174352 | deck | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3303069-5637 | 3303069 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3352905-20037 | 3352905 | plan3 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3404201-20555 | 3404201 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3417669-16651 | 3417669 | rr | 0.1 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3446648-13327 | 3446648 | rr | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3486158-3795 | 3486158 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3506660-24572 | 3506660 | rr | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 2.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | so.run | 3.9 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3050275_short_3c1202c8b6 | so_3050275_short_3c1202c8b6 | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 2.8 | last meaningful line -0.0 h ago (36883/36883 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 2.8 | last meaningful line 0.8 h ago (6010/6010 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 2.6 | last meaningful line 0.7 h ago (6103/6103 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 2.6 | last meaningful line 0.7 h ago (6160/6160 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3584306 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.8 | overflow best 0.6274 last 0.9756 rows 12 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.8 | overflow best 0.0995 last 0.0995 rows 43 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 3.1 | overflow best 0.4967 last 0.4967 rows 31 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-3757748-1-check_digest | ot-rb-3757748-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3950386-0-check | ot-rb-3950386-0-check | check | 0.0 | last meaningful line -0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 2.0 | last meaningful line 0.1 h ago (430/430 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 3.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 3.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | short | 1.8 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 1.6 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 1.5 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3313097-11981 | 3313097 | deck | 0.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 0.4 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3402498-24716 | 3402498 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3743242-16841 | 3743242 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3771914-23768 | 3771914 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3794993-13146 | 3794993 | dk | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-3795547-27585 | 3795547 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3796285-18588 | 3796285 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3796783-5529 | 3796783 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3822498-17170 | 3822498 | strict | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3845160-589 | 3845160 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3886378-16203 | 3886378 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3893219-9828 | 3893219 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3894132-9964 | 3894132 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3919635-22024 | 3919635 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3933481-14930 | 3933481 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 4.2 | last meaningful line 4.1 h ago (2/2 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 4.2 | last meaningful line 4.1 h ago (2/2 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (2104/2104 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 2.7 | last meaningful line 0.7 h ago (1143/1143 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 49.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 16.6 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 4.2 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-3709821-2146 | 3709821 | deck | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | otc-4190183-28145 | 4190183 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 6.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 4.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 5.6 | drt_violations best 252235 last 252235 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | ot-rb-620681-0-check | ot-rb-620681-0-check | check | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 1.7 | last meaningful line 0.1 h ago (2737/2737 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 1.6 | last meaningful line 0.3 h ago (3182/3182 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_415536_pg_29785 | so_415536_pg_29785 | pg_check | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_417554_pg_972 | so_417554_pg_972 | pg_check | 0.2 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_728156_ff_95303 | so_728156_ff_95303 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_728156_tt_95303 | so_728156_tt_95303 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_820167_ff_41483 | so_820167_ff_41483 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_820167_tt_41483 | so_820167_tt_41483 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_916442_ff_55029 | so_916442_ff_55029 | sta | 0.0 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (2167/2167 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (2217/2217 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 1.3 | last meaningful line 0.3 h ago (1459/1459 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.5723 last 0.5723 rows 24 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | kqc-l0_t2-319035 | l0_t2 | 5_2_route | 0.7 | drt_violations best 29 last 29 rows 18 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 147.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-816310-1-check | ot-rb-816310-1-check | check | 0.0 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-122001-30364 | 122001 | short | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 3.3 | last meaningful line 1.5 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 2.2 | last meaningful line 1.5 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 0.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3913212-20858 | 3913212 | m1v1 | 1.3 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-396820-28605 | 396820 | deck | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | s81col-c3-pvc6132d1e-3448692-scan0 | s81col-c3-pvc6132d1e-3448692-scan0 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3520332-13602 | 3520332 | rail_after | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvfb42a1ad-2921871 | s2eco-dp_col_h9_r2__t1 | route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 19.8 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | PROGRESS: drt_violations: falling inside the active iteration (2047 -> 1988) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 17.8 | drt_violations best 471 last 1100 rows 28 | before-window best 916, window best 471 | PROGRESS: drt_violations improved 48.6 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 26.1 | last meaningful line 6.3 h ago (58026/58026 lines) | PROGRESS: computing (2.7 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 15.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.0 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 22.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 14.6 | last meaningful line 8.0 h ago (66695/66695 lines) | PROGRESS: computing (2.38 cores), quiet 8.01 h < 12 h: silence is not a stall while the CP |  |
