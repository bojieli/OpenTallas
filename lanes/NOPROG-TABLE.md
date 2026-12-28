# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 19:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 161, 'NO-DATA': 21, 'KEEP': 4, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 37.4 | last meaningful line 22.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 23.1 | drt_violations best 989 last 3958 rows 18 | before-window best 1064, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 15.7 | drt_violations best 4147 last 4147 rows 13 | before-window best 7473, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-515058 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 0.9 | last meaningful line 0.2 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (145/145 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (1580/1580 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-1588025 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | pregrt_ff_hold | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-street_stn__s_7S_x10__s_7S_x11-1962391 | street_stn__s_7S_x10__s_7S_x11 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (287/288 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-938255 | svc_hi_dsdv_svc_rs__t6_rs | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (593/593 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | laughing_feistel | laughing_feistel | kv_cland_w909_ns_e56d0-48ab4a56b79c.job3 | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 1.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1390450-15040 | 1390450 | deck | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1752810-5846 | 1752810 | short | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1998986-22455 | 1998986 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-2035571-22024 | 2035571 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 1.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | run | 1.6 | last meaningful line 1.1 h ago (8/8 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 1.3 | last meaningful line 1.0 h ago (352/352 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 1.4 | last meaningful line 1.0 h ago (354/354 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 21.9 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (60269/60269 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 144.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 1.6 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-288011-14032 | 288011 | short | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 1.3 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 1.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-332577-5047 | 332577 | deck | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 1.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-535163-12170 | 535163 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-584637-4011 | 584637 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-588980-5481 | 588980 | pa_0_27 | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-633437-4450 | 633437 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-4053954 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (540/540 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 144.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-4069267-1-check_digest | ot-rb-4069267-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 2.0 | last meaningful line 0.3 h ago (358/358 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 1.6 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 1.6 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 1.6 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 1.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2995574-21381 | 2995574 | short | 1.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3165931-27253 | 3165931 | macros_only_4 | 1.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3345636-23480 | 3345636 | deck | 0.8 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3701038-15370 | 3701038 | deck | 0.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 4.0 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-3809950-4072 | 3809950 | deck | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3891927-10445 | 3891927 | plan_r1 | 0.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-4015134-30226 | 4015134 | deck | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-4098284-37 | 4098284 | short | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 4.0 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-4158292-24455 | 4158292 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-90515-7219 | 90515 | obs | 0.0 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | short | 1.5 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 0.8 | last meaningful line 0.0 h ago (4079/4079 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 0.8 | last meaningful line 0.0 h ago (4181/4181 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_3473796_pg_58651 | so_3473796_pg_58651 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3893720_ff_71522 | so_3893720_ff_71522 | sta | 0.3 | last meaningful line 0.0 h ago (1584/1584 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3893720_tt_71522 | so_3893720_tt_71522 | sta | 0.3 | last meaningful line 0.0 h ago (1587/1587 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_4063072_ff_81708 | so_4063072_ff_81708 | sta | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_4063072_tt_81708 | so_4063072_tt_81708 | sta | 0.2 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_88925_ff_54803 | so_88925_ff_54803 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_88925_tt_54803 | so_88925_tt_54803 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (941/941 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.3 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.3 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 1.8 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3410-0-check | ot-rb-3410-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4028575-1-check_digest | ot-rb-4028575-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4046116-1-check_digest | ot-rb-4046116-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4076220-0-check | ot-rb-4076220-0-check | check | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 1.6 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 1.6 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-1976765-6127 | 1976765 | make | 1.2 | repair_TNS best 679464 last 679464 rows 39 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1976766-18001 | 1976766 | make | 1.2 | repair_TNS best 939694 last 939694 rows 66 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2105531-11658 | 2105531 | short | 1.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 1.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 1.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 0.7 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 0.7 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3269390-12956 | 3269390 | deck | 0.5 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3347093-3538 | 3347093 | deck | 0.5 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3416298-15623 | 3416298 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3581819-15303 | 3581819 | deck | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3900272-22686 | 3900272 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3930968-14001 | 3930968 | deck | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3937220-14695 | 3937220 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3942015-4851 | 3942015 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3953964-16516 | 3953964 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4020480-17342 | 4020480 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4037688-19981 | 4037688 | run | 0.1 | last meaningful line 0.1 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4085129-21131 | 4085129 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4110058-14254 | 4110058 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4184079-202 | 4184079 | det | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-757-9969 | 757 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 1.7 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 0.7 | last meaningful line 0.3 h ago (2471/2471 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 0.7 | last meaningful line 0.3 h ago (2488/2488 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_3112597_ff_44173 | so_3112597_ff_44173 | sta | 0.6 | last meaningful line 0.0 h ago (2506/2506 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3112597_tt_44173 | so_3112597_tt_44173 | sta | 0.6 | last meaningful line 0.0 h ago (3456/3456 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 0.5 | last meaningful line 0.2 h ago (2818/2818 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 0.5 | last meaningful line 0.2 h ago (2832/2832 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 0.4 | last meaningful line 0.0 h ago (2937/2937 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 0.4 | last meaningful line 0.0 h ago (2940/2940 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.5798 last 0.9937 rows 91 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.5358 last 0.9756 rows 54 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (657/657 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.8 | last meaningful line -0.0 h ago (30522/30522 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.2979 last 0.2979 rows 41 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.5 | last meaningful line -0.0 h ago (42055/42055 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 0.9 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1021268-1-check_digest | ot-rb-1021268-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1176264-0-check | ot-rb-1176264-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1017922-4827 | 1017922 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1181861-3878 | 1181861 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 1.7 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 1.6 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-1947332-19337 | 1947332 | deck | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2203419-13252 | 2203419 | t_1_4 | 1.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2362183-28459 | 2362183 | short | 1.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2463242-18190 | 2463242 | short | 1.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 1.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-315592-17275 | 315592 | short | 0.7 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-368539-1802 | 368539 | rd | 0.7 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-395034-9165 | 395034 | deck | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-679283-30889 | 679283 | route | 0.4 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-792135-29323 | 792135 | lepw_var3 | 0.3 | last meaningful line 0.0 h ago (2196/2196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-856337-9492 | 856337 | route | 0.3 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-934511-28411 | 934511 | short | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_D | 1.2 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-B-2204763 | rdc1x-pnr-B | pnr_D | 1.3 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-C-2569489 | rdc1x-pnr-C | pnr_D | 1.1 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_D | 1.2 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-N-2170230 | rdc1x-pnr-N | pnr_D | 1.3 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 0.4 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 46.8 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 14.3 | last meaningful line 0.2 h ago (25/25 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 1.9 | last meaningful line 0.2 h ago (25/25 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2288649-10345 | 2288649 | m1v1_s2 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-2333222-10145 | 2333222 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-2343818-23454 | 2343818 | meas | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 3.4 | last meaningful line 0.7 h ago (588/589 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | otc-1089776-9620 | 1089776 | deck | 0.4 | last meaningful line 0.2 h ago (358/358 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1560870-2155 | 1560870 | deck | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1624632-16164 | 1624632 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1658334-24833 | 1658334 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-560340-6523 | 560340 | deck | 0.7 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_1629185_ff_979 | so_1629185_ff_979 | sta | 0.0 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1629185_tt_979 | so_1629185_tt_979 | sta | 0.0 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_242418_ff_3122 | so_242418_ff_3122 | sta | 0.8 | last meaningful line 0.1 h ago (1264/1264 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_242418_tt_3122 | so_242418_tt_3122 | sta | 0.8 | last meaningful line 0.0 h ago (1328/1328 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_612868_pg_98878 | so_612868_pg_98878 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_645599_ff_78080 | so_645599_ff_78080 | sta | 0.6 | last meaningful line 0.0 h ago (7653/7653 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_645599_tt_78080 | so_645599_tt_78080 | sta | 0.6 | last meaningful line 0.0 h ago (25399/25399 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.7 | last meaningful line 0.5 h ago (174/174 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-2221769 | dsdv_slice_c3x_C__t1 | 5_2_route | 0.9 | last meaningful line 0.2 h ago (475/475 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | tt_setup_measure | 0.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.6 | last meaningful line 0.3 h ago (1438/1442 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 144.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3100568-0-check | ot-rb-3100568-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1925186-25011 | 1925186 | t_1_5 | 1.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | run | 1.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | run | 1.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2073228-23344 | 2073228 | t_1_5 | 1.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | run | 1.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2099543-10973 | 2099543 | m1v1 | 1.1 | last meaningful line 1.0 h ago (21/21 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-3030434-14752 | 3030434 | plan1 | 0.1 |  | NO-DATA: empty log |  |
| intel3 | otc-3087536-3482 | 3087536 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3088905-13433 | 3088905 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-1569479-2875819 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | tcl | 0.2 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvc6132d1e-3089130 | s2eco-dp_col_h9_r2__t1 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf1445dce-1837726 | s2eco-dp_col_h9_r2__t1 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 17.6 | drt_violations best 750 last 2336 rows 20 | before-window best 750, window best 2336 | PROGRESS: drt_violations: falling inside the active iteration (2336 -> 2117) |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 15.5 | drt_violations best 471 last 2796 rows 26 | before-window best 995, window best 471 | PROGRESS: drt_violations improved 52.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 23.8 | last meaningful line 4.0 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 13.7 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 180689 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | tt_setup_repair | 0.7 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 20.7 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 12.3 | last meaningful line 5.8 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
