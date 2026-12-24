# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 05:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 127, 'NO-DATA': 43, 'KEEP': 2, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 14.4 | drt_violations best 3027 last 3027 rows 8 | before-window best 218585, window best 3027 | R5 iteration 5 report: 2257 of | DRT-BOX-STALL: iteration 5 report: 2257 of 3606 markers inside one 100 um box at x650 y450 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 9.8 | overflow best 0.2938 last 0.3278 rows 1791 | before-window best 0.2938, window best 0.3006 | NO-PROGRESS: overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 18.8 | last meaningful line 12.3 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 23.0 | last meaningful line 13.8 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 9.3 | grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | otc-19510-17317 | 19510 | otrun | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3825106-15573 | 3825106 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3880159-14985 | 3880159 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3883005-9432 | 3883005 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3898358-24767 | 3898358 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3919098-25617 | 3919098 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3965584-29835 | 3965584 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4002418-2716 | 4002418 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4037081-15036 | 4037081 | route | 0.2 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-79555-24970 | 79555 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-80767-9755 | 80767 | otrun | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | retime_tt_A | retime_tt_A | sta | 0.2 | last meaningful line 0.0 h ago (2471/2471 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_102822_ff_85738 | so_102822_ff_85738 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_102822_tt_85738 | so_102822_tt_85738 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 18.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 18.9 |  | NO-DATA: no log found |  |
| epyc10 | so_4058612_ff_37193 | so_4058612_ff_37193 | sta | 0.2 | last meaningful line 0.0 h ago (1127/1127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_4058612_tt_37193 | so_4058612_tt_37193 | sta | 0.2 | last meaningful line 0.0 h ago (1138/1138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_40996_ff_17196 | so_40996_ff_17196 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_40996_tt_17196 | so_40996_tt_17196 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_4118651_ff_11471 | so_4118651_ff_11471 | sta | 0.1 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_4118651_tt_11471 | so_4118651_tt_11471 | sta | 0.1 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-glue-1648516 | glue | postcts_gate_FF | 4.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | tt_setup_repair | 4.8 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 58.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1730227-0-check | ot-rb-1730227-0-check | check | 1.9 | last meaningful line 0.1 h ago (15378/15378 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-0-check | ot-rb-3031144-0-check | check | 1.0 | last meaningful line 0.1 h ago (15366/15366 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-111704-14711 | 111704 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1432592-13755 | 1432592 | macros_only_3 | 2.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-150425-19398 | 150425 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1595485-18624 | 1595485 | shorts | 4.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-3658604-28163 | 3658604 | ss | 0.6 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3935184-6326 | 3935184 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-4046645-8723 | 4046645 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4076462-11570 | 4076462 | drc_truth | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4099797-19314 | 4099797 | check | 0.2 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 3.0 | last meaningful line 0.2 h ago (1443/1443 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-56896-27551 | 56896 | drc_truth | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-59586-23874 | 59586 | run | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | diag | 0.8 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | pr4_995_diag | pr4_995_diag | diag | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-sle_fe_v1__cl8210183c_eco-2828341 | s2eco-sle_fe_v1 | route | 4.1 | last meaningful line 0.1 h ago (477/477 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 0.7 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 2.4 | last meaningful line 0.3 h ago (3939/3939 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 2.4 | last meaningful line 0.3 h ago (5061/5061 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_124204_ff_16428 | so_124204_ff_16428 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_124204_tt_16428 | so_124204_tt_16428 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 1_2_yosys | 3.3 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 3.2 | overflow best 0.604 last 0.6616 rows 48 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (6037/6037 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_3_fillcell | 29.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.8 | last meaningful line 1.0 h ago (15086/15086 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 4.5 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 4.5 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 57.8 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-fin-pvso_t2_rs | m11hi-fin-pvso_t2_rs | 6_report | 1.4 | last meaningful line 0.3 h ago (144/144 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | merged_0 | 4.3 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | macros_only_3 | 2.4 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2310802-24085 | 2310802 | merged_3 | 1.7 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3769765-25971 | 3769765 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_c4da42d37f | seamrev_c4da42d37f | check | 0.5 | last meaningful line 0.3 h ago (136/136 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_3616888_short_c876004392 | so_3616888_short_c876004392 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t0_12b | tiles_runs_kit2h_var_tiles_t0_12b | drt | 0.1 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27b | tiles_runs_kit2h_var_tiles_t2_27b | drt | 0.2 | last meaningful line 0.0 h ago (1001/1001 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t4_10b | tiles_runs_kit2h_var_tiles_t4_10b | drt | 0.2 | last meaningful line 0.0 h ago (729/729 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | acl-2585308 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (609/609 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2600351 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.6 | last meaningful line 0.5 h ago (88/88 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.4 | repair_Viol best 4040 last 4040 rows 125 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | abstract_exact | 27.7 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.4 | last meaningful line 2.0 h ago (71/71 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.3 | last meaningful line 2.0 h ago (72/72 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-123916-0-check | ot-rb-123916-0-check | check | 1.3 | last meaningful line 0.0 h ago (6184/6184 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 0.5 | last meaningful line 0.1 h ago (21413/21413 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1779225-23380 | 1779225 | so | 0.5 | last meaningful line 0.1 h ago (20/20 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1873996-29794 | 1873996 | gp | 0.5 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2196375-11264 | 2196375 | route | 0.3 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2499954-32347 | 2499954 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3024788-28984 | 3024788 | merged_0 | 4.3 | last meaningful line 0.0 h ago (863/863 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3977431-6312 | 3977431 | abstract_exact | 1.5 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 7.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 0.8 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | seamrev_b8ba193b0b | seamrev_b8ba193b0b | check | 1.0 | last meaningful line 0.8 h ago (133/133 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-1904879 | cbf_q00_s2 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.3 | last meaningful line 0.2 h ago (522/522 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 3.6 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (2097/2097 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-3994918 | sle_su_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5902/5902 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1669630 | slw_fe_v1 | 3_3_place_gp | 0.9 | overflow best 0.0986 last 0.0986 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-4095457 | slw_sc_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5747/5747 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | tt_setup_repair | 4.5 | repair_Viol best 705 last 705 rows 29 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.8 | overflow best 0.6354 last 0.6354 rows 29 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.6 | overflow best 0.767 last 0.767 rows 19 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3515063 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.2421 last 0.2421 rows 42 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 43.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3745729-0-check | ot-rb-3745729-0-check | check | 1.8 | last meaningful line 0.2 h ago (15370/15370 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | merged_3 | 3.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-3598866-5576 | 3598866 | merged_1 | 4.3 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_glue-1382030 | s2eco-dp_glue | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_b17e5205e8 | seamrev_b17e5205e8 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2138852_pg_29120 | so_2138852_pg_29120 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3821_ff_70957 | so_3821_ff_70957 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3821_tt_70957 | so_3821_tt_70957 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 1.4 | overflow best 0.3075 last 0.3266 rows 58 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.0 | last meaningful line 0.0 h ago (1111/1111 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 6.3 | last meaningful line 2.8 h ago (99/99 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | great_driscoll | great_driscoll | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 0.9 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1613192-8298 | 1613192 | otrun | 0.9 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2039621 | s2eco-dp_phy_bridge__8_12 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_1342998_pg_71911 | so_1342998_pg_71911 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 3.7 | overflow best 0.194 last 0.194 rows 46 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 3.5 | last meaningful line 0.1 h ago (15375/15375 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | otc-1292078-1175 | 1292078 | lb_1995_1995 | 1.2 | last meaningful line 1.0 h ago (169/169 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 4.1 | last meaningful line 0.4 h ago (1437/1437 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 1.0 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-2181201-24812 | 2181201 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 0.8 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | macros_only_3 | 0.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3428866-31235 | 3428866 | drvh | 0.5 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-3662496-12116 | 3662496 | lb_1995_1995 | 1.9 | last meaningful line 1.8 h ago (220/220 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3787411-32024 | 3787411 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 0.3 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-4052389-12684 | 4052389 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-4158500-32275 | 4158500 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-48901-27787 | 48901 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 1.6 | last meaningful line 0.3 h ago (272/272 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 3.5 | last meaningful line 0.2 h ago (418/418 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | so_1292856_ff_60014 | so_1292856_ff_60014 | sta | 1.2 | last meaningful line -0.0 h ago (74057/74057 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_1292856_tt_60014 | so_1292856_tt_60014 | sta | 1.2 | last meaningful line 0.2 h ago (1437/1437 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_2957885_ff_3337 | so_2957885_ff_3337 | sta | 0.6 | last meaningful line 0.0 h ago (2027/2027 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2957885_tt_3337 | so_2957885_tt_3337 | sta | 0.6 | last meaningful line 0.0 h ago (2049/2049 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_3842388_ff_14889 | so_3842388_ff_14889 | sta | 0.3 | last meaningful line 0.1 h ago (1053/1053 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_3842388_tt_14889 | so_3842388_tt_14889 | sta | 0.3 | last meaningful line 0.1 h ago (1053/1053 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_421234_ff_76787 | so_421234_ff_76787 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_421234_tt_76787 | so_421234_tt_76787 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 6_report | 10.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (382/1403 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 5_2_route | 4.0 | drt_violations best 21745 last 21745 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (9071/9071 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 5.6 | last meaningful line 3.3 h ago (1541/1542 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 58.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1029622-19770 | 1029622 | deck_pin | 4.5 | last meaningful line 4.4 h ago (1/1 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | otc-2492572-8622 | 2492572 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-2532481-12492 | 2532481 | gp | 0.5 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2708971-24575 | 2708971 | - | 3.4 |  | NO-DATA: no log found |  |
| intel3 | otc-3179220-30698 | 3179220 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-564552-17001 | 564552 | - | 4.8 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 4.8 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 5.5 | last meaningful line 0.2 h ago (554/554 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1513998 | s2eco-slw_su_l0 | route | 1.2 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | seamrev_4662a9b492 | seamrev_4662a9b492 | check | 1.0 | last meaningful line 0.8 h ago (125/125 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174-ins | s2eco-dp_col_h9_r1__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3429478-21855 | 3429478 | drvh | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 10.8 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 140206 < best completed total 225904 (in-ite |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 9.8 | last meaningful line 6.3 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.8 | last meaningful line 6.8 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 9.5 | last meaningful line 0.0 h ago (505/505 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 3.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 10.6 | last meaningful line 1.7 h ago (1761/1762 lines) | PROGRESS: log still growing |  |
