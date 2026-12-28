# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 22:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 132, 'NO-DATA': 14, 'KEEP': 6, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 39.9 | last meaningful line 22.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.6 | drt_violations best 989 last 3958 rows 18 | before-window best 1020, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 18.2 | drt_violations best 4107 last 4107 rows 14 | before-window best 4706, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.0 | overflow best 0.2404 last 0.5163 rows 225 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.4 | overflow best 0.2417 last 0.9937 rows 176 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 3.9 | last meaningful line 0.5 h ago (462/463 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_4_place_resized | 2.0 | last meaningful line 0.0 h ago (453/453 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | hat_gate_before_FF | 3.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (529/530 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1309650-13097 | 1309650 | run | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1325437-2905 | 1325437 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-262466-9678 | 262466 | short | 0.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 0.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 4.1 | last meaningful line 1.8 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 1.0 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-516562-25754 | 516562 | deck | 0.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 2.3 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | tt_setup_repair_grt | 3.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3345217 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.73 last 0.73 rows 21 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.8 | last meaningful line 0.3 h ago (1606/1606 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 147.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 1.9 | last meaningful line 0.3 h ago (334/334 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 1.8 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 1.8 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 1.8 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 1.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 1.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 4.1 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 1.0 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2937935-30525 | 2937935 | short | 0.8 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 0.8 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 3.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-3667886-27224 | 3667886 | deck | 0.2 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3681013-18595 | 3681013 | eco | 0.2 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3949580-29574 | 3949580 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3956946-10138 | 3956946 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.7 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2350024 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7382 last 0.7382 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 146.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1572210-17093 | 1572210 | short | 1.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 4.5 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 4.1 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 4.1 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 4.1 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-2558480-4397 | 2558480 | short | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2811333-25362 | 2811333 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2879967-19000 | 2879967 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2919092-996 | 2919092 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2925465-21633 | 2925465 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2939148-9071 | 2939148 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 3.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.5 | repair_Violations best 17350 last 17350 rows 11 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.3 | overflow best 0.3143 last 0.3143 rows 33 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | ot-rb-3847597-1-check_digest | ot-rb-3847597-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3917821-0-check | ot-rb-3917821-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 4.1 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 4.1 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2773043-8400 | 2773043 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3011311-12129 | 3011311 | deck | 0.6 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3650795-10369 | 3650795 | plan3 | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | otc-3717555-19028 | 3717555 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3723426-6778 | 3723426 | deck | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3735624-31004 | 3735624 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3741560-3810 | 3741560 | plan1 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 2.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3871429-22864 | 3871429 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3873852-6854 | 3873852 | deck | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3880761-7153 | 3880761 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3881117-12513 | 3881117 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3898989-9536 | 3898989 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3903029-20222 | 3903029 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | so.run | 4.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 3.0 | last meaningful line -0.0 h ago (85767/85767 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 3.0 | last meaningful line -0.0 h ago (38011/38011 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 2.9 | last meaningful line 0.2 h ago (6112/6112 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 2.9 | last meaningful line 0.1 h ago (6169/6169 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3584306 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (32733/32733 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.0 | overflow best 0.5052 last 0.9756 rows 114 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.1 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.399 last 0.399 rows 38 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ot-rb-10477-0-check | ot-rb-10477-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-18092-0-check | ot-rb-18092-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-4070404-0-check | ot-rb-4070404-0-check | check | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-4126555-0-check | ot-rb-4126555-0-check | check | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-4190114-0-check | ot-rb-4190114-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 2.2 | last meaningful line 0.1 h ago (434/434 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 4.2 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 4.1 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-16255-5849 | 16255 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | short | 2.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 1.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 1.7 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3313097-11981 | 3313097 | deck | 0.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 0.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3402498-24716 | 3402498 | deck | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-4038826-31672 | 4038826 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4069383-26708 | 4069383 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4137777-26366 | 4137777 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | deck | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-6325-16802 | 6325 | obs | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-8376-3636 | 8376 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 4.4 | last meaningful line 4.3 h ago (2/2 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 4.4 | last meaningful line 4.3 h ago (2/2 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 1.0 | repair_Viol best 14615 last 14615 rows 30 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (2120/2176 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 2.9 | last meaningful line 1.0 h ago (1143/1143 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 49.3 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 16.8 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 4.4 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | ot-rb-180110-0-check | ot-rb-180110-0-check | check | 0.2 | last meaningful line 0.1 h ago (9033/9033 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-263875-23382 | 263875 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 6.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 4.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 5.9 | drt_violations best 252235 last 252235 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | ot-rb-620681-0-check | ot-rb-620681-0-check | check | 0.5 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_1169062_ff_96513 | so_1169062_ff_96513 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1169062_tt_96513 | so_1169062_tt_96513 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 2.0 | last meaningful line 0.3 h ago (2737/2737 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 1.8 | last meaningful line 0.2 h ago (3191/3191 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | so_415536_pg_29785 | so_415536_pg_29785 | pg_check | 0.3 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_728156_pg_95303 | so_728156_pg_95303 | pg_check | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_820167_pg_41483 | so_820167_pg_41483 | pg_check | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_916442_pg_55029 | so_916442_pg_55029 | pg_check | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (2177/2226 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (2230/2278 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 1.5 | last meaningful line 0.5 h ago (1459/1459 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.3781 last 0.3781 rows 33 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | kqc-l0_t2-319035 | l0_t2 | 6_report | 0.9 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 147.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1216631-0-check | ot-rb-1216631-0-check | check | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-816310-1-check | ot-rb-816310-1-check | check | 0.3 | last meaningful line 0.0 h ago (440/440 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1108399-1218 | 1108399 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 3.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 2.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 0.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3578441_short_31ec7f5a63 | so_3578441_short_31ec7f5a63 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-scan0 | s81col-c3-pvfb42a1ad-2912504-scan0 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-scan1 | s81col-c3-pv8995e794-1885270-scan1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 20.1 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | PROGRESS: drt_violations: falling inside the active iteration (2047 -> 1988) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 18.0 | drt_violations best 471 last 1100 rows 28 | before-window best 916, window best 471 | PROGRESS: drt_violations improved 48.6 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 26.3 | last meaningful line 6.5 h ago (58026/58026 lines) | PROGRESS: computing (2.53 cores), quiet 6.51 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 16.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.2 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 23.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 14.8 | last meaningful line 8.3 h ago (66695/66695 lines) | PROGRESS: computing (2.37 cores), quiet 8.26 h < 12 h: silence is not a stall while the CP |  |
