# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 143, 'NO-DATA': 17, 'KEEP': 7, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 90.9 | last meaningful line 30.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 38.6 | drt_violations best 813 last 2558 rows 35 | before-window best 814, window best 813 | NO-PROGRESS: drt_violations best 813 vs 814 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8722 last 0.8722 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7994 last 0.7994 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.459 last 0.459 rows 32 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.7 | overflow best 0.4742 last 0.8538 rows 216 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 2.1 | overflow best 0.2711 last 0.4993 rows 246 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | pregrt_ff_hold | 3.0 | repair_Violations best 53017 last 53017 rows 14 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | pregrt_ff_hold | 2.8 | repair_TNS best 855909 last 855909 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 3_3_place_gp | 0.9 | overflow best 0.5521 last 0.5521 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | otc-2707975-23697 | 2707975 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-2742524-759 | 2742524 | flat | 0.5 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2959165-17757 | 2959165 | rr | 0.4 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2978992-24832 | 2978992 | flat | 0.4 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3003542-15966 | 3003542 | rr | 0.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3093383-2703 | 3093383 | rr | 0.3 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3111627-17339 | 3111627 | route | 0.3 | last meaningful line 0.1 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3145280-8689 | 3145280 | rr | 0.3 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3242613-16026 | 3242613 | rr | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3253653-13763 | 3253653 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | memwatch70 | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3418188-29022 | 3418188 | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3450869-29789 | 3450869 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3454499-13357 | 3454499 | route | 0.1 | last meaningful line 0.0 h ago (351/351 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3460482-23100 | 3460482 | flat | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3600384-29866 | 3600384 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3604721-21275 | 3604721 | vc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3609168-27675 | 3609168 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_new | 2.4 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_in | 2.4 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_in | 1.7 | last meaningful line 0.1 h ago (896/896 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | ir_in | 0.7 | last meaningful line 0.1 h ago (884/884 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 198.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3847860-0-check | ot-rb-3847860-0-check | check | 0.2 | last meaningful line 0.0 h ago (9154/9154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 1.8 | last meaningful line 1.8 h ago (8/8 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 1.8 | last meaningful line 1.8 h ago (8/8 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_new | 1.6 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | base | 1.6 | last meaningful line 1.5 h ago (36/36 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3353155-3576 | 3353155 | deck | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3364228-6102 | 3364228 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3654473-2932 | 3654473 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3665512-26343 | 3665512 | chk | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-4112010-30761 | 4112010 | obs | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4128076-19595 | 4128076 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 3.3 | last meaningful line 0.2 h ago (2809/2809 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.3142 last 0.3142 rows 38 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 2.0 | overflow best 0.1917 last 0.7736 rows 213 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-hd_spn_eshim_rx-277091 | hd_spn_eshim_rx | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (381/381 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (12468/12468 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (13116/13116 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (1529/1529 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 1.4 | last meaningful line 0.0 h ago (2421/2421 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 197.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-131517-14552 | 131517 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 3.0 | last meaningful line 1.3 h ago (76/76 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-201542-4564 | 201542 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-207349-5719 | 207349 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-246493-29418 | 246493 | route | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-269178-29668 | 269178 | cf | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-269582-17823 | 269582 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_in | 4.6 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 4.6 | last meaningful line 0.2 h ago (273/273 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-3673179-22549 | 3673179 | gds | 1.1 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3907930-7916 | 3907930 | route | 0.8 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-4057369-6208 | 4057369 | route | 0.6 | last meaningful line 0.1 h ago (236/236 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-45916-604 | 45916 | shorts | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_331184_ff_8990 | so_331184_ff_8990 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | so_331184_tt_8990 | so_331184_tt_8990 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 1.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-1531324-1087749 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 7.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 1.42445e+07 last 1.42445e+07 rows 821 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.3 | overflow best 0.4485 last 0.9895 rows 80 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 1.1 | repair_Violations best 11 last 11 rows 14 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 22.7 | last meaningful line 1.6 h ago (95/95 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_in | 1.3 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | pg_new | 1.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | ir_in | 1.3 | last meaningful line 0.5 h ago (897/897 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_2722924_short_a1c445bd92 | so_2722924_short_a1c445bd92 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_new | 7.6 | last meaningful line 1.0 h ago (885/885 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | pg_new | 1.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_in | 1.3 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 4.6 | drt_violations best 180856 last 180856 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_4_place_resized | 2.2 | repair_Remaining best 103172 last 103172 rows 562 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.5 | overflow best 0.52 last 0.9891 rows 90 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 3.3 | last meaningful line 0.0 h ago (4347/4347 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | pg_new | 1.5 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | ir_new | 1.5 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_in | 1.5 | last meaningful line 0.2 h ago (884/884 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | leafreset_cts_1488871 | leafreset_cts_1488871 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | pg_new | 1.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ot-rb-1428209-0-check | ot-rb-1428209-0-check | check | 0.2 | last meaningful line 0.0 h ago (7459/7459 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 0.8 | last meaningful line 0.2 h ago (322/322 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1409144-15831 | 1409144 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1481077-26721 | 1481077 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-395190-25687 | 395190 | rr | 1.1 | last meaningful line 0.1 h ago (324/324 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-4186869-3628 | 4186869 | clk | 1.4 | last meaningful line 0.0 h ago (861/861 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 0.9 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 0.9 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_1547496_ff_35143 | so_1547496_ff_35143 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1547496_tt_35143 | so_1547496_tt_35143 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_3_place_gp | 0.9 | overflow best 0.2895 last 0.2895 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 0.8 | overflow best 0.5509 last 0.5509 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 0.8 | overflow best 0.5031 last 0.5031 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-484884 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1511/1511 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.4 | last meaningful line 0.8 h ago (111/111 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 100.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_chkin | kvfix_chkin | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1052240-0-check | ot-rb-1052240-0-check | check | 0.3 | last meaningful line 0.1 h ago (6451/6451 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-1508639-1-check_digest | ot-rb-1508639-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-626206-0-check | ot-rb-626206-0-check | check | 0.6 | last meaningful line 0.0 h ago (6457/6457 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1312398-24554 | 1312398 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1447929-21356 | 1447929 | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 2.1 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 1.1 | last meaningful line 0.2 h ago (271/271 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 1.1 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 1.0 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 1.0 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 1.0 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 1.6 | last meaningful line 1.5 h ago (3/3 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 3.9 | last meaningful line 0.2 h ago (1698/1698 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 11.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-973870 | dsdv_slice_c1x_C__t1 | 1_2_yosys | 0.7 | last meaningful line 0.1 h ago (460/460 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-1025200 | dsdv_slice_c1x_C__t6 | 1_2_yosys | 0.6 | last meaningful line 0.1 h ago (474/474 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | 3_3_place_gp | 0.8 | overflow best 0.4293 last 0.4293 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 3.7 | last meaningful line 0.5 h ago (16551/16551 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 25.4 | last meaningful line 1.5 h ago (10/10 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (1749/2762 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 198.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1112453-25013 | 1112453 | rr | 0.6 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1204666-19193 | 1204666 | rr | 0.5 | last meaningful line 0.1 h ago (264/264 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1314210-31021 | 1314210 | rr | 0.4 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1386501-18491 | 1386501 | rr | 0.3 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1655330-28527 | 1655330 | rr | 0.1 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-801815-12182 | 801815 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-802066-25975 | 802066 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-802493-1137 | 802493 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-802746-23069 | 802746 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1498775_ff_10649 | so_1498775_ff_10649 | sta | 0.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-915711-24010 | 915711 | lb_997_997 | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-915873-774 | 915873 | lb_997_997 | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-917668-18323 | 917668 | lb_997_997 | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-917882-1560 | 917882 | lb_997_997 | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 7.53469e+06 last 7.53469e+06 rows 2087 | before-window best 8.6608e+06, window best 7.53469e+06 | PROGRESS: repair_TNS improved 13.0 % in window |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-gunit__t1-1296958 | gunit__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 9.8 | last meaningful line 9.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 9.4 | last meaningful line 9.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 9.0 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 9.0 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 8.0 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.77 h < 12 h: silence is not a stall while the CPU w |  |
