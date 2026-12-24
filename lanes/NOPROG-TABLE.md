# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'YOUNG': 120, 'NO-DATA': 37, 'KEEP': 1, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 14.2 | drt_violations best 3182 last 3182 rows 7 | before-window best 218585, window best 3182 | R5 iteration 5 report: 2257 of | DRT-BOX-STALL: iteration 5 report: 2257 of 3606 markers inside one 100 um box at x650 y450 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 9.5 | overflow best 0.2938 last 0.3367 rows 1736 | before-window best 0.2938, window best 0.3006 | NO-PROGRESS: overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 18.5 | last meaningful line 12.0 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 22.8 | last meaningful line 13.6 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 13.6 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc10 | ot-rb-3060697-0-check | ot-rb-3060697-0-check | check | 0.5 | last meaningful line 0.1 h ago (3380/3380 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3825106-15573 | 3825106 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3880159-14985 | 3880159 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3883005-9432 | 3883005 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3898358-24767 | 3898358 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 18.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 18.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-glue-1648516 | glue | 5_1_grt | 4.6 | last meaningful line 0.3 h ago (1193/1228 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (7038/7038 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 58.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1538642-0-check | ot-rb-1538642-0-check | check | 1.8 | last meaningful line 0.1 h ago (15377/15377 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | ot-rb-1730227-0-check | ot-rb-1730227-0-check | check | 1.7 | last meaningful line 0.2 h ago (15374/15374 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-0-check | ot-rb-3031144-0-check | check | 0.7 | last meaningful line 0.1 h ago (15362/15362 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | ot-rb-3157906-1-probe | ot-rb-3157906-1-probe | probe | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | deck_pin | 1.9 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | merged_3 | 4.7 | last meaningful line 0.0 h ago (1010/1010 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3630474-10192 | 3630474 | run | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3658604-28163 | 3658604 | run | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3819340-2706 | 3819340 | landing | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3879288-16888 | 3879288 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3932285-12340 | 3932285 | run | 3.2 | last meaningful line 0.4 h ago (1443/1443 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-3935184-6326 | 3935184 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3963714-16806 | 3963714 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-454898-19292 | 454898 | run | 2.7 | last meaningful line 0.2 h ago (1441/1441 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | diag | 0.6 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | pr4_995_diag | pr4_995_diag | diag | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_glue_eco2c-3251964 | s2eco-dp_glue_eco2c | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_fe_v1__cl8210183c_eco-2828341 | s2eco-sle_fe_v1 | route | 3.8 | last meaningful line 0.2 h ago (473/473 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 0.5 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 2.2 | last meaningful line 0.2 h ago (3939/3939 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 2.2 | last meaningful line 0.2 h ago (5061/5061 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | so_2418597_short_5dea9380ad | so_2418597_short_5dea9380ad | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2429382_short_e2093c3e6a | so_2429382_short_e2093c3e6a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2914123_short_ee9bc57c97 | so_2914123_short_ee9bc57c97 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-573247 | dsdv_slice_c1x_C__t3 | synth_odb_v | 3.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | selrange | 3.0 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.9 | overflow best 0.6479 last 0.8368 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.5 | last meaningful line 0.8 h ago (15086/15086 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 4.3 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 4.3 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 57.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-fin-pvso_t2_rs | m11hi-fin-pvso_t2_rs | 6_report | 1.2 | last meaningful line 0.2 h ago (144/144 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | deck_pin | 4.1 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | macros_only_1 | 2.1 | last meaningful line 0.0 h ago (803/803 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2310802-24085 | 2310802 | merged_0 | 1.5 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2446723-5420 | 2446723 | gen_lint_yosys | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3497681-25486 | 3497681 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3556992-19867 | 3556992 | route | 0.0 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_c4da42d37f | seamrev_c4da42d37f | check | 0.2 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2149951_short_a4b1f498c4 | so_2149951_short_a4b1f498c4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3347155_short_6b205ef77a | so_3347155_short_6b205ef77a | 6_report | 0.3 | last meaningful line 0.2 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3391020_short_c876004392 | so_3391020_short_c876004392 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t0_12yn | tiles_runs_kit2h_var_tiles_t0_12yn | drt | 0.7 | last meaningful line 0.0 h ago (1101/1101 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27yn | tiles_runs_kit2h_var_tiles_t2_27yn | drt | 0.8 | last meaningful line 0.0 h ago (1562/1562 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27yp | tiles_runs_kit2h_var_tiles_t2_27yp | drt | 0.5 | last meaningful line 0.0 h ago (1390/1390 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.3 | last meaningful line 0.3 h ago (88/88 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | abstract_exact | 27.4 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.1 | last meaningful line 1.8 h ago (71/71 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.1 | last meaningful line 1.8 h ago (72/72 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-123916-0-check | ot-rb-123916-0-check | check | 1.1 | last meaningful line 0.1 h ago (6178/6178 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 0.3 | last meaningful line 0.1 h ago (21289/21289 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1779225-23380 | 1779225 | so | 0.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1873996-29794 | 1873996 | trim | 0.2 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2196375-11264 | 2196375 | route | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3024788-28984 | 3024788 | deck_pin | 4.1 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | otc-3977431-6312 | 3977431 | abstract_exact | 1.2 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_lep0N-1632779 | s2eco-dp_hd_lep0N | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 7.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 0.6 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_b8ba193b0b | seamrev_b8ba193b0b | check | 0.7 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_34469_ff_74403 | so_34469_ff_74403 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_34469_tt_74403 | so_34469_tt_74403 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-1904879 | cbf_q00_s2 | 3_3_place_gp | 0.6 | overflow best 0.1427 last 0.147 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.1 h ago (520/520 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_1_place_gp_skip_io | 3.3 | overflow best 0.3409 last 0.4023 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (371/371 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (2078/2078 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (115/115 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-3994918 | sle_su_c | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5874/5874 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1669630 | slw_fe_v1 | 3_3_place_gp | 0.7 | overflow best 0.3186 last 0.3186 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-4095457 | slw_sc_v1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | tt_setup_repair | 4.3 | repair_TNS best 3137.41 last 3137.41 rows 782 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.5 | overflow best 0.7739 last 0.784 rows 16 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.3 | overflow best 0.7691 last 0.7799 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3515063 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.6032 last 0.6032 rows 32 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 43.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3745729-0-check | ot-rb-3745729-0-check | check | 1.5 | last meaningful line 0.1 h ago (15368/15368 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | merged_22 | 3.0 | last meaningful line -0.0 h ago (541/541 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3598866-5576 | 3598866 | merged_0 | 4.1 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-4111906-15593 | 4111906 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-4163632-13468 | 4163632 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_glue-1382030 | s2eco-dp_glue | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_aa938376ac | seamrev_aa938376ac | check | 0.7 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2138852_ff_29120 | so_2138852_ff_29120 | sta | 0.5 | last meaningful line -0.0 h ago (72216/72216 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_2138852_tt_29120 | so_2138852_tt_29120 | sta | 0.5 | last meaningful line -0.0 h ago (44559/44559 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 2_1_floorplan | 0.3 | repair_Viol best 2815 last 2815 rows 339 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 2_1_floorplan | 0.3 | repair_Viol best 2815 last 2815 rows 205 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 1.2 | overflow best 0.3669 last 0.3669 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.8 | last meaningful line 0.0 h ago (1080/1080 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 6.0 | last meaningful line 2.5 h ago (99/99 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | interesting_northcutt | interesting_northcutt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1363578-2-check_digest | ot-rb-1363578-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 0.7 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1613192-8298 | 1613192 | otrun | 0.6 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2000924-31329 | 2000924 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2185955-13542 | 2185955 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2039621 | s2eco-dp_phy_bridge__8_12 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1133011_short_7896ec9040 | so_1133011_short_7896ec9040 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_1342998_ff_71911 | so_1342998_ff_71911 | sta | 0.8 | last meaningful line 0.1 h ago (107552/107552 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_1342998_tt_71911 | so_1342998_tt_71911 | sta | 0.8 | last meaningful line 0.0 h ago (107566/107566 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 3.4 | overflow best 0.2012 last 0.2012 rows 45 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 3.2 | last meaningful line 0.1 h ago (15373/15373 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | otc-1292078-1175 | 1292078 | lb_1995_1995 | 1.0 | last meaningful line 0.8 h ago (169/169 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 3.9 | last meaningful line 0.1 h ago (1437/1437 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 0.7 | last meaningful line 0.2 h ago (145/145 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-2181201-24812 | 2181201 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 0.6 | last meaningful line 0.2 h ago (137/137 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | macros_only_0 | 0.5 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3428866-31235 | 3428866 | drvh | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3662496-12116 | 3662496 | lb_1995_1995 | 1.7 | last meaningful line 1.5 h ago (220/220 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-3787411-32024 | 3787411 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 0.0 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-627270-5224 | 627270 | drc_truth | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 1.3 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 3.3 | last meaningful line 0.2 h ago (416/416 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | so_1292856_ff_60014 | so_1292856_ff_60014 | sta | 1.0 | last meaningful line 0.0 h ago (1351/1351 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_1292856_tt_60014 | so_1292856_tt_60014 | sta | 1.0 | last meaningful line 0.2 h ago (1428/1428 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_2957885_ff_3337 | so_2957885_ff_3337 | sta | 0.4 | last meaningful line 0.1 h ago (1295/1295 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_2957885_tt_3337 | so_2957885_tt_3337 | sta | 0.4 | last meaningful line 0.1 h ago (1318/1318 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_3842388_ff_14889 | so_3842388_ff_14889 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3842388_tt_14889 | so_3842388_tt_14889 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_3_fillcell | 9.9 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (382/1397 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 5_2_route | 3.7 | drt_violations best 21745 last 21745 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (8984/8984 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 5.4 | last meaningful line 3.0 h ago (1541/1542 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 58.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1029622-19770 | 1029622 | deck_pin | 4.2 | last meaningful line 4.1 h ago (1/1 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2492572-8622 | 2492572 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-2532481-12492 | 2532481 | trim | 0.2 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2708971-24575 | 2708971 | - | 3.2 |  | NO-DATA: no log found |  |
| intel3 | otc-564552-17001 | 564552 | - | 4.6 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 4.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 5.3 | last meaningful line 0.2 h ago (552/552 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1513998 | s2eco-slw_su_l0 | route | 1.0 | last meaningful line 0.1 h ago (399/399 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | seamrev_4662a9b492 | seamrev_4662a9b492 | check | 0.8 | last meaningful line 0.5 h ago (125/125 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3429478-21855 | 3429478 | drvh | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 10.6 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 140206 < best completed total 225904 (in-ite |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 9.5 | last meaningful line 6.0 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 28.8 | drt_violations best 0 last 0 rows 19 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.5 | last meaningful line 6.5 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 9.3 | last meaningful line 0.1 h ago (492/492 lines) | PROGRESS: log still growing |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 10.4 | last meaningful line 1.5 h ago (1761/1762 lines) | PROGRESS: log still growing |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 9.1 | last meaningful line 1.5 h ago (1865/1866 lines) | PROGRESS: log still growing |  |
