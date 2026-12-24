# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 158, 'NO-DATA': 47, 'KEEP': 5, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 8.2 | grt rounds 13 overflow 7:16167 -> 8:5585 -> 9:4299 -> 10:3624 -> 11:3492 -> 12:3267 | GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927633 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.1 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.1 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | port_bind | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v2__clf4365a62-3189451 | slw_st_a_v2 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.1 | repair_Viol best 3006 last 3006 rows 165 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | ot-rb-3000500-1-check_digest | ot-rb-3000500-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1974524-3947 | 1974524 | route | 0.9 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 0.9 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 0.9 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 0.9 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2242559-32386 | 2242559 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2260495-18496 | 2260495 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2276705-3832 | 2276705 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2417566-26436 | 2417566 | run | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 0.3 | last meaningful line 0.1 h ago (20/20 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3273074-22179 | 3273074 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3372677-14693 | 3372677 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 23.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 23.6 |  | NO-DATA: no log found |  |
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
| epyc14 | charming_gould | charming_gould | merged_10.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 7.4 | overflow best 0.227 last 0.429 rows 353 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 8.0 | overflow best 0.2331 last 0.271 rows 523 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 4.7 | overflow best 0.6598 last 0.6598 rows 29 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 19.2 | last meaningful line 0.9 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 4.3 | overflow best 0.6935 last 0.6935 rows 28 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 4.8 | last meaningful line 0.3 h ago (63/63 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 5_1_grt | 8.2 | last meaningful line 0.0 h ago (1032/1032 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 33.8 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3489833 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 4.2 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 4.2 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 62.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 3.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-1054386-5905 | 1054386 | route | 3.1 | last meaningful line 0.1 h ago (455/455 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-1287796-32007 | 1287796 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1793935-23209 | 1793935 | shorts | 7.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-3212276-25891 | 3212276 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-3414018-16196 | 3414018 | check | 0.3 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3631864-11052 | 3631864 | geom_eol | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | romantic_easley | romantic_easley | merged_10.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | so_1774849_pg_55820 | so_1774849_pg_55820 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_3390359_ff_52213 | so_3390359_ff_52213 | sta | 0.3 | last meaningful line 0.0 h ago (39155/39155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3390359_tt_52213 | so_3390359_tt_52213 | sta | 0.3 | last meaningful line 0.0 h ago (39407/39407 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 5.9 | last meaningful line 4.3 h ago (780/1799 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (527/527 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 3_3_place_gp | 1.6 | overflow best 0.3006 last 0.3863 rows 129 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 3_3_place_gp | 1.5 | overflow best 0.3035 last 0.3206 rows 105 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t2-2134455 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.2 h ago (359/359 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 5.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1336202-4855 | 1336202 | run | 0.9 |  | NO-DATA: empty log |  |
| epyc7 | otc-2690448-768 | 2690448 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2699752-20596 | 2699752 | deck_pin | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2987387-3044 | 2987387 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_6fcfe066b4 | seamrev_6fcfe066b4 | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_895f327868 | seamrev_895f327868 | check | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_8f33a0efa4 | seamrev_8f33a0efa4 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_b9f38aa655 | seamrev_b9f38aa655 | check | 0.2 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_cf47ab15a4 | seamrev_cf47ab15a4 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_dce3943a70 | seamrev_dce3943a70 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_e3b815c037 | seamrev_e3b815c037 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_f01fdee8eb | seamrev_f01fdee8eb | check | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2770391_ff_42569 | so_2770391_ff_42569 | sta | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2770391_tt_42569 | so_2770391_tt_42569 | sta | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2959014_ff_66551 | so_2959014_ff_66551 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2959014_tt_66551 | so_2959014_tt_66551 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2976704_ff_63331 | so_2976704_ff_63331 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2976704_tt_63331 | so_2976704_tt_63331 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 3_3_place_gp | 7.1 | overflow best 0.3004 last 0.4069 rows 476 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (1354/1354 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | tt_setup_repair | 4.1 | repair_TNS best 383726 last 383726 rows 991 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-604765 | slw_sc_v1 | 3_3_place_gp | 0.4 | overflow best 0.3094 last 0.3113 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 9.3 | last meaningful line 0.0 h ago (2516/2516 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (395/1406 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.5 | last meaningful line 3.8 h ago (97/97 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.3 | last meaningful line 3.5 h ago (99/99 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 48.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-271556-23317 | 271556 | route | 3.3 | last meaningful line 0.1 h ago (475/475 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | pedantic_ellis | pedantic_ellis | merged_1.m3 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 3.7 | last meaningful line -0.0 h ago (7867/7867 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 3.7 | last meaningful line 1.3 h ago (5093/5093 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | tender_engelbart | tender_engelbart | merged_1.m3 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | bold_dhawan | bold_dhawan | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 5.3 | last meaningful line 0.3 h ago (82/82 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 4_2_tapbal_grt | 1.9 | last meaningful line 0.0 h ago (71/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 6.2 | overflow best 0.2978 last 0.7726 rows 853 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5860/5860 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3593742 | slw_st_a_v2 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 0.8 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 0.8 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | ot-rb-731173-0-check | ot-rb-731173-0-check | check | 2.7 | last meaningful line 0.1 h ago (432592/432592 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 5.7 | last meaningful line 0.4 h ago (677/677 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | otc-3589267-14221 | 3589267 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3746309-3386 | 3746309 | geom_eol | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3746674-19257 | 3746674 | geom_eol | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3767854-30662 | 3767854 | 4_2_tapbal_grt | 0.0 | last meaningful line 0.0 h ago (71/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | sleepy_williams | sleepy_williams | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3529332_pg_46349 | so_3529332_pg_46349 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3552655_ff_19875 | so_3552655_ff_19875 | sta | 0.2 | last meaningful line -0.0 h ago (51717/51717 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3552655_tt_19875 | so_3552655_tt_19875 | sta | 0.2 | last meaningful line 0.0 h ago (1059/1059 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (6107/6107 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 1.4 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9961 last 0.9961 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | modest_goldberg | modest_goldberg | _srv_opentallas-scratch2_claude_QC-KRUN-2_hhe_out.m12 | 0.0 |  | NO-DATA: empty log |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 1.6 | last meaningful line 0.4 h ago (9157/9157 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | ot-rb-1503381-0-check | ot-rb-1503381-0-check | check | 0.2 | last meaningful line 0.0 h ago (2958/2958 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-3840993-0-check | ot-rb-3840993-0-check | check | 2.2 | last meaningful line 0.4 h ago (118922/118922 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| intel2 | otc-1975527-30119 | 1975527 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1980864-7413 | 1980864 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 5.7 | last meaningful line 0.4 h ago (426/426 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | otc-3181213-31264 | 3181213 | lb_1995_1995 | 1.0 | last meaningful line 0.8 h ago (100/100 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3729239-11193 | 3729239 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-3891580-13119 | 3891580 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 0.7 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | run | 3.3 |  | NO-DATA: empty log |  |
| intel2 | otc-708992-22182 | 708992 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | peaceful_hodgkin | peaceful_hodgkin | macros_only_0.m12 | 0.0 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 1.0 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | seamrev_374c2b82f8 | seamrev_374c2b82f8 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | seamrev_65de944371 | seamrev_65de944371 | check | 0.4 | last meaningful line 0.4 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | seamrev_870936add4 | seamrev_870936add4 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | seamrev_b62b42dac3 | seamrev_b62b42dac3 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_1067339_ff_34459 | so_1067339_ff_34459 | sta | 0.3 | last meaningful line 0.0 h ago (1046/1046 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1067339_tt_34459 | so_1067339_tt_34459 | sta | 0.3 | last meaningful line 0.0 h ago (1046/1046 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1976098_ff_65309 | so_1976098_ff_65309 | sta | 0.0 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1976098_tt_65309 | so_1976098_tt_65309 | sta | 0.0 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3293543_short_fe57ca0720 | so_3293543_short_fe57ca0720 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_404409_short_64c453af24 | so_404409_short_64c453af24 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_525268_short_8480dba339 | so_525268_short_8480dba339 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 8.6 | last meaningful line 0.2 h ago (399/400 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-1966966 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 3_3_place_gp | 1.3 | overflow best 0.0989 last 0.0996 rows 84 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v12-3474605 | kv3_pv_v12 | 3_3_place_gp | 1.7 | overflow best 0.5165 last 0.5165 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_3_place_gp | 2.2 | overflow best 0.2987 last 0.443 rows 108 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3n-3358114 | kv3_pv_v3n | 3_3_place_gp | 1.7 | overflow best 0.4634 last 0.4634 rows 4 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-138238 | slw_sc_v1 | 3_3_place_gp | 1.2 | overflow best 0.0993 last 0.0993 rows 53 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | postcts_gate_TT | 9.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 63.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 0.6 | last meaningful line 0.1 h ago (432424/432424 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-1148280-0-check | ot-rb-1148280-0-check | check | 0.6 | last meaningful line 0.1 h ago (11665/11665 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 0.1 | last meaningful line 0.0 h ago (21051/21051 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1068212-14281 | 1068212 | route | 0.6 | last meaningful line 0.0 h ago (359/359 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1172249-457 | 1172249 | lb_1995_1995 | 0.6 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1636246-21613 | 1636246 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-1758638-19846 | 1758638 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-2057975-5995 | 2057975 | parent | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-293462-14283 | 293462 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2961127-19793 | 2961127 | merged_1 | 2.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 1.3 | last meaningful line 1.0 h ago (199/199 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-663447-3909 | 663447 | lb_1995_1995 | 0.9 | last meaningful line 0.8 h ago (118/118 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | pipe_1215405_8152 | pipe_1215405_8152 | grt | 0.6 | last meaningful line 0.3 h ago (386/386 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 1.1 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | seamrev_245559e9a1 | seamrev_245559e9a1 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1204534_short_995cbe227b | so_1204534_short_995cbe227b | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1619822_pg_21901 | so_1619822_pg_21901 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1694392_pg_71479 | so_1694392_pg_71479 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1866188_ff_81377 | so_1866188_ff_81377 | sta | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1866188_tt_81377 | so_1866188_tt_81377 | sta | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1876969_ff_69586 | so_1876969_ff_69586 | sta | 0.2 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1876969_tt_69586 | so_1876969_tt_69586 | sta | 0.2 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2084794_ff_7963 | so_2084794_ff_7963 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_2084794_tt_7963 | so_2084794_tt_7963 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3085873_short_19bb0b151d | so_3085873_short_19bb0b151d | scan | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_953211_short_290b70f425 | so_953211_short_290b70f425 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2296207-9968 | 2296207 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-1578100-30432 | 1578100 | run | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 15.6 | drt_violations best 1957 last 1957 rows 9 | before-window best 225904, window best 1957 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc14 | dpkit-hd_lep0N-976371 | hd_lep0N | 4_2_tapbal_grt | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 14.5 | last meaningful line 11.5 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 11.51 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 14.3 | last meaningful line 0.0 h ago (701/701 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 8.1 | last meaningful line 6.8 h ago (71/71 lines) | PROGRESS: computing (1 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 851 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 11.0 | last meaningful line 7.5 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 7.5 h < 12 h: silence is not a stall while the CPU wo |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 6.3 | last meaningful line 0.2 h ago (416/416 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 8.3 | last meaningful line 0.4 h ago (476/476 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 10.4 | last meaningful line 3.5 h ago (1547/1548 lines) | PROGRESS: log still growing |  |
