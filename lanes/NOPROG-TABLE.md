# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 10:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'NO-DATA': 38, 'YOUNG': 169, 'KEEP': 6, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 8.4 | grt rounds 14 overflow 8:5585 -> 9:4299 -> 10:3624 -> 11:3492 -> 12:3267 -> 13:3044 | GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927633 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.4 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.4 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | selrange | 1.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | reg_fanout | 1.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (1390/2034 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-canary-3772065 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3724702-0-check | ot-rb-3724702-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 1.1 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 1.1 | last meaningful line 0.2 h ago (418/418 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 1.1 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2242559-32386 | 2242559 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2260495-18496 | 2260495 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2276705-3832 | 2276705 | gen_lint_yosys | 1.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | macros_only_1 | 0.9 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 0.6 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 23.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 23.9 |  | NO-DATA: no log found |  |
| epyc10 | so_3430588_ff_538 | so_3430588_ff_538 | sta | 0.2 | last meaningful line 0.0 h ago (1073/1073 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3430588_tt_538 | so_3430588_tt_538 | sta | 0.2 | last meaningful line 0.0 h ago (1075/1075 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3697620_ff_69939 | so_3697620_ff_69939 | sta | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3697620_tt_69939 | so_3697620_tt_69939 | sta | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3711966_ff_68217 | so_3711966_ff_68217 | sta | 0.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_3711966_tt_68217 | so_3711966_tt_68217 | sta | 0.0 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-3676915 | kv3_pv_v1 | 3_4_place_resized | 2.4 | last meaningful line -0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-377033 | kv3_pv_v3 | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 0.9 | repair_Viol best 4746 last 4746 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 4.8 | overflow best 0.1995 last 0.1995 rows 44 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | gallant_rosalind | gallant_rosalind | macros_only_2.m3 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 63.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 4.1 | last meaningful line 0.6 h ago (835623/835623 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | ot-rb-696520-0-check | ot-rb-696520-0-check | check | 1.5 | last meaningful line 0.2 h ago (12369/12369 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1140753-25314 | 1140753 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2282346-9494 | 2282346 | check | 0.4 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2433681-3556 | 2433681 | run | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2605794-8789 | 2605794 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 2.1 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 2.1 | last meaningful line 0.2 h ago (548/548 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3977919 | s2eco-slw_su_l1 | route | 2.1 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | seamrev_6d2893b0b6 | seamrev_6d2893b0b6 | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_7b5f8b9f53 | seamrev_7b5f8b9f53 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_b867eeceac | seamrev_b867eeceac | check | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1305710_ff_2819 | so_1305710_ff_2819 | sta | 1.1 | last meaningful line 0.2 h ago (73881/73881 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_1305710_tt_2819 | so_1305710_tt_2819 | sta | 1.1 | last meaningful line 0.2 h ago (73893/73893 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_1651644_ff_36244 | so_1651644_ff_36244 | check | 0.8 | last meaningful line 0.1 h ago (20939/20939 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1651644_tt_36244 | so_1651644_tt_36244 | sta | 0.8 | last meaningful line -0.0 h ago (19198/19198 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2525205_ff_88525 | so_2525205_ff_88525 | sta | 0.2 | last meaningful line 0.1 h ago (570/570 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2525205_tt_88525 | so_2525205_tt_88525 | sta | 0.2 | last meaningful line 0.1 h ago (574/574 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2550140_ff_32132 | so_2550140_ff_32132 | sta | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2550140_tt_32132 | so_2550140_tt_32132 | sta | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_409493_pg_44498 | so_409493_pg_44498 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_618848_ff_5681 | so_618848_ff_5681 | sta | 1.6 | last meaningful line 0.1 h ago (110815/110815 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | so_618848_tt_5681 | so_618848_tt_5681 | sta | 1.6 | last meaningful line 0.0 h ago (110866/110866 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 7.7 | overflow best 0.227 last 0.2485 rows 399 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 8.3 | overflow best 0.2 last 0.2 rows 556 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 5.0 | overflow best 0.2364 last 0.2364 rows 41 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 19.4 | last meaningful line 1.1 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 4.6 | overflow best 0.2548 last 0.2548 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 5.1 | overflow best 0.6647 last 0.9994 rows 26 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | 5_1_grt | 8.4 | last meaningful line 0.0 h ago (1111/1121 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 34.0 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 4.4 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 4.4 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 62.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 4.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 4.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1054386-5905 | 1054386 | route | 3.4 | last meaningful line 0.1 h ago (463/463 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1287796-32007 | 1287796 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1793935-23209 | 1793935 | shorts | 7.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-3414018-16196 | 3414018 | check | 0.6 | last meaningful line 0.5 h ago (128/128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_0b12151488 | seamrev_0b12151488 | check | 0.1 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_fc9092e5df | seamrev_fc9092e5df | check | 0.1 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1774849_pg_55820 | so_1774849_pg_55820 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | so_3390359_short_6a8404ddec | so_3390359_short_6a8404ddec | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3826944_ff_1432 | so_3826944_ff_1432 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3826944_tt_1432 | so_3826944_tt_1432 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 6.1 | last meaningful line 4.5 h ago (780/1799 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.1 h ago (531/531 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 3_3_place_gp | 1.8 | overflow best 0.2022 last 0.2022 rows 165 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 3_3_place_gp | 1.8 | overflow best 0.3035 last 0.504 rows 152 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t2-2134455 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3445274 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-grt-off-TT | dproto-KV-q8proof6-grt-off-TT | combo_TT | 0.1 | last meaningful line 0.1 h ago (305/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-grt-st-FF | dproto-KV-q8proof6-grt-st-FF | combo_FF | 0.1 | last meaningful line 0.1 h ago (315/316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-grt-st-TT | dproto-KV-q8proof6-grt-st-TT | combo_TT | 0.1 | last meaningful line 0.1 h ago (304/305 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1336202-4855 | 1336202 | check | 1.2 | last meaningful line 1.1 h ago (198/198 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2690448-768 | 2690448 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2699752-20596 | 2699752 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 0.2 | last meaningful line 0.2 h ago (27/27 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_6fcfe066b4 | seamrev_6fcfe066b4 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_895f327868 | seamrev_895f327868 | check | 0.3 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_9e0c196519 | seamrev_9e0c196519 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_b9f38aa655 | seamrev_b9f38aa655 | check | 0.4 | last meaningful line 0.3 h ago (184/184 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_f01fdee8eb | seamrev_f01fdee8eb | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2770391_pg_42569 | so_2770391_pg_42569 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2959014_short_95312924e4 | so_2959014_short_95312924e4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2976704_short_95882c9cd9 | so_2976704_short_95882c9cd9 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | adoring_rosalind | adoring_rosalind | macros_only_3.m3 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-coll_core-1336462 | coll_core | 1_synth | 0.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-1289287 | kv3_pv_v1n | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | pregrt_ff_hold | 6.3 | repair_TNS best 9.038 last 9.038 rows 321 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 6.6 | last meaningful line 0.1 h ago (2633/2633 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | tt_setup_repair | 4.4 | repair_TNS best 152772 last 152772 rows 1725 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-604765 | slw_sc_v1 | 3_3_place_gp | 0.6 | overflow best 0.0993 last 0.0993 rows 53 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 9.5 | last meaningful line 0.1 h ago (2541/2558 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (1435/2550 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.8 | last meaningful line 4.0 h ago (97/97 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.6 | last meaningful line 3.8 h ago (99/99 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 48.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-1294240-9777 | 1294240 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1364819-5649 | 1364819 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-271556-23317 | 271556 | route | 3.6 | last meaningful line 0.1 h ago (479/479 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 4.0 | last meaningful line -0.0 h ago (77834/77834 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 4.0 | last meaningful line 1.5 h ago (5093/5093 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | zen_lalande | zen_lalande | macros_only_3.m3 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 5.6 | last meaningful line 0.5 h ago (82/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 6.4 | overflow best 0.2978 last 0.777 rows 896 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5982/5982 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 1.1 | last meaningful line 0.3 h ago (421/421 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 1.1 | last meaningful line 0.3 h ago (421/421 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | ot-rb-731173-0-check | ot-rb-731173-0-check | check | 3.0 | last meaningful line 0.3 h ago (432592/432592 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 5.9 | last meaningful line 0.6 h ago (677/677 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | otc-4076619-29288 | 4076619 | geom_eol | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4077728-16418 | 4077728 | geom_eol | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | quirky_dewdney | quirky_dewdney | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (6159/6159 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 1.6 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9706 last 0.9707 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | objective_nobel | objective_nobel | merged_6.m12 | 0.0 |  | NO-DATA: empty log |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 1.9 | last meaningful line 0.2 h ago (9159/9159 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | ot-rb-1503381-0-check | ot-rb-1503381-0-check | check | 0.4 | last meaningful line 0.1 h ago (3077/3077 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 0.0 | last meaningful line 0.0 h ago (402406/402406 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-3840993-0-check | ot-rb-3840993-0-check | check | 2.4 | last meaningful line 0.2 h ago (118924/118924 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | macros_only_1 | 0.8 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 6.0 | last meaningful line 0.6 h ago (426/426 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | otc-3181213-31264 | 3181213 | lb_1995_1995 | 1.2 | last meaningful line 1.0 h ago (100/100 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-3729239-11193 | 3729239 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3891580-13119 | 3891580 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 0.9 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | run | 3.5 |  | NO-DATA: empty log |  |
| intel2 | otc-708992-22182 | 708992 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 1.3 | last meaningful line 0.1 h ago (325/325 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | seamrev_e0aab61738 | seamrev_e0aab61738 | make | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1067339_pg_34459 | so_1067339_pg_34459 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2103574_ff_37068 | so_2103574_ff_37068 | sta | 0.2 | last meaningful line 0.0 h ago (5118/5118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2103574_tt_37068 | so_2103574_tt_37068 | sta | 0.2 | last meaningful line 0.0 h ago (5132/5132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2186274_short_97898d9e01 | so_2186274_short_97898d9e01 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2188374_short_98371a8e5a | so_2188374_short_98371a8e5a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2220453_ff_2412 | so_2220453_ff_2412 | sta | 0.2 | last meaningful line 0.0 h ago (568/568 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2220453_tt_2412 | so_2220453_tt_2412 | sta | 0.2 | last meaningful line 0.0 h ago (568/568 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2447119_ff_13417 | so_2447119_ff_13417 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2447119_tt_13417 | so_2447119_tt_13417 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_404409_short_64c453af24 | so_404409_short_64c453af24 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_525268_short_8480dba339 | so_525268_short_8480dba339 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | thirsty_perlman | thirsty_perlman | merged_6.m12 | 0.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 8.9 | last meaningful line 0.5 h ago (399/400 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-1966966 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 3_4_place_resized | 1.6 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-3474605 | kv3_pv_v12 | 3_3_place_gp | 1.9 | overflow best 0.404 last 0.4247 rows 19 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_3_place_gp | 2.4 | overflow best 0.2987 last 0.4036 rows 139 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-3358114 | kv3_pv_v3n | 3_3_place_gp | 2.0 | overflow best 0.3288 last 0.3288 rows 31 | YOUNG: stage 0.6 h < 1 h |  |
| intel3 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-138238 | slw_sc_v1 | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | postcts_gate_TT | 9.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 63.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 0.9 | last meaningful line 0.3 h ago (432425/432425 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | ot-rb-1148280-0-check | ot-rb-1148280-0-check | check | 0.8 | last meaningful line 0.0 h ago (11786/11786 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 0.3 | last meaningful line 0.0 h ago (21069/21069 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | ot-rb-2429232-0-check | ot-rb-2429232-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 0.1 | last meaningful line 0.0 h ago (21062/21062 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1068212-14281 | 1068212 | route | 0.9 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-1172249-457 | 1172249 | lb_1995_1995 | 0.8 | last meaningful line 0.8 h ago (118/118 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-1758638-19846 | 1758638 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-2057975-5995 | 2057975 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| intel3 | otc-2386038-25376 | 2386038 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel3 | otc-293462-14283 | 293462 | - | 1.3 |  | NO-DATA: no log found |  |
| intel3 | otc-2961127-19793 | 2961127 | merged_1 | 2.3 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 1.5 | last meaningful line 1.3 h ago (199/199 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-663447-3909 | 663447 | lb_1995_1995 | 1.1 | last meaningful line 1.0 h ago (118/118 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 1.4 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | seamrev_245559e9a1 | seamrev_245559e9a1 | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_6ee42fb99a | seamrev_6ee42fb99a | check | 0.2 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_b53d0bdc95 | seamrev_b53d0bdc95 | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1204534_short_995cbe227b | so_1204534_short_995cbe227b | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1619822_short_802ae928d7 | so_1619822_short_802ae928d7 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1694392_short_5e648d2f11 | so_1694392_short_5e648d2f11 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1866188_ff_81377 | so_1866188_ff_81377 | sta | 0.4 | last meaningful line 0.1 h ago (1084/1084 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1866188_tt_81377 | so_1866188_tt_81377 | sta | 0.4 | last meaningful line 0.1 h ago (1120/1120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1876969_ff_69586 | so_1876969_ff_69586 | sta | 0.4 | last meaningful line 0.0 h ago (814/814 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1876969_tt_69586 | so_1876969_tt_69586 | sta | 0.4 | last meaningful line 0.0 h ago (836/836 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2227718_ff_38447 | so_2227718_ff_38447 | sta | 0.2 | last meaningful line 0.0 h ago (866/866 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2227718_tt_38447 | so_2227718_tt_38447 | sta | 0.2 | last meaningful line 0.0 h ago (885/885 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2395109_short_1aeabd409c | so_2395109_short_1aeabd409c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2395310_pg_53654 | so_2395310_pg_53654 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2395639_pg_33811 | so_2395639_pg_33811 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2396196_ff_83917 | so_2396196_ff_83917 | sta | 0.2 | last meaningful line 0.0 h ago (28294/28294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2396196_tt_83917 | so_2396196_tt_83917 | sta | 0.2 | last meaningful line -0.0 h ago (24552/24552 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2396763_pg_42993 | so_2396763_pg_42993 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2397797_ff_87052 | so_2397797_ff_87052 | sta | 0.2 | last meaningful line 0.0 h ago (28284/28284 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2397797_tt_87052 | so_2397797_tt_87052 | sta | 0.2 | last meaningful line 0.0 h ago (28324/28324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2296207-9968 | 2296207 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-1578100-30432 | 1578100 | run | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 15.8 | drt_violations best 1831 last 1831 rows 10 | before-window best 225904, window best 1831 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 14.5 | last meaningful line 0.0 h ago (712/712 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 6.6 | last meaningful line 0.4 h ago (416/416 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 8.5 | last meaningful line 0.6 h ago (476/476 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 10.6 | last meaningful line 3.8 h ago (1547/1548 lines) | PROGRESS: log still growing |  |
