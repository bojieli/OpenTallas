# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 145, 'NO-DATA': 16, 'KEEP': 5, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 90.2 | last meaningful line 30.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 37.9 | drt_violations best 813 last 2558 rows 35 | before-window best 818, window best 813 | NO-PROGRESS: drt_violations best 813 vs 818 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-979574 | dsdv_slice_c1x_C__t10 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-641680 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.3 | overflow best 0.6424 last 0.9937 rows 14 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | pregrt_ff_hold | 2.2 | repair_TNS best 910987 last 910987 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (10381/10381 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | elegant_mendeleev | elegant_mendeleev | run | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1840667-15969 | 1840667 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1852557-22888 | 1852557 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1927552-19260 | 1927552 | rr | 0.3 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1946840-28656 | 1946840 | rr | 0.2 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 2.5 | last meaningful line 0.0 h ago (3442/3442 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-2293007-31491 | 2293007 | add | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2346811-6462 | 2346811 | vc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_new | 1.7 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_new | 1.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | pg_in | 0.9 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 3_3_place_gp | 3.2 | overflow best 0.099 last 0.099 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_4_place_resized | 3.5 | last meaningful line 0.1 h ago (437/437 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.4 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 197.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 1.1 | last meaningful line 1.0 h ago (8/8 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 1.1 | last meaningful line 1.0 h ago (8/8 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_in | 0.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | base | 0.8 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2161110-23372 | 2161110 | base | 0.6 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2715016-11077 | 2715016 | chk | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2726544-20444 | 2726544 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2745545-9117 | 2745545 | chk | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2748089-8559 | 2748089 | chk | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2766803-7176 | 2766803 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2938521-20986 | 2938521 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 2.5 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 2.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 2.5 | last meaningful line 0.1 h ago (2796/2796 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.1 | last meaningful line -0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 1.7 | last meaningful line 0.7 h ago (445/1466 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.3 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-hd_turn_a-3834877 | hd_turn_a | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (248/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (12407/12407 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (13032/13032 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1520/1520 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (2171/2171 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 197.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3882766-0-check | ot-rb-3882766-0-check | check | 0.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 2.3 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 4.9 | last meaningful line 4.8 h ago (9/9 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-3145715-21031 | 3145715 | base | 0.9 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3594875-25811 | 3594875 | obs | 0.4 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3609213-18991 | 3609213 | gds | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_new | 3.9 | last meaningful line 0.2 h ago (326/326 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-3641273-18658 | 3641273 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 3.8 | last meaningful line 0.4 h ago (269/269 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-3673179-22549 | 3673179 | gds | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3699256-27292 | 3699256 | deck | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3722109-8067 | 3722109 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3730320-18018 | 3730320 | gds | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3859563-25 | 3859563 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3865904-24226 | 3865904 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3881724-16257 | 3881724 | pads | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3907930-7916 | 3907930 | route | 0.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | pg_in | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 6.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 0.6 | repair_TNS best 1.50122e+07 last 1.50122e+07 rows 286 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3901992 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 0.6 | repair_Violations best 7053 last 7053 rows 3 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3911372 | dsdv_slice_c1x_C__t6 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-3902790 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 21.9 | last meaningful line 0.8 h ago (95/95 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | pg_in | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-571713-0-check | ot-rb-571713-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-525575-30770 | 525575 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-590360-6966 | 590360 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | ir_in | 0.5 | last meaningful line 0.2 h ago (885/885 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2722924_short_a1c445bd92 | so_2722924_short_a1c445bd92 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_513073_short_2c43b447c8 | so_513073_short_2c43b447c8 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | compassionate_bose | compassionate_bose | ir_in | 0.8 | last meaningful line 0.2 h ago (885/885 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_in | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 3.8 | last meaningful line 0.1 h ago (371/372 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.4 | overflow best 0.5566 last 0.9937 rows 154 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.8 | last meaningful line 0.2 h ago (103/103 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 2.6 | last meaningful line 0.0 h ago (3851/3851 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | ir_in | 0.8 | last meaningful line 0.2 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | kind_shannon | kind_shannon | pg_in | 0.8 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | kve0_ff_222516 | kve0_ff_222516 | sta | 0.2 | last meaningful line 0.0 h ago (44564/44564 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-4126405-0-check | ot-rb-4126405-0-check | check | 0.6 | last meaningful line 0.1 h ago (11308/11308 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-285933-30052 | 285933 | clk | 0.4 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2865908-21694 | 2865908 | chk | 1.7 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 1.6 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-395190-25687 | 395190 | rr | 0.3 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-413996-25937 | 413996 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-416861-2622 | 416861 | det | 0.3 | last meaningful line 0.2 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-4186869-3628 | 4186869 | base | 0.6 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-457565-23683 | 457565 | det | 0.3 | last meaningful line 0.2 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-488453-16323 | 488453 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 0.2 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 0.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | ir_in | 0.7 | last meaningful line 0.2 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.6927 last 0.6927 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4041393 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8834 last 0.8913 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3573329 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 99.5 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | run | 0.4 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | ot-rb-162636-2-check_gaps | ot-rb-162636-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-185592-546 | 185592 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-257536-22696 | 257536 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-273908-17266 | 273908 | pic | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-274302-15743 | 274302 | route_binding.56d672b56e456c3b.router | 0.0 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-274617-16316 | 274617 | route_binding.2c17f31736d120b0.router | 0.0 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-279401-14849 | 279401 | route_binding.18ca0270ac07c9b7.router | 0.0 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-283038-14991 | 283038 | route_binding.99f323e7ce0dc51d.router | 0.0 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 1.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3952489-15625 | 3952489 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 0.3 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 0.3 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-4028461-9779 | 4028461 | rr | 0.3 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 0.3 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 0.2 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 3.1 | last meaningful line 0.1 h ago (1692/1692 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | so_88020_pg_96824 | so_88020_pg_96824 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-398174-3965 | 398174 | vc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 10.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9904 last 0.9904 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 3.0 | last meaningful line 0.5 h ago (16523/16523 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 24.7 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1749/1751 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 197.7 |  | NO-DATA: no log found |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-801815-12182 | 801815 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-802066-25975 | 802066 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-802493-1137 | 802493 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-802746-23069 | 802746 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_734079_ff_32495 | so_734079_ff_32495 | sta | 0.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_803419_ff_44780 | so_803419_ff_44780 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | so_803419_tt_44780 | so_803419_tt_44780 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3962917-14692 | 3962917 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-298169 | s2eco-dp_col_h10_r1__t1 | route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-790066-28215 | 790066 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-792550-626 | 792550 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 7.88082e+06 last 7.88082e+06 rows 1806 | before-window best 9.17036e+06, window best 7.88082e+06 | PROGRESS: repair_TNS improved 14.1 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 9.0 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 8.2 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 8.2 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
