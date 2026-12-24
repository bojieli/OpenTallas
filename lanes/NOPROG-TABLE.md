# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 23:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'NO-DATA': 28, 'YOUNG': 165, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-392359 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 12.9 | overflow best 0.2153 last 0.4712 rows 1461 | before-window best 0.2153, window best 0.2194 | NO-PROGRESS: overflow best 0.2194 vs 0.2153 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | 5_1_grt | 10.4 | grt rounds 19 overflow 13:1655 -> 14:1472 -> 15:1314 -> 16:1246 -> 17:1117 -> 18:1098 | GRT-LABEL: DESIGN-FAIL: overflow 2765 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-3364450 | glue | kit_views | 2.3 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_fe_v2-2144027 | sle_fe_v2 | 3_3_place_gp | 0.5 | overflow best 0.0995 last 0.0995 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3806190 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.0 | overflow best 0.2858 last 0.2858 rows 44 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3738392 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3725290 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2511137 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-2326637-0-check | ot-rb-2326637-0-check | check | 0.4 | last meaningful line 0.0 h ago (11792/11792 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | ot-rb-2548679-0-digest | ot-rb-2548679-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2865730-0-check_gaps | ot-rb-2865730-0-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2836492-27372 | 2836492 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2836493-18689 | 2836493 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-pv38_eco-4154022 | s2eco-pv38_eco | route | 1.7 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | seamrev_ce0e5ada1d | seamrev_ce0e5ada1d | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2614612_ff_30055 | so_2614612_ff_30055 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2614612_tt_30055 | so_2614612_tt_30055 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2748329_short_e8b16273f1 | so_2748329_short_e8b16273f1 | kit_views | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_2898634_ff_67329 | so_2898634_ff_67329 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2898634_tt_67329 | so_2898634_tt_67329 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 13.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 13.3 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 52.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1140212-16024 | 1140212 | macros_only_2 | 2.8 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-358431-4745 | 358431 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-736805-29376 | 736805 | macros_only_2 | 3.0 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | seamrev_f6631eb06c | seamrev_f6631eb06c | check | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3866190_ff_73190 | so_3866190_ff_73190 | sta | 0.6 | last meaningful line 0.1 h ago (1810/1810 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_3866190_tt_73190 | so_3866190_tt_73190 | sta | 0.6 | last meaningful line 0.1 h ago (1813/1813 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_4143228_ff_22182 | so_4143228_ff_22182 | sta | 0.6 | last meaningful line 0.0 h ago (110785/110785 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_4143228_tt_22182 | so_4143228_tt_22182 | sta | 0.7 | last meaningful line 0.0 h ago (110836/110836 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_4159277_short_b935e416eb | so_4159277_short_b935e416eb | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3275503 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 5.4 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 5.3 | last meaningful line 0.5 h ago (433/434 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3345833 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-3394555 | dsdv_slice_c1x_C__t5 | 5_1_grt | 5.2 | last meaningful line 0.8 h ago (390/1399 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3354770 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 8.9 | drt_violations best 218585 last 218585 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2119127 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.9683 last 0.9683 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2147028 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8381 last 0.8381 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-3281971 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 5.4 | last meaningful line 0.2 h ago (225/225 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.3 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.3 | overflow best 0.2938 last 0.3286 rows 709 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2143742 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.3 | last meaningful line 1.3 h ago (87/87 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 7.6 | last meaningful line 0.2 h ago (996/996 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 52.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1727536-0-check | ot-rb-1727536-0-check | check | 2.1 | last meaningful line 0.2 h ago (17905/17905 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | ot-rb-2870343-0-check | ot-rb-2870343-0-check | check | 0.7 | last meaningful line 0.2 h ago (9151/9151 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1785720-8824 | 1785720 | gen_lint_yosys | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-2067679-26890 | 2067679 | gen_lint_yosys | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-2937995-28383 | 2937995 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3303897-14354 | 3303897 | pws | 0.2 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | s81dsdvlive-iqcont2 | s81dsdvlive-iqcont2 | - | 9.5 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_401d65f5b1 | seamrev_401d65f5b1 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_cb1a857f9b | seamrev_cb1a857f9b | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_f4cd81e1c1 | seamrev_f4cd81e1c1 | check | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1854643_tt_49916 | so_1854643_tt_49916 | sta | 1.9 | last meaningful line -0.0 h ago (88105/88105 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | so_1876951_ff_22817 | so_1876951_ff_22817 | sta | 1.9 | last meaningful line 0.1 h ago (99484/99484 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | so_2148402_short_e27a4a4b96 | so_2148402_short_e27a4a4b96 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2332480_ff_22669 | so_2332480_ff_22669 | sta | 1.4 | last meaningful line 0.3 h ago (1929/1929 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_2332480_tt_22669 | so_2332480_tt_22669 | sta | 1.4 | last meaningful line 0.1 h ago (1925/1925 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_2608012_ff_71717 | so_2608012_ff_71717 | sta | 1.0 | last meaningful line 0.0 h ago (115839/115839 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_2608012_tt_71717 | so_2608012_tt_71717 | sta | 1.0 | last meaningful line 0.1 h ago (115858/115858 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_2993443_ff_27192 | so_2993443_ff_27192 | sta | 0.5 | last meaningful line 0.0 h ago (4802/4802 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_2993443_tt_27192 | so_2993443_tt_27192 | sta | 0.5 | last meaningful line 0.0 h ago (4797/4797 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 4.0 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | distracted_nobel | distracted_nobel | stage1 | 2.9 | last meaningful line 2.8 h ago (6/6 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-886568 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.3 | overflow best 0.5645 last 0.7176 rows 54 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3765037 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.7 | repair_Viol best 4027 last 4027 rows 1261 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | abstract_exact | 22.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-173829-10080 | 173829 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-2386742-16935 | 2386742 | abstract_exact | 1.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3945638-24205 | 3945638 | abstract_exact | 0.6 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-4041643-1835 | 4041643 | abstract_exact | 0.5 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-693638 | s2eco-dp_kv3_io_ft | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_18d6d8a1c0 | seamrev_18d6d8a1c0 | check | 0.3 | last meaningful line 0.3 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_6ca129e742 | seamrev_6ca129e742 | check | 0.2 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_a15bbd33e2 | seamrev_a15bbd33e2 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_c5a86655d7 | seamrev_c5a86655d7 | check | 0.1 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_237671_ff_38387 | so_237671_ff_38387 | sta | 0.3 | last meaningful line 0.0 h ago (930/930 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_237671_tt_38387 | so_237671_tt_38387 | sta | 0.3 | last meaningful line 0.0 h ago (957/957 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_857635_ff_41683 | so_857635_ff_41683 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_857635_tt_41683 | so_857635_tt_41683 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-504037 | coll_core | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3893980 | kv3_pv_v1n | 3_5_place_dp | 5.3 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-605795 | slw_fe_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-241001 | slw_sc_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2622343 | slw_su_c | 3_3_place_gp | 1.3 | overflow best 0.1981 last 0.1981 rows 43 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-2646750 | slw_su_c | 3_3_place_gp | 1.3 | overflow best 0.2864 last 0.2992 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 37.8 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 5.1 | last meaningful line 4.0 h ago (723/1736 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | ot-rb-463291-0-check | ot-rb-463291-0-check | check | 0.2 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3545735-25064 | 3545735 | merged_35 | 3.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-606410-28356 | 606410 | route | 2.5 | last meaningful line 0.2 h ago (422/422 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-606764-21485 | 606764 | route | 2.5 | last meaningful line 0.1 h ago (463/463 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-906881-31993 | 906881 | drc_truth | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_glue-1404974 | s2eco-dp_glue | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_3124c7aa07 | seamrev_3124c7aa07 | check | 0.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_70108daf62 | seamrev_70108daf62 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_fedaf366b5 | seamrev_fedaf366b5 | check | 0.7 | last meaningful line 0.5 h ago (123/123 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_123493_ff_76735 | so_123493_ff_76735 | sta | 0.4 | last meaningful line 0.0 h ago (2241/2241 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_123493_tt_76735 | so_123493_tt_76735 | sta | 0.4 | last meaningful line 0.0 h ago (2116/2116 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_4003645_ff_33481 | so_4003645_ff_33481 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_4003645_tt_33481 | so_4003645_tt_33481 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_820919_ff_2423 | so_820919_ff_2423 | sta | 0.1 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_820919_tt_2423 | so_820919_tt_2423 | sta | 0.1 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | trk-geo-3854211 | trk-geo | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1894312 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.5 | overflow best 0.2268 last 0.2683 rows 101 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-2625965 | kv3_hgi_v1 | 5_2_route | 1.8 | drt_violations best 37107 last 37107 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1655067 | phy_bridge__8_12 | 5_1_grt | 2.7 | last meaningful line 1.6 h ago (309/326 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.8 | repair_Viol best 3008 last 3008 rows 69 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3677439 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 0.8 | repair_Viol best 4671 last 4671 rows 648 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 3.8 | last meaningful line 2.3 h ago (723/1734 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | ot-rb-3576044-0-check | ot-rb-3576044-0-check | check | 0.9 | last meaningful line 0.1 h ago (17903/17903 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2680690-24723 | 2680690 | run | 1.7 | last meaningful line 0.2 h ago (1434/1434 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-3287300-30968 | 3287300 | macros_only_0 | 1.1 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-4019838-24103 | 4019838 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2917778 | s2eco-dp_phy_bridge__8_12 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_148578_ff_76755 | so_148578_ff_76755 | sta | 0.3 | last meaningful line 0.0 h ago (1617/1617 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_148578_tt_76755 | so_148578_tt_76755 | sta | 0.3 | last meaningful line 0.0 h ago (1631/1631 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_189661_short_a4a2854327 | so_189661_short_a4a2854327 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_204560_ff_36991 | so_204560_ff_36991 | sta | 0.3 | last meaningful line 0.0 h ago (1367/1367 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_204560_tt_36991 | so_204560_tt_36991 | sta | 0.3 | last meaningful line 0.0 h ago (1394/1394 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_26476_ff_336 | so_26476_ff_336 | sta | 0.4 | last meaningful line 0.1 h ago (1788/1788 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_26476_tt_336 | so_26476_tt_336 | sta | 0.4 | last meaningful line 0.1 h ago (1789/1789 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_319956_ff_38008 | so_319956_ff_38008 | sta | 0.2 | last meaningful line 0.0 h ago (1073/1073 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_319956_tt_38008 | so_319956_tt_38008 | sta | 0.2 | last meaningful line 0.0 h ago (1075/1075 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3869912_short_ccb3c413a6 | so_3869912_short_ccb3c413a6 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3917950_ff_19551 | so_3917950_ff_19551 | sta | 0.6 | last meaningful line 0.2 h ago (773/773 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_3917950_tt_19551 | so_3917950_tt_19551 | sta | 0.6 | last meaningful line -0.0 h ago (13143/13143 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_3991737_short_41e6614616 | so_3991737_short_41e6614616 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_4114233_ff_33283 | so_4114233_ff_33283 | sta | 0.5 | last meaningful line 0.1 h ago (932/932 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_4114233_tt_33283 | so_4114233_tt_33283 | sta | 0.5 | last meaningful line 0.1 h ago (927/927 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_4164671_ff_76645 | so_4164671_ff_76645 | sta | 0.5 | last meaningful line 0.1 h ago (1290/1290 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_4164671_tt_76645 | so_4164671_tt_76645 | sta | 0.5 | last meaningful line 0.1 h ago (1297/1297 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_425514_ff_51182 | so_425514_ff_51182 | sta | 0.1 | last meaningful line 0.0 h ago (1486/1486 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_425514_tt_51182 | so_425514_tt_51182 | sta | 0.1 | last meaningful line 0.0 h ago (1482/1482 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_474868_ff_32234 | so_474868_ff_32234 | sta | 0.1 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_474868_tt_32234 | so_474868_tt_32234 | sta | 0.1 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-926240 | kv3_hub_Eo | 3_4_place_resized | 2.9 | last meaningful line 0.1 h ago (507/507 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-2908265 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 0.8 | repair_Viol best 4033 last 4033 rows 130 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | ot-rb-1840375-0-check | ot-rb-1840375-0-check | check | 2.6 | last meaningful line 0.2 h ago (15374/15374 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | ot-rb-579009-0-check | ot-rb-579009-0-check | check | 0.3 | last meaningful line 0.0 h ago (382746/382746 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1771334-9954 | 1771334 | macros_only_2 | 1.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1976399-12325 | 1976399 | macros_only_0 | 1.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-268789-4686 | 268789 | diag | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-326684-5351 | 326684 | merged_0 | 4.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3476717-15224 | 3476717 | run | 0.6 |  | NO-DATA: empty log |  |
| intel2 | otc-3525220-5817 | 3525220 | check | 0.6 | last meaningful line 0.6 h ago (198/198 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-371561-23925 | 371561 | merged_1 | 3.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3991567-11461 | 3991567 | merged_0 | 3.3 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3998931-750 | 3998931 | macros_only_6 | 0.5 | last meaningful line -0.0 h ago (437/437 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-406958-15280 | 406958 | merged_0 | 4.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 4.3 | last meaningful line 0.2 h ago (565/565 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | so_3766909_short_71b0c50a66 | so_3766909_short_71b0c50a66 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_3904129_ff_51428 | so_3904129_ff_51428 | sta | 0.5 | last meaningful line 0.0 h ago (783/783 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3904129_tt_51428 | so_3904129_tt_51428 | sta | 0.5 | last meaningful line 0.0 h ago (796/796 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_393062_short_c876004392 | so_393062_short_c876004392 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_4011044_ff_16543 | so_4011044_ff_16543 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_4011044_tt_16543 | so_4011044_tt_16543 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_4086054_ff_73098 | so_4086054_ff_73098 | sta | 0.5 | last meaningful line 0.0 h ago (2024/2024 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_4086054_tt_73098 | so_4086054_tt_73098 | sta | 0.5 | last meaningful line 0.0 h ago (2043/2043 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_431705_short_638014d495 | so_431705_short_638014d495 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_2_route | 4.6 | last meaningful line 0.3 h ago (402/403 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-3522008 | phy_bridge__8_12 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 52.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-113412-2-check | ot-rb-113412-2-check | check | 4.0 | last meaningful line 0.1 h ago (432591/432591 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 4.1 | last meaningful line 0.2 h ago (11330/11330 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | ot-rb-3203439-0-check | ot-rb-3203439-0-check | check | 0.3 | last meaningful line 0.1 h ago (11294/11294 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | ot-rb-3560826-0-check_gaps | ot-rb-3560826-0-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-4113416-0-check | ot-rb-4113416-0-check | check | 5.3 | last meaningful line 0.2 h ago (217044/217044 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel3 | otc-2423253-9828 | 2423253 | run | 0.9 |  | NO-DATA: empty log |  |
| intel3 | otc-2595682-22769 | 2595682 | route | 0.8 | last meaningful line 0.2 h ago (391/391 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2826894-11275 | 2826894 | deck_pin | 0.6 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3428264-29593 | 3428264 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-3622111-14906 | 3622111 | mk_trim | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-2580055 | s2eco-sle_su_l0 | route | 0.7 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3614773 | s2eco-slw_su_l0 | route | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_482197fd4b | seamrev_482197fd4b | check | 0.2 | last meaningful line 0.2 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_c0802103c4 | seamrev_c0802103c4 | check | 0.7 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_daa5338438 | seamrev_daa5338438 | check | 0.2 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_fbd6bbbe0f | seamrev_fbd6bbbe0f | check | 0.5 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | check | 4.1 | last meaningful line 0.2 h ago (11330/11330 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | check | 4.1 | last meaningful line 0.2 h ago (11330/11330 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | so_2520190_ff_19304 | so_2520190_ff_19304 | sta | 0.8 | last meaningful line 0.0 h ago (42534/42534 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_2520190_tt_19304 | so_2520190_tt_19304 | sta | 0.8 | last meaningful line 0.1 h ago (42851/42851 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_2980874_ff_83840 | so_2980874_ff_83840 | sta | 0.5 | last meaningful line 0.1 h ago (896/896 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_2980874_tt_83840 | so_2980874_tt_83840 | sta | 0.5 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_3355415_pg_4511 | so_3355415_pg_4511 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | vigorous_sutherland | vigorous_sutherland | run | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.0 | last meaningful line 0.1 h ago (1174/1174 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 19.0 | last meaningful line 12.3 h ago (1485/2500 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 19.6 | last meaningful line 12.3 h ago (1502/2521 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3154427 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 14.5 | last meaningful line 8.8 h ago (71/71 lines) | PROGRESS: computing (0.8 cores), quiet 8.76 h < 12 h: silence is not a stall while the CPU |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 23.5 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best 128310 | PROGRESS: drt_violations: active iteration at 53232 < best completed total 128310 (in-iter |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 22.2 | drt_violations best 173647 last 173647 rows 1 | before-window best 173647, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 13.3 | last meaningful line 6.8 h ago (59/59 lines) | PROGRESS: computing (1.03 cores), quiet 6.75 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | dpkit-glue-4085078 | glue | 5_1_grt | 0.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 17.5 | last meaningful line 8.3 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 8.33 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | 5_1_grt | 21.5 | last meaningful line 0.2 h ago (3232/3232 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-pvso_t2a | m11hi-nr34-pvso_t2a | 5_1_grt | 12.5 | last meaningful line 11.2 h ago (448/1467 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | 5_1_grt | 10.4 | last meaningful line 8.3 h ago (418/1435 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
