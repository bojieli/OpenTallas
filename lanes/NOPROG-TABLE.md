# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 23:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 2, 'YOUNG': 129, 'NO-DATA': 16, 'KEEP': 7, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 21.1 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | NO-PROGRESS: drt_violations best 1829 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 40.9 | last meaningful line 23.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 26.6 | drt_violations best 989 last 3958 rows 18 | before-window best 1020, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 19.2 | drt_violations best 4107 last 4107 rows 14 | before-window best 4706, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 4.9 | last meaningful line 0.5 h ago (468/469 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (2247/2267 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 3.3 | last meaningful line 0.5 h ago (533/534 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (1563/1563 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-control | ot-kvdie-ctl-control | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (423/423 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-strip | ot-kvdie-ctl-strip | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1325437-2905 | 1325437 | deck | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2157860-1773 | 2157860 | deck | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2562920-30075 | 2562920 | short | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 1.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 1.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 5.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 2.0 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 3.3 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (2189/2195 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.8 | last meaningful line 1.3 h ago (1606/1606 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 148.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1269374-0-check | ot-rb-1269374-0-check | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-1313219-0-check | ot-rb-1313219-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1093081-28078 | 1093081 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1193391-24285 | 1193391 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1200018-26235 | 1200018 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1297768-20600 | 1297768 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1306836-12344 | 1306836 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1307102-15080 | 1307102 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1307546-28541 | 1307546 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1308096-11388 | 1308096 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 2.9 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 2.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 5.1 | last meaningful line 0.7 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 2.0 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 1.8 | last meaningful line 0.5 h ago (334/334 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 4.8 | last meaningful line 0.7 h ago (46/46 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | otc-590007-14521 | 590007 | proof | 0.4 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-948539-9137 | 948539 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2350024 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.5 | overflow best 0.4956 last 0.4971 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 147.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-4005716-0-check | ot-rb-4005716-0-check | check | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 5.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 5.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 5.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 0.8 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 0.6 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 4.0 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3760699-5699 | 3760699 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3981200-8278 | 3981200 | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4048167-18105 | 4048167 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 5.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 5.3 | last meaningful line 0.4 h ago (67/67 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-1050909-0-check | ot-rb-1050909-0-check | check | 0.2 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1259289-0-check | ot-rb-1259289-0-check | check | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1266445-0-check | ot-rb-1266445-0-check | check | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1314210-0-check | ot-rb-1314210-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 0.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-735323-0-check | ot-rb-735323-0-check | check | 0.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-904132-1-check_digest | ot-rb-904132-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 5.1 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 5.1 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-1095419-14801 | 1095419 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1268222-6306 | 1268222 | gds | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1277808-17109 | 1277808 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1347681-19041 | 1347681 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-227523-29950 | 227523 | tiles2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 2.0 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 1.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 1.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 3.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 0.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-656086-29001 | 656086 | run | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-716428-4820 | 716428 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-841002-25665 | 841002 | deck | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3260174_short_362766d5e3 | so_3260174_short_362766d5e3 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 3.9 | last meaningful line 1.0 h ago (6112/6112 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 3.9 | last meaningful line 1.0 h ago (6169/6169 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-739277 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_4_place_resized | 5.0 | last meaningful line 0.1 h ago (774/774 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 5.1 | last meaningful line 0.1 h ago (1911/1911 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.4 | last meaningful line 0.5 h ago (180/180 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (1445/1445 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ot-rb-1110665-2-check_gaps | ot-rb-1110665-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1122715-0-check | ot-rb-1122715-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1178005-0-check | ot-rb-1178005-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1179123-0-check | ot-rb-1179123-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1047295-7366 | 1047295 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1157873-2947 | 1157873 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1175157-26808 | 1175157 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1185173-28693 | 1185173 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1188442-2850 | 1188442 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-1214087-23921 | 1214087 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1214806-17253 | 1214806 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 3.2 | last meaningful line 0.0 h ago (490/490 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 5.2 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 5.1 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 2.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 2.7 | last meaningful line 0.0 h ago (489/489 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 1.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3402498-24716 | 3402498 | deck | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 1.6 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | dk | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-797957-25238 | 797957 | base | 0.4 | last meaningful line 0.3 h ago (187/187 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-956560-2549 | 956560 | deck | 0.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (2/2 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (2/2 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (400/1413 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 3.9 | last meaningful line 0.2 h ago (2220/2220 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 50.3 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 17.8 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 5.4 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | ot-canary-1373169 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-180110-2-check_digest | ot-rb-180110-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1315503-29855 | 1315503 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1364660-4223 | 1364660 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 7.3 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-1965183-2-check_gaps | ot-rb-1965183-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-1965622-2-check_gaps | ot-rb-1965622-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2092445-0-check | ot-rb-2092445-0-check | check | 0.5 | last meaningful line 0.1 h ago (88995/88995 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2597861-12297 | 2597861 | sup | 0.3 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2888198-30210 | 2888198 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2947318-8135 | 2947318 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_1169062_ff_96513 | so_1169062_ff_96513 | sta | 1.1 | last meaningful line 0.2 h ago (1003/1003 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_1169062_tt_96513 | so_1169062_tt_96513 | sta | 1.1 | last meaningful line 0.1 h ago (1209/1209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_2493263_short_995ff772df | so_2493263_short_995ff772df | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.745 last 0.745 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | port_bind | 0.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | hat_gate_before_TT | 4.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | hat_gate_before_TT | 4.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 2.5 | last meaningful line 0.8 h ago (1462/1463 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.2 | last meaningful line 0.3 h ago (234/234 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (487/487 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 148.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1803637-1-check | ot-rb-1803637-1-check | check | 0.1 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1108399-1218 | 1108399 | short | 1.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-1697871-30235 | 1697871 | deck | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 4.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 3.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 1.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 1.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-458464-2842 | 458464 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvee6f8140-1068037-scan0 | s81col-c3-pvee6f8140-1068037-scan0 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-1 | s81col-c3-pvfb42a1ad-2912504 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 27.3 | last meaningful line 7.5 h ago (58026/58026 lines) | PROGRESS: computing (2.64 cores), quiet 7.51 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 3.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 6.9 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 179634 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 17.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 24.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 15.8 | last meaningful line 9.3 h ago (66695/66695 lines) | PROGRESS: computing (2.36 cores), quiet 9.26 h < 12 h: silence is not a stall while the CP |  |
