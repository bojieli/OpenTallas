# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'NO-DATA': 32, 'YOUNG': 151, 'KEEP': 7, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 8.7 | grt rounds 14 overflow 8:5585 -> 9:4299 -> 10:3624 -> 11:3492 -> 12:3267 -> 13:3044 | GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927633 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.6 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.6 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3893201 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3956118 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | synth_odb_v | 1.4 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (2147/2147 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (759/759 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (886/886 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 1.4 | last meaningful line 0.1 h ago (500/500 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 1.4 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 1.4 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | macros_only_3 | 1.1 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 0.8 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3837491-8062 | 3837491 | route | 0.2 | last meaningful line 0.0 h ago (358/358 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 24.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 24.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3430588_short_8a349096ef | so_3430588_short_8a349096ef | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3697620_short_8f7584274f | so_3697620_short_8f7584274f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-3676915 | kv3_pv_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.1 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-377033 | kv3_pv_v3 | 3_3_place_gp | 2.2 | overflow best 0.304 last 0.3835 rows 34 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 1.4 | last meaningful line 0.0 h ago (908/908 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 5.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | keen_maxwell | keen_maxwell | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 63.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 4.6 | last meaningful line 0.4 h ago (835625/835625 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | ot-rb-696520-3-check_gaps | ot-rb-696520-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2795135-4758 | 2795135 | geom_eol | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3112304-17026 | 3112304 | route | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3138013-13109 | 3138013 | route | 0.2 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3293260-419 | 3293260 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 2.6 | last meaningful line 0.5 h ago (657/657 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 2.6 | last meaningful line 0.2 h ago (554/554 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 0.3 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3977919 | s2eco-slw_su_l1 | route | 2.6 | last meaningful line 0.1 h ago (492/492 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | seamrev_b197ee0e98 | seamrev_b197ee0e98 | check | 0.2 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_ecc0f6b77d | seamrev_ecc0f6b77d | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1651644_short_bedb9975fe | so_1651644_short_bedb9975fe | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2525205_ff_88525 | so_2525205_ff_88525 | sta | 0.7 | last meaningful line 0.1 h ago (42736/42736 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_2525205_tt_88525 | so_2525205_tt_88525 | sta | 0.7 | last meaningful line 0.1 h ago (42748/42748 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_2550140_ff_32132 | so_2550140_ff_32132 | sta | 0.6 | last meaningful line 0.3 h ago (937/937 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_2550140_tt_32132 | so_2550140_tt_32132 | sta | 0.6 | last meaningful line 0.3 h ago (944/944 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | vibrant_bartik | vibrant_bartik | merged_3.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 7.9 | overflow best 0.227 last 0.2456 rows 437 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 19.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 4.8 | last meaningful line 0.2 h ago (69/69 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 5.3 | overflow best 0.5281 last 0.7617 rows 56 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | 5_1_grt | 8.7 | last meaningful line 0.1 h ago (1184/1201 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 34.3 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 4.7 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 4.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 63.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 4.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 4.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3954181-2281 | 3954181 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3986862-2487 | 3986862 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_0b12151488 | seamrev_0b12151488 | check | 0.4 | last meaningful line 0.3 h ago (164/164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_177ee64417 | seamrev_177ee64417 | check | 0.2 | last meaningful line 0.2 h ago (184/184 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_50ad3e302f | seamrev_50ad3e302f | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1774849_pg_55820 | so_1774849_pg_55820 | abstract_exact | 1.2 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | so_3826944_ff_1432 | so_3826944_ff_1432 | sta | 0.3 | last meaningful line 0.0 h ago (40897/40897 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3826944_tt_1432 | so_3826944_tt_1432 | sta | 0.3 | last meaningful line 0.0 h ago (40897/40897 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 6.4 | last meaningful line 4.8 h ago (780/1801 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.1 h ago (535/535 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 3_3_place_gp | 2.1 | overflow best 0.0996 last 0.0996 rows 178 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 3_3_place_gp | 2.0 | overflow best 0.3035 last 0.3404 rows 210 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t2-2134455 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 1.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3445274 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.3 | repair_Violations best 738699 last 738699 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dproto-KV-q8proof6-grt-off-TT | dproto-KV-q8proof6-grt-off-TT | combo_TT | 0.4 | last meaningful line 0.3 h ago (305/306 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-grt-st-FF | dproto-KV-q8proof6-grt-st-FF | combo_FF | 0.4 | last meaningful line 0.3 h ago (315/316 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-grt-st-TT | dproto-KV-q8proof6-grt-st-TT | combo_TT | 0.4 | last meaningful line 0.0 h ago (330/330 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2699752-20596 | 2699752 | macros_only_0 | 0.7 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 0.4 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3910157-16295 | 3910157 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3949452-3015 | 3949452 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_4c0033776e | seamrev_4c0033776e | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_895f327868 | seamrev_895f327868 | check | 0.5 | last meaningful line 0.3 h ago (165/165 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_b9f38aa655 | seamrev_b9f38aa655 | check | 0.7 | last meaningful line 0.5 h ago (184/184 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | seamrev_f01fdee8eb | seamrev_f01fdee8eb | check | 0.5 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_2770391_short_b353a1f9b2 | so_2770391_short_b353a1f9b2 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2959014_short_95312924e4 | so_2959014_short_95312924e4 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2976704_short_95882c9cd9 | so_2976704_short_95882c9cd9 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3884923_ff_23211 | so_3884923_ff_23211 | sta | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3884923_tt_23211 | so_3884923_tt_23211 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-1336462 | coll_core | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | rtl_lint | 0.6 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-1289287 | kv3_pv_v1n | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (2670/2697 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | tt_setup_repair | 4.6 | repair_TNS best 37696.6 last 37696.6 rows 2707 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5963/5963 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-604765 | slw_sc_v1 | 3_5_place_dp | 0.9 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 9.8 | last meaningful line 0.1 h ago (2601/2618 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (2575/2575 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 7.0 | last meaningful line 4.3 h ago (97/97 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.8 | last meaningful line 4.0 h ago (99/99 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 48.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-271556-23317 | 271556 | route | 3.8 | last meaningful line 0.0 h ago (607/607 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 4.2 | last meaningful line -0.0 h ago (144754/144754 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 4.2 | last meaningful line -0.0 h ago (56207/56207 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | ap-render-dpkit-kv512W4-place-205071 | ap-render-dpkit-kv512W4-place | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 5.8 | last meaningful line 0.8 h ago (82/82 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 6.7 | overflow best 0.2978 last 0.7797 rows 942 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6310/6310 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (7135/7135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | goofy_rubin | goofy_rubin | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 1.3 | last meaningful line 0.5 h ago (421/421 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 1.3 | last meaningful line 0.1 h ago (423/423 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | ot-rb-731173-2-check_digest | ot-rb-731173-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 6.2 | last meaningful line 0.2 h ago (679/679 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | otc-165349-12871 | 165349 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | qcr3_trace | qcr3_trace | trace | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (6186/6186 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 1.9 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.7002 last 0.7002 rows 32 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 2.1 | last meaningful line 0.2 h ago (9161/9161 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | ot-rb-1503381-0-check | ot-rb-1503381-0-check | check | 0.7 | last meaningful line 0.1 h ago (3083/3083 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 0.3 | last meaningful line 0.0 h ago (402637/402637 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-3099472-0-check | ot-rb-3099472-0-check | check | 0.1 | last meaningful line 0.0 h ago (118530/118530 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-3840993-0-check | ot-rb-3840993-0-check | check | 2.7 | last meaningful line 0.4 h ago (118924/118924 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | macros_only_0 | 1.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 6.2 | last meaningful line 0.2 h ago (428/428 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel2 | otc-2824081-15484 | 2824081 | lb_997_997 | 0.2 | last meaningful line 0.2 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3729239-11193 | 3729239 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3891580-13119 | 3891580 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 1.2 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | check | 3.8 | last meaningful line 3.3 h ago (240/240 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | otc-708992-22182 | 708992 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 1.5 | last meaningful line 0.1 h ago (449/449 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_1067339_short_54dc3460bb | so_1067339_short_54dc3460bb | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2220453_short_608c6162dd | so_2220453_short_608c6162dd | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2447119_pg_13417 | so_2447119_pg_13417 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2732843_short_85583f4ccb | so_2732843_short_85583f4ccb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3231931_ff_44064 | so_3231931_ff_44064 | sta | 0.0 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3231931_tt_44064 | so_3231931_tt_44064 | sta | 0.0 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3232537_ff_65867 | so_3232537_ff_65867 | sta | 0.0 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3232537_tt_65867 | so_3232537_tt_65867 | sta | 0.0 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_404409_short_64c453af24 | so_404409_short_64c453af24 | scan | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_525268_short_8480dba339 | so_525268_short_8480dba339 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 9.1 | last meaningful line 0.7 h ago (399/400 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-1966966 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-3474605 | kv3_pv_v12 | 3_3_place_gp | 2.2 | overflow best 0.3054 last 0.4666 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_3_place_gp | 2.7 | overflow best 0.1987 last 0.1987 rows 165 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-3358114 | kv3_pv_v3n | 3_3_place_gp | 2.2 | overflow best 0.3122 last 0.4946 rows 49 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-138238 | slw_sc_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | postcts_gate_FF | 9.6 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 63.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 1.1 | last meaningful line 0.0 h ago (432567/432567 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | ot-rb-1148280-0-check | ot-rb-1148280-0-check | check | 1.1 | last meaningful line 0.3 h ago (11786/11786 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 0.6 | last meaningful line 0.1 h ago (21072/21072 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-2429232-0-check | ot-rb-2429232-0-check | check | 0.4 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 0.3 | last meaningful line 0.1 h ago (21071/21071 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1068212-14281 | 1068212 | route | 1.1 | last meaningful line -0.0 h ago (755/755 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-1172249-457 | 1172249 | lb_1995_1995 | 1.1 | last meaningful line 1.0 h ago (118/118 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| intel3 | otc-2386038-25376 | 2386038 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| intel3 | otc-293462-14283 | 293462 | - | 1.6 |  | NO-DATA: no log found |  |
| intel3 | otc-2961127-19793 | 2961127 | merged_1 | 2.5 | last meaningful line -0.0 h ago (2123/2123 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3117427-17549 | 3117427 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 1.8 | last meaningful line 1.5 h ago (199/199 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 1.6 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | seamrev_245559e9a1 | seamrev_245559e9a1 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | seamrev_6ee42fb99a | seamrev_6ee42fb99a | check | 0.4 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_b53d0bdc95 | seamrev_b53d0bdc95 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1619822_short_802ae928d7 | so_1619822_short_802ae928d7 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1694392_short_5e648d2f11 | so_1694392_short_5e648d2f11 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1866188_short_e30c314475 | so_1866188_short_e30c314475 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1876969_short_7853e16df2 | so_1876969_short_7853e16df2 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2084794_short_70a2bc6f2d | so_2084794_short_70a2bc6f2d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_2227718_short_0c6ee24bef | so_2227718_short_0c6ee24bef | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1683182 | s2eco-dp_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2296207-9968 | 2296207 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-1578100-30432 | 1578100 | run | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 16.1 | drt_violations best 1831 last 1831 rows 10 | before-window best 225904, window best 1831 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 14.8 | last meaningful line 0.0 h ago (719/719 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 6.8 | last meaningful line 0.2 h ago (457/457 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 8.8 | last meaningful line 0.2 h ago (478/478 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 10.9 | last meaningful line 4.0 h ago (1547/1548 lines) | PROGRESS: log still growing |  |
