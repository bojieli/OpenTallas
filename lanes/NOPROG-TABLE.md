# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 147, 'NO-DATA': 27, 'KEEP': 4, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 19.3 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | NO-PROGRESS: drt_violations best 2047 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 39.2 | last meaningful line 22.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 24.8 | drt_violations best 989 last 3958 rows 18 | before-window best 1042, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 17.4 | drt_violations best 4147 last 4147 rows 13 | before-window best 5191, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.3 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (458/459 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.1891 last 0.1891 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (2204/2210 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.6 | last meaningful line 0.5 h ago (525/526 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-2860280 | svc_hi_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (57400/57401 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-284414-21140 | 284414 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-342860-23674 | 342860 | short | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-344467-16924 | 344467 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 3.4 | last meaningful line 1.0 h ago (37/37 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | toolfix-eco-rules_old.tcl | toolfix-eco-rules_old.tcl | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | acl-934937 | acl | s2close.queue | 1.5 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 2.6 | repair_Remaining best 50642 last 50642 rows 344 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (1569/1569 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 146.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3005033-0-check | ot-rb-3005033-0-check | check | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-3015731-0-check | ot-rb-3015731-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 1.1 | last meaningful line 0.1 h ago (244/244 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 1.1 | last meaningful line 0.0 h ago (670/670 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 1.1 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 1.1 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 0.8 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1976266-19245 | 1976266 | short | 0.8 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 0.7 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 3.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2921950-29226 | 2921950 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2937935-30525 | 2937935 | short | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 0.1 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2981584-5054 | 2981584 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3005167-16523 | 3005167 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3007702-13708 | 3007702 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3020906-11258 | 3020906 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-3026010-12416 | 3026010 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 3.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc13 | rdkvleaf-eval-strip-2979465 | rdkvleaf-eval-strip | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.9 | last meaningful line 1.0 h ago (113/113 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-975168 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kqc-l6_t2-1231709 | l6_t2 | sta_FF | 0.8 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l6_t2-1231709-lec | l6_t2 | lec | 0.8 | LEC last write 0.1 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 146.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1568663-13070 | 1568663 | deck | 0.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1572210-17093 | 1572210 | short | 0.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1640386-27196 | 1640386 | deck | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1865275-15464 | 1865275 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2005994-10550 | 2005994 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2025299-32717 | 2025299 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2038507-4926 | 2038507 | deck | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 3.8 | last meaningful line 0.1 h ago (670/670 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 3.4 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 3.4 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 3.4 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 2.9 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 2.3 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-907828-18143 | 907828 | deck | 1.0 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 3.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3893720_short_c1fea24e75 | so_3893720_short_c1fea24e75 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | postplace_setup | 3.0 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.6 | last meaningful line 0.0 h ago (2712/2712 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | ot-rb-2714390-0-check | ot-rb-2714390-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 3.4 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 3.4 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-1519255-6565 | 1519255 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-1671912-31500 | 1671912 | deck | 0.7 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1875217-7149 | 1875217 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875218-22928 | 1875218 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875219-26040 | 1875219 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875225-2052 | 1875225 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1949235-20463 | 1949235 | deck | 0.5 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2013512-17927 | 2013512 | deck | 0.5 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2189226-580 | 2189226 | deck | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 2.8 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2468143-22686 | 2468143 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2535838-7455 | 2535838 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2561938-13763 | 2561938 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2582071-15017 | 2582071 | plan3 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-2615149-5762 | 2615149 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2641722-13110 | 2641722 | rr | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2646756-17662 | 2646756 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2666038-32264 | 2666038 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2668218-20747 | 2668218 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2672137-19297 | 2672137 | rr | 0.0 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2673578-16318 | 2673578 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2696863-8942 | 2696863 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 2.5 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 2.5 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 2.0 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | so.run | 3.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3050275_short_3c1202c8b6 | so_3050275_short_3c1202c8b6 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 2.3 | last meaningful line 0.5 h ago (5935/5935 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 2.3 | last meaningful line 0.3 h ago (6010/6010 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 2.1 | last meaningful line 0.2 h ago (6103/6103 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 2.1 | last meaningful line 0.2 h ago (6160/6160 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.3 | last meaningful line 0.2 h ago (187/187 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.3 | overflow best 0.693 last 0.693 rows 19 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.664 last 0.664 rows 18 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | ot-rb-3133354-0-check | ot-rb-3133354-0-check | check | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3295900-0-check | ot-rb-3295900-0-check | check | 0.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | chk | 1.5 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 3.4 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 3.4 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | short | 1.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 1.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 1.0 | last meaningful line 0.1 h ago (249/249 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 2.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-2653121-17645 | 2653121 | c2 | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2704938-10609 | 2704938 | short | 0.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2869896-16125 | 2869896 | m1v1_01 | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-2948362-23154 | 2948362 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-2982653-30997 | 2982653 | deck | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3008062-9076 | 3008062 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3151415-22747 | 3151415 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3164481-29480 | 3164481 | chk | 0.1 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3172316-29509 | 3172316 | obs | 0.1 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3219434-17171 | 3219434 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3232246-18007 | 3232246 | core | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3233897-27340 | 3233897 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3249487-26013 | 3249487 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3257094-10743 | 3257094 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3263578-17374 | 3263578 | chk | 0.0 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3276854-19308 | 3276854 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3277029-9120 | 3277029 | deck | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3281217-21351 | 3281217 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3292414-20489 | 3292414 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 3.7 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 3.7 | last meaningful line 3.6 h ago (2/2 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (400/1407 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 2.2 | last meaningful line 0.2 h ago (1143/1143 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 48.5 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 16.1 | last meaningful line 0.2 h ago (52/52 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 3.7 | last meaningful line 0.2 h ago (52/52 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | ot-rb-3789097-1-check_digest | ot-rb-3789097-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3709821-2146 | 3709821 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 6.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 5.1 | last meaningful line 0.7 h ago (594/595 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | ot-rb-2222303-0-check | ot-rb-2222303-0-check | check | 1.4 | last meaningful line 0.1 h ago (8102/8102 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | ot-rb-2603597-0-check | ot-rb-2603597-0-check | check | 1.2 | last meaningful line 0.1 h ago (8098/8098 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ot-rb-2634616-0-check | ot-rb-2634616-0-check | check | 1.2 | last meaningful line 0.1 h ago (8100/8100 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_242418_short_02fa937a0b | so_242418_short_02fa937a0b | scan | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 1.2 | last meaningful line 0.0 h ago (2725/2725 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 1.1 | last meaningful line 0.3 h ago (1196/1196 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_4_place_resized | 3.5 | repair_Remaining best 163158 last 163158 rows 782 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-163555 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (2162/2162 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (2203/2203 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (1451/1451 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7381 last 0.7381 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t5-3836009 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (477/477 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | kqc-l0_t2-319035 | l0_t2 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (259/260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | kqc-l0_t2-319035-lec | l0_t2 | lec | 0.2 | LEC last write 0.0 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 146.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-411717-0-check | ot-rb-411717-0-check | check | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-122001-30364 | 122001 | short | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 2.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 2.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 1.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3913212-20858 | 3913212 | m1v1 | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-396820-28605 | 396820 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-4139038-30653 | 4139038 | gds | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvfb42a1ad-2921871 | s2eco-dp_col_h9_r2__t1 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 17.3 | drt_violations best 471 last 1104 rows 27 | before-window best 916, window best 471 | PROGRESS: drt_violations improved 48.6 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 25.6 | last meaningful line 5.8 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 3.0 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 3.0 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 1.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 3.3 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 15.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 22.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 14.1 | last meaningful line 7.5 h ago (66695/66695 lines) | PROGRESS: computing (2.31 cores), quiet 7.51 h < 12 h: silence is not a stall while the CP |  |
