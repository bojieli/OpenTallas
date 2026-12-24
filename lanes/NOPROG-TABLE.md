# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 174, 'NO-DATA': 56, 'KEEP': 8, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 11.6 | grt rounds 15 overflow 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 -> 13:10797 -> 14:10095 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-701153 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8092 last 0.8159 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-782548 | dsdv_slice_c3x_C__t1 | port_bind | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-529995 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.0 | last meaningful line 0.5 h ago (1030/1030 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2675746 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.5 | repair_Viol best 4027 last 4027 rows 563 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1491102 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.3 | overflow best 0.6876 last 0.6876 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | ot-rb-565515-0-check | ot-rb-565515-0-check | check | 2.0 | last meaningful line 0.1 h ago (664499/664499 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-1192443-4405 | 1192443 | route | 1.6 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-1439264-5141 | 1439264 | route | 1.4 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2860010-15365 | 2860010 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3120087-11672 | 3120087 | run | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3288954-31897 | 3288954 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3311151-24176 | 3311151 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3319383-25337 | 3319383 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3352031-1099 | 3352031 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3577460-2678 | 3577460 | route | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3594792-18574 | 3594792 | route | 0.0 | last meaningful line -0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_8410e8e09c | seamrev_8410e8e09c | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_e9f7e1739b | seamrev_e9f7e1739b | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 21.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 21.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3316267_ff_1221 | so_3316267_ff_1221 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3316267_tt_1221 | so_3316267_tt_1221 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 2.3 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 2.3 | last meaningful line 0.0 h ago (897/897 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dreamy_heisenberg | dreamy_heisenberg | rip | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 60.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 1.6 | last meaningful line 0.5 h ago (835619/835619 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | ot-rb-2201577-0-check | ot-rb-2201577-0-check | check | 0.9 | last meaningful line 0.1 h ago (12357/12357 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | ot-rb-2600424-1-check_digest | ot-rb-2600424-1-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-3-check_gaps | ot-rb-3031144-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | def | 4.4 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2291931-17913 | 2291931 | route | 0.8 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2861886-20781 | 2861886 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-2873382-28359 | 2873382 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3072118-10760 | 3072118 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3240067-24031 | 3240067 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3247713-14291 | 3247713 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3323881-21545 | 3323881 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3333789-25405 | 3333789 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3347832-6488 | 3347832 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3433805-7183 | 3433805 | check | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3435118-4762 | 3435118 | check | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 5.2 | last meaningful line 0.2 h ago (1510/1510 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | clip2 | 3.1 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_1537028_ff_46130 | so_1537028_ff_46130 | sta | 1.3 | last meaningful line 0.2 h ago (110815/110815 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_1537028_tt_46130 | so_1537028_tt_46130 | sta | 1.3 | last meaningful line 0.2 h ago (110866/110866 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_2334567_ff_54722 | so_2334567_ff_54722 | sta | 0.8 | last meaningful line 0.2 h ago (55348/55348 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2334567_tt_54722 | so_2334567_tt_54722 | sta | 0.8 | last meaningful line 0.2 h ago (55367/55367 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2335635_ff_84879 | so_2335635_ff_84879 | sta | 0.8 | last meaningful line 0.1 h ago (1309/1309 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2335635_tt_84879 | so_2335635_tt_84879 | sta | 0.8 | last meaningful line 0.1 h ago (1315/1315 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2555147_ff_96939 | so_2555147_ff_96939 | sta | 0.5 | last meaningful line 0.1 h ago (52518/52518 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2555147_tt_96939 | so_2555147_tt_96939 | sta | 0.5 | last meaningful line 0.1 h ago (52530/52530 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2738658_tt_97355 | so_2738658_tt_97355 | sta | 0.5 | last meaningful line 0.2 h ago (42917/42917 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_829598_ff_67093 | so_829598_ff_67093 | sta | 1.8 | last meaningful line 0.3 h ago (6543/6543 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | so_829598_tt_67093 | so_829598_tt_67093 | sta | 1.8 | last meaningful line 0.3 h ago (6597/6597 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 4.9 | last meaningful line 0.2 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 5.5 | overflow best 0.2419 last 0.4327 rows 111 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.8 h ago (130/130 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 6_report | 16.7 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | tt_setup_repair | 5.7 | repair_Viol best 26 last 26 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-hd_lep0N-976371 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (10186/10187 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-321155 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.7511 last 0.7511 rows 24 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | stage1 | 31.3 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.0 | last meaningful line 0.5 h ago (1398/1398 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 60.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1054386-5905 | 1054386 | route | 0.6 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1182509-26953 | 1182509 | check | 0.5 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1186936-18544 | 1186936 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1212774-3134 | 1212774 | route | 0.4 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1287796-32007 | 1287796 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1409724-18190 | 1409724 | check | 0.2 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1426708-27023 | 1426708 | macros_only_1 | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-1524436-31243 | 1524436 | stage1 | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1538108-26404 | 1538108 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1568025-15150 | 1568025 | mk | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1575860-302 | 1575860 | mk | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | deck_pin | 6.6 | last meaningful line 6.5 h ago (1/1 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | merged_3 | 4.6 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-570995-16456 | 570995 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-970764-2914 | 970764 | route | 0.7 | last meaningful line 0.0 h ago (401/401 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_a08c879e33 | seamrev_a08c879e33 | regrid2 | 1.5 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_1060854_ff_47243 | so_1060854_ff_47243 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_1060854_tt_47243 | so_1060854_tt_47243 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27_a3N | tiles_runs_kit2h_var_tiles_t2_27_a3N | drt | 0.5 | last meaningful line 0.0 h ago (1269/1269 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27_a4P400 | tiles_runs_kit2h_var_tiles_t2_27_a4P400 | drt | 0.6 | last meaningful line 0.0 h ago (1364/1364 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.4 | last meaningful line 1.7 h ago (780/1789 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1555262 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.6 | repair_Viol best 4027 last 4027 rows 1142 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.8 | last meaningful line 2.8 h ago (88/88 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | abstract_exact | 29.9 | last meaningful line 1.2 h ago (10/10 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.6 | last meaningful line 4.3 h ago (71/71 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 5.6 | last meaningful line 4.3 h ago (72/72 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 2.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-1773304-2-check_digest | ot-rb-1773304-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1467122-30655 | 1467122 | route | 0.7 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2110167-23014 | 2110167 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-2637865-15734 | 2637865 | check | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2641285-4885 | 2641285 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2657714-28428 | 2657714 | lb_997_997 | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2689254-254 | 2689254 | openroad | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2690820-16278 | 2690820 | openroad | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3024788-28984 | 3024788 | shorts | 6.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-3398312-5804 | 3398312 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902-ins | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902-ins | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951-ins | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951-ins | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_51e15b0a40 | seamrev_51e15b0a40 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_1263754_pg_39790 | so_1263754_pg_39790 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 3_3_place_gp | 4.6 | overflow best 0.3045 last 0.322 rows 74 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 5.8 | overflow best 0.2007 last 0.2007 rows 277 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 5.7 | last meaningful line 2.0 h ago (492/1507 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 3_3_place_gp | 2.8 | overflow best 0.1992 last 0.1992 rows 175 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | postcts_gate_FF | 4.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (6125/6125 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | tt_setup_repair | 3.9 | repair_TNS best 632122 last 632122 rows 233 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (6344/6344 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (2560/2614 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (8864/8864 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (97/97 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 3.8 | last meaningful line 1.0 h ago (99/99 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 45.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1116199-31839 | 1116199 | lb_1995_1995 | 0.3 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1313779-25643 | 1313779 | lb_997_997 | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-271556-23317 | 271556 | route | 0.8 | last meaningful line 0.2 h ago (406/406 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-705044-4653 | 705044 | route | 0.6 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202-ins | s2eco-dp_kv3_hgi_v8-1244202-ins | s2close.queue | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3748878_ff_53559 | so_3748878_ff_53559 | sta | 1.3 | last meaningful line -0.0 h ago (77691/77691 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_3748878_tt_53559 | so_3748878_tt_53559 | sta | 1.3 | last meaningful line -0.0 h ago (46183/46183 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 1.2 | last meaningful line 0.8 h ago (1145/1145 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 1.2 | last meaningful line 0.8 h ago (1165/1165 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_3876608_ff_6037 | so_3876608_ff_6037 | sta | 1.2 | last meaningful line -0.0 h ago (26489/26489 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_3876608_tt_6037 | so_3876608_tt_6037 | sta | 1.2 | last meaningful line -0.0 h ago (10319/10319 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | blissful_goldberg | blissful_goldberg | eco | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | busy_matsumoto | busy_matsumoto | eco | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.8 | overflow best 0.2898 last 0.3885 rows 157 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.8 | overflow best 0.2898 last 0.3072 rows 147 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-383811 | hd_lep0N | 3_3_place_gp | 0.5 | overflow best 0.5159 last 0.5159 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 3.7 | overflow best 0.2978 last 0.4355 rows 437 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3629927 | slw_su_c | 3_3_place_gp | 1.2 | overflow best 0.5156 last 0.5156 rows 22 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-213745 | slw_su_c | 3_3_place_gp | 0.6 | overflow best 0.5274 last 0.5274 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-3637070 | slw_su_c | 3_3_place_gp | 1.2 | overflow best 0.4933 last 0.4933 rows 20 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2569727 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 8.5 | last meaningful line 5.0 h ago (99/99 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.7441 last 0.7441 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | hgeo_v1p2_route | hgeo_v1p2_route | route | 0.3 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-731173-0-check | ot-rb-731173-0-check | check | 0.2 | last meaningful line 0.0 h ago (432420/432420 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-140177-4252 | 140177 | route | 0.7 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 3.2 | last meaningful line 0.2 h ago (671/671 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-3642426-766 | 3642426 | macros_only_1 | 1.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-448359-32115 | 448359 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-701803-11444 | 701803 | run | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-723064-5008 | 723064 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-899159-29192 | 899159 | run | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-944288-3031 | 944288 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-945771-4424 | 945771 | run | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_581056_pg_25400 | so_581056_pg_25400 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.9 | last meaningful line 1.3 h ago (88/88 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-1934294-0-check | ot-rb-1934294-0-check | check | 0.3 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-2115845-0-check | ot-rb-2115845-0-check | check | 0.3 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1806414-3476 | 1806414 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 3.2 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | otc-2016185-28718 | 2016185 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 3.1 | last meaningful line 0.2 h ago (410/410 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-2513336-2820 | 2513336 | check | 0.1 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2746099-17495 | 2746099 | check | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2794124-29785 | 2794124 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-394833-23264 | 394833 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 2.5 | last meaningful line 0.2 h ago (415/415 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | otc-522690-5267 | 522690 | run | 0.8 |  | NO-DATA: empty log |  |
| intel2 | otc-692641-13620 | 692641 | stage | 2.2 | last meaningful line 0.9 h ago (17/17 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417 | s2eco-dp_ot_s81sl_leaf__t27 | route | 1.7 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 3.8 | last meaningful line 0.2 h ago (406/406 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 5.8 | last meaningful line 0.3 h ago (466/466 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | so_2290975_ff_67864 | so_2290975_ff_67864 | sta | 0.2 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2290975_tt_67864 | so_2290975_tt_67864 | sta | 0.2 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2367432_ff_89512 | so_2367432_ff_89512 | sta | 0.2 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2367432_tt_89512 | so_2367432_tt_89512 | sta | 0.2 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2411598_ff_44895 | so_2411598_ff_44895 | sta | 0.2 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2411598_tt_44895 | so_2411598_tt_44895 | sta | 0.2 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2473562_pg_38636 | so_2473562_pg_38636 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2518172_ff_29700 | so_2518172_ff_29700 | sta | 0.1 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2518172_tt_29700 | so_2518172_tt_29700 | sta | 0.1 | last meaningful line 0.0 h ago (741/741 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2857785_short_2b49add5e2 | so_2857785_short_2b49add5e2 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2858681_ff_59411 | so_2858681_ff_59411 | sta | 0.0 | last meaningful line -0.0 h ago (671/671 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2858681_tt_59411 | so_2858681_tt_59411 | sta | 0.0 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2860136_ff_56783 | so_2860136_ff_56783 | sta | 0.0 | last meaningful line 0.0 h ago (667/667 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2860136_tt_56783 | so_2860136_tt_56783 | sta | 0.0 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2860545_ff_31810 | so_2860545_ff_31810 | sta | 0.0 | last meaningful line 0.0 h ago (2373/2373 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2860989_ff_65378 | so_2860989_ff_65378 | sta | 0.0 | last meaningful line 0.0 h ago (679/679 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2860989_tt_65378 | so_2860989_tt_65378 | sta | 0.0 | last meaningful line 0.0 h ago (678/678 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2862191_ff_53549 | so_2862191_ff_53549 | sta | 0.0 | last meaningful line 0.0 h ago (2373/2373 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2862191_tt_53549 | so_2862191_tt_53549 | sta | 0.0 | last meaningful line 0.0 h ago (2373/2373 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3842388_short_e1ddaace17 | so_3842388_short_e1ddaace17 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | abstract_exact | 6.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 5_1_grt | 6.6 | last meaningful line 0.2 h ago (1427/1493 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 60.7 |  | NO-DATA: no log found |  |
| intel3 | nkeco2_fork | nkeco2_fork | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3665872-0-check | ot-rb-3665872-0-check | check | 1.9 | last meaningful line 0.0 h ago (9241/9241 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-1305275-2935 | 1305275 | abstract_exact | 0.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1736690-2763 | 1736690 | run | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1935428-32180 | 1935428 | check | 0.2 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2115128-19930 | 2115128 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2117290-4285 | 2117290 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2197903-18088 | 2197903 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2215864-12467 | 2215864 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2532481-12492 | 2532481 | drc | 2.7 | last meaningful line 0.2 h ago (226/226 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-3702629-20588 | 3702629 | route | 1.9 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 7.1 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 7.0 |  | NO-DATA: no log found |  |
| intel3 | seamrev_788e5b5efb | seamrev_788e5b5efb | regrid2 | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | so_1079662_ff_1792 | so_1079662_ff_1792 | reg_fanout | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1079662_tt_1792 | so_1079662_tt_1792 | reg_fanout | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1189566_ff_74452 | so_1189566_ff_74452 | sta | 0.7 | last meaningful line 0.1 h ago (3032/3032 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_1189566_tt_74452 | so_1189566_tt_74452 | sta | 0.7 | last meaningful line 0.1 h ago (3048/3048 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_1687661_ff_6347 | so_1687661_ff_6347 | sta | 0.4 | last meaningful line 0.2 h ago (521/521 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1687661_tt_6347 | so_1687661_tt_6347 | sta | 0.4 | last meaningful line 0.2 h ago (537/537 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2194755_ff_61394 | so_2194755_ff_61394 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | so_2194755_tt_61394 | so_2194755_tt_61394 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 2.3 | last meaningful line 0.8 h ago (6543/6543 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 2.3 | last meaningful line 0.5 h ago (6597/6597 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | so_w3_repdry_81575 | so_w3_repdry_81575 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-775314 | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-3866624 | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174 | s2eco-dp_col_h9_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_719550_short_14a161da2d | so_719550_short_14a161da2d | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171-ins | s2eco-dp_col_h9_r0_p5__t1 | drv | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2064507-20536 | 2064507 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 13.1 | drt_violations best 65802 last 65802 rows 2 | before-window best 225904, window best 65802 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 12.0 | last meaningful line 8.5 h ago (75/75 lines) | PROGRESS: computing (1.03 cores), quiet 8.51 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 12.0 | last meaningful line 9.0 h ago (87/87 lines) | PROGRESS: computing (1.01 cores), quiet 9.01 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 11.8 | last meaningful line 0.0 h ago (593/593 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 7.9 | last meaningful line 2.0 h ago (1545/1546 lines) | PROGRESS: log still growing |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 7.8 | last meaningful line 0.2 h ago (615/615 lines) | PROGRESS: log still growing |  |
