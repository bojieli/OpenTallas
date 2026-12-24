# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 173, 'NO-DATA': 44, 'KEEP': 5, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 7.7 | grt rounds 12 overflow 6:25568 -> 7:16167 -> 8:5585 -> 9:4299 -> 10:3624 -> 11:3492 | GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | selrange | 0.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-2098683 | ot_s81sl_leaf__t30 | 3_3_place_gp | 0.3 | overflow best 0.4223 last 0.4223 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | tt_setup_repair_grt | 0.2 | last meaningful line 0.0 h ago (672/672 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.6 | repair_Viol best 3006 last 3006 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | ot-rb-2379320-0-check | ot-rb-2379320-0-check | check | 0.2 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-2592864-0-check | ot-rb-2592864-0-check | check | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1581950-1769 | 1581950 | route | 0.6 | last meaningful line 0.2 h ago (154/154 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1664540-7603 | 1664540 | route | 0.6 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1671571-26781 | 1671571 | route | 0.6 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1974524-3947 | 1974524 | route | 0.4 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1999095-9806 | 1999095 | route | 0.4 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 0.4 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 0.4 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 0.4 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2242559-32386 | 2242559 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2260495-18496 | 2260495 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2276705-3832 | 2276705 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2330503-2780 | 2330503 | run | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2417566-26436 | 2417566 | run | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 23.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 23.1 |  | NO-DATA: no log found |  |
| epyc13 | competent_mclaren | competent_mclaren | pvdf | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_pv_v1-3676915 | kv3_pv_v1 | 3_3_place_gp | 1.9 | overflow best 0.3032 last 0.6073 rows 106 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3-377033 | kv3_pv_v3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.8452 last 0.8452 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (684/684 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 4.3 | overflow best 0.7466 last 0.7466 rows 23 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | flamboyant_moser | flamboyant_moser | macros_only_2.supp | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | hungry_lichterman | hungry_lichterman | macros_only_2.supp | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 62.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 3.6 | last meaningful line 0.2 h ago (835623/835623 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | ot-rb-565706-0-check | ot-rb-565706-0-check | check | 1.1 | last meaningful line 0.1 h ago (11792/11792 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | ot-rb-696520-0-check | ot-rb-696520-0-check | check | 1.0 | last meaningful line 0.1 h ago (12363/12363 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1007341-18277 | 1007341 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-1024302-21922 | 1024302 | route | 0.8 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1140753-25314 | 1140753 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | run | 6.4 | last meaningful line 3.2 h ago (2/2 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc13 | otc-1917357-14982 | 1917357 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1920580-6332 | 1920580 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1982264-27391 | 1982264 | landing | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2000314-9957 | 2000314 | lb_997_997 | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2031221-15755 | 2031221 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2075167-96 | 2075167 | lb_997_997 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2291931-17913 | 2291931 | route | 2.8 | last meaningful line 0.2 h ago (468/468 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 1.6 | last meaningful line 0.1 h ago (499/499 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 1.6 | last meaningful line 0.2 h ago (544/544 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3977919 | s2eco-slw_su_l1 | route | 1.6 | last meaningful line 0.0 h ago (433/433 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | so_1182900_short_9d13c03eed | so_1182900_short_9d13c03eed | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1305710_ff_2819 | so_1305710_ff_2819 | sta | 0.6 | last meaningful line 0.0 h ago (2423/2423 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1305710_tt_2819 | so_1305710_tt_2819 | sta | 0.6 | last meaningful line 0.0 h ago (2435/2435 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1651644_ff_36244 | so_1651644_ff_36244 | sta | 0.3 | last meaningful line 0.1 h ago (520/520 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_1651644_tt_36244 | so_1651644_tt_36244 | sta | 0.3 | last meaningful line 0.1 h ago (530/530 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_409493_ff_44498 | so_409493_ff_44498 | sta | 1.2 | last meaningful line 0.3 h ago (1935/1935 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_409493_tt_44498 | so_409493_tt_44498 | sta | 1.2 | last meaningful line 0.3 h ago (1925/1925 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_618848_ff_5681 | so_618848_ff_5681 | sta | 1.1 | last meaningful line 0.1 h ago (2107/2107 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_618848_tt_5681 | so_618848_tt_5681 | sta | 1.1 | last meaningful line 0.1 h ago (2158/2158 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_829598_short_19bb0b151d | so_829598_short_19bb0b151d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 6.9 | overflow best 0.227 last 0.2351 rows 271 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 7.5 | overflow best 0.2348 last 0.4293 rows 459 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 4.2 | overflow best 0.8359 last 0.8359 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 18.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 3.8 | overflow best 0.8906 last 0.8906 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 4.3 | overflow best 0.5628 last 0.5628 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | 5_1_grt | 7.7 | last meaningful line 0.0 h ago (961/961 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-976371 | hd_lep0N | 4_2_tapbal_grt | 2.7 | last meaningful line 0.2 h ago (71/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 33.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 62.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 3.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 3.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1054386-5905 | 1054386 | route | 2.6 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-1212774-3134 | 1212774 | route | 2.4 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1287796-32007 | 1287796 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1793935-23209 | 1793935 | shorts | 6.7 |  | NO-DATA: empty log |  |
| epyc14 | otc-2811993-30052 | 2811993 | route | 0.6 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3203837-18134 | 3203837 | route | 0.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3212276-25891 | 3212276 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-970764-2914 | 970764 | route | 2.7 | last meaningful line 0.1 h ago (467/467 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | seamrev_5e527e0a7a | seamrev_5e527e0a7a | regrid2 | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_1774849_pg_55820 | so_1774849_pg_55820 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3051024_ff_51596 | so_3051024_ff_51596 | 6_report | 0.3 | last meaningful line 0.3 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3051024_tt_51596 | so_3051024_tt_51596 | 6_report | 0.3 | last meaningful line 0.3 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 5.4 | last meaningful line 3.8 h ago (780/1797 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (513/513 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 3_3_place_gp | 1.1 | overflow best 0.4059 last 0.4059 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 3_3_place_gp | 1.0 | overflow best 0.5506 last 0.5506 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 4.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3498732-0-digest | ot-rb-3498732-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1265863-17642 | 1265863 | route | 0.5 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1336202-4855 | 1336202 | run | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-1467122-30655 | 1467122 | route | 2.7 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-1724275-25218 | 1724275 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1814532-26490 | 1814532 | run | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1863723-5308 | 1863723 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2027472-2708 | 2027472 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3446650-523 | 3446650 | route | 1.6 | last meaningful line 0.2 h ago (426/426 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3843935-20820 | 3843935 | route | 1.4 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3917587-30337 | 3917587 | route | 1.3 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2007732_short_8ef3c88665 | so_2007732_short_8ef3c88665 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_4013452_short_a255188a07 | so_4013452_short_a255188a07 | scan | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_453050_pg_96144 | so_453050_pg_96144 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 3_3_place_gp | 6.6 | overflow best 0.3045 last 0.4982 rows 391 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_5_place_dp | 7.8 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | tt_setup_repair | 5.6 | repair_TNS best 248.977 last 248.977 rows 31 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | tt_setup_repair | 3.6 | repair_TNS best 1.03885e+06 last 1.03885e+06 rows 57 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 8.8 | last meaningful line 0.0 h ago (380/396 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | pregrt_ff_hold | 4.6 | last meaningful line 0.0 h ago (1263/1263 lines) | YOUNG: evidence 0.6 h < 2.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.0 | last meaningful line 3.3 h ago (97/97 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.8 | last meaningful line 3.0 h ago (99/99 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 47.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2379347-28660 | 2379347 | route | 1.4 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2381110-29242 | 2381110 | route | 1.4 | last meaningful line 0.1 h ago (439/439 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-271556-23317 | 271556 | route | 2.8 | last meaningful line 0.1 h ago (469/469 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-3344721-19636 | 3344721 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-705044-4653 | 705044 | route | 2.6 | last meaningful line 0.1 h ago (497/497 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 3.2 | last meaningful line 0.8 h ago (3971/3971 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 3.2 | last meaningful line 0.8 h ago (5093/5093 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (10390/10390 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 5.7 | overflow best 0.2978 last 0.7727 rows 760 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 0.3 | last meaningful line 0.1 h ago (257/257 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 0.3 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-731173-0-check | ot-rb-731173-0-check | check | 2.2 | last meaningful line 0.3 h ago (432586/432586 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-140177-4252 | 140177 | route | 2.7 | last meaningful line 0.2 h ago (483/483 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-1421478-25781 | 1421478 | route | 1.6 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-1518767-1672 | 1518767 | route | 1.5 | last meaningful line 0.1 h ago (465/465 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 5.2 | last meaningful line 0.6 h ago (675/675 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | otc-2476821-15890 | 2476821 | lb_997_997 | 0.6 | last meaningful line 0.5 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2591599-15919 | 2591599 | route | 0.5 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2965521-17409 | 2965521 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3642426-766 | 3642426 | merged_2 | 3.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2286862_short_bedb9975fe | so_2286862_short_bedb9975fe | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2323563_short_cebe1f6661 | so_2323563_short_cebe1f6661 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2683918_short_117bc5b0d7 | so_2683918_short_117bc5b0d7 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2904882_short_27c7f2c101 | so_2904882_short_27c7f2c101 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (6039/6039 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | postcts_gate_TT | 0.9 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-672680 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 1.3 | last meaningful line 0.2 h ago (820/820 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 1.1 | last meaningful line 0.2 h ago (9155/9155 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | ot-rb-3840993-0-check | ot-rb-3840993-0-check | check | 1.7 | last meaningful line 0.4 h ago (118920/118920 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-1403219-380 | 1403219 | route | 1.1 | last meaningful line 0.3 h ago (145/145 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-166903-5099 | 166903 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 5.2 | last meaningful line 0.4 h ago (424/424 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 5.1 | last meaningful line 0.2 h ago (469/469 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | otc-3181213-31264 | 3181213 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (100/100 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-336042-18854 | 336042 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3729239-11193 | 3729239 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3891580-13119 | 3891580 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 4.5 | last meaningful line 0.2 h ago (469/469 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-4004405-29189 | 4004405 | check | 0.2 | last meaningful line 0.1 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-458865-19307 | 458865 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-522690-5267 | 522690 | run | 2.8 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 0.5 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417 | s2eco-dp_ot_s81sl_leaf__t27 | route | 3.7 | last meaningful line 0.2 h ago (486/486 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 5.8 | last meaningful line 0.4 h ago (414/414 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | seamrev_b906845cc3 | seamrev_b906845cc3 | check | 0.1 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_233020_ff_31935 | so_233020_ff_31935 | sta | 0.1 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_233020_tt_31935 | so_233020_tt_31935 | sta | 0.1 | last meaningful line 0.0 h ago (642/642 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2452727_short_54dc3460bb | so_2452727_short_54dc3460bb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3293543_short_fe57ca0720 | so_3293543_short_fe57ca0720 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_4043442_short_98371a8e5a | so_4043442_short_98371a8e5a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_404409_ff_52514 | so_404409_ff_52514 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_404409_tt_52514 | so_404409_tt_52514 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_46291_ff_89624 | so_46291_ff_89624 | sta | 0.1 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_46291_tt_89624 | so_46291_tt_89624 | sta | 0.1 | last meaningful line 0.0 h ago (721/721 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 8.1 | last meaningful line 1.0 h ago (395/396 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-554046 | dsdv_slice_c1x_C__t3 | selrange | 0.4 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-564568 | dsdv_slice_c1x_C__t3 | selrange | 0.4 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 3_1_place_gp_skip_io | 0.8 | last meaningful line -0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-3474605 | kv3_pv_v12 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7186 last 0.7275 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_3_place_gp | 1.7 | overflow best 0.3053 last 0.447 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3n-3358114 | kv3_pv_v3n | 3_1_place_gp_skip_io | 1.2 | overflow best 0.507 last 0.507 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-138238 | slw_sc_v1 | 3_3_place_gp | 0.7 | overflow best 0.3094 last 0.3122 rows 6 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 5_1_grt | 8.6 | last meaningful line 0.3 h ago (2588/2605 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (11521/11521 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 62.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 0.1 | last meaningful line 0.0 h ago (432402/432402 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-1148280-0-check | ot-rb-1148280-0-check | check | 0.1 | last meaningful line 0.0 h ago (11656/11656 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1068212-14281 | 1068212 | route | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1172249-457 | 1172249 | lb_1995_1995 | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2532481-12492 | 2532481 | drc | 4.7 | last meaningful line 0.5 h ago (313/313 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | otc-293462-14283 | 293462 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-2961127-19793 | 2961127 | macros_only_3 | 1.5 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-4053070-24491 | 4053070 | route | 0.8 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-4055097-8116 | 4055097 | route | 0.8 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | run | 0.8 |  | NO-DATA: empty log |  |
| intel3 | otc-500006-2712 | 500006 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-535848-6591 | 535848 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-663447-3909 | 663447 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-817298-15720 | 817298 | route_bind | 0.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-897692-19088 | 897692 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-953874-28564 | 953874 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | pipe_1215405_8152 | pipe_1215405_8152 | grt | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_1011702_short_11f32154a3 | so_1011702_short_11f32154a3 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1193450_short_5361273f29 | so_1193450_short_5361273f29 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1194334_short_040dfb6e50 | so_1194334_short_040dfb6e50 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1195196_short_4df37ad000 | so_1195196_short_4df37ad000 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1195199_short_55128e5efb | so_1195199_short_55128e5efb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1195395_short_1aeabd409c | so_1195395_short_1aeabd409c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1204534_ff_72076 | so_1204534_ff_72076 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1204534_tt_72076 | so_1204534_tt_72076 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_2997363_short_d85bd66853 | so_2997363_short_d85bd66853 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3085873_short_19bb0b151d | so_3085873_short_19bb0b151d | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_3782221_short_e30c314475 | so_3782221_short_e30c314475 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_3856966_pg_65066 | so_3856966_pg_65066 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_953211_ff_46385 | so_953211_ff_46385 | sta | 0.2 | last meaningful line -0.0 h ago (575/575 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_953211_tt_46385 | so_953211_tt_46385 | sta | 0.2 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2296207-9968 | 2296207 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3879570-5701 | 3879570 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 15.1 | drt_violations best 2456 last 2456 rows 6 | before-window best 225904, window best 2456 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 14.0 | last meaningful line 11.0 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 11.01 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 13.8 | last meaningful line 0.1 h ago (684/684 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 7.6 | last meaningful line 6.3 h ago (71/71 lines) | PROGRESS: computing (0.96 cores), quiet 6.25 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 541 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 10.5 | last meaningful line 7.0 h ago (99/99 lines) | PROGRESS: computing (0.99 cores), quiet 7.01 h < 12 h: silence is not a stall while the CP |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 7.8 | last meaningful line 0.4 h ago (474/474 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 9.9 | last meaningful line 3.0 h ago (1547/1548 lines) | PROGRESS: log still growing |  |
