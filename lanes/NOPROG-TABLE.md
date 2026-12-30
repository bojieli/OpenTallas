# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 03:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 138, 'NO-DATA': 15, 'KEEP': 5, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 92.9 | last meaningful line 30.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 40.6 | drt_violations best 813 last 2558 rows 35 | before-window best 813, window best 2558 | NO-PROGRESS: drt_violations best 2558 vs 813 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 2.2 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.3 | overflow best 0.5542 last 0.9621 rows 90 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.8 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.9 | overflow best 0.4601 last 0.9895 rows 64 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 3.7 | overflow best 0.5935 last 0.9356 rows 144 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-2339545 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 4.1 | last meaningful line 0.0 h ago (861/861 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-624005 | ot_s81sl_leaf__t42 | postcts_gate_TT | 1.3 | last meaningful line 0.0 h ago (442/442 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 5_1_grt | 5.0 | last meaningful line 1.0 h ago (329/1338 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 5_1_grt | 4.8 | repair_Remaining best 68389 last 68389 rows 251 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (9649/9649 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-2374508-25252 | 2374508 | rr | 0.2 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2555696-18788 | 2555696 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2655682-10109 | 2655682 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | chk | 2.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-3418188-29022 | 3418188 | chk | 2.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 2.1 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | beol_in | 4.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_new | 4.4 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-687997-3483 | 687997 | chk | 1.3 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_new | 3.7 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | ir_new | 2.7 | last meaningful line 0.3 h ago (885/885 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 200.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2536311-0-check | ot-rb-2536311-0-check | check | 0.0 | last meaningful line -0.0 h ago (21274/21274 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1145516-18960 | 1145516 | obs | 1.1 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | pnr_prompt | 3.8 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | chk_new | 3.6 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 3.0 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 5.3 | last meaningful line 0.2 h ago (2870/2870 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t7-3288831-1872339 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | 5_2_route | 0.2 | last meaningful line 0.1 h ago (2431/2432 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_4_place_resized | 4.9 | repair_Remaining best 384992 last 384992 rows 323 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 4.0 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 3.3 | last meaningful line 1.8 h ago (503/1524 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-773611 | kv3_hg_v1p4 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_Wo-1642600 | kv3_hub_Wo | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (19652/19652 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | pregrt_ff_hold | 6.2 | repair_TNS best 280819 last 280819 rows 1513 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 6.0 | last meaningful line 0.1 h ago (13713/13713 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 3.8 | last meaningful line 1.8 h ago (1547/1547 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 3.4 | last meaningful line 1.3 h ago (2431/2432 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 199.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1789858-1-check_digest | ot-rb-1789858-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1324070-15288 | 1324070 | route | 0.8 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1931594-3932 | 1931594 | ins2_ffwin | 0.2 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2040845-18289 | 2040845 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2071739-23790 | 2071739 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | beol_new | 6.6 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 6.6 | last meaningful line 0.2 h ago (281/281 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | vigilant_lichterman | vigilant_lichterman | chk_in | 0.4 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 3.5 | last meaningful line 1.8 h ago (885/885 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 9.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 2.5 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.3 | overflow best 0.4434 last 0.9366 rows 176 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 2.6 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-472957 | dsdv_slice_c1x_C__t7 | pregrt_ff_hold | 0.4 | repair_TNS best 1.29159e+07 last 1.29159e+07 rows 64 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.7 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3939351 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-870883 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2613204 | kv3_pv_v3e | 3_3_place_gp | 1.5 | overflow best 0.6263 last 0.6263 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6-947822 | kv3_pv_v6 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3598231 | kv3_pv_v8e | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (644/644 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 24.7 | last meaningful line 1.4 h ago (97/97 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | pg_new | 3.3 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | - | 3.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1017377-21218 | 1017377 | gate_b.ys | 0.1 | last meaningful line 0.1 h ago (128787/128787 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1019338-22454 | 1019338 | gate_b.ys | 0.1 | last meaningful line 0.1 h ago (128787/128787 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1156425-2012 | 1156425 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3325887-20661 | 3325887 | deck | 1.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 4.6 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | chk_new | 3.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_new | 9.6 | last meaningful line 0.5 h ago (896/896 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | chk_in | 3.5 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | ir_in | 3.3 | last meaningful line 0.8 h ago (897/897 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 6.6 | drt_violations best 47910 last 47910 rows 2 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-3067538 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6714 last 0.6714 rows 11 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | drcfix-qcm9-1379502-21149 | drcfix-qcm9-1379502 | chk | 1.7 | last meaningful line 0.1 h ago (322/322 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-2255250-22297 | drcfix-qcm9-2255250 | fix2 | 1.6 | last meaningful line 0.1 h ago (386/386 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | chk_in | 3.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | chk_in | 3.5 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_in | 3.5 | last meaningful line 0.5 h ago (896/896 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 2.8 | last meaningful line 0.2 h ago (336/336 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-2356815-17562 | 2356815 | chk | 1.5 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3638787-24362 | 3638787 | 86c.drc | 0.5 | last meaningful line 0.0 h ago (670/670 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3938958-17019 | 3938958 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3965474-10035 | 3965474 | rr | 0.2 | last meaningful line 0.0 h ago (610/610 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4172659-11256 | 4172659 | rr | 0.0 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 2.9 | last meaningful line 0.2 h ago (335/335 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 2.9 | last meaningful line 0.2 h ago (342/342 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | so_3313836_short_3251a01fda | so_3313836_short_3251a01fda | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3432489 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (101/101 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (1544/1544 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 102.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy_fix2deck | kvfix_kv3_phy_fix2deck | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3006615-22410 | 3006615 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3389528-23953 | 3389528 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3419036-29308 | 3419036 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3579572-12943 | 3579572 | rr | 0.4 | last meaningful line 0.0 h ago (2023/2023 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3610416-8619 | 3610416 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3838359-8019 | 3838359 | wdef | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3872285-12391 | 3872285 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3902620-32113 | 3902620 | patch | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3927181-18702 | 3927181 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 3.1 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 3.6 | last meaningful line 3.5 h ago (3/3 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 5.9 | last meaningful line 0.0 h ago (2055/2055 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3902913 | kv3_hg_v1__r889141819 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-4038416 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-4132969 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1038 last 0.1038 rows 45 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2078352 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (490/506 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-3744307 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.8 | overflow best 0.5264 last 0.5264 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2288343 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (356/356 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-2546900 | kv3_hg_v1p5 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-2804918 | kv3_hg_v1p6 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3650759 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | leafreset_lec2_1036736 | leafreset_lec2_1036736 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-966615-0-check | ot-rb-966615-0-check | check | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1097610-25602 | 1097610 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1189270-9306 | 1189270 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 2.2 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-4016611-25543 | 4016611 | deck | 0.7 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-511957-7231 | 511957 | rr | 0.4 | last meaningful line 0.0 h ago (2074/2074 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-524984-13202 | 524984 | x | 0.3 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-717674-22427 | 717674 | run | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-744284-27467 | 744284 | run | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-797676-28518 | 797676 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-859962-20867 | 859962 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 13.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-2921496 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-3053447 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.2774 last 0.2774 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-2993270 | dsdv_slice_c1x_C__t7 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-3384277 | kv3_hg_v1p2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (11033/11033 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_3_place_gp | 2.9 | overflow best 0.2039 last 0.2039 rows 36 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 5.7 | last meaningful line 0.3 h ago (16686/16686 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | kvfix_v6 | kvfix_v6 | fix | 0.6 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 200.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1807458-20065 | 1807458 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2473064-19199 | 2473064 | deck | 1.2 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-2523277-19772 | 2523277 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-2943882-20947 | 2943882 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2973156-15459 | 2973156 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3109452-175 | 3109452 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3282191-23849 | 3282191 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3494057-3739 | 3494057 | chk | 0.2 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3678172-75 | 3678172 | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv0713a75a-3225327-fit0 | s81col-c3-pv0713a75a-3225327-fit0 | core0 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 6.80847e+06 last 6.80847e+06 rows 2669 | before-window best 7.53469e+06, window best 6.80847e+06 | PROGRESS: repair_TNS improved 9.6 % in window |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.9 | grt_overflow best 0 last 111 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 1.27532e+07 last 1.27532e+07 rows 1884 | before-window best 1.42433e+07, window best 1.27532e+07 | PROGRESS: repair_TNS improved 10.5 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 5.5 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | leafreset_cts_67113 | leafreset_cts_67113 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 11.4 | last meaningful line 11.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 11.0 | last meaningful line 10.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.77 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 11.0 | last meaningful line 10.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.77 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 10.0 | last meaningful line 9.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.77 h < 12 h: silence is not a stall while the CPU w |  |
