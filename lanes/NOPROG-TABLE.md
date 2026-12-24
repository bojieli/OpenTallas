# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 00:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 137, 'NO-DATA': 33, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-392359 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 13.9 | overflow best 0.2153 last 0.512 rows 1589 | before-window best 0.2153, window best 0.2194 | NO-PROGRESS: overflow best 0.2194 vs 0.2153 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | 5_1_grt | 11.4 | grt rounds 19 overflow 13:1655 -> 14:1472 -> 15:1314 -> 16:1246 -> 17:1117 -> 18:1098 | GRT-LABEL: DESIGN-FAIL: overflow 2765 at round 10 > 1000 |  |
| epyc10 | dpkit-sle_fe_v2-4188269 | sle_fe_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-324413 | slw_su_c | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3806190 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.0 | last meaningful line 0.3 h ago (84/84 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3738392 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.0 | last meaningful line 0.8 h ago (83/83 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3725290 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-14100 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-3275234 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.8 | last meaningful line 0.0 h ago (1542/1542 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-3350331 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.7 | last meaningful line 0.0 h ago (1527/1527 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2511137 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.9292 last 0.9292 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-227537-22289 | 227537 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3019583-7388 | 3019583 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (13/13 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-374639-30732 | 374639 | shapes | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-38344-15459 | 38344 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-91377-14275 | 91377 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-pv38_eco-4154022 | s2eco-pv38_eco | route | 2.7 | last meaningful line 0.0 h ago (673/673 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 14.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 14.3 |  | NO-DATA: no log found |  |
| epyc10 | tiles_runs_kit2h_rt_tiles_t3_10 | tiles_runs_kit2h_rt_tiles_t3_10 | drt | 0.1 | last meaningful line 0.0 h ago (691/691 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_runs_kit2h_rt_tiles_t4_10 | tiles_runs_kit2h_rt_tiles_t4_10 | drt | 0.4 | last meaningful line 0.0 h ago (1152/1152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_runs_kit2h_rt_tiles_t4_22 | tiles_runs_kit2h_rt_tiles_t4_22 | drt | 0.0 | last meaningful line 0.0 h ago (636/636 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-glue-1648516 | glue | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | 3_3_place_gp | 0.3 | overflow best 0.0985 last 0.0985 rows 218 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-2034389 | svc_lo_dsdv_svc_rs__t2 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 53.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1865895-0-check | ot-rb-1865895-0-check | check | 0.3 | last meaningful line 0.0 h ago (21113/21113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1140212-16024 | 1140212 | merged_3 | 3.8 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1685970-22141 | 1685970 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-358431-4745 | 358431 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-736805-29376 | 736805 | merged_3 | 4.0 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2043152_pg_29937 | so_2043152_pg_29937 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_runs_kit2h_rt_tiles_t1_10 | tiles_runs_kit2h_rt_tiles_t1_10 | drt | 0.1 | last meaningful line 0.0 h ago (754/754 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_runs_kit2h_rt_tiles_t1_23 | tiles_runs_kit2h_rt_tiles_t1_23 | drt | 0.1 | last meaningful line 0.0 h ago (571/571 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_runs_kit2h_rt_tiles_t2_1 | tiles_runs_kit2h_rt_tiles_t2_1 | drt | 0.1 | last meaningful line 0.0 h ago (1009/1009 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_runs_kit2h_rt_tiles_t3_27 | tiles_runs_kit2h_rt_tiles_t3_27 | drt | 0.1 | last meaningful line 0.0 h ago (1122/1122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_runs_kit2h_rt_tiles_t4_15 | tiles_runs_kit2h_rt_tiles_t4_15 | drt | 0.1 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_runs_kit2h_rt_tiles_t5_14 | tiles_runs_kit2h_rt_tiles_t5_14 | drt | 0.1 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | trk-check-2032959 | trk-check | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | trk-check-2053001 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3275503 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 6.4 | overflow best 0.1999 last 0.7442 rows 151 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 6.3 | last meaningful line 0.4 h ago (439/440 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3345833 | dsdv_slice_c1x_C__t4 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-3394555 | dsdv_slice_c1x_C__t5 | 5_1_grt | 6.2 | last meaningful line 1.8 h ago (390/1403 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3354770 | dsdv_slice_c1x_C__t8 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2119127 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.5147 last 0.5147 rows 39 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2147028 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.6 | last meaningful line 0.3 h ago (64/64 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-3281971 | dsdv_slice_lepw_mu_C__t1 | 3_4_place_resized | 6.4 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.3 | last meaningful line 1.8 h ago (75/75 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.3 | overflow best 0.2938 last 0.3388 rows 881 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2143742 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 2.6 | last meaningful line 0.8 h ago (395/399 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.3 | last meaningful line 2.3 h ago (87/87 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.6 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 53.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1727536-0-check | ot-rb-1727536-0-check | check | 3.1 | last meaningful line 0.2 h ago (17913/17913 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | ot-rb-2870343-0-check | ot-rb-2870343-0-check | check | 1.7 | last meaningful line 0.2 h ago (9161/9161 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-2937995-28383 | 2937995 | gen_lint_yosys | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-32728-4306 | 32728 | otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3700239-5667 | 3700239 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-4062281-15730 | 4062281 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-4088171-10922 | 4088171 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-4190297-23692 | 4190297 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | s81dsdvlive-iqcont2 | s81dsdvlive-iqcont2 | - | 10.5 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_691fc3d985 | seamrev_691fc3d985 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_c0802103c4 | seamrev_c0802103c4 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_f6d861f599 | seamrev_f6d861f599 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_2332480_ff_22669 | so_2332480_ff_22669 | sta | 2.4 | last meaningful line -0.0 h ago (90715/90715 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | so_2332480_tt_22669 | so_2332480_tt_22669 | sta | 2.4 | last meaningful line 0.0 h ago (100810/100810 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | so_2993443_tt_27192 | so_2993443_tt_27192 | sta | 1.5 | last meaningful line 0.0 h ago (56986/56986 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 5.0 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-886568 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 3.3 | overflow best 0.2275 last 0.6159 rows 231 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3765037 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-173829-10080 | 173829 | macros_only_3 | 1.4 | last meaningful line 0.0 h ago (368/368 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2699605-26715 | 2699605 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-693638 | s2eco-dp_kv3_io_ft | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 3.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_36425b215b | seamrev_36425b215b | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_3f738f3f70 | seamrev_3f738f3f70 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_445d28edcf | seamrev_445d28edcf | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_9cad3fd591 | seamrev_9cad3fd591 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_1293591_ff_77874 | so_1293591_ff_77874 | sta | 0.8 | last meaningful line -0.0 h ago (49751/49751 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_1293591_tt_77874 | so_1293591_tt_77874 | sta | 0.8 | last meaningful line -0.0 h ago (61283/61283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_2066517_ff_56201 | so_2066517_ff_56201 | sta | 0.4 | last meaningful line 0.1 h ago (1796/1796 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2066517_tt_56201 | so_2066517_tt_56201 | sta | 0.4 | last meaningful line 0.1 h ago (1786/1786 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2076462_ff_41455 | so_2076462_ff_41455 | sta | 0.4 | last meaningful line 0.0 h ago (720/720 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2076462_tt_41455 | so_2076462_tt_41455 | sta | 0.4 | last meaningful line 0.0 h ago (857/857 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2701559_ff_89272 | so_2701559_ff_89272 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2701559_tt_89272 | so_2701559_tt_89272 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-504037 | coll_core | 3_3_place_gp | 1.2 | overflow best 0.0988 last 0.0988 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1807980 | sle_st_b_v1 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-1067304 | slw_fe_v1 | 3_3_place_gp | 1.0 | overflow best 0.0997 last 0.0997 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-605795 | slw_fe_v1 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-241001 | slw_sc_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dsdvlive_ctl | dsdvlive_ctl | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dsdvlive_swB | dsdvlive_swB | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 38.8 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 6.1 | last meaningful line 5.0 h ago (723/1740 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | otc-2676263-7407 | 2676263 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-606410-28356 | 606410 | route | 3.5 | last meaningful line 0.2 h ago (473/473 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-606764-21485 | 606764 | route | 3.5 | last meaningful line 0.2 h ago (473/473 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2060572 | s2eco-dp_kv3_hgi_v8 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-stm_v3_eco20-2681372 | s2eco-stm_v3_eco20 | route | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_42782edb43 | seamrev_42782edb43 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_52532d34ae | seamrev_52532d34ae | check | 0.2 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1022371_ff_22990 | so_1022371_ff_22990 | sta | 1.0 | last meaningful line 0.0 h ago (99588/99588 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_1022371_tt_22990 | so_1022371_tt_22990 | sta | 1.0 | last meaningful line 0.2 h ago (1315/1315 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_123493_short_df759cbb57 | so_123493_short_df759cbb57 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1362033_ff_94176 | so_1362033_ff_94176 | sta | 0.8 | last meaningful line -0.0 h ago (48197/48197 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_1362033_tt_94176 | so_1362033_tt_94176 | sta | 0.8 | last meaningful line -0.0 h ago (38769/38769 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_1362574_ff_93837 | so_1362574_ff_93837 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_1362574_tt_93837 | so_1362574_tt_93837 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_1466426_ff_97080 | so_1466426_ff_97080 | sta | 0.8 | last meaningful line 0.0 h ago (132555/132555 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_1466426_tt_97080 | so_1466426_tt_97080 | sta | 0.8 | last meaningful line 0.1 h ago (132573/132573 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_1653071_ff_10158 | so_1653071_ff_10158 | sta | 0.7 | last meaningful line 0.0 h ago (1941/1941 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_1653071_tt_10158 | so_1653071_tt_10158 | sta | 0.7 | last meaningful line 0.1 h ago (1931/1931 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2264383_short_01df04bc7d | so_2264383_short_01df04bc7d | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2280895_ff_24749 | so_2280895_ff_24749 | sta | 0.4 | last meaningful line 0.3 h ago (612/612 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2280895_tt_24749 | so_2280895_tt_24749 | sta | 0.4 | last meaningful line 0.1 h ago (1098/1098 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | trk-check-2755213 | trk-check | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | trk-geo-2733595 | trk-geo | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1894312 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 3.5 | overflow best 0.2214 last 0.3496 rows 375 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-2625965 | kv3_hgi_v1 | 5_2_route | 2.8 | drt_violations best 5485 last 5485 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.8578 last 0.8578 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3677439 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.8206 last 0.8206 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 4.8 | last meaningful line 0.5 h ago (1853/1854 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-2680690-24723 | 2680690 | run | 2.7 | last meaningful line 0.2 h ago (1444/1444 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-4019838-24103 | 4019838 | merged_1 | 1.6 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2917778 | s2eco-dp_phy_bridge__8_12 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | so_425514_short_1b25be8d6c | so_425514_short_1b25be8d6c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-926240 | kv3_hub_Eo | 3_5_place_dp | 3.9 | last meaningful line 0.3 h ago (145/145 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-2908265 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.1 h ago (1055/1055 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-579009-0-check | ot-rb-579009-0-check | check | 1.3 | last meaningful line 0.2 h ago (382762/382762 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-1771334-9954 | 1771334 | parent_only_2 | 2.2 | last meaningful line -0.0 h ago (302/302 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3040161-28079 | 3040161 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-326684-5351 | 326684 | merged_1 | 5.6 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-371561-23925 | 371561 | merged_32 | 4.1 | last meaningful line -0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3991567-11461 | 3991567 | landing | 4.3 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | otc-406958-15280 | 406958 | merged_0 | 5.5 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 5.3 | last meaningful line 0.1 h ago (577/577 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | so_4011044_ff_16543 | so_4011044_ff_16543 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | so_4011044_tt_16543 | so_4011044_tt_16543 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | so_4086054_short_2a0b115038 | so_4086054_short_2a0b115038 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_2_route | 5.6 | drt_violations best 85252 last 85252 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-921332 | cbf_q00_s2 | hold_gate | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-3522008 | phy_bridge__8_12 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (1336/1336 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 53.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-113412-4-check_digest | ot-rb-113412-4-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 5.1 | last meaningful line 0.4 h ago (11334/11334 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | ot-rb-3203439-0-check | ot-rb-3203439-0-check | check | 1.3 | last meaningful line 0.2 h ago (11306/11306 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | ot-rb-4113416-2-check_digest | ot-rb-4113416-2-check_digest | check_digest | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-25255-8224 | 25255 | run | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2595682-22769 | 2595682 | route | 1.8 | last meaningful line 0.4 h ago (542/542 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-3779111-11920 | 3779111 | route | 1.0 | last meaningful line 0.3 h ago (267/267 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-618962-13006 | 618962 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-677720-441 | 677720 | reach_orig | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 1.0 | last meaningful line 0.1 h ago (219/219 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-2580055 | s2eco-sle_su_l0 | route | 1.7 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3614773 | s2eco-slw_su_l0 | route | 1.0 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | seamrev_0f6cd4d3c2 | seamrev_0f6cd4d3c2 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_bca8a66a7f | seamrev_bca8a66a7f | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_c5df2595ff | seamrev_c5df2595ff | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_daa5338438 | seamrev_daa5338438 | check | 1.2 | last meaningful line 1.0 h ago (128/128 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | sta | 5.1 | last meaningful line -0.0 h ago (54134/54134 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | sta | 5.1 | last meaningful line -0.0 h ago (49816/49816 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.0 | last meaningful line 0.3 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 20.0 | last meaningful line 13.3 h ago (1485/2502 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 20.6 | last meaningful line 13.3 h ago (1502/2523 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 9.9 | drt_violations best 218585 last 218585 rows 1 | before-window best 218585, window best 218585 | PROGRESS: drt_violations: active iteration at 122301 < best completed total 218585 (in-ite |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3154427 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 15.5 | last meaningful line 9.8 h ago (71/71 lines) | PROGRESS: computing (0.93 cores), quiet 9.76 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 24.5 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 23.2 | drt_violations best 22983 last 22983 rows 2 | before-window best 173647, window best 22983 | PROGRESS: drt_violations improved 86.8 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 14.3 | last meaningful line 7.8 h ago (59/59 lines) | PROGRESS: computing (0.98 cores), quiet 7.75 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 18.5 | last meaningful line 9.3 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 9.33 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | 5_1_grt | 11.4 | last meaningful line 9.3 h ago (418/1437 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
