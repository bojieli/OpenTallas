# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 19:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 161, 'NO-DATA': 15, 'KEEP': 4, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 37.7 | last meaningful line 22.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 23.3 | drt_violations best 989 last 3958 rows 18 | before-window best 1064, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 15.9 | drt_violations best 4147 last 4147 rows 13 | before-window best 7473, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-515058 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.2 | overflow best 0.4501 last 0.9937 rows 24 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-1588025 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-street_stn__s_7S_x10__s_7S_x11-1962391 | street_stn__s_7S_x10__s_7S_x11 | 5_2_route | 0.3 | drt_violations best 1022 last 1022 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2295234 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-2285719 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-938255 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (50751/50751 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_1_place_gp_skip_io | 0.0 | overflow best 0.8329 last 0.8329 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 1.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1390450-15040 | 1390450 | deck | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1752810-5846 | 1752810 | short | 0.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1998986-22455 | 1998986 | deck | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 1.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | run | 1.9 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | toolfix-softcap | toolfix-softcap | 3_1_place_gp_skip_io | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 1.6 | last meaningful line 1.3 h ago (352/352 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (76/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 1.7 | last meaningful line 1.3 h ago (354/354 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 22.2 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (60581/60581 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 145.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 1.9 | last meaningful line 1.1 h ago (19/19 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-288011-14032 | 288011 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 1.6 | last meaningful line 1.1 h ago (19/19 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 1.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 1.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-535163-12170 | 535163 | deck | 0.3 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-907808-18981 | 907808 | short | 0.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_1_floorplan | 0.4 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 144.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-293099-0-check | ot-rb-293099-0-check | check | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-303679-0-check | ot-rb-303679-0-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-348148-0-check | ot-rb-348148-0-check | check | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-88925-2-final.drc | ot-rb-88925-2-final.drc | final.drc | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-137269-20696 | 137269 | gds | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-146437-20945 | 146437 | short | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 2.3 | last meaningful line 0.5 h ago (358/358 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-234376-27963 | 234376 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 1.9 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 1.9 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 1.9 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 1.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3165931-27253 | 3165931 | merged_13 | 1.2 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3345636-23480 | 3345636 | deck | 1.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-352404-14177 | 352404 | main | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 4.2 | last meaningful line 1.3 h ago (670/670 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-387276-13999 | 387276 | obs | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4098284-37 | 4098284 | short | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 4.2 | last meaningful line 1.3 h ago (670/670 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-4158292-24455 | 4158292 | deck | 0.4 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 1.0 | last meaningful line 0.0 h ago (4282/4282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 1.0 | last meaningful line 0.0 h ago (4527/4527 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3473796_short_ae1455c4bf | so_3473796_short_ae1455c4bf | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3893720_ff_71522 | so_3893720_ff_71522 | sta | 0.6 | last meaningful line 0.0 h ago (3047/3047 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_3893720_tt_71522 | so_3893720_tt_71522 | sta | 0.6 | last meaningful line 0.0 h ago (3051/3051 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_4063072_ff_81708 | so_4063072_ff_81708 | sta | 0.4 | last meaningful line 0.1 h ago (763/763 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_4063072_tt_81708 | so_4063072_tt_81708 | sta | 0.4 | last meaningful line 0.1 h ago (773/773 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | brave_bose | brave_bose | kv_cland_w1057_ew_94a44-3b7aecc7f260.job3 | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 1.5 | overflow best 0.2975 last 0.9892 rows 207 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.5 | overflow best 0.5977 last 0.9895 rows 99 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.5 | overflow best 0.6872 last 0.9895 rows 27 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | ot-rb-289256-0-check | ot-rb-289256-0-check | check | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-374666-0-check | ot-rb-374666-0-check | check | 0.0 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-402213-0-check | ot-rb-402213-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 1.9 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 1.9 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-1976765-6127 | 1976765 | make | 1.5 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-1976766-18001 | 1976766 | make | 1.5 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2105531-11658 | 2105531 | run | 1.4 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | run | 1.4 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | run | 1.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-279095-25416 | 279095 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 1.0 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 1.0 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-308870-27309 | 308870 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-323262-25971 | 323262 | det | 0.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-346817-10892 | 346817 | make | 0.1 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-346818-25618 | 346818 | make | 0.1 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3581819-15303 | 3581819 | deck | 0.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | run | 0.5 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3930968-14001 | 3930968 | deck | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3937220-14695 | 3937220 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-4037688-19981 | 4037688 | run | 0.3 | last meaningful line 0.0 h ago (806/806 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 0.3 | last meaningful line 0.0 h ago (730/730 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4110058-14254 | 4110058 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4184079-202 | 4184079 | det | 0.3 | last meaningful line 0.3 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-757-9969 | 757 | deck | 0.3 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 1.9 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 1.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 0.9 | last meaningful line 0.0 h ago (4948/4948 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 0.9 | last meaningful line 0.0 h ago (4969/4969 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3112597_ff_44173 | so_3112597_ff_44173 | sta | 0.9 | last meaningful line -0.0 h ago (64352/64352 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3112597_tt_44173 | so_3112597_tt_44173 | sta | 0.9 | last meaningful line -0.0 h ago (39026/39026 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 0.8 | last meaningful line 0.2 h ago (2818/2818 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 0.8 | last meaningful line 0.2 h ago (2832/2832 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 0.6 | last meaningful line 0.2 h ago (2937/2937 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 0.6 | last meaningful line 0.2 h ago (2940/2940 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.8 | overflow best 0.5119 last 0.6252 rows 182 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.8 | overflow best 0.4819 last 0.7285 rows 144 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.3 h ago (657/657 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (53413/53413 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.1306 last 0.1306 rows 47 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (51253/51253 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1232390-21664 | 1232390 | lepw_var1 | 0.2 | last meaningful line 0.0 h ago (2196/2196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1286861-7305 | 1286861 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1315531-4069 | 1315531 | deck | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1316369-22988 | 1316369 | flat | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1400765-16208 | 1400765 | plan1 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1468302-18403 | 1468302 | rr | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 1.9 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 1.9 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1947332-19337 | 1947332 | deck | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2203419-13252 | 2203419 | t_1_6 | 1.5 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2362183-28459 | 2362183 | short | 1.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-2463242-18190 | 2463242 | short | 1.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 1.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-856337-9492 | 856337 | route | 0.5 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-934511-28411 | 934511 | short | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_N | 1.5 | last meaningful line 0.0 h ago (1395/1395 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-C-2569489 | rdc1x-pnr-C | pnr_N | 1.3 | last meaningful line 0.0 h ago (1395/1395 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_N | 1.5 | last meaningful line 0.0 h ago (1395/1395 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-N-2170230 | rdc1x-pnr-N | pnr_N | 1.5 | last meaningful line 0.0 h ago (1395/1395 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 0.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 47.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 14.6 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 2.2 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-2288649-10345 | 2288649 | m1v1_s2 | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-2333222-10145 | 2333222 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-2469271-12681 | 2469271 | eco3 | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2519557-17953 | 2519557 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 3.6 | last meaningful line 1.0 h ago (588/589 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | ot-rb-1787618-0-check | ot-rb-1787618-0-check | check | 0.2 | last meaningful line 0.0 h ago (2964/2964 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2018778-3841 | 2018778 | deck | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2076044-8072 | 2076044 | deck | 0.0 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2087136-10137 | 2087136 | deck | 0.0 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-560340-6523 | 560340 | deck | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_242418_ff_3122 | so_242418_ff_3122 | sta | 1.1 | last meaningful line 0.2 h ago (1273/1273 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_242418_tt_3122 | so_242418_tt_3122 | sta | 1.0 | last meaningful line 0.1 h ago (1337/1337 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_612868_short_3a6988874c | so_612868_short_3a6988874c | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_645599_ff_78080 | so_645599_ff_78080 | sta | 0.9 | last meaningful line 0.1 h ago (7666/7666 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_645599_tt_78080 | so_645599_tt_78080 | sta | 0.9 | last meaningful line 0.1 h ago (25412/25412 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.0 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-2221769 | dsdv_slice_c3x_C__t1 | 5_2_route | 1.2 | last meaningful line 0.2 h ago (476/477 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | pregrt_ff_hold | 1.0 | repair_TNS best 1449.41 last 1449.41 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | pregrt_ff_hold | 1.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (1438/2449 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 145.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3100568-1-check_digest | ot-rb-3100568-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1925186-25011 | 1925186 | t_2_0 | 1.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 1.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | short | 1.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2073228-23344 | 2073228 | t_2_0 | 1.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 1.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2099543-10973 | 2099543 | m1v1 | 1.3 | last meaningful line 1.3 h ago (21/21 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-3088905-13433 | 3088905 | gds | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3151565-16813 | 3151565 | short | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3160633-9139 | 3160633 | deck | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | s81col-c3-pvc6132d1e-3068500-fit0 | s81col-c3-pvc6132d1e-3068500-fit0 | core0 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf1445dce-1837726 | s2eco-dp_col_h9_r2__t1 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 17.8 | drt_violations best 750 last 2336 rows 20 | before-window best 750, window best 2336 | PROGRESS: drt_violations: falling inside the active iteration (2336 -> 2117) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 15.8 | drt_violations best 471 last 2796 rows 26 | before-window best 995, window best 471 | PROGRESS: drt_violations improved 52.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 24.1 | last meaningful line 4.3 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 13.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 180689 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 20.9 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 12.6 | last meaningful line 6.0 h ago (66695/66695 lines) | PROGRESS: computing (2.3 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU |  |
