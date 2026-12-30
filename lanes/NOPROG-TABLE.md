# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 142, 'NO-DATA': 14, 'KEEP': 5, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 91.4 | last meaningful line 30.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 39.1 | drt_violations best 813 last 2558 rows 35 | before-window best 814, window best 813 | NO-PROGRESS: drt_violations best 813 vs 814 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7302 last 0.7302 rows 23 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.334 last 0.334 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8649 last 0.8649 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.4 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.84 last 0.84 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.7546 last 0.7546 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-56107 | ot_s81sl_leaf__t38 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | pregrt_ff_hold | 3.5 | repair_Violations best 41332 last 41335 rows 151 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | pregrt_ff_hold | 3.3 | repair_TNS best 855909 last 855909 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 3_3_place_gp | 1.4 | overflow best 0.3096 last 0.4587 rows 74 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | otc-138570-23175 | 138570 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-233578-22216 | 233578 | gds | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2707975-23697 | 2707975 | chk | 1.0 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2742524-759 | 2742524 | gds | 1.0 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-307781-21629 | 307781 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-308230-29336 | 308230 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | memwatch70 | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3418188-29022 | 3418188 | chk | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | chk_plant | 2.9 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_plant | 2.9 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4144955-30610 | 4144955 | route | 0.2 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-4189250-20602 | 4189250 | gds | 0.2 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4918-1986 | 4918 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_279422_ff_96558 | so_279422_ff_96558 | sta | 0.0 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_279422_tt_96558 | so_279422_tt_96558 | sta | 0.0 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_in | 2.2 | last meaningful line 0.5 h ago (897/897 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.4 | last meaningful line 0.3 h ago (1730/2737 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | ir_in | 1.2 | last meaningful line 0.2 h ago (896/896 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 198.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3847860-0-check | ot-rb-3847860-0-check | check | 0.7 | last meaningful line 0.1 h ago (9168/9168 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 2.3 | last meaningful line 2.3 h ago (8/8 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 2.3 | last meaningful line 2.3 h ago (8/8 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_new | 2.1 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 1.5 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-314746-8571 | 314746 | 8096babd0bb2 | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3353155-3576 | 3353155 | deck | 1.1 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3364228-6102 | 3364228 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3654473-2932 | 3654473 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-453291-29172 | 453291 | rr | 0.1 | last meaningful line 0.0 h ago (9379/9379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-500837-22840 | 500837 | pads | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-587084-16174 | 587084 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 3.8 | last meaningful line 0.2 h ago (2813/2813 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.4 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.5 | overflow best 0.9949 last 0.9949 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-hd_spn_eshim_rx-701573 | hd_spn_eshim_rx | generate_abstract | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 1.8 | last meaningful line 0.3 h ago (503/507 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (12680/12680 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (13155/13155 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (1547/1547 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 1.9 | last meaningful line 0.5 h ago (2422/2422 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 198.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-352027-0-check | ot-rb-352027-0-check | check | 0.5 | last meaningful line 0.1 h ago (3520/3520 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | ot-rb-593767-2-final.drc | ot-rb-593767-2-final.drc | generate_abstract | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-634972-0-check | ot-rb-634972-0-check | check | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-732561-0-digest | ot-rb-732561-0-digest | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-246493-29418 | 246493 | route | 0.6 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 6.2 | last meaningful line 6.0 h ago (9/9 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_in | 5.1 | last meaningful line 0.3 h ago (330/330 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 5.1 | last meaningful line 0.2 h ago (275/275 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-4057369-6208 | 4057369 | route | 1.1 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-432147-17808 | 432147 | shorts | 0.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-609262-8626 | 609262 | gds | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-626854-7400 | 626854 | gds | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-698652-15286 | 698652 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 2.0 | last meaningful line 0.3 h ago (885/885 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 7.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | ckc_w909_ff | ckc_w909_ff | sta | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 1.38429e+07 last 1.38429e+07 rows 1115 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 1.0 | overflow best 0.5498 last 0.9323 rows 88 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9972 last 0.9972 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.1 | overflow best 0.4251 last 0.9892 rows 105 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.2 | overflow best 0.3398 last 0.9892 rows 192 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2139284 | dsdv_slice_c1x_C__t9 | 2_1_floorplan | 0.3 | repair_Viol best 282 last 282 rows 147 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2613204 | kv3_pv_v3e | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 23.2 | last meaningful line 2.1 h ago (95/95 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_in | 1.8 | last meaningful line 0.2 h ago (896/896 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | ir_new | 1.8 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2347172-5769 | 2347172 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | ir_new | 1.8 | last meaningful line 0.1 h ago (885/885 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 8.1 |  | NO-DATA: no log found |  |
| epyc8 | compassionate_bose | compassionate_bose | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | distracted_spence | distracted_spence | ir_in | 1.8 | last meaningful line 0.3 h ago (884/884 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 5.1 | drt_violations best 180856 last 180856 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.0 | overflow best 0.1974 last 0.2889 rows 173 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-21149 | drcfix-qcm9-1379502 | chk | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-2255250-22297 | drcfix-qcm9-2255250 | fix2 | 0.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | ir_new | 2.0 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | chk_in | 2.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_in | 2.0 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | leafreset_cts_2171165 | leafreset_cts_2171165 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | leafreset_cts_2190001 | leafreset_cts_2190001 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1428209-0-check | ot-rb-1428209-0-check | check | 0.7 | last meaningful line 0.0 h ago (7478/7478 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 1.3 | last meaningful line 0.2 h ago (326/326 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1983129-7218 | 1983129 | patch | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2238188-25808 | 2238188 | apply | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 1.4 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 1.4 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_1547496_pg_35143 | so_1547496_pg_35143 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | ir_new | 1.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_3_place_gp | 1.4 | overflow best 0.0997 last 0.0997 rows 51 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 1.3 | overflow best 0.1367 last 0.1367 rows 44 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 1.3 | overflow best 0.0988 last 0.0988 rows 47 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-484884 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 1.1 | overflow best 0.2049 last 0.2049 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (1516/1516 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (196/196 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 100.8 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1882801-1-check | ot-rb-1882801-1-check | check | 0.1 | last meaningful line 0.0 h ago (22347/22347 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1447929-21356 | 1447929 | chk | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1914014-15841 | 1914014 | route | 0.3 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 2.6 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 1.6 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 1.6 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 1.5 | last meaningful line 0.1 h ago (316/316 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 1.5 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 1.5 | last meaningful line 0.2 h ago (271/271 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 2.1 | last meaningful line 2.0 h ago (3/3 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 4.4 | last meaningful line 0.1 h ago (1762/1762 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | so_2059926_tt_26367 | so_2059926_tt_26367 | sta | 0.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2078352 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2288343 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 0.7 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-2406778-4821 | 2406778 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 11.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-1870037 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-1932185 | dsdv_slice_c1x_C__t6 | 2_1_floorplan | 0.2 | repair_Viol best 284 last 284 rows 276 | YOUNG: stage 0.1 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-1789971 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (27553/27553 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | 3_3_place_gp | 1.3 | overflow best 0.2049 last 0.2049 rows 44 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (1845/1845 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 4.2 | last meaningful line 0.3 h ago (16623/16623 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 198.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1386501-18491 | 1386501 | rr | 0.8 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-1807458-20065 | 1807458 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2042940-8048 | 2042940 | chk | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2056345-30153 | 2056345 | chk | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2096463-25401 | 2096463 | rr | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2139077-11274 | 2139077 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2146235-32549 | 2146235 | patch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2149277-27784 | 2149277 | chk | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-801815-12182 | 801815 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-802066-25975 | 802066 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-802493-1137 | 802493 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-802746-23069 | 802746 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 7.35696e+06 last 7.35696e+06 rows 2238 | before-window best 8.37658e+06, window best 7.35696e+06 | PROGRESS: repair_TNS improved 12.2 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 2.7 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-gunit__t1-1296958 | gunit__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.8 | grt_overflow best 0 last 9 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 10.3 | last meaningful line 10.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.02 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 9.9 | last meaningful line 9.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 9.5 | last meaningful line 9.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 9.5 | last meaningful line 9.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 8.5 | last meaningful line 8.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.27 h < 12 h: silence is not a stall while the CPU w |  |
