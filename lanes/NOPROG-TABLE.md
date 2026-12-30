# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 00:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 142, 'NO-DATA': 14, 'KEEP': 6, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 89.9 | last meaningful line 30.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 37.6 | drt_violations best 813 last 2558 rows 35 | before-window best 818, window best 813 | NO-PROGRESS: drt_violations best 813 vs 818 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-979574 | dsdv_slice_c1x_C__t10 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-641680 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.3 h ago (60/60 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-2750465 | ot_s81sl_leaf__t38 | pregrt_ff_hold | 2.0 | repair_TNS best 561756 last 561756 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (9245/9245 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (9962/9962 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | rr | 2.7 | last meaningful line 0.0 h ago (1986/1986 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-1466316-16802 | 1466316 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1478663-17726 | 1478663 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1712795-7604 | 1712795 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1735587-4421 | 1735587 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1840667-15969 | 1840667 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1850706-12074 | 1850706 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1852557-22888 | 1852557 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1927552-19260 | 1927552 | rr | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1929196-2325 | 1929196 | pg2 | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 2.3 | last meaningful line 0.0 h ago (1986/1986 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_new | 1.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_new | 1.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t3-2600842-2428238 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | condescending_bohr | condescending_bohr | pg_in | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 3_4_place_resized | 3.3 | repair_Remaining best 259853 last 259853 rows 81 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 3.2 | overflow best 0.0995 last 0.0995 rows 51 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 3_3_place_gp | 3.0 | overflow best 0.4306 last 0.4371 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 3_3_place_gp | 3.2 | overflow best 0.0982 last 0.0982 rows 50 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_3_place_gp | 3.3 | overflow best 0.0999 last 0.0999 rows 49 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 19.7 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 197.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 0.8 | last meaningful line 0.8 h ago (8/8 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 0.8 | last meaningful line 0.8 h ago (8/8 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_in | 0.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1773409-2573 | 1773409 | clk | 0.6 | last meaningful line 0.1 h ago (511/511 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | base | 0.6 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1929114-26980 | 1929114 | loc.otrun | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2161110-23372 | 2161110 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2539486-2095 | 2539486 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2715016-11077 | 2715016 | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2726544-20444 | 2726544 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2745545-9117 | 2745545 | chk | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2748089-8559 | 2748089 | chk | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2766803-7176 | 2766803 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2795500-17683 | 2795500 | vc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 2.3 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 2.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 2.3 | last meaningful line 0.0 h ago (2622/2622 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.9 | overflow best 0.1976 last 0.3881 rows 240 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (445/1458 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (10014/10014 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (12366/12366 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (12985/12985 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1515/1515 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 196.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 2.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 4.7 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | otc-3042440-20059 | 3042440 | base | 0.7 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3145715-21031 | 3145715 | base | 0.6 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3452405-3576 | 3452405 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3594875-25811 | 3594875 | obs | 0.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3609213-18991 | 3609213 | gds | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_plant | 3.6 | last meaningful line 0.2 h ago (324/324 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-3641273-18658 | 3641273 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3660728-12929 | 3660728 | cf | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3665712-3686 | 3665712 | cf | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 3.6 | last meaningful line 0.2 h ago (269/269 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-3673179-22549 | 3673179 | gds | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3687967-6133 | 3687967 | gds | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3699256-27292 | 3699256 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3722109-8067 | 3722109 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3730320-18018 | 3730320 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | pg_in | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 6.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | hold_gate | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 21.4 | last meaningful line 0.3 h ago (95/95 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3754955-0-check | ot-rb-3754955-0-check | check | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3764865-1-check_digest | ot-rb-3764865-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3777643-0-check | ot-rb-3777643-0-check | check | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3788043-0-check | ot-rb-3788043-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | pg_in | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2722924_short_a1c445bd92 | so_2722924_short_a1c445bd92 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | pg_new | 6.4 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | ir_in | 0.5 | last meaningful line 0.1 h ago (884/884 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_in | 0.3 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 3.6 | last meaningful line 0.3 h ago (367/368 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.2 | overflow best 0.5951 last 0.9937 rows 35 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6-174239 | kv3_pv_v6 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t31-2668342 | ot_s81sl_leaf__t31 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 2.3 | last meaningful line 0.0 h ago (3607/3607 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | ir_in | 0.5 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | ir_in | 0.5 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | pg_in | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | kve0_tt_222516 | kve0_tt_222516 | sta | 0.2 | last meaningful line 0.0 h ago (44647/44647 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-4126405-0-check | ot-rb-4126405-0-check | check | 0.4 | last meaningful line 0.0 h ago (11302/11302 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-285933-30052 | 285933 | base | 0.2 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2865908-21694 | 2865908 | chk | 1.5 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 1.4 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-395190-25687 | 395190 | rr | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4083875-7136 | 4083875 | deck | 0.4 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-413996-25937 | 413996 | base | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-416861-2622 | 416861 | det | 0.1 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4186869-3628 | 4186869 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-457565-23683 | 457565 | det | 0.0 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | gds | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-472582-27505 | 472582 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-474878-28515 | 474878 | pic | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-477019-121 | 477019 | pg1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | ir_in | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4041393 | ot_s81sl_leaf__t32 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3573329 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 99.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_deck | kvfix_kv3_phy-ot8_deck | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_deck | kvfix_kv3_phy_deck | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3519323-2-check_digest | ot-rb-3519323-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-3519333-2-check_digest | ot-rb-3519333-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 1.1 | last meaningful line 0.4 h ago (37/37 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3761198-29097 | 3761198 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3833686-13191 | 3833686 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3952489-15625 | 3952489 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4016785-3497 | 4016785 | cf | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 0.1 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4028461-9779 | 4028461 | rr | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4058389-9495 | 4058389 | pg1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4113596-18440 | 4113596 | route | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 2.9 | last meaningful line 0.2 h ago (1688/1688 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3618869-2278 | 3618869 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3693689-28375 | 3693689 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3753731-27741 | 3753731 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3961156-30394 | 3961156 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 10.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 4.4 | last meaningful line 0.4 h ago (147/147 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 2.7 | last meaningful line 0.3 h ago (16523/16523 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 24.4 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 197.4 |  | NO-DATA: no log found |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-3732323 | s2eco-sle_su_l1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-35464 | s2eco-dp_col_h10_r1__t1 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-47569 | s2eco-dp_col_h10_r1__t1 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-298169 | s2eco-dp_col_h10_r1__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-338572-18919 | 338572 | check | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-340087-840 | 340087 | check | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 8.04105e+06 last 8.04105e+06 rows 1687 | before-window best 9.32553e+06, window best 8.04105e+06 | PROGRESS: repair_TNS improved 13.8 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 1.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 8.8 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 8.4 | last meaningful line 8.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 8.0 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 8.0 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 7.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
