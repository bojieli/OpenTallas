# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 00:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 153, 'NO-DATA': 17, 'KEEP': 7, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 90.4 | last meaningful line 30.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 38.1 | drt_violations best 813 last 2558 rows 35 | before-window best 818, window best 813 | NO-PROGRESS: drt_violations best 813 vs 818 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-979574 | dsdv_slice_c1x_C__t10 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (101/101 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-641680 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (561/561 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7007 last 0.7007 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (656/656 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.6 | overflow best 0.4502 last 0.8219 rows 182 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | pregrt_ff_hold | 2.5 | repair_TNS best 910987 last 910987 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | pregrt_ff_hold | 2.3 | repair_TNS best 120806 last 120806 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (1472/1472 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1927552-19260 | 1927552 | rr | 0.5 | last meaningful line 0.1 h ago (536/536 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1946840-28656 | 1946840 | rr | 0.5 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 2.8 | last meaningful line 0.1 h ago (3849/3849 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-2386651-15094 | 2386651 | apply | 0.2 | last meaningful line 0.1 h ago (24/24 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2674750-21041 | 2674750 | w | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2686273-26268 | 2686273 | plan | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-2707975-23697 | 2707975 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721877-7125 | 2721877 | rr | 0.0 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2742524-759 | 2742524 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2755721-14649 | 2755721 | gds | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2779592-26724 | 2779592 | route | 0.0 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2779749-32716 | 2779749 | patch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2786477-17109 | 2786477 | patch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2788769-30434 | 2788769 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_new | 1.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_new | 1.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_in | 1.2 | last meaningful line 0.2 h ago (884/884 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 3_4_place_resized | 3.5 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 3_5_place_dp | 3.7 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_5_place_dp | 3.8 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.7 | last meaningful line 0.3 h ago (215/215 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | pg_in | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 197.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 1.3 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 1.3 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_in | 1.1 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | base | 1.1 | last meaningful line 1.0 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2161110-23372 | 2161110 | clk | 0.9 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2715016-11077 | 2715016 | chk | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2745545-9117 | 2745545 | chk | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3202101-3511 | 3202101 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3353155-3576 | 3353155 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3364228-6102 | 3364228 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3502675-21297 | 3502675 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 2.5 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 2.8 | last meaningful line 0.1 h ago (2805/2805 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.7827 last 0.7832 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (1498/1575 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.5 | overflow best 0.327 last 0.9937 rows 27 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-hd_turn_a-3834877 | hd_turn_a | 5_2_route | 0.4 | last meaningful line 0.0 h ago (239/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (12410/12410 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (13033/13033 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (1523/1523 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (2196/2196 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 197.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 2.5 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 5.2 | last meaningful line 5.0 h ago (9/9 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-3145715-21031 | 3145715 | clk | 1.1 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_in | 4.1 | last meaningful line 0.2 h ago (326/326 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 4.1 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-3673179-22549 | 3673179 | gds | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3722109-8067 | 3722109 | shorts | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3730320-18018 | 3730320 | gds | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3859563-25 | 3859563 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3865904-24226 | 3865904 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3907930-7916 | 3907930 | route | 0.3 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4057369-6208 | 4057369 | route | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4076433-4788 | 4076433 | cf | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4082341-15640 | 4082341 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4161151-2345 | 4161151 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-4172941-28586 | 4172941 | cf | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4173813-17014 | 4173813 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | admiring_blackwell | admiring_blackwell | pg_in | 1.0 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 6.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 0.8 | repair_TNS best 1.47119e+07 last 1.47119e+07 rows 495 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7879 last 0.7879 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7852 last 0.7897 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-778193 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 22.2 | last meaningful line 1.1 h ago (95/95 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_in | 0.8 | last meaningful line 0.0 h ago (884/884 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | ir_in | 0.8 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1018396-25336 | 1018396 | deck | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1043030-18117 | 1043030 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1043368-8171 | 1043368 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-982008-9843 | 982008 | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | m8w | 2.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | relaxed_hoover | relaxed_hoover | ir_in | 0.8 | last meaningful line 0.1 h ago (896/896 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_2722924_short_a1c445bd92 | so_2722924_short_a1c445bd92 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_new | 7.1 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | ir_in | 1.0 | last meaningful line 0.2 h ago (896/896 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_in | 0.8 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 4.1 | last meaningful line 0.4 h ago (371/372 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.7 | overflow best 0.4892 last 0.4892 rows 182 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.0 | last meaningful line 0.3 h ago (103/103 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 2.8 | last meaningful line 0.0 h ago (3993/3993 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | ir_in | 1.0 | last meaningful line 0.2 h ago (87/87 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | pg_new | 1.0 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-4126405-0-check | ot-rb-4126405-0-check | check | 0.9 | last meaningful line 0.1 h ago (11314/11314 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 0.3 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1049779-24656 | 1049779 | pads | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2865908-21694 | 2865908 | chk | 2.0 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 1.9 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-395190-25687 | 395190 | rr | 0.6 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-416861-2622 | 416861 | det | 0.6 | last meaningful line 0.5 h ago (233/233 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-4186869-3628 | 4186869 | base | 0.9 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-488453-16323 | 488453 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 0.4 | last meaningful line 0.1 h ago (266/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 0.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | ir_in | 0.9 | last meaningful line 0.2 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4975 last 0.5092 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6054 last 0.6721 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.3 | overflow best 0.5928 last 0.6528 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-484884 | kv3_hg_v1p3__r838481cd7 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.6879 last 0.6879 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.9 | last meaningful line 0.3 h ago (111/111 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 99.8 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | run | 0.7 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | ot-rb-611547-0-check | ot-rb-611547-0-check | check | 0.1 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-626206-0-check | ot-rb-626206-0-check | check | 0.1 | last meaningful line 0.0 h ago (6431/6431 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-764962-0-check | ot-rb-764962-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-185592-546 | 185592 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 1.6 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 0.6 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 0.6 | last meaningful line 0.2 h ago (260/260 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4028461-9779 | 4028461 | rr | 0.6 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 0.5 | last meaningful line 0.2 h ago (253/253 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 0.5 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 0.5 | last meaningful line 0.2 h ago (259/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-432248-27382 | 432248 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-680187-19062 | 680187 | lec | 0.1 | LEC last write 0.1 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | otc-703944-32250 | 703944 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-726484-20882 | 726484 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-758476-15760 | 758476 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-766617-19974 | 766617 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-773301-14121 | 773301 | gate.ys | 0.0 | last meaningful line 0.0 h ago (8227/8227 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-786998-15709 | 786998 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-797077-18283 | 797077 | gold.ys | 0.0 | last meaningful line -0.0 h ago (4626/4626 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-3825432-293542 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 1.1 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 3.4 | last meaningful line 0.1 h ago (1694/1694 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | so_783904_ff_98506 | so_783904_ff_98506 | sta | 0.0 | last meaningful line -0.0 h ago (2228/2228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_783904_tt_98506 | so_783904_tt_98506 | sta | 0.0 | last meaningful line -0.0 h ago (2228/2228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 10.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-973870 | dsdv_slice_c1x_C__t1 | rtl_lint | 0.2 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-1025200 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-977479 | dsdv_slice_c1x_C__t7 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 0.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.4996 last 0.5987 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4744 last 0.4744 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (16551/16551 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 24.9 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 1.8 | last meaningful line 0.3 h ago (1749/2756 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 197.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1112453-25013 | 1112453 | rr | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1185573-18632 | 1185573 | pg1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-801815-12182 | 801815 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-802066-25975 | 802066 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-802493-1137 | 802493 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-802746-23069 | 802746 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_734079_ff_32495 | so_734079_ff_32495 | sta | 0.4 | last meaningful line 0.0 h ago (1298/1298 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_803419_short_6ef6d4f2b1 | so_803419_short_6ef6d4f2b1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2776568-8712 | 2776568 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-915711-24010 | 915711 | lb_997_997 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-915873-774 | 915873 | lb_997_997 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-917668-18323 | 917668 | lb_997_997 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-917882-1560 | 917882 | lb_997_997 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 7.75263e+06 last 7.75263e+06 rows 1908 | before-window best 8.97286e+06, window best 7.75263e+06 | PROGRESS: repair_TNS improved 13.6 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 9.3 | last meaningful line 9.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 8.9 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 8.5 | last meaningful line 8.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 8.5 | last meaningful line 8.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 7.5 | last meaningful line 7.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.27 h < 12 h: silence is not a stall while the CPU w |  |
