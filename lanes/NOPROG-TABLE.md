# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 23:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 123, 'NO-DATA': 17, 'KEEP': 10, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 41.4 | last meaningful line 23.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.1 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 19.7 | drt_violations best 4107 last 4107 rows 14 | before-window best 4402, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.5 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 5.4 | last meaningful line 0.5 h ago (470/471 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (1568/1568 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-control | ot-kvdie-ctl-control | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-strip | ot-kvdie-ctl-strip | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-rb-3360679-0-check | ot-rb-3360679-0-check | check | 0.1 | last meaningful line 0.0 h ago (194304/194304 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 2.3 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-2839282-6076 | 2839282 | eco | 0.4 | last meaningful line 0.3 h ago (1403/1403 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3314647-18947 | 3314647 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-342860-23674 | 342860 | short | 2.3 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-3479708-7454 | 3479708 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 5.6 | last meaningful line 0.8 h ago (46/46 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 3.8 | last meaningful line 3.8 h ago (4/4 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | postcts_gate_FF | 4.9 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (1623/1623 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | ecstatic_ishizaka | ecstatic_ishizaka | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 148.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1934493-1-check_digest | ot-rb-1934493-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1093081-28078 | 1093081 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 3.4 | last meaningful line 1.3 h ago (646/646 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-1779514-29520 | 1779514 | r3 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1830617-23817 | 1830617 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1930381-1521 | 1930381 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 2.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 2.3 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | run | 5.3 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | otc-948539-9137 | 948539 | short | 0.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.8 h ago (113/113 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 148.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-157346-1-check | ot-rb-157346-1-check | check | 0.1 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-215332-1-check_digest | ot-rb-215332-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 5.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 5.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 5.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 1.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 1.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-34569-16141 | 34569 | short | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-352922-23990 | 352922 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 4.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | otc-363573-8962 | 363573 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-376353-31811 | 376353 | parent | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-72633-26313 | 72633 | deck | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 5.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (432/448 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 5.8 | repair_Remaining best 561824 last 561824 rows 1493 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 0.6 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-1849792-0-check | ot-rb-1849792-0-check | check | 0.2 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1859440-0-check | ot-rb-1859440-0-check | check | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-2116373-0-check | ot-rb-2116373-0-check | check | 0.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2246129-0-check | ot-rb-2246129-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 5.6 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 5.6 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-1495169-15418 | 1495169 | gds | 0.4 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | pg | 0.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 0.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1952800-23937 | 1952800 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2152842-28471 | 2152842 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | short | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2204730-22615 | 2204730 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2267344-18236 | 2267344 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-227523-29950 | 227523 | tiles2 | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 2.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 2.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 4.2 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 1.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | qrbA-v6pg-q01 | qrbA-v6pg-q01 | pg | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2239506_ff_64602 | so_2239506_ff_64602 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2239506_tt_64602 | so_2239506_tt_64602 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 4.4 | last meaningful line -0.0 h ago (36603/36603 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 4.4 | last meaningful line 1.5 h ago (6169/6169 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-739277 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (311/311 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.6 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.8 | last meaningful line 0.0 h ago (1174/1174 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (1448/1448 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | ot-rb-1870860-0-check | ot-rb-1870860-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1935734-0-check | ot-rb-1935734-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1308974-21242 | 1308974 | short | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 5.7 | last meaningful line 1.0 h ago (46/46 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-1524143-27891 | 1524143 | c1 | 0.3 | last meaningful line 0.3 h ago (187/187 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1544218-15558 | 1544218 | deck | 0.3 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 5.6 | last meaningful line 1.0 h ago (46/46 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-1801991-13302 | 1801991 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1825724-15453 | 1825724 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1838193-24276 | 1838193 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1856373-12888 | 1856373 | obs | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1858745-21205 | 1858745 | obs | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1887856-32117 | 1887856 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1899714-20874 | 1899714 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1907733-25134 | 1907733 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1914652-12790 | 1914652 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1936209-5258 | 1936209 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1950451-3245 | 1950451 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1952703-30106 | 1952703 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1953092-28230 | 1953092 | swap | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 3.2 | last meaningful line 0.0 h ago (1184/1184 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 2.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 2.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | deck | 1.6 | last meaningful line 1.4 h ago (670/670 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 5.9 | last meaningful line 5.8 h ago (2/2 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 5.9 | last meaningful line 5.8 h ago (2/2 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 1.5 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (2225/2259 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 4.4 | last meaningful line 0.5 h ago (2220/2220 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-1463451 | street_stn__phy_br_eng__phy_hbm | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (1579/1579 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | drcfix-vr-914347d94210 | drcfix-vr-914347d94210 | 914347d94210.vr | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 50.8 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 18.3 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 5.9 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | ot-canary-2001031 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1714015-2287 | 1714015 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-1852516-7029 | 1852516 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1972759-10476 | 1972759 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1985234_ff_27586 | so_1985234_ff_27586 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1985234_tt_27586 | so_1985234_tt_27586 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2092445-0-check | ot-rb-2092445-0-check | check | 1.0 | last meaningful line 0.1 h ago (89007/89007 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-3930720-0-check | ot-rb-3930720-0-check | check | 0.1 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1169062_pg_96513 | so_1169062_pg_96513 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2493263_short_995ff772df | so_2493263_short_995ff772df | scan | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 3.0 | last meaningful line 0.8 h ago (1464/1465 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.7 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (42739/42739 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 148.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2508893-0-check | ot-rb-2508893-0-check | check | 0.2 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1108399-1218 | 1108399 | short | 1.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 5.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2588103-29554 | 2588103 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2610590-8736 | 2610590 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2642408-4898 | 2642408 | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 3.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 2.4 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 1.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1851540-20111 | 1851540 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1851801-28242 | 1851801 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1595831-9502 | 1595831 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1595840-16504 | 1595840 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-1 | s81col-c3-pvfb42a1ad-2912504 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 21.6 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | PROGRESS: drt_violations: falling inside the active iteration (1829 -> 1789) |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 27.8 | last meaningful line 8.0 h ago (58026/58026 lines) | PROGRESS: computing (2.57 cores), quiet 8.01 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 5.5 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 7.4 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 179634 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 17.7 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 24.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 16.3 | last meaningful line 9.8 h ago (66695/66695 lines) | PROGRESS: computing (2.33 cores), quiet 9.76 h < 12 h: silence is not a stall while the CP |  |
