# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 18:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 151, 'NO-DATA': 23, 'KEEP': 4, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 16.8 | drt_violations best 750 last 2336 rows 20 | before-window best 750, window best 2336 | NO-PROGRESS: drt_violations best 2336 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 36.7 | last meaningful line 22.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 22.3 | drt_violations best 989 last 3958 rows 18 | before-window best 1064, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 14.9 | drt_violations best 4147 last 4147 rows 13 | before-window best 14058, window best 4147 | R5 iteration 10 report: 2982 o | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-515058 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8102 last 0.8102 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.812 last 0.812 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 0.7 | last meaningful line 0.3 h ago (102/102 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | ot-rb-3978108-0-check | ot-rb-3978108-0-check | check | 0.6 | last meaningful line 0.1 h ago (194436/194436 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | run | 0.9 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-4170023-8943 | 4170023 | deck | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-703681-1049 | 703681 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-844609-23613 | 844609 | gen_lint_check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-97550-13771 | 97550 | short | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_653661_ff_17840 | so_653661_ff_17840 | sta | 0.0 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_653661_tt_17840 | so_653661_tt_17840 | sta | 0.0 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 0.6 | last meaningful line 0.3 h ago (352/352 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3668095 | serdes__t12 | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (354/354 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 21.2 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2326256 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 144.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 0.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3276297-30557 | 3276297 | short | 0.4 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 0.4 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 0.4 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3714519-30325 | 3714519 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3753007-2622 | 3753007 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3758378-8893 | 3758378 | short | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3878627-17398 | 3878627 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-2970645 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 143.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3263867-0-digest | ot-rb-3263867-0-digest | digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 1.3 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 0.9 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 0.9 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 0.9 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2473122-92 | 2473122 | deck | 0.8 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2837914-29486 | 2837914 | deck | 0.5 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2900826-25622 | 2900826 | gds | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2990527-18848 | 2990527 | run | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | run | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2995574-21381 | 2995574 | run | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3044900-10251 | 3044900 | deck | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3059410-17612 | 3059410 | deck | 0.3 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3080666-2862 | 3080666 | lb_997_997 | 0.3 | last meaningful line 0.3 h ago (116/116 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3165931-27253 | 3165931 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-3276582-22068 | 3276582 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3345636-23480 | 3345636 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3347554-16514 | 3347554 | gds | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3348110-5036 | 3348110 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3366529-11888 | 3366529 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3387498-23666 | 3387498 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3405497-12075 | 3405497 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-3405688-21791 | 3405688 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3406691-2648 | 3406691 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 3.2 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 3.2 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7445 last 0.7542 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8143 last 0.827 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8143 last 0.8163 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.5171 last 0.5171 rows 25 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | ot-rb-2357352-0-check | ot-rb-2357352-0-check | check | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1657540-11319 | 1657540 | deck | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1719311-21570 | 1719311 | short | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1908461-6100 | 1908461 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1935534-26822 | 1935534 | run | 0.2 | repair_Viol best 14416 last 14416 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-1936034-28693 | 1936034 | run | 0.2 | repair_Viol best 27068 last 27068 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-1943147-6636 | 1943147 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1943334-25364 | 1943334 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1959264-10295 | 1959264 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1976766-18001 | 1976766 | make | 0.2 | repair_TNS best 961409 last 961409 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-2001481-31295 | 2001481 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2105531-11658 | 2105531 | short | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2180004-22895 | 2180004 | deck | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2214496-19527 | 2214496 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2215574-7355 | 2215574 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2218377-12576 | 2218377 | short | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2249720-12495 | 2249720 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2298485-2462 | 2298485 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2338665-23393 | 2338665 | short | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2366155-21409 | 2366155 | qkd_hr_cdc_ci | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2401703-2771 | 2401703 | flow | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2406007-13771 | 2406007 | flow | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 0.7 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | sfkvhub-s6c-48ab4a56b79c | sfkvhub-s6c-48ab4a56b79c | short | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-1971629 | serdes__t15 | pregrt_ff_hold | 0.6 | repair_TNS best 1030.04 last 1030.04 rows 54 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.0 | last meaningful line 0.8 h ago (100/100 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6387 last 0.6387 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.8 | last meaningful line 0.5 h ago (101/101 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-124123-25312 | 124123 | chk | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 0.9 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 0.9 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1941653-30701 | 1941653 | route | 0.6 | last meaningful line 0.0 h ago (907/907 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1947332-19337 | 1947332 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2203419-13252 | 2203419 | t_0_3 | 0.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-232479-14289 | 232479 | plan | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2329293-14175 | 2329293 | short | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2362183-28459 | 2362183 | short | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2463242-18190 | 2463242 | short | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2551242-19278 | 2551242 | short | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2675741-14996 | 2675741 | route | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2808488-14977 | 2808488 | flow | 0.1 | repair_TNS best 46015.1 last 46015.1 rows 45 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_C | 0.5 | last meaningful line 0.0 h ago (1194/1194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-B-2204763 | rdc1x-pnr-B | pnr_C | 0.5 | last meaningful line 0.0 h ago (1194/1194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-C-2569489 | rdc1x-pnr-C | pnr_C | 0.3 | last meaningful line 0.0 h ago (1194/1194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_C | 0.5 | last meaningful line 0.0 h ago (1194/1194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-N-2170230 | rdc1x-pnr-N | pnr_C | 0.5 | last meaningful line 0.0 h ago (1194/1194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_106597_ff_70548 | so_106597_ff_70548 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_106597_tt_70548 | so_106597_tt_70548 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_78133_ff_69756 | so_78133_ff_69756 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_78133_tt_69756 | so_78133_tt_69756 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (8502/8502 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 46.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 13.6 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 1.2 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1159305-31445 | 1159305 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-1514285-6811 | 1514285 | rc | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1613763-24615 | 1613763 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1636775-19087 | 1636775 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-990419-25148 | 990419 | route | 0.7 | last meaningful line 0.0 h ago (342/342 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (586/587 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | objective_aryabhata | objective_aryabhata | plant | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-306119-0-check | ot-rb-306119-0-check | check | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-322149-0-check | ot-rb-322149-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-214954-11321 | 214954 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3040553-24393 | 3040553 | deck | 0.8 | last meaningful line 0.1 h ago (385/385 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-358683-10968 | 358683 | deck | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-379556-25077 | 379556 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-393785-1795 | 393785 | core | 0.0 |  | NO-DATA: empty log |  |
| intel2 | so_242418_ff_3122 | so_242418_ff_3122 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_242418_tt_3122 | so_242418_tt_3122 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-2221769 | dsdv_slice_c3x_C__t1 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1366344 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.1 | last meaningful line 0.3 h ago (523/523 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (1300/1300 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-1344778 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (1513/1513 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 0.8 | last meaningful line 0.5 h ago (102/102 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 144.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1517970-19921 | 1517970 | route | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-1923014-25405 | 1923014 | deck | 0.5 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1925186-25011 | 1925186 | t_0_5 | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1925382-32039 | 1925382 | deck | 0.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2066021-4852 | 2066021 | short | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | short | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2073228-23344 | 2073228 | t_0_5 | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2099543-10973 | 2099543 | m1v1 | 0.3 | last meaningful line 0.3 h ago (21/21 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2228862-5327 | 2228862 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2370702-20290 | 2370702 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2375885-29317 | 2375885 | 5_2_route | 0.0 | drt_violations best 4147 last 4147 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | otc-2376163-8218 | 2376163 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvc6132d1e-3089130 | s2eco-dp_col_h9_r2__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3081138-32133 | 3081138 | lb_997_997 | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf1445dce-1837726 | s2eco-dp_col_h9_r2__t1 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 14.8 | drt_violations best 471 last 471 rows 24 | before-window best 1543, window best 471 | PROGRESS: drt_violations improved 69.5 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 23.1 | last meaningful line 3.3 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1976765-6127 | 1976765 | make | 0.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-2810033-194 | 2810033 | flow | 0.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 12.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 204249 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 19.9 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 11.6 | last meaningful line 5.0 h ago (66695/66695 lines) | PROGRESS: log still growing |  |
