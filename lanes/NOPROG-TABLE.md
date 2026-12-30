# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 01:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 151, 'NO-DATA': 10, 'KEEP': 5, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 91.7 | last meaningful line 30.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 39.4 | drt_violations best 813 last 2558 rows 35 | before-window best 814, window best 813 | NO-PROGRESS: drt_violations best 813 vs 814 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.4076 last 0.4076 rows 34 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7779 last 0.7911 rows 17 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.6 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.7638 last 0.7638 rows 27 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.7054 last 0.7054 rows 25 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-56107 | ot_s81sl_leaf__t38 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-624005 | ot_s81sl_leaf__t42 | pregrt_ff_hold | 0.0 | repair_Violations best 127 last 144 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | pregrt_ff_hold | 3.5 | repair_TNS best 855909 last 855909 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 3_3_place_gp | 1.6 | overflow best 0.6082 last 0.6082 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | ot-rb-623989-0-check | ot-rb-623989-0-check | check | 0.1 | last meaningful line 0.0 h ago (811/811 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-233578-22216 | 233578 | chk | 0.3 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2707975-23697 | 2707975 | chk | 1.3 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | chk | 0.9 | last meaningful line 0.4 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3418188-29022 | 3418188 | chk | 0.9 | last meaningful line 0.7 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | chk_plant | 3.2 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_plant | 3.2 | last meaningful line 0.1 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-4144955-30610 | 4144955 | route | 0.5 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-437258-26336 | 437258 | chk | 0.2 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-675668-711 | 675668 | rr | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-675927-18509 | 675927 | rr | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-678165-2195 | 678165 | rr | 0.0 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-683972-5952 | 683972 | rr | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-687177-24289 | 687177 | rr | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-687997-3483 | 687997 | chk | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | pg_new | 2.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.6 | last meaningful line 0.5 h ago (1730/2741 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | ir_in | 1.5 | last meaningful line 0.2 h ago (897/897 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 199.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3847860-2-check_digest | ot-rb-3847860-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 2.6 | last meaningful line 2.5 h ago (8/8 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 2.6 | last meaningful line 2.5 h ago (8/8 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_new | 2.4 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 1.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3353155-3576 | 3353155 | deck | 1.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-3364228-6102 | 3364228 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3654473-2932 | 3654473 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-587084-16174 | 587084 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-856256-27147 | 856256 | rr | 0.1 | last meaningful line 0.0 h ago (9530/9530 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 4.0 | last meaningful line 0.2 h ago (2815/2815 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.6 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.7486 last 0.7643 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-hd_turn_b-869866 | hd_turn_b | postcts_gate_TT | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (503/1512 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-773611 | kv3_hg_v1p4 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | pregrt_ff_hold | 5.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (13181/13181 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (1547/1547 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 2.2 | last meaningful line 0.1 h ago (2430/2430 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 198.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-352027-0-check | ot-rb-352027-0-check | check | 0.7 | last meaningful line 0.1 h ago (3524/3524 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | ot-rb-851595-0-check | ot-rb-851595-0-check | check | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_in | 5.4 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 5.3 | last meaningful line 0.4 h ago (275/275 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-609262-8626 | 609262 | flat | 0.4 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-698652-15286 | 698652 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-810984-15074 | 810984 | flat | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-889652-32233 | 889652 | flat | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-929582-3735 | 929582 | flat | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 2.2 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 8.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 1.36251e+07 last 1.36251e+07 rows 1264 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 1.3 | overflow best 0.2 last 0.2503 rows 217 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.6761 last 0.6838 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.4 | overflow best 0.1878 last 0.1878 rows 177 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.5 | overflow best 0.1985 last 0.1985 rows 350 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | net_load | 2.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2139284 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2613204 | kv3_pv_v3e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 23.4 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_in | 2.0 | last meaningful line 0.2 h ago (897/897 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | ir_new | 2.0 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2896030-22307 | 2896030 | x | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 3.4 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | ir_new | 2.0 | last meaningful line 0.2 h ago (885/885 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | unruffled_einstein | unruffled_einstein | m12 | 0.1 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 8.4 |  | NO-DATA: no log found |  |
| epyc8 | compassionate_bose | compassionate_bose | ir_new | 2.3 | last meaningful line 0.1 h ago (896/896 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | ir_in | 2.0 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 5.3 | drt_violations best 180856 last 180856 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.3 | overflow best 0.1938 last 0.1999 rows 196 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-21149 | drcfix-qcm9-1379502 | chk | 0.5 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-2255250-22297 | drcfix-qcm9-2255250 | fix2 | 0.3 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | ir_new | 2.3 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | kind_shannon | kind_shannon | ir_in | 2.3 | last meaningful line 0.7 h ago (885/885 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | leafreset_cts_2499998 | leafreset_cts_2499998 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | ir_new | 2.2 | last meaningful line 0.1 h ago (897/897 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | ot-rb-1428209-0-check | ot-rb-1428209-0-check | check | 0.9 | last meaningful line 0.1 h ago (7484/7484 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 1.5 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2356815-17562 | 2356815 | chk | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2367950-30218 | 2367950 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 1.7 | last meaningful line 0.2 h ago (282/282 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 1.6 | last meaningful line 0.1 h ago (326/326 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | so_1547496_short_6dce7e14bb | so_1547496_short_6dce7e14bb | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_4_place_resized | 1.6 | last meaningful line 0.1 h ago (459/459 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-484884 | kv3_hg_v1p3__r838481cd7 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (1519/1519 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.1 | last meaningful line -0.0 h ago (40507/40507 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 101.0 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1882801-3-check_digest | ot-rb-1882801-3-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1447929-21356 | 1447929 | chk | 0.9 | last meaningful line 0.7 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2448500-25010 | 2448500 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-2464360-29338 | 2464360 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-2467929-308 | 2467929 | rr | 0.0 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2475250-26283 | 2475250 | rr | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2478239-32435 | 2478239 | rr | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2482802-5107 | 2482802 | rr | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2488026-29468 | 2488026 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-2901952-886 | 2901952 | conn | 2.9 | last meaningful line 2.1 h ago (6/6 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 1.8 | last meaningful line 0.2 h ago (279/279 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 1.8 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 1.8 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 1.7 | last meaningful line 0.1 h ago (326/326 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 1.7 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 2.4 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 4.6 | last meaningful line 0.1 h ago (1768/1768 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | so_2059926_short_8f571eb77e | so_2059926_short_8f571eb77e | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2119152_short_d9fd89fa85 | so_2119152_short_d9fd89fa85 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2078352 | kv3_hg_v1p3__r81da466fe | net_load | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2288343 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (11153/11153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-2546900 | kv3_hg_v1p5 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-2804918 | kv3_hg_v1p6 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 0.9 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 12.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-1870037 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.2 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-1932185 | dsdv_slice_c1x_C__t6 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-1789971 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.2 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | 3_3_place_gp | 1.5 | overflow best 0.0989 last 0.0989 rows 51 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_3_place_gp | 1.6 | overflow best 0.5733 last 0.5733 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (16650/16650 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 199.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1807458-20065 | 1807458 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2042940-8048 | 2042940 | chk | 0.4 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2096463-25401 | 2096463 | rr | 0.3 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2149277-27784 | 2149277 | chk | 0.3 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2186622-5945 | 2186622 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2207765-24799 | 2207765 | chk | 0.2 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2209720-14105 | 2209720 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2219582-21107 | 2219582 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2243099-11634 | 2243099 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2346336-14234 | 2346336 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2388251-25776 | 2388251 | rr | 0.0 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2407802-19014 | 2407802 | gunit_sta | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2410457-32048 | 2410457 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | so_2137523_ff_30214 | so_2137523_ff_30214 | sta | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 7.24292e+06 last 7.24292e+06 rows 2325 | before-window best 8.20522e+06, window best 7.24292e+06 | PROGRESS: repair_TNS improved 11.7 % in window |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 6.4 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 1.8 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 2.9 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 3.1 | grt_overflow best 0 last 9 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 10.5 | last meaningful line 10.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.27 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 10.2 | last meaningful line 10.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.01 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 9.7 | last meaningful line 9.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 9.7 | last meaningful line 9.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
