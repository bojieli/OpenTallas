# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 20:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 142, 'NO-DATA': 28, 'KEEP': 3, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 37.9 | last meaningful line 22.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 23.6 | drt_violations best 989 last 3958 rows 18 | before-window best 1042, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 16.2 | drt_violations best 4147 last 4147 rows 13 | before-window best 6466, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.4 | overflow best 0.241 last 0.7812 rows 200 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 1.9 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | selrange | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-street_stn__s_7S_x10__s_7S_x11-1962391 | street_stn__s_7S_x10__s_7S_x11 | abstract_exact | 0.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2771125 | svc_hi_dsdv_svc_rs__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (57029/57029 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-100407-21496 | 100407 | run | 1.7 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1752810-5846 | 1752810 | run | 0.7 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1998986-22455 | 1998986 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | run | 1.6 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2753978-11266 | 2753978 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 2.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | toolfix-softcap | toolfix-softcap | 3_1_place_gp_skip_io | 0.2 | overflow best 0.3788 last 0.3788 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 1.8 | last meaningful line 1.5 h ago (352/352 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 1.9 | last meaningful line 1.5 h ago (354/354 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 22.4 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (60604/60604 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | ecstatic_leavitt | ecstatic_leavitt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 145.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1246342-0-check | ot-rb-1246342-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1008414-1303 | 1008414 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1186832-29057 | 1186832 | route | 0.1 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1232385-2900 | 1232385 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 2.1 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-288011-14032 | 288011 | short | 0.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 1.8 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 1.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 1.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | strange_fermat | strange_fermat | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 144.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-303679-1-check | ot-rb-303679-1-check | check | 0.2 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-397746-0-check | ot-rb-397746-0-check | check | 0.3 | last meaningful line 0.0 h ago (6041/6041 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | ot-rb-460449-0-check | ot-rb-460449-0-check | check | 0.2 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-649865-0-check | ot-rb-649865-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-137269-20696 | 137269 | w | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-146437-20945 | 146437 | short | 0.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 2.5 | last meaningful line 0.8 h ago (358/358 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 2.1 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 2.1 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 2.1 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 1.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-3165931-27253 | 3165931 | merged_22 | 1.5 |  | NO-DATA: empty log |  |
| epyc14 | otc-3345636-23480 | 3345636 | deck | 1.3 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-352404-14177 | 352404 | main | 0.3 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 1.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 4.5 | last meaningful line 1.5 h ago (670/670 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | otc-4098284-37 | 4098284 | short | 0.6 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 4.5 | last meaningful line 1.5 h ago (670/670 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | otc-648517-22863 | 648517 | obs | 0.0 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-659160-13878 | 659160 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-661024-25205 | 661024 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 1.3 | last meaningful line 0.0 h ago (109646/109646 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 1.3 | last meaningful line 0.0 h ago (109748/109748 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_3473796_short_ae1455c4bf | so_3473796_short_ae1455c4bf | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_3893720_ff_71522 | so_3893720_ff_71522 | sta | 0.8 | last meaningful line 0.2 h ago (3539/3539 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_3893720_tt_71522 | so_3893720_tt_71522 | sta | 0.8 | last meaningful line 0.2 h ago (4019/4019 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_4063072_ff_81708 | so_4063072_ff_81708 | sta | 0.6 | last meaningful line 0.1 h ago (1815/1815 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_4063072_tt_81708 | so_4063072_tt_81708 | sta | 0.7 | last meaningful line 0.1 h ago (2943/2943 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_573757_ff_67848 | so_573757_ff_67848 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_573757_tt_67848 | so_573757_tt_67848 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_645129_pg_488 | so_645129_pg_488 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 1.8 | overflow best 0.177 last 0.1855 rows 291 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.8 | overflow best 0.4596 last 0.7809 rows 216 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.8 | overflow best 0.5565 last 0.7841 rows 207 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.3 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | ot-rb-657249-1-check_digest | ot-rb-657249-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-729717-0-check | ot-rb-729717-0-check | check | 0.1 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-758419-0-check | ot-rb-758419-0-check | check | 0.0 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 2.1 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 2.1 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2105531-11658 | 2105531 | short | 1.7 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 1.6 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 1.6 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 1.2 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 1.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-308870-27309 | 308870 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-323262-25971 | 323262 | det | 0.3 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-346818-25618 | 346818 | make | 0.3 | last meaningful line 0.2 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3930968-14001 | 3930968 | deck | 0.7 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-4037688-19981 | 4037688 | run | 0.6 | last meaningful line 0.0 h ago (1014/1014 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 0.6 | last meaningful line 0.0 h ago (935/935 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-4110058-14254 | 4110058 | deck | 0.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-595240-4778 | 595240 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-645799-7909 | 645799 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-757-9969 | 757 | black_all | 0.5 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-819421-5540 | 819421 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-828791-31422 | 828791 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 2.2 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | pedantic_bell | pedantic_bell | mdrc | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 1.2 | last meaningful line 0.2 h ago (6287/6287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 1.2 | last meaningful line 0.2 h ago (6690/6690 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_3112597_short_7649176604 | so_3112597_short_7649176604 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 1.0 | last meaningful line 0.5 h ago (2818/2818 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 1.0 | last meaningful line 0.5 h ago (2832/2832 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 0.9 | last meaningful line 0.5 h ago (2937/2937 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 0.9 | last meaningful line 0.5 h ago (2940/2940 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_764966_short_1967295aac | so_764966_short_1967295aac | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 2.0 | overflow best 0.1959 last 0.1977 rows 248 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.0 | overflow best 0.2263 last 0.431 rows 169 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.5 h ago (657/657 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (59717/59717 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.1 | last meaningful line 0.1 h ago (179/179 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (51543/51543 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (596/596 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 0.2 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 2.2 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-1576159-10908 | 1576159 | base | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 2.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | run | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1684407-1520 | 1684407 | route | 0.0 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1710194-26298 | 1710194 | route | 0.0 | last meaningful line -0.0 h ago (325/325 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1713908-2762 | 1713908 | route | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1716160-28594 | 1716160 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2463242-18190 | 2463242 | run | 1.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-2505165-14634 | 2505165 | run | 1.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-856337-9492 | 856337 | chk | 0.8 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-934511-28411 | 934511 | run | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_A | 1.7 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_A | 1.7 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-N-2170230 | rdc1x-pnr-N | pnr_A | 1.8 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (2/2 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (2/2 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 0.9 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 47.3 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 14.8 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 2.4 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-2288649-10345 | 2288649 | m1v1_s2 | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | otc-2469271-12681 | 2469271 | eco3 | 0.4 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2721406-9225 | 2721406 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2764893-30045 | 2764893 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 3.9 | last meaningful line 0.5 h ago (590/591 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | ot-rb-1787618-0-check | ot-rb-1787618-0-check | check | 0.4 | last meaningful line 0.1 h ago (3084/3084 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-2222303-0-check | ot-rb-2222303-0-check | check | 0.2 | last meaningful line 0.0 h ago (8077/8077 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2446415-11235 | 2446415 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2456493-20097 | 2456493 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2476549-2293 | 2476549 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-560340-6523 | 560340 | deck | 1.2 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_242418_pg_3122 | so_242418_pg_3122 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_612868_short_3a6988874c | so_612868_short_3a6988874c | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_645599_pg_78080 | so_645599_pg_78080 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.2 | overflow best 0.4334 last 0.9892 rows 120 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | pregrt_ff_hold | 1.2 | repair_Violations best 2566 last 2566 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (1438/2460 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (208/208 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 145.4 |  | NO-DATA: no log found |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 1.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | short | 1.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 1.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2099543-10973 | 2099543 | m1v1 | 1.6 | last meaningful line 1.5 h ago (21/21 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-3088905-13433 | 3088905 | gds | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3151565-16813 | 3151565 | short | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3160633-9139 | 3160633 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3503236-24946 | 3503236 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1255694-6523 | 1255694 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 18.1 | drt_violations best 750 last 2336 rows 20 | before-window best 750, window best 2336 | PROGRESS: drt_violations: falling inside the active iteration (2336 -> 2117) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-938255 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.2 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 16.0 | drt_violations best 471 last 2796 rows 26 | before-window best 977, window best 471 | PROGRESS: drt_violations improved 51.8 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 24.3 | last meaningful line 4.5 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 14.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 180689 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 21.2 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 12.8 | last meaningful line 6.3 h ago (66695/66695 lines) | PROGRESS: computing (2.52 cores), quiet 6.26 h < 12 h: silence is not a stall while the CP |  |
