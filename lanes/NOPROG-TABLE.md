# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 162, 'NO-DATA': 28, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-392359 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 13.1 | overflow best 0.2153 last 0.4688 rows 1495 | before-window best 0.2153, window best 0.2194 | NO-PROGRESS: overflow best 0.2194 vs 0.2153 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | 5_1_grt | 10.6 | grt rounds 19 overflow 13:1655 -> 14:1472 -> 15:1314 -> 16:1246 -> 17:1117 -> 18:1098 | GRT-LABEL: DESIGN-FAIL: overflow 2765 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-3364450 | glue | abstract_exact | 2.5 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2144027 | sle_fe_v2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3806190 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (601/601 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3738392 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3725290 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-3275234 | svc_lo_dsdv_svc_rs__t4 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2511137 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 0.5 | repair_Viol best 4029 last 4029 rows 243 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | ot-rb-2326637-2-check_digest | ot-rb-2326637-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2548679-0-digest | ot-rb-2548679-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2614612-0-digest | ot-rb-2614612-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2898634-0-digest | ot-rb-2898634-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3019583-7388 | 3019583 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3303146-19750 | 3303146 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-pv38_eco-4154022 | s2eco-pv38_eco | route | 2.0 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | seamrev_e1b53b8de5 | seamrev_e1b53b8de5 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 13.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 13.6 |  | NO-DATA: no log found |  |
| epyc10 | so_3008533_ff_45598 | so_3008533_ff_45598 | sta | 0.2 | last meaningful line 0.0 h ago (1008/1008 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3008533_tt_45598 | so_3008533_tt_45598 | sta | 0.2 | last meaningful line 0.0 h ago (1031/1031 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 53.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1140212-16024 | 1140212 | merged_1 | 3.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-358431-4745 | 358431 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-736805-29376 | 736805 | merged_1 | 3.3 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_f6631eb06c | seamrev_f6631eb06c | check | 0.3 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3866190_short_dfee488863 | so_3866190_short_dfee488863 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4143228_pg_22182 | so_4143228_pg_22182 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3275503 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 5.6 | overflow best 0.5774 last 0.6939 rows 60 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 5.6 | last meaningful line 0.5 h ago (435/436 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3345833 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-3394555 | dsdv_slice_c1x_C__t5 | 5_1_grt | 5.5 | last meaningful line 1.0 h ago (390/1399 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3354770 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 9.2 | drt_violations best 218585 last 218585 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2119127 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.8426 last 0.8639 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2147028 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.7393 last 0.7405 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-3281971 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 5.6 | overflow best 0.7672 last 0.9159 rows 24 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.5 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.5 | overflow best 0.2938 last 0.3484 rows 751 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2143742 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (380/394 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.5 | last meaningful line 1.5 h ago (87/87 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.8 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 52.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1727536-0-check | ot-rb-1727536-0-check | check | 2.3 | last meaningful line 0.2 h ago (17907/17907 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | ot-rb-2870343-0-check | ot-rb-2870343-0-check | check | 0.9 | last meaningful line 0.2 h ago (9153/9153 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | ot-rb-3543990-0-check_gaps | ot-rb-3543990-0-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2067679-26890 | 2067679 | gen_lint_yosys | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2937995-28383 | 2937995 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3303897-14354 | 3303897 | pws | 0.4 | last meaningful line 0.3 h ago (14/14 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | s81dsdvlive-iqcont2 | s81dsdvlive-iqcont2 | - | 9.7 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_401d65f5b1 | seamrev_401d65f5b1 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | seamrev_cb1a857f9b | seamrev_cb1a857f9b | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | seamrev_f4cd81e1c1 | seamrev_f4cd81e1c1 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1854643_pg_49916 | so_1854643_pg_49916 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1876951_short_aac44602c5 | so_1876951_short_aac44602c5 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2148402_short_e27a4a4b96 | so_2148402_short_e27a4a4b96 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_2332480_ff_22669 | so_2332480_ff_22669 | sta | 1.6 | last meaningful line 0.2 h ago (1935/1935 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_2332480_tt_22669 | so_2332480_tt_22669 | sta | 1.6 | last meaningful line 0.3 h ago (1925/1925 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_2608012_short_3498a98202 | so_2608012_short_3498a98202 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2993443_ff_27192 | so_2993443_ff_27192 | sta | 0.8 | last meaningful line 0.2 h ago (5020/5020 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_2993443_tt_27192 | so_2993443_tt_27192 | sta | 0.8 | last meaningful line 0.2 h ago (5018/5018 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 4.3 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | distracted_nobel | distracted_nobel | stage1 | 3.2 | last meaningful line 3.0 h ago (6/6 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dkvdbg-dbg1 | dkvdbg-dbg1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-886568 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.6 | overflow best 0.2275 last 0.2275 rows 79 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3765037 | svc_hi_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | stage1 | 22.7 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1245449-16909 | 1245449 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1351629-9001 | 1351629 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-173829-10080 | 173829 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-4041643-1835 | 4041643 | abstract_exact | 0.8 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-693638 | s2eco-dp_kv3_io_ft | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_01338b86e2 | seamrev_01338b86e2 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_67100bf3e0 | seamrev_67100bf3e0 | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_6ca129e742 | seamrev_6ca129e742 | check | 0.5 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_c5a86655d7 | seamrev_c5a86655d7 | check | 0.4 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_1293591_ff_77874 | so_1293591_ff_77874 | sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_1293591_tt_77874 | so_1293591_tt_77874 | sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_237671_ff_38387 | so_237671_ff_38387 | sta | 0.6 | last meaningful line 0.0 h ago (1200/1200 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_237671_tt_38387 | so_237671_tt_38387 | sta | 0.6 | last meaningful line 0.0 h ago (1230/1230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_857635_ff_41683 | so_857635_ff_41683 | sta | 0.3 | last meaningful line 0.0 h ago (1176/1176 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_857635_tt_41683 | so_857635_tt_41683 | sta | 0.3 | last meaningful line 0.0 h ago (1424/1424 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-504037 | coll_core | 2_1_floorplan | 0.4 | repair_Viol best 1485 last 1485 rows 800 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-glue-4085078 | glue | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (401/420 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3893980 | kv3_pv_v1n | 3_5_place_dp | 5.6 | last meaningful line 0.2 h ago (177/177 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-1067304 | slw_fe_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-605795 | slw_fe_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-241001 | slw_sc_v1 | 3_3_place_gp | 0.6 | overflow best 0.3374 last 0.3374 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2622343 | slw_su_c | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (491/491 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-2646750 | slw_su_c | 3_3_place_gp | 1.5 | overflow best 0.0997 last 0.0997 rows 49 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 38.0 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 5.4 | last meaningful line 0.1 h ago (1751/1752 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | otc-1550093-3519 | 1550093 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3545735-25064 | 3545735 | parent_only_39 | 3.3 | last meaningful line -0.0 h ago (365/365 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-606410-28356 | 606410 | route | 2.7 | last meaningful line 0.1 h ago (465/465 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-606764-21485 | 606764 | route | 2.7 | last meaningful line 0.2 h ago (465/465 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-906881-31993 | 906881 | so | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_21258107d6 | seamrev_21258107d6 | check | 0.0 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_70108daf62 | seamrev_70108daf62 | check | 0.3 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_c5155f786d | seamrev_c5155f786d | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1022371_ff_22990 | so_1022371_ff_22990 | sta | 0.2 | last meaningful line 0.1 h ago (521/521 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1022371_tt_22990 | so_1022371_tt_22990 | sta | 0.2 | last meaningful line 0.1 h ago (541/541 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1100175_ff_46788 | so_1100175_ff_46788 | sta | 0.2 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1100175_tt_46788 | so_1100175_tt_46788 | sta | 0.2 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_123493_ff_76735 | so_123493_ff_76735 | sta | 0.6 | last meaningful line 0.1 h ago (2366/2366 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_123493_tt_76735 | so_123493_tt_76735 | sta | 0.6 | last meaningful line 0.1 h ago (2372/2372 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_1263788_pg_8210 | so_1263788_pg_8210 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1362033_ff_94176 | so_1362033_ff_94176 | sta | 0.1 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1362033_tt_94176 | so_1362033_tt_94176 | sta | 0.1 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1362574_ff_93837 | so_1362574_ff_93837 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1362574_tt_93837 | so_1362574_tt_93837 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1466426_ff_97080 | so_1466426_ff_97080 | sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1466426_tt_97080 | so_1466426_tt_97080 | sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4003645_ff_33481 | so_4003645_ff_33481 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_4003645_tt_33481 | so_4003645_tt_33481 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1894312 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.7 | overflow best 0.2214 last 0.3919 rows 161 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-2625965 | kv3_hgi_v1 | 5_2_route | 2.0 | drt_violations best 37107 last 37107 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1655067 | phy_bridge__8_12 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (329/329 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.0 | last meaningful line 0.0 h ago (806/806 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3677439 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.0 | repair_Viol best 4671 last 4671 rows 1333 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 4.1 | last meaningful line 2.5 h ago (723/1734 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | ot-rb-3576044-0-check | ot-rb-3576044-0-check | check | 1.1 | last meaningful line 0.1 h ago (17907/17907 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2680690-24723 | 2680690 | run | 2.0 | last meaningful line 0.2 h ago (1436/1436 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3287300-30968 | 3287300 | macros_only_3 | 1.4 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4019838-24103 | 4019838 | macros_only_2 | 0.8 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2917778 | s2eco-dp_phy_bridge__8_12 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_148578_ff_76755 | so_148578_ff_76755 | sta | 0.6 | last meaningful line 0.1 h ago (99260/99260 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_148578_tt_76755 | so_148578_tt_76755 | sta | 0.6 | last meaningful line 0.0 h ago (99274/99274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_204560_ff_36991 | so_204560_ff_36991 | sta | 0.5 | last meaningful line 0.1 h ago (1631/1631 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_204560_tt_36991 | so_204560_tt_36991 | sta | 0.5 | last meaningful line 0.1 h ago (1665/1665 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_26476_ff_336 | so_26476_ff_336 | sta | 0.7 | last meaningful line 0.2 h ago (1794/1794 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_26476_tt_336 | so_26476_tt_336 | sta | 0.7 | last meaningful line 0.2 h ago (1795/1795 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_319956_short_8a349096ef | so_319956_short_8a349096ef | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3917950_short_f67c843ceb | so_3917950_short_f67c843ceb | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_4114233_ff_33283 | so_4114233_ff_33283 | sta | 0.7 | last meaningful line 0.1 h ago (938/938 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_4114233_tt_33283 | so_4114233_tt_33283 | sta | 0.7 | last meaningful line 0.2 h ago (933/933 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_4164671_ff_76645 | so_4164671_ff_76645 | sta | 0.7 | last meaningful line -0.0 h ago (6846/6846 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_4164671_tt_76645 | so_4164671_tt_76645 | sta | 0.7 | last meaningful line 0.2 h ago (1303/1303 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_425514_ff_51182 | so_425514_ff_51182 | sta | 0.4 | last meaningful line 0.0 h ago (2454/2454 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_425514_tt_51182 | so_425514_tt_51182 | sta | 0.4 | last meaningful line 0.0 h ago (2573/2573 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_474868_ff_32234 | so_474868_ff_32234 | sta | 0.3 | last meaningful line 0.0 h ago (1689/1689 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_474868_tt_32234 | so_474868_tt_32234 | sta | 0.3 | last meaningful line 0.0 h ago (1684/1684 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-926240 | kv3_hub_Eo | 3_4_place_resized | 3.2 | last meaningful line 0.3 h ago (507/507 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-2908265 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 1.0 | repair_Viol best 4033 last 4033 rows 740 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | ot-rb-1840375-2-check_digest | ot-rb-1840375-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-579009-0-check | ot-rb-579009-0-check | check | 0.5 | last meaningful line 0.2 h ago (382754/382754 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1771334-9954 | 1771334 | merged_1 | 1.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1976399-12325 | 1976399 | macros_only_2 | 1.4 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-326684-5351 | 326684 | merged_1 | 4.8 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3476717-15224 | 3476717 | run | 0.9 |  | NO-DATA: empty log |  |
| intel2 | otc-3525220-5817 | 3525220 | run | 0.9 |  | NO-DATA: empty log |  |
| intel2 | otc-371561-23925 | 371561 | merged_18 | 3.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3991567-11461 | 3991567 | merged_2 | 3.6 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3998931-750 | 3998931 | merged_3 | 0.7 | last meaningful line -0.0 h ago (713/713 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-406958-15280 | 406958 | merged_1 | 4.8 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 4.5 | last meaningful line 0.2 h ago (567/567 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | so_3904129_ff_51428 | so_3904129_ff_51428 | sta | 0.8 | last meaningful line 0.1 h ago (790/790 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_3904129_tt_51428 | so_3904129_tt_51428 | sta | 0.8 | last meaningful line 0.1 h ago (802/802 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_4011044_ff_16543 | so_4011044_ff_16543 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_4011044_tt_16543 | so_4011044_tt_16543 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_4086054_ff_73098 | so_4086054_ff_73098 | sta | 0.7 | last meaningful line 0.1 h ago (2271/2271 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_4086054_tt_73098 | so_4086054_tt_73098 | sta | 0.7 | last meaningful line 0.1 h ago (2293/2293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_2_route | 4.9 | drt_violations best 85252 last 85252 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-3522008 | phy_bridge__8_12 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (1318/1318 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | keen_cori | keen_cori | run2 | 0.0 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 53.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-113412-2-check | ot-rb-113412-2-check | check | 4.2 | last meaningful line 0.4 h ago (432591/432591 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 4.4 | last meaningful line 0.1 h ago (11332/11332 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | ot-rb-3203439-0-check | ot-rb-3203439-0-check | check | 0.6 | last meaningful line 0.2 h ago (11296/11296 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-3560826-0-check_gaps | ot-rb-3560826-0-check_gaps | check_gaps | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-4113416-0-check | ot-rb-4113416-0-check | check | 5.6 | last meaningful line 0.4 h ago (217044/217044 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel3 | otc-2595682-22769 | 2595682 | route | 1.0 | last meaningful line 0.1 h ago (538/538 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-2826894-11275 | 2826894 | macros_only_0 | 0.9 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-3779111-11920 | 3779111 | route | 0.2 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3875967-10017 | 3875967 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-3915886-14251 | 3915886 | debb7e83fb7d48b40cde1e53cc3f726dbce08d9aaced60e235c78a306973887b | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 0.3 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-2580055 | s2eco-sle_su_l0 | route | 1.0 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3614773 | s2eco-slw_su_l0 | route | 0.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_482197fd4b | seamrev_482197fd4b | check | 0.5 | last meaningful line 0.3 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | seamrev_815f2730bc | seamrev_815f2730bc | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_c0802103c4 | seamrev_c0802103c4 | regrid2 | 0.9 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | seamrev_daa5338438 | seamrev_daa5338438 | check | 0.5 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | check | 4.3 | last meaningful line 0.1 h ago (11332/11332 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | check | 4.3 | last meaningful line 0.1 h ago (11332/11332 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | so_2520190_short_debb7e83fb | so_2520190_short_debb7e83fb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_2980874_ff_83840 | so_2980874_ff_83840 | sta | 0.7 | last meaningful line -0.0 h ago (24031/24031 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_2980874_tt_83840 | so_2980874_tt_83840 | sta | 0.7 | last meaningful line -0.0 h ago (15702/15702 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | vigorous_sutherland | vigorous_sutherland | run2 | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.3 | last meaningful line 0.0 h ago (1184/1184 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 19.3 | last meaningful line 12.5 h ago (1485/2500 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 19.8 | last meaningful line 12.5 h ago (1502/2521 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3154427 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 14.7 | last meaningful line 9.0 h ago (71/71 lines) | PROGRESS: computing (0.92 cores), quiet 9.01 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 23.8 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best 128310 | PROGRESS: drt_violations: active iteration at 53232 < best completed total 128310 (in-iter |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 22.4 | drt_violations best 173647 last 173647 rows 1 | before-window best 173647, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 13.5 | last meaningful line 7.0 h ago (59/59 lines) | PROGRESS: computing (1 cores), quiet 7 h < 12 h: silence is not a stall while the CPU work |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 17.8 | last meaningful line 8.6 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 8.58 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | 5_1_grt | 21.8 | last meaningful line 0.3 h ago (3232/3238 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-pvso_t2a | m11hi-nr34-pvso_t2a | 5_1_grt | 12.8 | last meaningful line 11.4 h ago (448/1467 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | 5_1_grt | 10.6 | last meaningful line 8.6 h ago (418/1435 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
