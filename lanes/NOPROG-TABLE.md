# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 04:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 2, 'YOUNG': 126, 'NO-DATA': 45, 'KEEP': 1, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 13.9 | drt_violations best 3606 last 3606 rows 6 | before-window best 218585, window best 3606 | R5 iteration 5 report: 2257 of | DRT-BOX-STALL: iteration 5 report: 2257 of 3606 markers inside one 100 um box at x650 y450 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 9.3 | overflow best 0.2938 last 0.3318 rows 1683 | before-window best 0.2938, window best 0.3006 | NO-PROGRESS: overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 22.5 | last meaningful line 13.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1367185 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.6 | overflow best 0.5028 last 0.5832 rows 81 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1578078 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 3.5 | overflow best 0.5915 last 0.8492 rows 48 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 2_1_floorplan | 24.0 | last meaningful line 1.0 h ago (108/108 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3725290 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.1 | last meaningful line 4.8 h ago (86/86 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | ot-rb-3060697-0-check | ot-rb-3060697-0-check | check | 0.2 | last meaningful line 0.0 h ago (3370/3370 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3271039-8434 | 3271039 | route | 0.2 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3424103-16308 | 3424103 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3455690-15616 | 3455690 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-3015819 | s2eco-dp_kv3_pv_v4n | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | retime_tt_A | retime_tt_A | sta | 0.2 | last meaningful line 0.1 h ago (2469/2469 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_451d353087 | seamrev_451d353087 | check | 0.6 | last meaningful line 0.5 h ago (124/124 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | seamrev_b2780b708d | seamrev_b2780b708d | check | 0.6 | last meaningful line 0.5 h ago (122/122 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | seamrev_d047a83d84 | seamrev_d047a83d84 | check | 0.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2510343_short_a0a3c82108 | so_2510343_short_a0a3c82108 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2846913_ff_5679 | so_2846913_ff_5679 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2846913_tt_5679 | so_2846913_tt_5679 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 18.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 18.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3084152_ff_81962 | so_3084152_ff_81962 | sta | 0.2 | last meaningful line 0.0 h ago (1133/1133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3084152_tt_81962 | so_3084152_tt_81962 | sta | 0.2 | last meaningful line 0.0 h ago (1144/1144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-glue-1648516 | glue | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (1193/1199 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (6704/6704 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 57.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1538642-0-check | ot-rb-1538642-0-check | check | 1.6 | last meaningful line 0.1 h ago (15373/15373 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | ot-rb-1730227-0-check | ot-rb-1730227-0-check | check | 1.4 | last meaningful line 0.1 h ago (15372/15372 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-0-check | ot-rb-3031144-0-check | check | 0.5 | last meaningful line 0.3 h ago (15230/15230 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | ot-rb-3157906-0-check | ot-rb-3157906-0-check | check | 0.4 | last meaningful line 0.0 h ago (6003/6003 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | macros_only_1 | 1.7 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | merged_2 | 4.4 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3036954-19644 | 3036954 | drc_truth | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-3630474-10192 | 3630474 | run | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3648309-31856 | 3648309 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3658604-28163 | 3658604 | run | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3932285-12340 | 3932285 | run | 3.0 | last meaningful line 0.1 h ago (1443/1443 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 2.5 | last meaningful line 0.2 h ago (1439/1439 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | dbg2 | 0.3 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_glue_eco2c-3251964 | s2eco-dp_glue_eco2c | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_fe_v1__cl8210183c_eco-2828341 | s2eco-sle_fe_v1 | route | 3.6 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 0.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 1.9 | last meaningful line 0.5 h ago (3933/3933 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 1.9 | last meaningful line 0.5 h ago (5055/5055 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_2418597_ff_61057 | so_2418597_ff_61057 | sta | 0.9 | last meaningful line 0.1 h ago (100062/100062 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_2429382_tt_43036 | so_2429382_tt_43036 | sta | 0.9 | last meaningful line 0.1 h ago (93626/93626 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-573247 | dsdv_slice_c1x_C__t3 | 1_2_yosys | 3.3 | last meaningful line -0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 2.8 | last meaningful line 1.0 h ago (131/131 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.7 | overflow best 0.6694 last 0.9172 rows 4 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.3 | last meaningful line 0.5 h ago (15086/15086 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 4.0 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 4.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 57.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-fin-pvso_t2_rs | m11hi-fin-pvso_t2_rs | 6_report | 0.9 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | deck_pin | 3.8 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | macros_only_0 | 1.9 | last meaningful line 0.0 h ago (350/350 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2205863-2424 | 2205863 | gen_lint_yosys | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2310802-24085 | 2310802 | macros_only_3 | 1.2 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2446723-5420 | 2446723 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_2125822_ff_33291 | so_2125822_ff_33291 | sta | 1.4 | last meaningful line 0.0 h ago (87447/87447 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_2149951_ff_66026 | so_2149951_ff_66026 | sta | 1.4 | last meaningful line 0.0 h ago (90220/90220 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_2149951_tt_66026 | so_2149951_tt_66026 | sta | 1.4 | last meaningful line -0.0 h ago (89568/89568 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_3347155_short_6b205ef77a | so_3347155_short_6b205ef77a | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t0_12yn | tiles_runs_kit2h_var_tiles_t0_12yn | drt | 0.5 | last meaningful line 0.0 h ago (985/985 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t11_25 | tiles_runs_kit2h_var_tiles_t11_25 | drt | 0.2 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t11_25A | tiles_runs_kit2h_var_tiles_t11_25A | drt | 0.1 | last meaningful line 0.0 h ago (722/722 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t11_25B | tiles_runs_kit2h_var_tiles_t11_25B | drt | 0.2 | last meaningful line 0.0 h ago (779/779 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t11_26A | tiles_runs_kit2h_var_tiles_t11_26A | drt | 0.2 | last meaningful line 0.0 h ago (832/832 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27yn | tiles_runs_kit2h_var_tiles_t2_27yn | drt | 0.6 | last meaningful line 0.0 h ago (1310/1310 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27yp | tiles_runs_kit2h_var_tiles_t2_27yp | drt | 0.2 | last meaningful line 0.0 h ago (997/997 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t4_10yn | tiles_runs_kit2h_var_tiles_t4_10yn | drt | 0.6 | last meaningful line 0.0 h ago (1050/1050 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t4_10yp | tiles_runs_kit2h_var_tiles_t4_10yp | drt | 0.7 | last meaningful line 0.0 h ago (1062/1062 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6684/6684 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.1 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | abstract_exact | 27.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.9 | last meaningful line 1.5 h ago (71/71 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.8 | last meaningful line 1.5 h ago (72/72 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-123916-0-check | ot-rb-123916-0-check | check | 0.8 | last meaningful line 0.0 h ago (6174/6174 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 0.0 | last meaningful line 0.0 h ago (21163/21163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1772155-21666 | 1772155 | sigs_cand | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1774465-20982 | 1774465 | sigs_cand | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1779225-23380 | 1779225 | sigs_cand | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3024788-28984 | 3024788 | merged_1 | 3.8 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3977431-6312 | 3977431 | abstract_exact | 1.0 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_lep0N-1632779 | s2eco-dp_hd_lep0N | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 7.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 0.3 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_3dde386ff3 | seamrev_3dde386ff3 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_b8ba193b0b | seamrev_b8ba193b0b | check | 0.5 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_34469_ff_74403 | so_34469_ff_74403 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_34469_tt_74403 | so_34469_tt_74403 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-1904879 | cbf_q00_s2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.2 h ago (517/517 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_1_place_gp_skip_io | 3.1 | overflow best 0.5309 last 0.5309 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (354/354 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5614/5614 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1669630 | slw_fe_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | tt_setup_repair | 4.0 | repair_TNS best 14751.1 last 14751.1 rows 246 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.3 | overflow best 0.8162 last 0.8162 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3515063 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.8227 last 0.8227 rows 20 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 42.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3745729-0-check | ot-rb-3745729-0-check | check | 1.3 | last meaningful line 0.3 h ago (15364/15364 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | merged_2 | 2.8 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2796801-27917 | 2796801 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3598866-5576 | 3598866 | merged_0 | 3.8 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_glue-1382030 | s2eco-dp_glue | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2060572 | s2eco-dp_kv3_hgi_v8 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_aa938376ac | seamrev_aa938376ac | check | 0.5 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_2138852_ff_29120 | so_2138852_ff_29120 | sta | 0.2 | last meaningful line 0.1 h ago (641/641 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2138852_tt_29120 | so_2138852_tt_29120 | sta | 0.2 | last meaningful line 0.0 h ago (642/642 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.5 | last meaningful line 0.0 h ago (1054/1054 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 5.8 | last meaningful line 2.3 h ago (99/99 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | epic_chandrasekhar | epic_chandrasekhar | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1363578-0-check | ot-rb-1363578-0-check | check | 0.6 | last meaningful line 0.0 h ago (6179/6179 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1430500-18006 | 1430500 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1445834-15428 | 1445834 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1453146-5668 | 1453146 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1488749-5328 | 1488749 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 0.4 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1613192-8298 | 1613192 | otrun | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1717697-2126 | 1717697 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1998910-633 | 1998910 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1998911-7291 | 1998911 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2000924-31329 | 2000924 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1133011_short_7896ec9040 | so_1133011_short_7896ec9040 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1342998_ff_71911 | so_1342998_ff_71911 | sta | 0.6 | last meaningful line 0.1 h ago (2114/2114 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_1342998_tt_71911 | so_1342998_tt_71911 | sta | 0.6 | last meaningful line 0.1 h ago (2128/2128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_1396509_short_7792ade06c | so_1396509_short_7792ade06c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 3.2 | overflow best 0.2983 last 0.3064 rows 42 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 3.0 | last meaningful line 0.2 h ago (15371/15371 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | otc-1292078-1175 | 1292078 | lb_1995_1995 | 0.7 | last meaningful line 0.5 h ago (169/169 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 3.6 | last meaningful line 0.4 h ago (1435/1435 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 0.5 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2181201-24812 | 2181201 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 0.3 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | parent_only.clip | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3127664-19695 | 3127664 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3218893-22408 | 3218893 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3662496-12116 | 3662496 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-627270-5224 | 627270 | drc_truth | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 1.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 3.0 | last meaningful line 0.4 h ago (414/414 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | so_1292856_ff_60014 | so_1292856_ff_60014 | sta | 0.7 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_1292856_tt_60014 | so_1292856_tt_60014 | sta | 0.7 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2957885_ff_3337 | so_2957885_ff_3337 | sta | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2957885_tt_3337 | so_2957885_tt_3337 | sta | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_4122990_short_0114babfbd | so_4122990_short_0114babfbd | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_4135516_short_0114babfbd | so_4135516_short_0114babfbd | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (365/381 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 5_2_route | 3.5 | drt_violations best 21745 last 21745 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (8920/8920 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 5.1 | last meaningful line 2.8 h ago (1541/1542 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 57.9 |  | NO-DATA: no log found |  |
| intel3 | ot-canary-2506061 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-1029622-19770 | 1029622 | deck_pin | 4.0 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | otc-2492572-8622 | 2492572 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2708971-24575 | 2708971 | - | 2.9 |  | NO-DATA: no log found |  |
| intel3 | otc-564552-17001 | 564552 | - | 4.3 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 4.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 5.0 | last meaningful line 0.4 h ago (550/550 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1513998 | s2eco-slw_su_l0 | route | 0.7 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_4662a9b492 | seamrev_4662a9b492 | check | 0.5 | last meaningful line 0.3 h ago (125/125 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb7e88dd2-2988474 | s2eco-dp_col_h9_r2__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 10.3 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 142673 < best completed total 225904 (in-ite |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 9.3 | last meaningful line 5.8 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 28.5 | drt_violations best 0 last 0 rows 19 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.3 | last meaningful line 6.3 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 9.0 | last meaningful line 0.0 h ago (482/482 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 18.3 | last meaningful line 11.8 h ago (59/59 lines) | PROGRESS: computing (0.99 cores), quiet 11.75 h < 12 h: silence is not a stall while the C |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | 5_1_grt | 1.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 10.1 | last meaningful line 1.3 h ago (1761/1762 lines) | PROGRESS: log still growing |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 8.8 | last meaningful line 1.3 h ago (1865/1866 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_2_route | 9.6 | drt_violations best 1033 last 1033 rows 4 | before-window best 85252, window best 1033 | PROGRESS: drt_violations improved 98.8 % in window |  |
