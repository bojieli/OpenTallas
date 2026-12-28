# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 143, 'NO-DATA': 30, 'KEEP': 7, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 19.1 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | NO-PROGRESS: drt_violations best 2047 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 38.9 | last meaningful line 22.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 24.6 | drt_violations best 989 last 3958 rows 18 | before-window best 1042, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 17.2 | drt_violations best 4147 last 4147 rows 13 | before-window best 5349, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.1974 last 0.1974 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 2.9 | last meaningful line 0.3 h ago (456/457 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8335 last 0.8335 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (2129/2129 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.3 | last meaningful line 0.5 h ago (523/524 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2771125 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.2 h ago (315/315 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-2860280 | svc_hi_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (57373/57373 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_3_place_gp | 0.6 | overflow best 0.0983 last 0.0983 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | ot-rb-4009454-0-check | ot-rb-4009454-0-check | check | 0.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-100407-21496 | 100407 | plant | 2.7 |  | NO-DATA: empty log |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 3.1 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-3668140-26630 | 3668140 | plant | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-4044133-4718 | 4044133 | base | 0.1 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-594765-12743 | 594765 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | toolfix-pa-rules_new.tcl | toolfix-pa-rules_new.tcl | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | acl-934937 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | drcfix-vr-7c40b74270e1 | drcfix-vr-7c40b74270e1 | 7c40b74270e1.vr | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 146.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2573945-1-check_digest | ot-rb-2573945-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2609304-0-check | ot-rb-2609304-0-check | check | 0.0 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2636666-0-check | ot-rb-2636666-0-check | check | 0.0 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 0.9 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 0.8 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 0.8 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 0.8 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 0.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1976266-19245 | 1976266 | short | 0.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2118993-5591 | 2118993 | route | 0.4 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2575216-3511 | 2575216 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 3.1 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-2612681-31406 | 2612681 | deck | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2640965-50 | 2640965 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2646339-27675 | 2646339 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 2.8 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.8 h ago (112/112 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-975168 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.7 | repair_Viol best 5226 last 5226 rows 473 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | kqc-l6_t2-1231709 | l6_t2 | 5_3_fillcell | 0.6 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l6_t2-1231709-lec | l6_t2 | lec | 0.6 | LEC last write 0.0 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 145.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-146437-20945 | 146437 | short | 1.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1504141-7280 | 1504141 | deck | 0.3 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1568663-13070 | 1568663 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1572210-17093 | 1572210 | short | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1640386-27196 | 1640386 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1688608-28982 | 1688608 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1768853-24228 | 1768853 | short | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1784688-15724 | 1784688 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-1804281-1123 | 1804281 | short | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 3.5 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 2.6 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 2.0 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-907828-18143 | 907828 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 3.0 |  | NO-DATA: no log found |  |
| epyc14 | so_3893720_short_c1fea24e75 | so_3893720_short_c1fea24e75 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.3 | last meaningful line 0.0 h ago (877/877 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | ot-rb-1994505-0-check | ot-rb-1994505-0-check | check | 0.2 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-2301189-0-check | ot-rb-2301189-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1180335-8196 | 1180335 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-1519255-6565 | 1519255 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1671912-31500 | 1671912 | deck | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1875217-7149 | 1875217 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875218-22928 | 1875218 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875219-26040 | 1875219 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875225-2052 | 1875225 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1914242-25819 | 1914242 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1949235-20463 | 1949235 | deck | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2013512-17927 | 2013512 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2049025-6718 | 2049025 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2130649-32495 | 2130649 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2155026-17690 | 2155026 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2161255-12534 | 2161255 | deck | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2167408-3416 | 2167408 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 2.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2189226-580 | 2189226 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2212712-29459 | 2212712 | deck | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 2.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2259775-14735 | 2259775 | deck | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2275646-4569 | 2275646 | deck | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 2.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 2.2 | last meaningful line 0.5 h ago (14/14 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 1.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 3.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 3.2 | last meaningful line 3.1 h ago (2/2 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 2.2 | last meaningful line 0.1 h ago (112378/112378 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 2.2 | last meaningful line 0.1 h ago (112781/112781 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 2.0 | last meaningful line 0.3 h ago (5935/5935 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 2.0 | last meaningful line 0.2 h ago (6010/6010 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 1.9 | last meaningful line 0.1 h ago (6103/6103 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 1.9 | last meaningful line 0.1 h ago (6160/6160 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.0 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.1 | last meaningful line 0.0 h ago (1420/1420 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (51638/51639 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.7035 last 0.7035 rows 11 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | ot-rb-2920414-0-check | ot-rb-2920414-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2955505-0-check | ot-rb-2955505-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 1.2 | last meaningful line 0.1 h ago (377/377 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 3.2 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 3.1 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | short | 1.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 0.9 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 0.7 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 2.6 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2653121-17645 | 2653121 | c2 | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2666728-235 | 2666728 | deck | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2704938-10609 | 2704938 | short | 0.2 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2727693-32713 | 2727693 | flat | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2729738-5260 | 2729738 | flat | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2844154-7225 | 2844154 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2847944-28049 | 2847944 | plan1 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-2869896-16125 | 2869896 | m1v1_01 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-2902637-12383 | 2902637 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2922642-19193 | 2922642 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2924046-21808 | 2924046 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2926369-23166 | 2926369 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2928208-4543 | 2928208 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2935830-11843 | 2935830 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2948362-23154 | 2948362 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2956755-14709 | 2956755 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2959192-16022 | 2959192 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2962315-12043 | 2962315 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2966187-15326 | 2966187 | gds | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2967086-15913 | 2967086 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (2/2 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (2/2 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 1.9 | last meaningful line 0.2 h ago (1143/1143 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 48.3 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 15.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 3.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-3487454-1089 | 3487454 | plan1 | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-3612213-21784 | 3612213 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 3.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 4.9 | last meaningful line 1.0 h ago (592/593 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | ot-rb-2222303-0-check | ot-rb-2222303-0-check | check | 1.2 | last meaningful line 0.1 h ago (8098/8098 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ot-rb-2603597-0-check | ot-rb-2603597-0-check | check | 0.9 | last meaningful line 0.1 h ago (8094/8094 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | ot-rb-2634616-0-check | ot-rb-2634616-0-check | check | 0.9 | last meaningful line 0.1 h ago (8096/8096 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_242418_short_02fa937a0b | so_242418_short_02fa937a0b | scan | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 1.0 | last meaningful line 0.3 h ago (1194/1194 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 0.8 | last meaningful line 0.2 h ago (1196/1196 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.2 | overflow best 0.187 last 0.1972 rows 278 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-163555 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2152/2152 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 2.2 | repair_Remaining best 100798 last 100798 rows 420 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (1280/1280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t5-3836009 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 146.4 |  | NO-DATA: no log found |  |
| intel3 | otc-122001-30364 | 122001 | short | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 2.6 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 2.6 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-234801-21115 | 234801 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| intel3 | otc-3151565-16813 | 3151565 | short | 1.5 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 1.4 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-38399-6787 | 38399 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3913212-20858 | 3913212 | m1v1 | 0.6 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-4139038-30653 | 4139038 | gds | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | s81col-c3-pvc6132d1e-2251756-fit0 | s81col-c3-pvc6132d1e-2251756-fit0 | core0 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2269404-27535 | 2269404 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-scan0 | s81col-c3-pv81a5dbf4-2939605-scan0 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvfb42a1ad-2921871 | s2eco-dp_col_h9_r2__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 2.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 17.0 | drt_violations best 471 last 1104 rows 27 | before-window best 975, window best 471 | PROGRESS: drt_violations improved 51.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 25.3 | last meaningful line 5.5 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 2.8 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 2.8 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 2.8 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 1.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 3.0 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 15.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 22.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 13.8 | last meaningful line 7.3 h ago (66695/66695 lines) | PROGRESS: computing (2.36 cores), quiet 7.26 h < 12 h: silence is not a stall while the CP |  |
