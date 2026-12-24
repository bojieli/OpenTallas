# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 2, 'YOUNG': 143, 'NO-DATA': 43, 'KEEP': 11, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 14.9 | drt_violations best 2653 last 2653 rows 9 | before-window best 218585, window best 2653 | R5 iteration 5 report: 2257 of | DRT-BOX-STALL: iteration 5 report: 2257 of 3606 markers inside one 100 um box at x650 y450 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 10.3 | overflow best 0.2938 last 0.3383 rows 1920 | before-window best 0.2938, window best 0.2973 | NO-PROGRESS: overflow best 0.2973 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 19.3 | last meaningful line 12.8 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 23.5 | last meaningful line 14.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 11.1 | grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 9.8 | grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-701153 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-782548 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-529995 | ot_s81sl_kv_leaf__t2 | selrange | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | ot-rb-565515-0-check | ot-rb-565515-0-check | check | 0.2 | last meaningful line 0.0 h ago (664479/664479 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3825106-15573 | 3825106 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-3880159-14985 | 3880159 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-888417-1643 | 888417 | check | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-897324-13181 | 897324 | check | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-903763-20811 | 903763 | check | 0.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | retime_ff_A | retime_ff_A | sta | 0.2 | last meaningful line 0.1 h ago (2468/2468 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | retime_tt_B | retime_tt_B | sta | 0.2 | last meaningful line 0.0 h ago (4800/4800 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_451d353087 | seamrev_451d353087 | check | 0.4 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_b2780b708d | seamrev_b2780b708d | check | 0.4 | last meaningful line 0.3 h ago (122/122 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_d047a83d84 | seamrev_d047a83d84 | check | 0.5 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_102822_short_7eb9bcf07c | so_102822_short_7eb9bcf07c | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 19.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 19.4 |  | NO-DATA: no log found |  |
| epyc10 | so_898802_ff_43380 | so_898802_ff_43380 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_898802_tt_43380 | so_898802_tt_43380 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_899004_ff_65489 | so_899004_ff_65489 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_899004_tt_65489 | so_899004_tt_65489 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | tt_setup_repair | 5.3 | repair_Violations best 13818 last 13818 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (620/620 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.6 | last meaningful line 0.0 h ago (661/661 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 58.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1538642-2-check_digest | ot-rb-1538642-2-check_digest | check_digest | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | ot-rb-1730227-2-check_digest | ot-rb-1730227-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-0-check | ot-rb-3031144-0-check | check | 1.5 | last meaningful line 0.1 h ago (15374/15374 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | def | 2.7 | last meaningful line 2.7 h ago (5/5 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | shorts | 5.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-333580-19947 | 333580 | route | 0.4 | last meaningful line 0.1 h ago (213/213 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 3.5 | last meaningful line 0.0 h ago (1496/1496 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-540526-18233 | 540526 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-560008-4241 | 560008 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-696203-16719 | 696203 | route | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-728557-6065 | 728557 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-741815-10841 | 741815 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-744087-14407 | 744087 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-749537-22299 | 749537 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-777118-10122 | 777118 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-811150-23433 | 811150 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | diag | 1.3 | last meaningful line 0.3 h ago (31/31 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-sle_fe_v1__cl8210183c_eco-2828341 | s2eco-sle_fe_v1 | route | 4.6 | last meaningful line 0.0 h ago (797/797 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 1.2 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 2.9 | last meaningful line 0.8 h ago (3939/3939 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 2.9 | last meaningful line 0.8 h ago (5061/5061 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | so_419320_ff_97801 | so_419320_ff_97801 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_419320_tt_97801 | so_419320_tt_97801 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_829598_ff_67093 | so_829598_ff_67093 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_829598_tt_67093 | so_829598_tt_67093 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 3.2 | last meaningful line 1.3 h ago (133/133 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 3.8 | overflow best 0.8312 last 0.8537 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 3.7 | last meaningful line 0.1 h ago (484/484 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (6409/6409 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 6_report | 29.5 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (15293/15293 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 5.0 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 5.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 58.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-fin-pvso_t2_rs | m11hi-fin-pvso_t2_rs | 6_report | 1.9 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | merged_3 | 4.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | macros_only_3 | 2.9 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2310802-24085 | 2310802 | shorts | 2.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-3769765-25971 | 3769765 | 6_report | 0.6 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-50927-14813 | 50927 | geom_eol_batch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ppr-hrb_lep0N_3_place-48022 | ppr-hrb_lep0N_3_place | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_c4da42d37f | seamrev_c4da42d37f | check | 1.0 | last meaningful line 0.8 h ago (136/136 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_20172_short_76e72b9d6a | so_20172_short_76e72b9d6a | 6_report | 0.0 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3894271_ff_32085 | so_3894271_ff_32085 | sta | 0.4 | last meaningful line -0.0 h ago (21830/21830 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_3894271_tt_32085 | so_3894271_tt_32085 | sta | 0.4 | last meaningful line 0.0 h ago (63742/63742 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t3_27rr | tiles_runs_kit2h_var_tiles_t3_27rr | drt | 0.1 | last meaningful line 0.0 h ago (1055/1055 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t4_10b | tiles_runs_kit2h_var_tiles_t4_10b | drt | 0.7 | last meaningful line 0.0 h ago (1071/1071 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (763/779 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2600351 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.6 | repair_Viol best 4032 last 4032 rows 366 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.1 | last meaningful line 1.0 h ago (88/88 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | stage1 | 28.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.9 | last meaningful line 2.5 h ago (71/71 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.8 | last meaningful line 2.5 h ago (72/72 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-123916-2-check_digest | ot-rb-123916-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 1.0 | last meaningful line 0.2 h ago (21417/21417 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2196375-11264 | 2196375 | route | 0.8 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2499954-32347 | 2499954 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3024788-28984 | 3024788 | merged_3 | 4.8 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3398312-5804 | 3398312 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-504991-26825 | 504991 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 8.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 1.3 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | seamrev_fa932749b1 | seamrev_fa932749b1 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-1904879 | cbf_q00_s2 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.8 | last meaningful line 0.2 h ago (528/528 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 4.1 | overflow best 0.3733 last 0.4203 rows 26 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 3.9 | last meaningful line 0.3 h ago (492/496 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.2 h ago (373/373 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | tt_setup_repair_grt | 2.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-3994918 | sle_su_c | 3_3_place_gp | 0.8 | overflow best 0.598 last 0.598 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (5954/5954 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | pregrt_ff_hold | 5.0 | last meaningful line 0.0 h ago (790/790 lines) | YOUNG: evidence 0.3 h < 2.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8318/8318 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (914/914 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.1 | overflow best 0.1983 last 0.1983 rows 44 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 43.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3745729-2-check_digest | ot-rb-3745729-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | merged_8 | 3.8 | last meaningful line -0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2798486-17146 | 2798486 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2799469-19470 | 2799469 | geom_eol_batch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2800464-3275 | 2800464 | job | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3598866-5576 | 3598866 | merged_2 | 4.8 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_b17e5205e8 | seamrev_b17e5205e8 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3821_ff_70957 | so_3821_ff_70957 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_3821_tt_70957 | so_3821_tt_70957 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01_s2-3036459 | cbf_q01_s2 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7716 last 0.7716 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8036 last 0.8036 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 1.9 | overflow best 0.3015 last 0.5479 rows 143 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.5 | last meaningful line 0.0 h ago (1159/1159 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2569727 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 6.8 | last meaningful line 3.3 h ago (99/99 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4671 last 4671 rows 72 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 1.4 | last meaningful line 0.5 h ago (665/665 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-2599709-9947 | 2599709 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2829889-31142 | 2829889 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2039621 | s2eco-dp_phy_bridge__8_12 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_2570900_ff_81575 | so_2570900_ff_81575 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_2570900_tt_81575 | so_2570900_tt_81575 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-glue-1854155 | glue | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 4.0 | last meaningful line 0.2 h ago (15377/15377 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | otc-1092876-24874 | 1092876 | route | 0.3 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1285533-30438 | 1285533 | run | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 4.6 | last meaningful line 0.4 h ago (1439/1439 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | otc-1570842-11814 | 1570842 | route | 0.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1806414-3476 | 1806414 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 1.5 | last meaningful line 0.3 h ago (280/280 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 1.3 | last meaningful line 0.2 h ago (267/267 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | merged_1 | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 0.8 | last meaningful line 0.2 h ago (286/286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-4052389-12684 | 4052389 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-4158500-32275 | 4158500 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-48901-27787 | 48901 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-692641-13620 | 692641 | drvh | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-848797-5352 | 848797 | route | 0.4 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417-ins | s2eco-dp_ot_s81sl_leaf__t27-1504417-ins | drv | 0.1 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 2.1 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 4.0 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | so_1292856_short_66feaea5ef | so_1292856_short_66feaea5ef | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2957885_ff_3337 | so_2957885_ff_3337 | sta | 1.1 | last meaningful line 0.3 h ago (2271/2271 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_2957885_tt_3337 | so_2957885_tt_3337 | sta | 1.1 | last meaningful line 0.3 h ago (2293/2293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_3842388_ff_14889 | so_3842388_ff_14889 | sta | 0.8 | last meaningful line 0.0 h ago (2863/2863 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_3842388_tt_14889 | so_3842388_tt_14889 | sta | 0.8 | last meaningful line 0.0 h ago (3076/3076 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_421234_ff_76787 | so_421234_ff_76787 | sta | 0.5 | last meaningful line 0.0 h ago (1046/1046 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_421234_tt_76787 | so_421234_tt_76787 | sta | 0.5 | last meaningful line 0.0 h ago (1112/1112 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (2171/2171 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 6_report | 4.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | pregrt_ff_hold | 4.8 | repair_TNS best 86947.7 last 86947.7 rows 97 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 6.1 | last meaningful line 1.8 h ago (1543/1544 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 58.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3665872-0-check | ot-rb-3665872-0-check | check | 0.2 | last meaningful line 0.0 h ago (9027/9027 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1029622-19770 | 1029622 | deck_pin | 5.0 | last meaningful line 4.9 h ago (1/1 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | otc-2532481-12492 | 2532481 | gp | 1.0 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3265047-22614 | 3265047 | check | 0.4 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3380486-30108 | 3380486 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3702629-20588 | 3702629 | route | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3780758-12246 | 3780758 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 5.3 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 5.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 6.0 | last meaningful line 0.4 h ago (556/556 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1513998 | s2eco-slw_su_l0 | route | 1.7 | last meaningful line 0.1 h ago (464/464 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | seamrev_7b07499719 | seamrev_7b07499719 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | serene_rhodes | serene_rhodes | dec | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 0.6 | last meaningful line 0.3 h ago (3306/3306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 0.6 | last meaningful line 0.3 h ago (3308/3308 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_3175732_short_434fbb43a9 | so_3175732_short_434fbb43a9 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3466085_short_f528f15c88 | so_3466085_short_f528f15c88 | kit_views | 0.3 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3737994_short_f13163598a | so_3737994_short_f13163598a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3738028_short_f13163598a | so_3738028_short_f13163598a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3757353_pg_8015 | so_3757353_pg_8015 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3757707_short_f13163598a | so_3757707_short_f13163598a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-787999-31454 | 787999 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_720208_ff_89898 | so_720208_ff_89898 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_720208_tt_89898 | so_720208_tt_89898 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_725080_ff_96413 | so_725080_ff_96413 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_725080_tt_96413 | so_725080_tt_96413 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174 | s2eco-dp_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2831471 | s2eco-dp_col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-626394-23729 | 626394 | drvh | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-1809759 | s2eco-dp_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_ff_86796 | so_1155133_ff_86796 | sta | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_tt_86796 | so_1155133_tt_86796 | sta | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 11.3 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 98978 < best completed total 225904 (in-iter |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 10.3 | last meaningful line 6.8 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 10.3 | last meaningful line 7.3 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 7.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 10.0 | last meaningful line 0.0 h ago (525/525 lines) | PROGRESS: log still growing |  |
