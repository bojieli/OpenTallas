# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 137, 'NO-DATA': 16, 'KEEP': 5, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 40.2 | last meaningful line 22.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.8 | drt_violations best 989 last 3958 rows 18 | before-window best 1020, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 18.4 | drt_violations best 4107 last 4107 rows 14 | before-window best 4706, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.3 | overflow best 0.1995 last 0.344 rows 293 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.7 | overflow best 0.1962 last 0.3492 rows 239 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (464/465 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 2.6 | last meaningful line 0.7 h ago (529/530 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-control | ot-kvdie-ctl-control | 3_1_place_gp_skip_io | 0.2 | overflow best 0.3736 last 0.3736 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | ot-kvdie-ctl-strip | ot-kvdie-ctl-strip | 3_1_place_gp_skip_io | 0.2 | overflow best 0.2299 last 0.2299 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | ot-rb-1448615-0-check | ot-rb-1448615-0-check | check | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1309650-13097 | 1309650 | run | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1325437-2905 | 1325437 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | otc-262466-9678 | 262466 | short | 1.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 4.4 | last meaningful line 2.0 h ago (37/37 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 1.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 2.5 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | hat_gate_before_FF | 3.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (1606/1606 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 147.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-133343-22247 | 133343 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 2.1 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 2.1 | last meaningful line 0.0 h ago (754/754 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 2.1 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 2.1 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 1.8 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 1.7 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 4.4 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 1.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2937935-30525 | 2937935 | short | 1.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 1.1 | last meaningful line 0.1 h ago (244/244 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 4.1 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-66530-5019 | 66530 | proof | 0.0 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-95674-26537 | 95674 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.9 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2350024 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.3633 last 0.3633 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 147.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2961840-1-check | ot-rb-2961840-1-check | check | 0.1 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1572210-17093 | 1572210 | short | 1.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 4.8 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 4.4 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 4.4 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 4.4 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-2558480-4397 | 2558480 | short | 0.6 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2879967-19000 | 2879967 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3168024-11311 | 3168024 | gds | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3173313-1517 | 3173313 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3174023-3288 | 3174023 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180336-17254 | 3180336 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180622-4753 | 3180622 | deck | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3184805-21846 | 3184805 | deck | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3210038-8795 | 3210038 | deep | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3224104-7447 | 3224104 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 3.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | short | 4.2 | last meaningful line 0.6 h ago (61/61 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.5 | repair_Violations best 2338 last 2338 rows 17 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.6 | overflow best 0.0987 last 0.0987 rows 44 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | ot-rb-3964567-0-check | ot-rb-3964567-0-check | check | 0.2 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-4097665-2-check_digest | ot-rb-4097665-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4174768-1-check_digest | ot-rb-4174768-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-74473-0-check | ot-rb-74473-0-check | check | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-98972-0-check | ot-rb-98972-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 4.4 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 4.4 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-107388-10405 | 107388 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-14662-11353 | 14662 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 1.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 1.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2773043-8400 | 2773043 | tiles | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 0.9 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3717555-19028 | 3717555 | deck | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 3.0 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3903029-20222 | 3903029 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3963567-24461 | 3963567 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3967137-4434 | 3967137 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3994451-10051 | 3994451 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4036434-3125 | 4036434 | deck | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4067760-8637 | 4067760 | deck | 0.2 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-63374-6616 | 63374 | deck | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-80151-1843 | 80151 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | so.run | 4.4 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 3.3 | last meaningful line 0.1 h ago (111088/111088 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 3.3 | last meaningful line -0.0 h ago (83640/83640 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 3.1 | last meaningful line 0.3 h ago (6112/6112 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 3.1 | last meaningful line 0.3 h ago (6169/6169 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.3 | overflow best 0.4819 last 0.7285 rows 144 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.3 | last meaningful line 0.2 h ago (68/68 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 3.6 | overflow best 0.1879 last 0.1879 rows 45 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1434/1434 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | ot-rb-194400-0-check | ot-rb-194400-0-check | check | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-277091-0-check | ot-rb-277091-0-check | check | 0.1 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 2.5 | last meaningful line 0.2 h ago (436/436 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 4.4 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 4.4 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | run | 2.1 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 2.0 | last meaningful line 0.0 h ago (364/364 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-220866-22912 | 220866 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-229204-19981 | 229204 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-249752-18110 | 249752 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-275854-28199 | 275854 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-286551-12860 | 286551 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-292006-24132 | 292006 | deck | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-305212-1384 | 305212 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-313538-18273 | 313538 | plan4 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-329641-29986 | 329641 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3313097-11981 | 3313097 | deck | 1.0 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | run | 0.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3402498-24716 | 3402498 | deck | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | run | 0.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | dk | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 4.7 | last meaningful line 4.6 h ago (2/2 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 4.7 | last meaningful line 4.6 h ago (2/2 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | tt_setup_repair_grt | 3.6 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 3.2 | last meaningful line 0.2 h ago (2214/2214 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 49.5 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 17.1 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 4.7 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | ot-rb-180110-0-check | ot-rb-180110-0-check | check | 0.4 | last meaningful line 0.0 h ago (9158/9158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-361192-28495 | 361192 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-546379-20508 | 546379 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 7.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1724246-7039 | 1724246 | check | 0.0 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1169062_ff_96513 | so_1169062_ff_96513 | sta | 0.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1169062_tt_96513 | so_1169062_tt_96513 | sta | 0.3 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1663172_short_093d7d1ded | so_1663172_short_093d7d1ded | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 2.2 | last meaningful line -0.0 h ago (83033/83033 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 2.1 | last meaningful line -0.0 h ago (27853/27853 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | so_415536_short_f665be1466 | so_415536_short_f665be1466 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_728156_pg_95303 | so_728156_pg_95303 | pg_check | 0.4 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_820167_pg_41483 | so_820167_pg_41483 | pg_check | 0.3 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 3.5 | repair_Viol best 50 last 50 rows 6 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (2288/2322 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 1.8 | last meaningful line 0.7 h ago (1460/1461 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | kqc-l0_t2-319035 | l0_t2 | generate_abstract | 1.2 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 147.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1216631-1-check_digest | ot-rb-1216631-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1108399-1218 | 1108399 | short | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1352354-24996 | 1352354 | route | 0.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 3.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 2.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 1.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 0.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-fit0 | s81col-c3-pvfb42a1ad-2912504-fit0 | core0 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-scan4 | s81col-c3-pv0713a75a-1029543-scan4 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-1402855-15882 | 1402855 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 20.3 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | PROGRESS: drt_violations: falling inside the active iteration (2047 -> 1988) |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 26.6 | last meaningful line 6.8 h ago (58026/58026 lines) | PROGRESS: computing (2.59 cores), quiet 6.76 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3584306 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 6.1 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 200031 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 16.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.5 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 23.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 15.1 | last meaningful line 8.5 h ago (66695/66695 lines) | PROGRESS: computing (2.45 cores), quiet 8.51 h < 12 h: silence is not a stall while the CP |  |
