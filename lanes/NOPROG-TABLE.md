# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 148, 'NO-DATA': 13, 'KEEP': 7, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 90.7 | last meaningful line 30.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 38.4 | drt_violations best 813 last 2558 rows 35 | before-window best 814, window best 813 | NO-PROGRESS: drt_violations best 813 vs 814 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.672 last 0.6842 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.4 | overflow best 0.5935 last 0.926 rows 153 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.8 | overflow best 0.4502 last 0.7641 rows 190 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | pregrt_ff_hold | 2.7 | repair_TNS best 910987 last 910987 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | pregrt_ff_hold | 2.5 | repair_TNS best 855909 last 855909 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2686273-26268 | 2686273 | plan | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | otc-2707975-23697 | 2707975 | chk | 0.3 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2742524-759 | 2742524 | gds | 0.3 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2902277-22036 | 2902277 | chk | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2930197-7495 | 2930197 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2941039-18705 | 2941039 | memwatch70 | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2959165-17757 | 2959165 | rr | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2965004-5882 | 2965004 | chk | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2967020-20170 | 2967020 | chk | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2978992-24832 | 2978992 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3003542-15966 | 3003542 | rr | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3027297-22605 | 3027297 | patch | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3042430-17213 | 3042430 | patch | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3083635-10535 | 3083635 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3093383-2703 | 3093383 | rr | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3095932-8110 | 3095932 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3111627-17339 | 3111627 | route | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3117676-5928 | 3117676 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3145280-8689 | 3145280 | rr | 0.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3162666-16051 | 3162666 | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_new | 2.2 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_new | 2.2 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_in | 1.4 | last meaningful line 0.2 h ago (885/885 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.9 | last meaningful line 0.5 h ago (215/215 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | pg_in | 0.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 198.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 1.6 | last meaningful line 1.5 h ago (8/8 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 1.6 | last meaningful line 1.5 h ago (8/8 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_in | 1.4 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | base | 1.3 | last meaningful line 1.3 h ago (36/36 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2780794-11495 | 2780794 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3353155-3576 | 3353155 | deck | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3364228-6102 | 3364228 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3654473-2932 | 3654473 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3665512-26343 | 3665512 | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3709796-22277 | 3709796 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-3820225-17829 | 3820225 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 2.8 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 3.0 | last meaningful line 0.1 h ago (2807/2807 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.7535 last 0.7535 rows 25 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (1578/1584 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.8 | overflow best 0.1917 last 0.9937 rows 125 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_turn_a-3834877 | hd_turn_a | 5_2_route | 0.6 | drt_violations best 5069 last 5069 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (12436/12436 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (13089/13089 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1526/1526 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (2202/2202 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 197.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-131517-14552 | 131517 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 2.8 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 5.4 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_in | 4.4 | last meaningful line 0.4 h ago (326/326 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 4.3 | last meaningful line 0.3 h ago (271/271 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-3673179-22549 | 3673179 | gds | 0.8 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3730320-18018 | 3730320 | gds | 0.8 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3907930-7916 | 3907930 | route | 0.6 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-4057369-6208 | 4057369 | route | 0.4 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-4082341-15640 | 4082341 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-45266-5142 | 45266 | pads | 0.2 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-45916-604 | 45916 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | pg_in | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-1531324-1087749 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | dump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 7.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 1.0 | repair_TNS best 1.44787e+07 last 1.44787e+07 rows 659 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6484 last 0.6484 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3381 last 0.3381 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2993 last 0.2993 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-778193 | dsdv_slice_c1x_C__t9 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (499/499 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 22.4 | last meaningful line 1.3 h ago (95/95 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_in | 1.0 | last meaningful line 0.3 h ago (885/885 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | ir_in | 1.0 | last meaningful line 0.3 h ago (88/88 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1418194-9213 | 1418194 | rr | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1440357-4731 | 1440357 | chk | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | ir_in | 1.0 | last meaningful line 0.3 h ago (897/897 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_2722924_short_a1c445bd92 | so_2722924_short_a1c445bd92 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_new | 7.4 | last meaningful line 0.7 h ago (885/885 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | pg_new | 1.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_in | 1.0 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 4.3 | drt_violations best 180856 last 180856 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 1.9 | overflow best 0.1929 last 0.1987 rows 258 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.3 | overflow best 0.6354 last 0.9891 rows 12 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 3.1 | last meaningful line 0.0 h ago (4163/4163 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | ir_in | 1.3 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | ir_new | 1.3 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | pg_in | 1.3 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-755920-0-check | ot-rb-755920-0-check | check | 0.5 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1248306-23120 | 1248306 | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1305754-11225 | 1305754 | apply | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1344107-10362 | 1344107 | check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 2.1 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-395190-25687 | 395190 | rr | 0.8 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-416861-2622 | 416861 | det | 0.8 | last meaningful line 0.7 h ago (233/233 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-4186869-3628 | 4186869 | base | 1.1 | last meaningful line 1.0 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 0.7 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 0.6 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | ir_in | 1.2 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-61493 | kv3_hg_v1__r889141819 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-176039 | kv3_hg_v1__r88f4bfb40 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.166 last 0.166 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-182144 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1619 last 0.1619 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-484884 | kv3_hg_v1p3__r838481cd7 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4819 last 0.4819 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (1292/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.1 | last meaningful line 0.5 h ago (111/111 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 100.0 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_chkin | kvfix_chkin | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_fix2 | kvfix_kv3_phy_fix2 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1052240-0-check | ot-rb-1052240-0-check | check | 0.1 | last meaningful line 0.0 h ago (6439/6439 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-626206-0-check | ot-rb-626206-0-check | check | 0.3 | last meaningful line 0.0 h ago (6447/6447 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1045250-5407 | 1045250 | patch | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1225302-20650 | 1225302 | route_binding.5947f517c8c9a196.router | 0.0 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1225948-20302 | 1225948 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-1226163-16553 | 1226163 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1228198-4616 | 1228198 | route_binding.e024ae8053d58df2.router | 0.0 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 1.9 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-4019783-1576 | 4019783 | rr | 0.8 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-4023424-29800 | 4023424 | rr | 0.8 | last meaningful line 0.1 h ago (266/266 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-4103486-28958 | 4103486 | rr | 0.8 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-4117100-28002 | 4117100 | rr | 0.7 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4162362-12985 | 4162362 | rr | 0.7 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-432248-27382 | 432248 | deck | 0.4 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 1.4 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 3.6 | last meaningful line 0.2 h ago (1696/1696 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 11.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-973870 | dsdv_slice_c1x_C__t1 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-1025200 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-977479 | dsdv_slice_c1x_C__t7 | port_bind | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-gunit__t1-1296958 | gunit__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5792/5792 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-850741 | kv3_hg_v1p2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1216 last 0.1216 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 3.5 | last meaningful line 0.3 h ago (16551/16551 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 25.2 | last meaningful line 1.2 h ago (10/10 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (1749/2758 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 198.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1112453-25013 | 1112453 | rr | 0.3 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1204666-19193 | 1204666 | rr | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1314210-31021 | 1314210 | rr | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1386501-18491 | 1386501 | rr | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-801815-12182 | 801815 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-802066-25975 | 802066 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-802493-1137 | 802493 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-802746-23069 | 802746 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-915711-24010 | 915711 | lb_997_997 | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-915873-774 | 915873 | lb_997_997 | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-917668-18323 | 917668 | lb_997_997 | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-917882-1560 | 917882 | lb_997_997 | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 7.64023e+06 last 7.64023e+06 rows 2002 | before-window best 8.8233e+06, window best 7.64023e+06 | PROGRESS: repair_TNS improved 13.4 % in window |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3673119 | dsdv_slice_c1x_C__t6 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-4122051 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3441090 | dsdv_slice_c1x_C__t8 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 9.5 | last meaningful line 9.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 9.2 | last meaningful line 9.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
