# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 00:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 129, 'NO-DATA': 18, 'KEEP': 57, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 41.9 | last meaningful line 23.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.6 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 20.2 | drt_violations best 4107 last 4107 rows 14 | before-window best 4402, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.0 | overflow best 0.5601 last 0.9714 rows 144 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 5.9 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 2.4 | last meaningful line 0.3 h ago (1571/1571 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | ot-rb-3360679-0-check | ot-rb-3360679-0-check | check | 0.6 | last meaningful line 0.1 h ago (194432/194432 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 2.8 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-2839282-6076 | 2839282 | eco | 0.9 | last meaningful line 0.1 h ago (1413/1413 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 2.8 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-3851575-24938 | 3851575 | deck | 0.3 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-4181597-28398 | 4181597 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | tt_setup_measure_grt | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.8 | last meaningful line 0.2 h ago (1712/1728 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 149.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2858562-0-check | ot-rb-2858562-0-check | check | 0.0 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1093081-28078 | 1093081 | short | 1.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 3.9 | last meaningful line 1.8 h ago (646/646 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-2687658-19961 | 2687658 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 3.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2851325-28080 | 2851325 | short | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 2.8 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 5.8 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | otc-948539-9137 | 948539 | short | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_2581149_ff_97245 | so_2581149_ff_97245 | sta | 0.2 | last meaningful line 0.1 h ago (49137/49137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2581149_tt_97245 | so_2581149_tt_97245 | sta | 0.1 | last meaningful line 0.0 h ago (49235/49235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2697164_ff_2313 | so_2697164_ff_2313 | sta | 0.1 | last meaningful line 0.0 h ago (1352/1352 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2697164_tt_2313 | so_2697164_tt_2313 | sta | 0.1 | last meaningful line 0.0 h ago (1401/1401 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-592250 | kv3_pv_v1n | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9694 last 0.9694 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 148.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-786228-0-check | ot-rb-786228-0-check | check | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-932598-0-check | ot-rb-932598-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 1.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 1.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-34569-16141 | 34569 | short | 0.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-376353-31811 | 376353 | macros_only_11 | 0.5 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-463603-25434 | 463603 | eco | 0.5 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-492928-9057 | 492928 | short | 0.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-574980-22223 | 574980 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-734224-8037 | 734224 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-737274-10740 | 737274 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-764410-22866 | 764410 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-775631-1776 | 775631 | short | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-837747-21897 | 837747 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-902593-23545 | 902593 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-927209-19027 | 927209 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-939881-19589 | 939881 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (426/430 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (411/427 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 6.3 | last meaningful line 0.1 h ago (2144/2144 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 1.1 | last meaningful line 0.1 h ago (322/322 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ot-rb-2849931-0-check | ot-rb-2849931-0-check | check | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3103536-1-check_digest | ot-rb-3103536-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 6.1 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 6.1 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | dt_v6.run | 0.9 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 0.9 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2152842-28471 | 2152842 | deck | 0.6 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | short | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 3.0 | last meaningful line 0.3 h ago (34/34 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-2497324-1334 | 2497324 | tiles3 | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2856326-321 | 2856326 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 2.7 | last meaningful line 0.3 h ago (34/34 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-2937016-31560 | 2937016 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3063172-6926 | 3063172 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3092755-2042 | 3092755 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3117911-27877 | 3117911 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3145852-607 | 3145852 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3178076-10646 | 3178076 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 1.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | qrbA-v6pg-q01 | qrbA-v6pg-q01 | pg | 0.6 | last meaningful line 0.4 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2965775_tt_64573 | so_2965775_tt_64573 | sta | 0.1 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 4.9 | last meaningful line -0.0 h ago (113853/113853 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 4.9 | last meaningful line -0.0 h ago (81588/81588 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-739277 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (432/1439 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2680475 | kv3_pv | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 2_1_floorplan | 0.4 | repair_Viol best 142 last 142 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 2_1_floorplan | 0.4 | repair_Viol best 142 last 142 rows 56 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 2_1_floorplan | 0.4 | repair_Viol best 142 last 142 rows 19 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 6.1 | last meaningful line 0.3 h ago (121/121 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9209 last 0.9209 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.3 | overflow best 0.5957 last 0.5957 rows 24 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.7 | last meaningful line 0.3 h ago (1450/1450 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | ot-rb-2312502-0-check | ot-rb-2312502-0-check | check | 0.3 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-2674073-1-check_digest | ot-rb-2674073-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1308974-21242 | 1308974 | short | 0.9 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1544218-15558 | 1544218 | deck | 0.8 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | run | 6.1 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | otc-2042669-27699 | 2042669 | gds | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2105204-9458 | 2105204 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2433552-31114 | 2433552 | c2 | 0.2 | last meaningful line 0.2 h ago (187/187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2562623-22586 | 2562623 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2652875-25420 | 2652875 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2653716-16982 | 2653716 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2706125-30237 | 2706125 | plan6 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-2741548-18470 | 2741548 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2764082-15586 | 2764082 | dk | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2803100-4247 | 2803100 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2814763-3219 | 2814763 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2824122-4754 | 2824122 | plan6 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 2.7 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 2.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_2468786_ff_44276 | so_2468786_ff_44276 | sta | 0.2 | last meaningful line 0.1 h ago (452/452 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2468786_tt_44276 | so_2468786_tt_44276 | sta | 0.2 | last meaningful line 0.1 h ago (453/453 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2549727_ff_58779 | so_2549727_ff_58779 | sta | 0.1 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2549727_tt_58779 | so_2549727_tt_58779 | sta | 0.1 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 2.0 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3669 last 0.3669 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | postcts_gate_TT | 5.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 4.9 | last meaningful line -0.0 h ago (58522/58522 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-1463451 | street_stn__phy_br_eng__phy_hbm | pregrt_ff_hold | 0.9 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 1.8 | last meaningful line 0.3 h ago (1605/1605 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 51.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2764934-0-check | ot-rb-2764934-0-check | check | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-2826268-0-check | ot-rb-2826268-0-check | check | 0.0 | last meaningful line 0.0 h ago (8978/8978 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2704957-8496 | 2704957 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2335674_ff_31455 | so_2335674_ff_31455 | sta | 0.3 | last meaningful line 0.0 h ago (1068/1068 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_2335674_tt_31455 | so_2335674_tt_31455 | sta | 0.3 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_2493991_ff_15021 | so_2493991_ff_15021 | sta | 0.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2493991_tt_15021 | so_2493991_tt_15021 | sta | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2803832_tt_95649 | so_2803832_tt_95649 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-128542-0-check | ot-rb-128542-0-check | check | 0.3 | last meaningful line 0.1 h ago (88989/88989 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-38627-0-check | ot-rb-38627-0-check | check | 0.4 | last meaningful line 0.0 h ago (3082/3082 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-752165-0-check | ot-rb-752165-0-check | check | 0.0 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-742983-4410 | 742983 | rep | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1169062_short_3849d566e4 | so_1169062_short_3849d566e4 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.0 | last meaningful line 0.3 h ago (174/174 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 5.3 | repair_Remaining best 38307 last 38307 rows 497 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 5.2 | repair_Remaining best 576433 last 576433 rows 13 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 3.5 | last meaningful line 0.8 h ago (1466/1467 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.2 | overflow best 0.5289 last 0.5289 rows 11 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (51873/51873 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 149.4 |  | NO-DATA: no log found |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 5.6 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel3 | otc-2610590-8736 | 2610590 | short | 0.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2724292-10763 | 2724292 | gds | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2984596-8458 | 2984596 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-3104749-6687 | 3104749 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 2.9 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 2.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_2347042_short_e2df965b88 | so_2347042_short_e2df965b88 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2351795_short_ebeba66226 | so_2351795_short_ebeba66226 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2612427_ff_87340 | so_2612427_ff_87340 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2612427_tt_87340 | so_2612427_tt_87340 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2786253_ff_52780 | so_2786253_ff_52780 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2786253_tt_52780 | so_2786253_tt_52780 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2853215_ff_64408 | so_2853215_ff_64408 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2853215_tt_64408 | so_2853215_tt_64408 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2882109_ff_90554 | so_2882109_ff_90554 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2882109_tt_90554 | so_2882109_tt_90554 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2920525_ff_52166 | so_2920525_ff_52166 | sta | 0.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | so_2920525_tt_52166 | so_2920525_tt_52166 | sta | 0.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2501024_short_38a826856e | so_2501024_short_38a826856e | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2523744_short_6b7ea6d39a | so_2523744_short_6b7ea6d39a | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2644478_short_726b1a0dd8 | so_2644478_short_726b1a0dd8 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3094985_ff_54187 | so_3094985_ff_54187 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3094985_tt_54187 | so_3094985_tt_54187 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3116580_ff_92936 | so_3116580_ff_92936 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-scan1 | s81col-c3-pv81a5dbf4-2939605-scan1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2033451_short_6ccf2bb2e1 | so_2033451_short_6ccf2bb2e1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2136240_pg_99319 | so_2136240_pg_99319 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2526649_ff_42767 | so_2526649_ff_42767 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2526649_tt_42767 | so_2526649_tt_42767 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2538914_ff_32351 | so_2538914_ff_32351 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2538914_tt_32351 | so_2538914_tt_32351 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2544579_ff_7225 | so_2544579_ff_7225 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2544579_tt_7225 | so_2544579_tt_7225 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2728225_ff_9879 | so_2728225_ff_9879 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2728225_tt_9879 | so_2728225_tt_9879 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2748648_ff_26901 | so_2748648_ff_26901 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-fit1 | s81col-c3-pvfb42a1ad-2912504-fit1 | core1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-ck-pv11c696bc-2874074 | s81col-ck-pv11c696bc | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2205444_short_565df11e90 | so_2205444_short_565df11e90 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2208332_short_32683fdfb5 | so_2208332_short_32683fdfb5 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2213935_pg_62510 | so_2213935_pg_62510 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2311562_short_f1bdeb2996 | so_2311562_short_f1bdeb2996 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2321893_short_ce5527399f | so_2321893_short_ce5527399f | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2633382_ff_89377 | so_2633382_ff_89377 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2633382_tt_89377 | so_2633382_tt_89377 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2676295_ff_1193 | so_2676295_ff_1193 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2685071_ff_89801 | so_2685071_ff_89801 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2685071_tt_89801 | so_2685071_tt_89801 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2695006_ff_76236 | so_2695006_ff_76236 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2695006_tt_76236 | so_2695006_tt_76236 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2701833_ff_78647 | so_2701833_ff_78647 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2783666_tt_54900 | so_2783666_tt_54900 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2794780_ff_64561 | so_2794780_ff_64561 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2794780_tt_64561 | so_2794780_tt_64561 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2827430_ff_5469 | so_2827430_ff_5469 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_667028_ff_40958 | so_667028_ff_40958 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_667028_tt_40958 | so_667028_tt_40958 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_734979_ff_34851 | so_734979_ff_34851 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 22.1 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | PROGRESS: drt_violations: falling inside the active iteration (1829 -> 1657) |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 28.3 | last meaningful line 8.5 h ago (58026/58026 lines) | PROGRESS: computing (2.55 cores), quiet 8.51 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 2.6 | grt_overflow best 0 last 30 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 6.0 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (2/2 lines) | PROGRESS: computing (0.98 cores), quiet 6.35 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.35 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 3.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 18.8 | last meaningful line 0.2 h ago (94/94 lines) | PROGRESS: log still growing |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 6.4 | last meaningful line 0.2 h ago (94/94 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 7.9 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 140514 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 18.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 25.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 16.8 | last meaningful line 10.3 h ago (66695/66695 lines) | PROGRESS: computing (2.25 cores), quiet 10.26 h < 12 h: silence is not a stall while the C |  |
