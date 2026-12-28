# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 125, 'NO-DATA': 19, 'KEEP': 37, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 41.7 | last meaningful line 23.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.3 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 19.9 | drt_violations best 4107 last 4107 rows 14 | before-window best 4402, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:38235 -> 10:15546 | GRT-LABEL: DESIGN-FAIL: overflow 15546 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (561/561 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 5.6 | last meaningful line 0.5 h ago (472/473 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (1570/1570 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | ot-rb-3360679-0-check | ot-rb-3360679-0-check | check | 0.4 | last meaningful line 0.1 h ago (194426/194426 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 2.6 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-2839282-6076 | 2839282 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-342860-23674 | 342860 | short | 2.5 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 5.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | otc-3614190-32735 | 3614190 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3851575-24938 | 3851575 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 4.0 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 149.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1093081-28078 | 1093081 | short | 0.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 3.6 | last meaningful line 1.5 h ago (646/646 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-1779514-29520 | 1779514 | r3 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2216874-3613 | 2216874 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2414874-27181 | 2414874 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2430883-16074 | 2430883 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 2.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 2.6 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | run | 5.6 | last meaningful line 0.6 h ago (15/15 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | otc-948539-9137 | 948539 | short | 1.0 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_2083863_short_dccaa7e1fb | so_2083863_short_dccaa7e1fb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-592250 | kv3_pv_v1n | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 148.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-157346-3-check | ot-rb-157346-3-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 1.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 1.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-34569-16141 | 34569 | short | 0.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-352922-23990 | 352922 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-363573-8962 | 363573 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-376353-31811 | 376353 | macros_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-463603-25434 | 463603 | eco | 0.2 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-492928-9057 | 492928 | short | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-574980-22223 | 574980 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-652009-3348 | 652009 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-667464-3000 | 667464 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-672625-5060 | 672625 | short | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (449/1462 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (346/352 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 6.1 | repair_Remaining best 362824 last 362824 rows 1692 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 0.8 | last meaningful line 0.2 h ago (318/318 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-1849792-1-check_digest | ot-rb-1849792-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2246129-2-check_gaps | ot-rb-2246129-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-2645951-0-check | ot-rb-2645951-0-check | check | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 5.9 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 5.9 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | pg | 0.7 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1595840-16504 | 1595840 | lb_997_997 | 0.6 | last meaningful line 0.5 h ago (116/116 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 0.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1952800-23937 | 1952800 | deck | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2152842-28471 | 2152842 | rb | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | short | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 2.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2497324-1334 | 2497324 | tiles3 | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2510506-13879 | 2510506 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2689647-24512 | 2689647 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2716559-2347 | 2716559 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 2.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 1.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | qrbA-v6pg-q01 | qrbA-v6pg-q01 | pg | 0.4 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2239506_ff_64602 | so_2239506_ff_64602 | sta | 0.3 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2239506_tt_64602 | so_2239506_tt_64602 | sta | 0.3 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 4.6 | last meaningful line -0.0 h ago (72922/72922 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 4.6 | last meaningful line -0.0 h ago (41269/41269 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-739277 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (432/434 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2314287 | kv3_pv | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.8 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | port_bind | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.1 | overflow best 0.7182 last 0.7182 rows 9 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (1449/1449 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | ot-rb-2143909-2-check_gaps | ot-rb-2143909-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2175230-0-check | ot-rb-2175230-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-2208006-0-check | ot-rb-2208006-0-check | check | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-2312502-0-check | ot-rb-2312502-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2337364-0-check | ot-rb-2337364-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1308974-21242 | 1308974 | short | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 5.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | otc-1544218-15558 | 1544218 | deck | 0.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 5.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | otc-2039860-20106 | 2039860 | gds | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2042669-27699 | 2042669 | gds | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2087160-19937 | 2087160 | obs | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2105204-9458 | 2105204 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2106570-19732 | 2106570 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2197071-4056 | 2197071 | obs | 0.1 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2222796-26591 | 2222796 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2242066-18170 | 2242066 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2343606-12238 | 2343606 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2351645-28319 | 2351645 | run | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2362470-25355 | 2362470 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 2.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 2.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | dk | 1.8 |  | NO-DATA: empty log |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 6.2 | last meaningful line 6.1 h ago (2/2 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 6.2 | last meaningful line 6.1 h ago (2/2 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | so_1985309_ff_74073 | so_1985309_ff_74073 | sta | 0.2 | last meaningful line 0.0 h ago (628/628 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1985309_tt_74073 | so_1985309_tt_74073 | sta | 0.2 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 1.7 | last meaningful line 1.6 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7006 last 0.7006 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | postcts_gate_TT | 5.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 4.7 | last meaningful line 0.8 h ago (2220/2220 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1605/1605 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 51.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1714015-2287 | 1714015 | deck | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | otc-2379777-3819 | 2379777 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2400783-21527 | 2400783 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1985234_short_f3f3364bcc | so_1985234_short_f3f3364bcc | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2335674_ff_31455 | so_2335674_ff_31455 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2335674_tt_31455 | so_2335674_tt_31455 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-128542-0-check | ot-rb-128542-0-check | check | 0.1 | last meaningful line 0.0 h ago (88840/88840 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-38627-0-check | ot-rb-38627-0-check | check | 0.1 | last meaningful line 0.0 h ago (2959/2959 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-151032-1742 | 151032 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-285951-31643 | 285951 | check | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-97128-11476 | 97128 | rep | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1169062_short_3849d566e4 | so_1169062_short_3849d566e4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2493263_short_995ff772df | so_2493263_short_995ff772df | scan | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.8 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 4_1_cts | 0.8 | repair_Violations best 4848 last 4848 rows 11 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (402/1415 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 3.3 | last meaningful line 1.0 h ago (1464/1465 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.9 | overflow best 0.5813 last 0.5813 rows 2 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.8 | last meaningful line 0.2 h ago (45445/45445 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 149.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2508893-1-check_digest | ot-rb-2508893-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | run | 5.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-2610590-8736 | 2610590 | run | 0.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2724292-10763 | 2724292 | gds | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2813124-289 | 2813124 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-3161260-1881 | 3161260 | run | 4.2 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | run | 2.7 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | run | 2.2 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | so_3595059_pg_45982 | so_3595059_pg_45982 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2099705_short_c834d856f1 | so_2099705_short_c834d856f1 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2180126_ff_5878 | so_2180126_ff_5878 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2180126_tt_5878 | so_2180126_tt_5878 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2347042_ff_50541 | so_2347042_ff_50541 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2347042_tt_50541 | so_2347042_tt_50541 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2351795_ff_14223 | so_2351795_ff_14223 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2351795_tt_14223 | so_2351795_tt_14223 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1595831-9502 | 1595831 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2501024_ff_17643 | so_2501024_ff_17643 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2501024_tt_17643 | so_2501024_tt_17643 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2523744_ff_38562 | so_2523744_ff_38562 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2523744_tt_38562 | so_2523744_tt_38562 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2644478_ff_22956 | so_2644478_ff_22956 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2644478_tt_22956 | so_2644478_tt_22956 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2033451_ff_25520 | so_2033451_ff_25520 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2033451_tt_25520 | so_2033451_tt_25520 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2136240_ff_99319 | so_2136240_ff_99319 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2136240_tt_99319 | so_2136240_tt_99319 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-scan1 | s81col-c3-pvfb42a1ad-2912504-scan1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2061127_pg_47428 | so_2061127_pg_47428 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2205444_ff_99033 | so_2205444_ff_99033 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2205444_tt_99033 | so_2205444_tt_99033 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2208332_ff_60139 | so_2208332_ff_60139 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2208332_tt_60139 | so_2208332_tt_60139 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2213935_ff_62510 | so_2213935_ff_62510 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2213935_tt_62510 | so_2213935_tt_62510 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2311562_ff_26159 | so_2311562_ff_26159 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2311562_tt_26159 | so_2311562_tt_26159 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2321893_ff_41130 | so_2321893_ff_41130 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2321893_tt_41130 | so_2321893_tt_41130 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 21.8 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | PROGRESS: drt_violations: falling inside the active iteration (1829 -> 1789) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 28.1 | last meaningful line 8.3 h ago (58026/58026 lines) | PROGRESS: computing (2.65 cores), quiet 8.26 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 5.8 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-1463451 | street_stn__phy_br_eng__phy_hbm | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 18.6 | last meaningful line 0.1 h ago (91/91 lines) | PROGRESS: log still growing |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 6.2 | last meaningful line 0.1 h ago (91/91 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 7.6 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 141383 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 17.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 5.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 24.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 16.6 | last meaningful line 10.0 h ago (66695/66695 lines) | PROGRESS: computing (2.24 cores), quiet 10.01 h < 12 h: silence is not a stall while the C |  |
