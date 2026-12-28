# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 2, 'YOUNG': 123, 'NO-DATA': 10, 'KEEP': 8, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 41.2 | last meaningful line 23.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 26.8 | drt_violations best 989 last 3958 rows 18 | before-window best 989, window best 3958 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 19.4 | drt_violations best 4107 last 4107 rows 14 | before-window best 4402, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.3 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 5.1 | last meaningful line 0.2 h ago (470/471 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | postcts_gate_TT | 4.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1565/1565 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-control | ot-kvdie-ctl-control | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-strip | ot-kvdie-ctl-strip | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-3074154-0-check | ot-rb-3074154-0-check | check | 0.0 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1325437-2905 | 1325437 | deck | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-2562920-30075 | 2562920 | short | 0.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 2.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2839282-6076 | 2839282 | eco | 0.2 | last meaningful line 0.0 h ago (1403/1403 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 2.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 5.4 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 3.5 | last meaningful line 3.5 h ago (4/4 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | postcts_gate_FF | 4.6 | last meaningful line 0.2 h ago (24/24 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.1 | last meaningful line 1.5 h ago (1606/1606 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 148.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1093081-28078 | 1093081 | short | 0.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1365185-6632 | 1365185 | check | 0.2 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 3.1 | last meaningful line 1.0 h ago (646/646 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-1655316-6207 | 1655316 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 2.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 5.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 2.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 2.1 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 5.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-948539-9137 | 948539 | short | 0.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.5 h ago (113/113 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 148.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-4121069-1-check_digest | ot-rb-4121069-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-129241-28540 | 129241 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 5.4 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 5.4 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 5.4 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 1.0 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 0.8 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-34569-16141 | 34569 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 4.3 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4048167-18105 | 4048167 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-72633-26313 | 72633 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 5.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 5.6 | repair_Remaining best 1.59582e+06 last 1.59582e+06 rows 459 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | ot-rb-1050909-1-check_digest | ot-rb-1050909-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 0.3 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-1696826-0-check | ot-rb-1696826-0-check | check | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1758005-0-check | ot-rb-1758005-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 5.4 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 5.4 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | otc-1268222-6306 | 1268222 | gds | 0.3 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1495169-15418 | 1495169 | gds | 0.2 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | fix | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1592369-21540 | 1592369 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1595840-16504 | 1595840 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1658810-4857 | 1658810 | plan4 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-1666458-8693 | 1666458 | rr | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1737184-2920 | 1737184 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1760838-949 | 1760838 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-227523-29950 | 227523 | tiles2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 2.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 1.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 4.0 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 1.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-716428-4820 | 716428 | deck | 0.6 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-841002-25665 | 841002 | deck | 0.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_3260174_short_362766d5e3 | so_3260174_short_362766d5e3 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 4.1 | last meaningful line 1.3 h ago (6112/6112 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 4.1 | last meaningful line 1.3 h ago (6169/6169 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-739277 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (290/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 5.3 | repair_Violations best 44053 last 44053 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 5.3 | last meaningful line 0.2 h ago (1911/1911 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.6 | last meaningful line 0.8 h ago (180/180 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (1447/1447 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | ot-rb-1122715-1-check_digest | ot-rb-1122715-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1272009-1-check_digest | ot-rb-1272009-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1400535-0-check | ot-rb-1400535-0-check | check | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1584234-0-check | ot-rb-1584234-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1308974-21242 | 1308974 | run | 0.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1380148-16783 | 1380148 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1454822-29497 | 1454822 | obs | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1498115-28809 | 1498115 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 3.5 | last meaningful line 0.0 h ago (564/564 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 5.4 | last meaningful line 0.7 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | otc-1510287-24927 | 1510287 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1524143-27891 | 1524143 | c1 | 0.0 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1529146-20216 | 1529146 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1544218-15558 | 1544218 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-1550914-27645 | 1550914 | obs | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1565165-21927 | 1565165 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 5.4 | last meaningful line 0.7 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 3.0 | last meaningful line 0.0 h ago (782/782 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | run | 1.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | run | 1.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | dk | 1.3 |  | NO-DATA: empty log |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 5.7 | last meaningful line 5.6 h ago (2/2 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 5.7 | last meaningful line 5.6 h ago (2/2 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (2139/2139 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 4.2 | last meaningful line 0.3 h ago (2220/2220 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-1463451 | street_stn__phy_br_eng__phy_hbm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (1569/1569 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 50.5 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 18.1 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 5.7 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | otc-1646659-7958 | 1646659 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1659824-6174 | 1659824 | deck | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1681197-6236 | 1681197 | w | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2092445-0-check | ot-rb-2092445-0-check | check | 0.8 | last meaningful line 0.1 h ago (89001/89001 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3095647-10058 | 3095647 | sup | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3491191-15685 | 3491191 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_1169062_ff_96513 | so_1169062_ff_96513 | sta | 1.3 | last meaningful line 0.0 h ago (124262/124262 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_1169062_tt_96513 | so_1169062_tt_96513 | sta | 1.3 | last meaningful line -0.0 h ago (85093/85093 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_2493263_short_995ff772df | so_2493263_short_995ff772df | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3153319_short_093d7d1ded | so_3153319_short_093d7d1ded | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3156545_short_44c8f27e42 | so_3156545_short_44c8f27e42 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.4197 last 0.4197 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 2.8 | last meaningful line 0.5 h ago (1464/1465 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.4 | last meaningful line 0.5 h ago (234/234 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.3 | last meaningful line 0.1 h ago (537/537 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 148.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1803637-2-check | ot-rb-1803637-2-check | check | 0.1 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1108399-1218 | 1108399 | short | 1.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-1697871-30235 | 1697871 | deck | 0.8 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 4.8 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 3.7 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 2.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 1.7 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-1595831-9502 | 1595831 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1615827-24283 | 1615827 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-1 | s81col-c3-pvfb42a1ad-2912504 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 21.3 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | PROGRESS: drt_violations: falling inside the active iteration (1829 -> 1789) |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 27.6 | last meaningful line 7.8 h ago (58026/58026 lines) | PROGRESS: computing (2.7 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 7.1 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 179634 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 17.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 24.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 16.1 | last meaningful line 9.5 h ago (66695/66695 lines) | PROGRESS: computing (2.33 cores), quiet 9.51 h < 12 h: silence is not a stall while the CP |  |
