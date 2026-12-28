# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 162, 'NO-DATA': 19, 'KEEP': 4, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 37.2 | last meaningful line 22.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 22.8 | drt_violations best 989 last 3958 rows 18 | before-window best 1064, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 15.4 | drt_violations best 4147 last 4147 rows 13 | before-window best 9017, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-515058 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (430/1449 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-1588025 | kv3_pv_v1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | tt_setup_repair | 0.5 | repair_Viol best 73 last 73 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-938255 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.4 | overflow best 0.2665 last 0.2665 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 0.9 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1390450-15040 | 1390450 | deck | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1619581-19492 | 1619581 | check | 0.0 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1657567-16201 | 1657567 | deck | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1675503-11463 | 1675503 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 0.9 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | run | 1.4 | last meaningful line 0.8 h ago (8/8 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-4170023-8943 | 4170023 | deck | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 1.1 | last meaningful line 0.8 h ago (352/352 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 1.2 | last meaningful line 0.8 h ago (354/354 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 21.7 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (53973/53973 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 144.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-193136-0-check | ot-rb-193136-0-check | check | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-244766-3389 | 244766 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 1.4 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-288011-14032 | 288011 | short | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 1.1 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 0.9 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-332577-5047 | 332577 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 0.9 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-363584-29044 | 363584 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3758378-8893 | 3758378 | short | 0.6 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 144.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3696453-2-final.drc | ot-rb-3696453-2-final.drc | final.drc | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 1.8 | last meaningful line 0.1 h ago (358/358 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 1.4 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 1.4 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 1.4 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 0.9 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2995574-21381 | 2995574 | short | 0.9 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3165931-27253 | 3165931 | macros_only_19 | 0.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3345636-23480 | 3345636 | deck | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3486400-16710 | 3486400 | deck | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3621794-13648 | 3621794 | deck | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3701038-15370 | 3701038 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 3.7 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-3774743-8285 | 3774743 | deck | 0.2 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3809950-4072 | 3809950 | deck | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3859761-2575 | 3859761 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3891927-10445 | 3891927 | plan_r1 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-3962308-23038 | 3962308 | gds | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3984348-7260 | 3984348 | new | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 3.7 | last meaningful line 0.8 h ago (670/670 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 0.5 | last meaningful line 0.0 h ago (3919/3919 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 0.5 | last meaningful line 0.0 h ago (2011/2011 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_3473796_ff_58651 | so_3473796_ff_58651 | sta | 0.4 | last meaningful line 0.1 h ago (1165/1165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_3473796_tt_58651 | so_3473796_tt_58651 | sta | 0.4 | last meaningful line 0.1 h ago (1364/1364 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_3893720_ff_71522 | so_3893720_ff_71522 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3893720_tt_71522 | so_3893720_tt_71522 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tender_goldberg | tender_goldberg | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (138/138 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.1183 last 0.1183 rows 45 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | ot-rb-3564865-0-check | ot-rb-3564865-0-check | check | 0.1 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 1.4 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 1.4 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1976765-6127 | 1976765 | make | 1.0 | repair_TNS best 683678 last 683678 rows 17 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | otc-1976766-18001 | 1976766 | make | 1.0 | repair_TNS best 945048 last 945048 rows 51 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | otc-2105531-11658 | 2105531 | short | 0.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 0.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2214496-19527 | 2214496 | short | 0.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 0.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2562455-1589 | 2562455 | deck | 0.7 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2693592-21549 | 2693592 | run | 0.6 | last meaningful line 0.0 h ago (902/902 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2803712-17230 | 2803712 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 0.5 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3122040-8368 | 3122040 | deck | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3269390-12956 | 3269390 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3347093-3538 | 3347093 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3357564-10210 | 3357564 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3416298-15623 | 3416298 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3472210-2046 | 3472210 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3525720-5723 | 3525720 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3581819-15303 | 3581819 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3583780-21707 | 3583780 | deck | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3599570-28536 | 3599570 | det | 0.1 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3617294-2896 | 3617294 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3638082-21387 | 3638082 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3642128-12241 | 3642128 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3721956-32742 | 3721956 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3731233-25347 | 3731233 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3733226-30941 | 3733226 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 1.4 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 0.4 | last meaningful line 0.0 h ago (2471/2471 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 0.4 | last meaningful line 0.0 h ago (2488/2488 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3112597_ff_44173 | so_3112597_ff_44173 | sta | 0.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3112597_tt_44173 | so_3112597_tt_44173 | sta | 0.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.3 | last meaningful line 0.5 h ago (192/192 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.3 | last meaningful line 0.5 h ago (187/187 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (649/649 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.4402 last 0.4402 rows 35 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 1_synth | 0.6 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-807986-0-check | ot-rb-807986-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 1.4 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 1.4 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-1947332-19337 | 1947332 | deck | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2203419-13252 | 2203419 | t_0_6 | 1.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2362183-28459 | 2362183 | short | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2463242-18190 | 2463242 | short | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2810033-194 | 2810033 | flow | 0.6 | repair_TNS best 84533 last 84533 rows 188 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | otc-315592-17275 | 315592 | short | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-368539-1802 | 368539 | flat | 0.4 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-395034-9165 | 395034 | deck | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-679283-30889 | 679283 | route | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-698292-13211 | 698292 | flat | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-699103-23177 | 699103 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-792135-29323 | 792135 | lepw_var0 | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-856337-9492 | 856337 | route | 0.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_C | 1.0 | last meaningful line 0.0 h ago (1344/1344 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-B-2204763 | rdc1x-pnr-B | pnr_C | 1.0 | last meaningful line 0.0 h ago (1344/1344 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-C-2569489 | rdc1x-pnr-C | pnr_C | 0.8 | last meaningful line 0.0 h ago (1344/1344 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_C | 1.0 | last meaningful line 0.0 h ago (1344/1344 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-N-2170230 | rdc1x-pnr-N | pnr_C | 1.0 | last meaningful line 0.0 h ago (1344/1344 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_106597_short_f6e03dc3ea | so_106597_short_f6e03dc3ea | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_78133_short_7f5c9e6ec7 | so_78133_short_7f5c9e6ec7 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 0.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 46.5 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 14.1 | last meaningful line 0.2 h ago (21/21 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 1.7 | last meaningful line 0.2 h ago (21/21 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1636775-19087 | 1636775 | deck | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | otc-1970136-28695 | 1970136 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-990419-25148 | 990419 | route | 1.2 | last meaningful line 0.1 h ago (397/397 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 3.1 | last meaningful line 0.7 h ago (586/587 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-1089776-9620 | 1089776 | deck | 0.1 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1180127-25366 | 1180127 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1219455-18290 | 1219455 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1255759-3517 | 1255759 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| intel2 | otc-560340-6523 | 560340 | deck | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_242418_ff_3122 | so_242418_ff_3122 | sta | 0.6 | last meaningful line 0.1 h ago (609/609 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_242418_tt_3122 | so_242418_tt_3122 | sta | 0.5 | last meaningful line 0.1 h ago (610/610 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_612868_ff_98878 | so_612868_ff_98878 | sta | 0.4 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_612868_tt_98878 | so_612868_tt_98878 | sta | 0.4 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_645599_ff_78080 | so_645599_ff_78080 | sta | 0.4 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_645599_tt_78080 | so_645599_tt_78080 | sta | 0.4 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.5 | last meaningful line 0.3 h ago (174/174 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-2221769 | dsdv_slice_c3x_C__t1 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | tt_setup_repair | 0.5 | repair_Viol best 75 last 75 rows 22 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | tt_setup_repair | 0.5 | repair_TNS best 48161.5 last 48161.5 rows 75 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1366344 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.6 | last meaningful line 0.7 h ago (524/525 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (1421/1437 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 1.3 | last meaningful line 1.0 h ago (102/102 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 144.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1925186-25011 | 1925186 | t_0_1 | 1.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1925382-32039 | 1925382 | deck | 1.0 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-2066021-4852 | 2066021 | short | 0.9 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 0.9 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | short | 0.9 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2073228-23344 | 2073228 | t_0_1 | 0.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 0.8 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2099543-10973 | 2099543 | m1v1 | 0.8 | last meaningful line 0.8 h ago (21/21 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2546611-5496 | 2546611 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2779236-4633 | 2779236 | route | 0.1 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2779627-26818 | 2779627 | short | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvc6132d1e-3089130 | s2eco-dp_col_h9_r2__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf1445dce-1837726 | s2eco-dp_col_h9_r2__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 17.3 | drt_violations best 750 last 2336 rows 20 | before-window best 750, window best 2336 | PROGRESS: drt_violations: falling inside the active iteration (2336 -> 2117) |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 15.3 | drt_violations best 471 last 2796 rows 26 | before-window best 1028, window best 471 | PROGRESS: drt_violations improved 54.2 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 23.6 | last meaningful line 3.8 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1935534-26822 | 1935534 | run | 1.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 13.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 180689 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 20.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 12.1 | last meaningful line 5.5 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
