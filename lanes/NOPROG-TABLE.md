# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 19:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 145, 'NO-DATA': 28, 'KEEP': 4, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 36.9 | last meaningful line 22.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 22.6 | drt_violations best 989 last 3958 rows 18 | before-window best 1064, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 15.2 | drt_violations best 4147 last 4147 rows 13 | before-window best 14058, window best 4147 | R5 iteration 10 report: 2982 o | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-515058 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7275 last 0.7275 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5356 last 0.5356 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (430/1437 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | tt_setup_repair | 0.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-938255 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.2 | overflow best 0.642 last 0.642 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (102/102 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | ot-rb-3978108-0-check | ot-rb-3978108-0-check | check | 0.9 | last meaningful line 0.0 h ago (194444/194444 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 0.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | run | 1.1 | last meaningful line 0.6 h ago (8/8 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-4170023-8943 | 4170023 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-703681-1049 | 703681 | short | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_653661_pg_17840 | so_653661_pg_17840 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 0.8 | last meaningful line 0.5 h ago (352/352 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 0.9 | last meaningful line 0.5 h ago (354/354 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 21.4 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 144.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-4181660-0-check | ot-rb-4181660-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 1.1 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 0.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 0.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3753007-2622 | 3753007 | deck | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3758378-8893 | 3758378 | short | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 143.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3625219-0-check | ot-rb-3625219-0-check | check | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 1.5 | last meaningful line 0.1 h ago (295/295 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 1.1 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 1.1 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 1.1 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2900826-25622 | 2900826 | gds | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2990527-18848 | 2990527 | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-2991375-18650 | 2991375 | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-2995574-21381 | 2995574 | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-3165931-27253 | 3165931 | macros_only_10 | 0.5 | last meaningful line -0.0 h ago (767/767 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3345636-23480 | 3345636 | deck | 0.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3486400-16710 | 3486400 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3569635-66 | 3569635 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3578370-25723 | 3578370 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3589454-26516 | 3589454 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3618328-12604 | 3618328 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3621794-13648 | 3621794 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-3647391-25845 | 3647391 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3661941-13478 | 3661941 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 3.5 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 3.5 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 0.3 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 0.3 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3473796_ff_58651 | so_3473796_ff_58651 | sta | 0.2 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3473796_tt_58651 | so_3473796_tt_58651 | sta | 0.2 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.2593 last 0.2593 rows 38 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | ot-rb-3109014-1-check_digest | ot-rb-3109014-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3236216-0-check | ot-rb-3236216-0-check | check | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 1.1 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 1.1 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1908461-6100 | 1908461 | deck | 0.7 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1935534-26822 | 1935534 | run | 0.7 | last meaningful line 0.0 h ago (1024/1024 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1976765-6127 | 1976765 | make | 0.7 | repair_Viol best 1218 last 1218 rows 1271 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | otc-1976766-18001 | 1976766 | make | 0.7 | repair_TNS best 950090 last 950090 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | otc-2105531-11658 | 2105531 | short | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2214496-19527 | 2214496 | short | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2215574-7355 | 2215574 | deck | 0.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2490798-29560 | 2490798 | deck | 0.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2562455-1589 | 2562455 | deck | 0.4 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2620600-2191 | 2620600 | flow | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2693592-21549 | 2693592 | run | 0.4 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2803712-17230 | 2803712 | short | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2859539-5557 | 2859539 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3101382-16678 | 3101382 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3122040-8368 | 3122040 | deck | 0.1 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3204033-6763 | 3204033 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3208811-21307 | 3208811 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3269390-12956 | 3269390 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3318657-8709 | 3318657 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 1.2 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | sfkvhub-s6c-d1954d1bfdce | sfkvhub-s6c-d1954d1bfdce | short | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 0.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3112597_ff_44173 | so_3112597_ff_44173 | sta | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3112597_tt_44173 | so_3112597_tt_44173 | sta | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ap-render-so_1192765_ff_25806-271941 | ap-render-so_1192765_ff_25806 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (192/192 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (187/187 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.5195 last 0.5195 rows 28 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (789/789 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 1.2 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 1.1 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-1947332-19337 | 1947332 | deck | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2203419-13252 | 2203419 | t_0_1 | 0.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2362183-28459 | 2362183 | short | 0.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2463242-18190 | 2463242 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2675741-14996 | 2675741 | route | 0.5 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2810033-194 | 2810033 | flow | 0.4 | repair_TNS best 118899 last 118899 rows 103 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-315592-17275 | 315592 | short | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-368539-1802 | 368539 | gds | 0.2 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-377007-4270 | 377007 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-395034-9165 | 395034 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-468909-31822 | 468909 | deck | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-535730-10946 | 535730 | lepw_var | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-538650-11651 | 538650 | gds | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_C | 0.7 | last meaningful line 0.0 h ago (1315/1315 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-B-2204763 | rdc1x-pnr-B | pnr_C | 0.8 | last meaningful line 0.0 h ago (1315/1315 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-C-2569489 | rdc1x-pnr-C | pnr_C | 0.6 | last meaningful line 0.0 h ago (1315/1315 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_C | 0.7 | last meaningful line 0.0 h ago (1315/1315 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-N-2170230 | rdc1x-pnr-N | pnr_C | 0.8 | last meaningful line 0.0 h ago (1315/1315 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_78133_pg_69756 | so_78133_pg_69756 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 46.3 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 13.8 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 1.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | ot-canary-1906573 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1832658-0-check | ot-rb-1832658-0-check | check | 0.1 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1159305-31445 | 1159305 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-1636775-19087 | 1636775 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-1728783-12955 | 1728783 | rc | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-990419-25148 | 990419 | route | 1.0 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 2.9 | last meaningful line 0.5 h ago (586/587 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | ot-rb-322149-1-check_digest | ot-rb-322149-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-731329-2-check_gaps | ot-rb-731329-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3040553-24393 | 3040553 | deck | 1.1 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-560340-6523 | 560340 | deck | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-671155-16916 | 671155 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-774322-6210 | 774322 | q9 | 0.0 |  | NO-DATA: empty log |  |
| intel2 | so_242418_ff_3122 | so_242418_ff_3122 | sta | 0.3 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_242418_tt_3122 | so_242418_tt_3122 | sta | 0.3 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_612868_ff_98878 | so_612868_ff_98878 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_612868_tt_98878 | so_612868_tt_98878 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_645599_ff_78080 | so_645599_ff_78080 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_645599_tt_78080 | so_645599_tt_78080 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.2 | last meaningful line 0.2 h ago (174/174 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-2221769 | dsdv_slice_c3x_C__t1 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | tt_setup_repair | 0.3 | repair_Remaining best 285694 last 285694 rows 160 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | tt_setup_repair | 0.2 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1366344 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.4 | last meaningful line 0.5 h ago (524/525 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1358/1368 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-1344778 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (1715/1715 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 1.1 | last meaningful line 0.8 h ago (102/102 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 144.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1925186-25011 | 1925186 | t_0_4 | 0.8 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1925382-32039 | 1925382 | deck | 0.8 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2066021-4852 | 2066021 | short | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | short | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2073228-23344 | 2073228 | t_0_4 | 0.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2099543-10973 | 2099543 | m1v1 | 0.6 | last meaningful line 0.5 h ago (21/21 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2546611-5496 | 2546611 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2577553-25962 | 2577553 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2592068-381 | 2592068 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvc6132d1e-3089130 | s2eco-dp_col_h9_r2__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf1445dce-1837726 | s2eco-dp_col_h9_r2__t1 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-cb0 | s81col-c3-pv8995e794-1885270-cb0 | coreblk0 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 17.1 | drt_violations best 750 last 2336 rows 20 | before-window best 750, window best 2336 | PROGRESS: drt_violations: falling inside the active iteration (2336 -> 2117) |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 15.0 | drt_violations best 471 last 2796 rows 26 | before-window best 1106, window best 471 | PROGRESS: drt_violations improved 57.4 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 23.3 | last meaningful line 3.5 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 13.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 180689 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 20.2 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 11.8 | last meaningful line 5.3 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
