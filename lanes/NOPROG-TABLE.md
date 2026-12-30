# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'NO-DATA': 20, 'YOUNG': 129, 'KEEP': 5, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 89.7 | last meaningful line 30.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-979574 | dsdv_slice_c1x_C__t10 | selrange | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3794917 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.2 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-641680 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.334 last 0.334 rows 37 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3641343 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.2 h ago (99/99 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6484 last 0.6484 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (60/60 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-2750465 | ot_s81sl_leaf__t38 | pregrt_ff_hold | 1.7 | repair_TNS best 561756 last 561756 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8753/8753 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 4_1_cts | 1.5 | repair_Viol best 3714 last 3714 rows 606 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | t | 2.5 | last meaningful line 0.0 h ago (1317/1317 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-1366164-19390 | 1366164 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1444119-25078 | 1444119 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1446140-6586 | 1446140 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1466316-16802 | 1466316 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1478663-17726 | 1478663 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 2.0 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_in | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_in | 1.2 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | ap-ageom-dies81-t55-dump-2371105 | ap-ageom-dies81-t55-dump | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | pg_in | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 3_3_place_gp | 3.0 | overflow best 0.2008 last 0.2008 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 3.0 | overflow best 0.3117 last 0.353 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 3_2_place_iop | 2.7 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 3_3_place_gp | 2.9 | overflow best 0.2818 last 0.2866 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_3_place_gp | 3.0 | overflow best 0.2932 last 0.2932 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_2_place_iop | 2.9 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 19.4 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 197.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1417607-22723 | 1417607 | deck-rr | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1425067-98 | 1425067 | face_prompt | 0.6 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1431420-23697 | 1431420 | face_prompt | 0.6 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | p_in | 0.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1773409-2573 | 1773409 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1836133-26417 | 1836133 | patch | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1845865-20178 | 1845865 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1856249-26180 | 1856249 | w | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1898726-4760 | 1898726 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1929114-26980 | 1929114 | loc.otrun | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2018906-11949 | 2018906 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2030539-14238 | 2030539 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2083077-4404 | 2083077 | add | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2161110-23372 | 2161110 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2203539-5893 | 2203539 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2225278-9890 | 2225278 | patch | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2259362-22609 | 2259362 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2329383-12731 | 2329383 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2331803-9666 | 2331803 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2350048-5127 | 2350048 | gold.ys | 0.0 | last meaningful line 0.0 h ago (9379/9379 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 2.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 1.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 2.0 | last meaningful line 0.6 h ago (2416/2416 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.6 | overflow best 0.2931 last 0.7542 rows 208 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (445/1452 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg-3451527 | kv3_hg | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (12309/12309 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (12954/12955 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 196.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 1.8 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 4.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-3042440-20059 | 3042440 | base | 0.5 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3145715-21031 | 3145715 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3196538-14334 | 3196538 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3287694-24050 | 3287694 | gds | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3291043-17462 | 3291043 | gds | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3421725-5787 | 3421725 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3450506-5465 | 3450506 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3452405-3576 | 3452405 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3454689-24993 | 3454689 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3470855-23969 | 3470855 | pads | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3486670-12309 | 3486670 | pic | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3490047-10511 | 3490047 | gds | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_in | 3.4 | last meaningful line 0.2 h ago (322/322 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 3.3 | last meaningful line 0.3 h ago (267/267 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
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
| epyc8 | compassionate_bose | compassionate_bose | pg_in | 0.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 3.3 | last meaningful line 0.1 h ago (365/366 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.4295 last 0.4295 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t31-2668342 | ot_s81sl_leaf__t31 | 3_4_place_resized | 1.4 | repair_Remaining best 7562 last 7562 rows 100 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 2.1 | last meaningful line 0.0 h ago (3245/3245 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | pg_in | 0.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | pg_in | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | pg_in | 0.3 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-4126405-0-check | ot-rb-4126405-0-check | check | 0.1 | last meaningful line 0.0 h ago (11289/11289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2865908-21694 | 2865908 | chk | 1.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 1.1 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3894570-21342 | 3894570 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3896189-10702 | 3896189 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-4009595-32074 | 4009595 | deck | 0.2 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4032325-20987 | 4032325 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-4083875-7136 | 4083875 | deck | 0.2 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4108605-9767 | 4108605 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4186869-3628 | 4186869 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3708601_short_f9a844c6fa | so_3708601_short_f9a844c6fa | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3818077_short_fe0ee74f2c | so_3818077_short_fe0ee74f2c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | pg_in | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ap-ageom-dies81-t62-dump-3782670 | ap-ageom-dies81-t62-dump | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ap-ageom-dies81-t65-dump-3787185 | ap-ageom-dies81-t65-dump | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3573329 | svc_lo_dsdv_svc_rs__t5 | KIT_ADVISORY | 0.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3605335 | svc_lo_dsdv_svc_rs_w__t1 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 99.0 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy | kvfix_kv3_phy | chk | 0.8 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy-ot8 | kvfix_kv3_phy-ot8 | chk | 0.8 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy-ot8_early | kvfix_kv3_phy-ot8_early | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy_early | kvfix_kv3_phy_early | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-3519323-0-check | ot-rb-3519323-0-check | check | 0.2 | last meaningful line 0.0 h ago (6449/6449 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-3519333-0-check | ot-rb-3519333-0-check | check | 0.2 | last meaningful line 0.0 h ago (6449/6449 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2901952-886 | 2901952 | conn | 0.9 | last meaningful line 0.4 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3705324-23706 | 3705324 | pads | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3719209-8419 | 3719209 | apply | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3720706-14118 | 3720706 | route | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3726224-29046 | 3726224 | cmake_build | 0.1 | last meaningful line -0.0 h ago (19362/19362 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3761198-29097 | 3761198 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3789943-14959 | 3789943 | add | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872-ins | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 2.6 | last meaningful line 0.1 h ago (1686/1686 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | otc-3618869-2278 | 3618869 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3656255-8579 | 3656255 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3693689-28375 | 3693689 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3753731-27741 | 3753731 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 10.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 4.1 | last meaningful line 0.2 h ago (147/147 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (16523/16523 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 24.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1630/1630 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 197.2 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-3732323 | s2eco-sle_su_l1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-35464 | s2eco-dp_col_h10_r1__t1 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-47569 | s2eco-dp_col_h10_r1__t1 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3242906 | s2eco-dp_col_h10_r1__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-338572-18919 | 338572 | check | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-340087-840 | 340087 | check | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 8.20522e+06 last 8.20522e+06 rows 1556 | before-window best 9.46325e+06, window best 8.20522e+06 | PROGRESS: repair_TNS improved 13.3 % in window |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 37.4 | drt_violations best 813 last 5406 rows 34 | before-window best 818, window best 813 | PROGRESS: drt_violations: falling inside the active iteration (5406 -> 2558) |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 8.5 | last meaningful line 8.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 8.2 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
