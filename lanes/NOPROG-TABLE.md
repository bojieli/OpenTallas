# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'NO-DATA': 43, 'YOUNG': 134, 'KEEP': 4, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 14.7 | drt_violations best 2653 last 2653 rows 9 | before-window best 218585, window best 2653 | R5 iteration 5 report: 2257 of | DRT-BOX-STALL: iteration 5 report: 2257 of 3606 markers inside one 100 um box at x650 y450 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 10.0 | overflow best 0.2938 last 0.3249 rows 1852 | before-window best 0.2938, window best 0.3006 | NO-PROGRESS: overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 19.0 | last meaningful line 12.5 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 23.3 | last meaningful line 14.1 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 14.1 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 9.6 | grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | otc-3825106-15573 | 3825106 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3880159-14985 | 3880159 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3883005-9432 | 3883005 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3898358-24767 | 3898358 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3919098-25617 | 3919098 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | retime_ff_A | retime_ff_A | sta | 0.2 | last meaningful line 0.1 h ago (2468/2468 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_451d353087 | seamrev_451d353087 | check | 0.2 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_b2780b708d | seamrev_b2780b708d | check | 0.2 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_d047a83d84 | seamrev_d047a83d84 | check | 0.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_102822_pg_85738 | so_102822_pg_85738 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 19.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 19.1 |  | NO-DATA: no log found |  |
| epyc10 | so_4058612_short_a0a3c82108 | so_4058612_short_a0a3c82108 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_40996_ff_17196 | so_40996_ff_17196 | sta | 0.3 | last meaningful line 0.0 h ago (2566/2566 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_40996_tt_17196 | so_40996_tt_17196 | sta | 0.3 | last meaningful line 0.0 h ago (3035/3035 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_4118651_pg_11471 | so_4118651_pg_11471 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 58.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1538642-2-check_digest | ot-rb-1538642-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-1730227-0-check | ot-rb-1730227-0-check | check | 2.2 | last meaningful line 0.2 h ago (15380/15380 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-0-check | ot-rb-3031144-0-check | check | 1.2 | last meaningful line 0.1 h ago (15370/15370 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | macros_only_3 | 2.4 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | shorts | 5.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-212777-8930 | 212777 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-319532-1089 | 319532 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-333580-19947 | 333580 | route | 0.1 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3658604-28163 | 3658604 | run | 0.8 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3935184-6326 | 3935184 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-4076462-11570 | 4076462 | drc_truth | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-430257-5681 | 430257 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 3.2 | last meaningful line 0.2 h ago (1445/1445 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-470265-2428 | 470265 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-56896-27551 | 56896 | drc_truth | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | diag | 1.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-sle_fe_v1__cl8210183c_eco-2828341 | s2eco-sle_fe_v1 | route | 4.3 | last meaningful line 0.2 h ago (479/479 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 1.0 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 2.7 | last meaningful line 0.5 h ago (3939/3939 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 2.7 | last meaningful line 0.5 h ago (5061/5061 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | so_124204_ff_16428 | so_124204_ff_16428 | sta | 0.3 | last meaningful line 0.0 h ago (1108/1108 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_124204_tt_16428 | so_124204_tt_16428 | sta | 0.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_419320_ff_97801 | so_419320_ff_97801 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_419320_tt_97801 | so_419320_tt_97801 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.9 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 3.5 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 3.4 | overflow best 0.197 last 0.1985 rows 77 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (6338/6338 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 6_report | 29.3 | last meaningful line 0.2 h ago (41/41 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (15277/15277 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 4.8 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 4.8 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 58.0 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-fin-pvso_t2_rs | m11hi-fin-pvso_t2_rs | 6_report | 1.7 | last meaningful line 0.5 h ago (145/145 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | merged_0 | 4.6 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | macros_only_3 | 2.6 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2310802-24085 | 2310802 | parent_only_0 | 2.0 | last meaningful line -0.0 h ago (836/836 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3769765-25971 | 3769765 | 6_report | 0.3 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3989213-31503 | 3989213 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_c4da42d37f | seamrev_c4da42d37f | check | 0.7 | last meaningful line 0.5 h ago (136/136 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_3894271_ff_32085 | so_3894271_ff_32085 | sta | 0.1 | last meaningful line 0.0 h ago (462/462 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3894271_tt_32085 | so_3894271_tt_32085 | sta | 0.1 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27b | tiles_runs_kit2h_var_tiles_t2_27b | drt | 0.4 | last meaningful line 0.0 h ago (1557/1557 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t4_10b | tiles_runs_kit2h_var_tiles_t4_10b | drt | 0.5 | last meaningful line 0.0 h ago (955/955 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | acl-2585308 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2600351 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.8 | last meaningful line 0.8 h ago (88/88 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.6 | repair_Viol best 4040 last 4040 rows 1340 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | stage1 | 27.9 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.6 | last meaningful line 2.3 h ago (71/71 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.6 | last meaningful line 2.3 h ago (72/72 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-123916-0-check | ot-rb-123916-0-check | check | 1.6 | last meaningful line 0.2 h ago (6186/6186 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 0.8 | last meaningful line 0.2 h ago (21415/21415 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1779225-23380 | 1779225 | so | 0.8 | last meaningful line 0.3 h ago (20/20 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1873996-29794 | 1873996 | gp | 0.7 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2196375-11264 | 2196375 | route | 0.6 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2499954-32347 | 2499954 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3024788-28984 | 3024788 | deck_pin | 4.6 | last meaningful line 4.5 h ago (1/1 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | otc-3977431-6312 | 3977431 | stage1 | 1.7 | last meaningful line 0.7 h ago (3/3 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 8.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 1.1 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | seamrev_b8ba193b0b | seamrev_b8ba193b0b | check | 1.2 | last meaningful line 1.0 h ago (133/133 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-1904879 | cbf_q00_s2 | 3_4_place_resized | 1.1 | last meaningful line 0.3 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.1 h ago (526/526 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 3.8 | overflow best 0.5209 last 0.5209 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (475/491 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (370/370 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2182/2182 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-3994918 | sle_su_c | 3_1_place_gp_skip_io | 0.6 | overflow best 0.0996 last 0.0996 rows 47 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 1.9 | last meaningful line 0.3 h ago (5902/5902 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1669630 | slw_fe_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | pregrt_ff_hold | 4.8 | repair_TNS best 9820.46 last 9820.46 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.0 | overflow best 0.2552 last 0.2552 rows 41 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.8 | overflow best 0.6121 last 0.6121 rows 31 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3515063 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 43.5 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3745729-0-check | ot-rb-3745729-0-check | check | 2.0 | last meaningful line 0.1 h ago (15374/15374 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | merged_37 | 3.5 | last meaningful line -0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3598866-5576 | 3598866 | merged_3 | 4.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_b17e5205e8 | seamrev_b17e5205e8 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2138852_short_c4cbeef9b1 | so_2138852_short_c4cbeef9b1 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3821_ff_70957 | so_3821_ff_70957 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3821_tt_70957 | so_3821_tt_70957 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | beautiful_burnell | beautiful_burnell | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.2 h ago (91/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.2 h ago (91/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 1.7 | overflow best 0.3015 last 0.4794 rows 102 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.3 | last meaningful line 0.0 h ago (1135/1135 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2569727 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.2 | repair_Viol best 4040 last 4040 rows 650 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 6.5 | last meaningful line 3.0 h ago (99/99 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (698/698 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 1.2 | last meaningful line 0.3 h ago (665/665 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2570352-15998 | 2570352 | route | 0.2 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2599709-9947 | 2599709 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2039621 | s2eco-dp_phy_bridge__8_12 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1342998_short_8aae576efa | so_1342998_short_8aae576efa | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2570900_ff_81575 | so_2570900_ff_81575 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2570900_tt_81575 | so_2570900_tt_81575 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_4_place_resized | 3.9 | last meaningful line 0.1 h ago (777/777 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 3.7 | last meaningful line 0.4 h ago (15375/15375 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | otc-1079143-19509 | 1079143 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1092876-24874 | 1092876 | route | 0.0 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1133683-29662 | 1133683 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 4.4 | last meaningful line 0.2 h ago (1439/1439 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 1.2 | last meaningful line 0.2 h ago (279/279 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-2181201-24812 | 2181201 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 1.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | merged_0 | 1.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3662496-12116 | 3662496 | lb_1995_1995 | 2.2 | last meaningful line 2.0 h ago (220/220 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-3787411-32024 | 3787411 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 0.5 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-4052389-12684 | 4052389 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-4158500-32275 | 4158500 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-48901-27787 | 48901 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-692641-13620 | 692641 | drvh | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-848797-5352 | 848797 | route | 0.1 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 1.8 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 3.8 | last meaningful line 0.4 h ago (418/418 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | so_1292856_pg_60014 | so_1292856_pg_60014 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2957885_ff_3337 | so_2957885_ff_3337 | sta | 0.9 | last meaningful line 0.0 h ago (2271/2271 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_2957885_tt_3337 | so_2957885_tt_3337 | sta | 0.9 | last meaningful line 0.0 h ago (2293/2293 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_3842388_ff_14889 | so_3842388_ff_14889 | sta | 0.6 | last meaningful line 0.2 h ago (1873/1873 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_3842388_tt_14889 | so_3842388_tt_14889 | sta | 0.6 | last meaningful line 0.2 h ago (1895/1895 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_421234_ff_76787 | so_421234_ff_76787 | sta | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_421234_tt_76787 | so_421234_tt_76787 | sta | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | generate_abstract | 10.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 4.1 | repair_Remaining best 128086 last 128086 rows 253 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 5_2_route | 4.2 | drt_violations best 1115 last 1115 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (9303/9303 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 5.9 | last meaningful line 1.5 h ago (1543/1544 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | hardcore_goodall | hardcore_goodall | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 58.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1029622-19770 | 1029622 | shorts | 4.7 |  | NO-DATA: empty log |  |
| intel3 | otc-2532481-12492 | 2532481 | gp | 0.7 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3265047-22614 | 3265047 | check | 0.2 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3380486-30108 | 3380486 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3466634-29722 | 3466634 | trim | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 5.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 5.8 | last meaningful line 0.2 h ago (556/556 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1513998 | s2eco-slw_su_l0 | route | 1.5 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | seamrev_7b07499719 | seamrev_7b07499719 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 0.3 | last meaningful line 0.0 h ago (3306/3306 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 0.3 | last meaningful line 0.0 h ago (3308/3308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_3175732_ff_16727 | so_3175732_ff_16727 | sta | 0.2 | last meaningful line 0.0 h ago (1590/1591 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3175732_tt_16727 | so_3175732_tt_16727 | sta | 0.2 | last meaningful line 0.0 h ago (859/859 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3384771_short_f13163598a | so_3384771_short_f13163598a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3466085_short_f528f15c88 | so_3466085_short_f528f15c88 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174-ins | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-626394-23729 | 626394 | drvh | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_ff_86796 | so_1155133_ff_86796 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_tt_86796 | so_1155133_tt_86796 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-glue-1790887 | glue | tt_setup_repair | 5.0 | repair_TNS best 0 last 0 rows 143 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 11.1 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 104108 < best completed total 225904 (in-ite |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 10.0 | last meaningful line 6.5 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 10.0 | last meaningful line 7.0 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 9.8 | last meaningful line 0.0 h ago (514/514 lines) | PROGRESS: log still growing |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 10.9 | last meaningful line 2.0 h ago (1761/1762 lines) | PROGRESS: log still growing |  |
