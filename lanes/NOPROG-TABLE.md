# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 147, 'NO-DATA': 16, 'KEEP': 3, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 91.2 | last meaningful line 30.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 38.9 | drt_violations best 813 last 2558 rows 35 | before-window best 814, window best 813 | NO-PROGRESS: drt_violations best 813 vs 814 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.741 last 0.747 rows 14 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7609 last 0.7609 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2227 last 0.2227 rows 41 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.9 | overflow best 0.1662 last 0.3702 rows 275 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.8711 last 0.8711 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | pregrt_ff_hold | 3.2 | repair_Violations best 41488 last 41488 rows 83 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | pregrt_ff_hold | 3.0 | repair_TNS best 855909 last 855909 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 3_3_place_gp | 1.1 | overflow best 0.3096 last 0.5702 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | ot-rb-4003197-0-check | ot-rb-4003197-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-4047824-0-check | ot-rb-4047824-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2707975-23697 | 2707975 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-2742524-759 | 2742524 | chk | 0.8 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3003542-15966 | 3003542 | rr | 0.6 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3093383-2703 | 3093383 | rr | 0.6 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3111627-17339 | 3111627 | route | 0.6 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | memwatch70 | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3418188-29022 | 3418188 | chk | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3454499-13357 | 3454499 | route | 0.4 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3687309-846 | 3687309 | chk | 0.2 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3787741-19516 | 3787741 | chk | 0.2 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_new | 2.7 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_in | 2.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3897206-20928 | 3897206 | plan | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-3901466-30814 | 3901466 | chk | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4019567-1906 | 4019567 | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_in | 1.9 | last meaningful line 0.3 h ago (896/896 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (1713/1729 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | ir_in | 1.0 | last meaningful line 0.2 h ago (885/885 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 198.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3847860-0-check | ot-rb-3847860-0-check | check | 0.5 | last meaningful line 0.1 h ago (9160/9160 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 2.1 | last meaningful line 2.0 h ago (8/8 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 2.1 | last meaningful line 2.0 h ago (8/8 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_new | 1.9 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-181978-23970 | 181978 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | clk | 1.8 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 1.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3353155-3576 | 3353155 | deck | 0.9 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3364228-6102 | 3364228 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3654473-2932 | 3654473 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-4149288-9290 | 4149288 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 3.5 | last meaningful line 0.2 h ago (2811/2811 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | clever_lumiere | clever_lumiere | bf_front-old | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 2.3 | overflow best 0.1917 last 0.377 rows 274 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-hd_spn_eshim_rx-277091 | hd_spn_eshim_rx | 5_3_fillcell | 0.3 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-hd_turn_b-408957 | hd_turn_b | postcts_gate_TT | 0.2 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-hd_turn_b-533784 | hd_turn_b | postcts_gate_TT | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (503/505 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (12562/12562 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 4.2 | last meaningful line 0.2 h ago (13125/13125 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (1547/1547 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 1.7 | last meaningful line 0.3 h ago (2421/2421 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 198.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-331184-2-final.drc | ot-rb-331184-2-final.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-352027-0-check | ot-rb-352027-0-check | check | 0.2 | last meaningful line 0.0 h ago (3516/3516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-207349-5719 | 207349 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-246493-29418 | 246493 | route | 0.4 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 5.9 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | otc-269582-17823 | 269582 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_new | 4.9 | last meaningful line 0.3 h ago (330/330 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 4.8 | last meaningful line 0.4 h ago (273/273 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-4057369-6208 | 4057369 | route | 0.9 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-432147-17808 | 432147 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-456098-1831 | 456098 | gds | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-545026-30117 | 545026 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 1.7 | last meaningful line 0.2 h ago (884/884 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 7.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 1.40573e+07 last 1.40573e+07 rows 964 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.3 h ago (87/87 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.5 | overflow best 0.3151 last 0.8324 rows 200 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (89/89 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2139284 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 22.9 | last meaningful line 1.8 h ago (95/95 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | loving_mclaren | loving_mclaren | pg_new | 1.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-2233836-0-check | ot-rb-2233836-0-check | check | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2163324-12135 | 2163324 | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2171216-16794 | 2171216 | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | pg_new | 1.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2218328_pg_6964 | so_2218328_pg_6964 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2722924_short_a1c445bd92 | so_2722924_short_a1c445bd92 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_new | 7.9 | last meaningful line 1.2 h ago (885/885 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | ir_new | 1.8 | last meaningful line 0.0 h ago (884/884 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | ir_in | 1.5 | last meaningful line 0.2 h ago (884/884 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 4.8 | drt_violations best 180856 last 180856 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.8 | overflow best 0.3065 last 0.624 rows 150 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-7749 | drcfix-qcm9-1379502 | patch | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | pg_new | 1.8 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | plant_r | 1.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_in | 1.8 | last meaningful line 0.3 h ago (884/884 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | leafreset_cts_1750359 | leafreset_cts_1750359 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1428209-0-check | ot-rb-1428209-0-check | check | 0.4 | last meaningful line 0.1 h ago (7470/7470 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 1.0 | last meaningful line 0.2 h ago (324/324 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1409144-15831 | 1409144 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1481077-26721 | 1481077 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1939341-5504 | 1939341 | pic | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-395190-25687 | 395190 | rr | 1.3 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 1.2 | last meaningful line 0.2 h ago (276/276 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 1.1 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | so_1547496_ff_35143 | so_1547496_ff_35143 | sta | 0.3 | last meaningful line 0.0 h ago (2495/2495 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1547496_tt_35143 | so_1547496_tt_35143 | sta | 0.3 | last meaningful line 0.0 h ago (2549/2549 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | pg_new | 1.7 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_3_place_gp | 1.1 | overflow best 0.2331 last 0.2331 rows 41 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 1.0 | overflow best 0.3339 last 0.3339 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 1.0 | overflow best 0.3094 last 0.3094 rows 31 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-484884 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.9 | overflow best 0.4154 last 0.4303 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (1513/1513 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 100.5 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1052240-2-check_digest | ot-rb-1052240-2-check_digest | check_digest | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-1882801-0-check | ot-rb-1882801-0-check | check | 0.0 | last meaningful line 0.0 h ago (22221/22221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-626206-3-check_gaps | ot-rb-626206-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1447929-21356 | 1447929 | chk | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1895940-30015 | 1895940 | gold.ys | 0.0 | last meaningful line 0.0 h ago (18786/18786 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1914014-15841 | 1914014 | route | 0.0 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 2.4 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 1.3 | last meaningful line 0.2 h ago (273/273 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 1.3 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 1.3 | last meaningful line 0.1 h ago (310/310 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 1.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 1.2 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 1.9 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 4.1 | last meaningful line 0.0 h ago (1756/1756 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1935991-5139 | 1935991 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 11.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-1870037 | dsdv_slice_c1x_C__t1 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-1789971 | dsdv_slice_c1x_C__t7 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-gunit__t1-1296958 | gunit__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | 3_3_place_gp | 1.0 | overflow best 0.3031 last 0.3254 rows 19 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (16623/16623 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 25.7 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.6 | last meaningful line 1.0 h ago (1749/2768 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 198.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1112453-25013 | 1112453 | rr | 0.8 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-1204666-19193 | 1204666 | rr | 0.7 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-1314210-31021 | 1314210 | rr | 0.6 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1386501-18491 | 1386501 | rr | 0.6 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1655330-28527 | 1655330 | rr | 0.3 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1807458-20065 | 1807458 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-801815-12182 | 801815 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-802066-25975 | 802066 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-802493-1137 | 802493 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-802746-23069 | 802746 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1498775_ff_10649 | so_1498775_ff_10649 | sta | 0.5 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 7.44827e+06 last 7.44827e+06 rows 2163 | before-window best 8.52938e+06, window best 7.44827e+06 | PROGRESS: repair_TNS improved 12.7 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 10.0 | last meaningful line 9.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 9.7 | last meaningful line 9.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 9.2 | last meaningful line 9.0 h ago (9/9 lines) | PROGRESS: computing (0.99 cores), quiet 9.02 h < 12 h: silence is not a stall while the CP |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 9.2 | last meaningful line 9.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 8.2 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.02 h < 12 h: silence is not a stall while the CPU w |  |
