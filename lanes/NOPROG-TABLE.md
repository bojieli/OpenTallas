# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 151, 'NO-DATA': 45, 'KEEP': 7, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 15.2 | drt_violations best 1515 last 1515 rows 10 | before-window best 218585, window best 1515 | R5 iteration 5 report: 2257 o | DRT-BOX-STALL: iteration 5 report: 2257 of 3606 markers inside one 100 um box at x650 y450 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 10.5 | overflow best 0.2938 last 0.3441 rows 1980 | before-window best 0.2938, window best 0.2973 | NO-PROGRESS: overflow best 0.2973 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 23.8 | last meaningful line 14.6 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 14.6 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 11.4 | grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-701153 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-782548 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-529995 | ot_s81sl_kv_leaf__t2 | port_bind | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | ot-rb-565515-0-check | ot-rb-565515-0-check | check | 0.5 | last meaningful line 0.2 h ago (664487/664487 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1015859-6482 | 1015859 | run | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1157168-19282 | 1157168 | route | 0.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1160898-4514 | 1160898 | run | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1190185-28809 | 1190185 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1192443-4405 | 1192443 | route | 0.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1211841-21943 | 1211841 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1213933-13720 | 1213933 | drc_truth | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-1236952-23420 | 1236952 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1245589-31813 | 1245589 | otrun | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1247229-30871 | 1247229 | drc_truth | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-1268955-13014 | 1268955 | otrun | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3825106-15573 | 3825106 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3880159-14985 | 3880159 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-897324-13181 | 897324 | check | 0.3 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-903763-20811 | 903763 | check | 0.3 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | retime_ff_B | retime_ff_B | sta | 0.2 | last meaningful line 0.1 h ago (2471/2471 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_21a0fe0baf | seamrev_21a0fe0baf | check | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_cd57e1a9ec | seamrev_cd57e1a9ec | check | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_d29c6ba5e1 | seamrev_d29c6ba5e1 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1010802_pg_90266 | so_1010802_pg_90266 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1109876_ff_2880 | so_1109876_ff_2880 | sta | 0.1 | last meaningful line 0.0 h ago (1221/1221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1109876_tt_2880 | so_1109876_tt_2880 | sta | 0.1 | last meaningful line 0.0 h ago (1852/1852 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 19.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 19.6 |  | NO-DATA: no log found |  |
| epyc10 | so_40996_short_fa2ca451d2 | so_40996_short_fa2ca451d2 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_898802_short_869e27818e | so_898802_short_869e27818e | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_899004_short_82730a1967 | so_899004_short_82730a1967 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_931628_short_01df04bc7d | so_931628_short_01df04bc7d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | pregrt_ff_hold | 5.5 | repair_TNS best 5050.51 last 5050.51 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.8 | last meaningful line 0.2 h ago (631/631 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.8 | last meaningful line 0.1 h ago (665/665 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 59.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 0.1 | last meaningful line 0.0 h ago (833830/833830 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-1538642-2-check_digest | ot-rb-1538642-2-check_digest | check_digest | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | ot-rb-1730227-3-check_gaps | ot-rb-1730227-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-0-check | ot-rb-3031144-0-check | check | 1.7 | last meaningful line 0.1 h ago (15378/15378 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1118846-15226 | 1118846 | route | 0.1 | last meaningful line 0.1 h ago (802/802 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1208754-14617 | 1208754 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | macros_only_3 | 2.9 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | shorts | 5.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-333580-19947 | 333580 | route | 0.6 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 3.7 | last meaningful line 0.2 h ago (1498/1498 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-560008-4241 | 560008 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-696203-16719 | 696203 | route | 0.4 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-728557-6065 | 728557 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-749537-22299 | 749537 | check | 0.3 | last meaningful line 0.3 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-811150-23433 | 811150 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-916129-7649 | 916129 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-963955-30271 | 963955 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | pr4_995_clip | pr4_995_clip | clip | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | clip | 1.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 1.5 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 3.2 | last meaningful line 1.0 h ago (3939/3939 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 3.2 | last meaningful line 1.0 h ago (5061/5061 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | so_124204_short_8c8d549758 | so_124204_short_8c8d549758 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_419320_ff_97801 | so_419320_ff_97801 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_419320_tt_97801 | so_419320_tt_97801 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_829598_ff_67093 | so_829598_ff_67093 | sta | 0.3 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_829598_tt_67093 | so_829598_tt_67093 | sta | 0.3 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 3.4 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 4.0 | overflow best 0.4567 last 0.4567 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 3.9 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (6466/6466 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-103951 | hd_lep0N | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (470/470 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 6_report | 29.8 | last meaningful line 0.1 h ago (135/135 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 5.3 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 5.3 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 58.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-170565-25749 | 170565 | deck_pin | 5.1 | last meaningful line 5.0 h ago (1/1 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | macros_only_3 | 3.2 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-269434-1908 | 269434 | job | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_a08c879e33 | seamrev_a08c879e33 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_20172_short_76e72b9d6a | so_20172_short_76e72b9d6a | 6_report | 0.3 | last meaningful line 0.3 h ago (115/115 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3894271_short_76765eae96 | so_3894271_short_76765eae96 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27_a1 | tiles_runs_kit2h_var_tiles_t2_27_a1 | drt | 0.1 | last meaningful line 0.0 h ago (928/928 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t3_27_a1 | tiles_runs_kit2h_var_tiles_t3_27_a1 | drt | 0.1 | last meaningful line 0.0 h ago (1053/1053 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t4_10_a1 | tiles_runs_kit2h_var_tiles_t4_10_a1 | drt | 0.1 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.9 | last meaningful line 0.3 h ago (780/782 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2600351 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.8 | repair_Viol best 4032 last 4032 rows 1309 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.3 | last meaningful line 1.3 h ago (88/88 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9963 last 0.9963 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | stage1 | 28.5 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.1 | last meaningful line 2.8 h ago (71/71 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.1 | last meaningful line 2.8 h ago (72/72 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-123916-3-check_gaps | ot-rb-123916-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 1.3 | last meaningful line 0.2 h ago (21419/21419 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2499954-32347 | 2499954 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-3024788-28984 | 3024788 | merged_2 | 5.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3398312-5804 | 3398312 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3652283-27662 | 3652283 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-4056963-16115 | 4056963 | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 8.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 1.6 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | seamrev_fa932749b1 | seamrev_fa932749b1 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3838656_short_2818b49050 | so_3838656_short_2818b49050 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2874696 | cbf_q00_s2 | 3_3_place_gp | 0.2 | overflow best 0.1917 last 0.1917 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-coll_core-2907288 | coll_core | 2_1_floorplan | 0.2 | repair_Viol best 1485 last 1485 rows 1049 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 2_4_floorplan_pdn | 3.1 | last meaningful line 0.4 h ago (528/528 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 4.3 | overflow best 0.3276 last 0.4571 rows 61 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 4.2 | last meaningful line 0.5 h ago (492/1499 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.2664 last 0.2664 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | hat_gate_before_FF | 2.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-3994918 | sle_su_c | 3_3_place_gp | 1.1 | overflow best 0.099 last 0.099 rows 48 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (5997/5997 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (8643/8643 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (926/926 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 44.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3745729-3-check_gaps | ot-rb-3745729-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | shorts | 4.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3347121-4652 | 3347121 | run | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3347695-18674 | 3347695 | run | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3598866-5576 | 3598866 | merged_2 | 5.1 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | seamrev_594be99d4e | seamrev_594be99d4e | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3239690_ff_36244 | so_3239690_ff_36244 | sta | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3239690_tt_36244 | so_3239690_tt_36244 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3821_pg_70957 | so_3821_pg_70957 | pg_check | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q01_s2-3036459 | cbf_q01_s2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.2883 last 0.2883 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.5852 last 0.5852 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 2.2 | overflow best 0.3012 last 0.6259 rows 185 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.8 | last meaningful line 0.0 h ago (1177/1177 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2569727 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.0 | last meaningful line 3.5 h ago (99/99 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.8 | repair_Viol best 4671 last 4671 rows 708 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 1.7 | last meaningful line 0.2 h ago (667/667 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-2599709-9947 | 2599709 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2829889-31142 | 2829889 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2039621 | s2eco-dp_phy_bridge__8_12 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2570900_ff_81575 | so_2570900_ff_81575 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2570900_tt_81575 | so_2570900_tt_81575 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-glue-1854155 | glue | 3_3_place_gp | 0.3 | overflow best 0.5876 last 0.5876 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.4 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.7 | last meaningful line 0.2 h ago (639/639 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 4.2 | last meaningful line 0.4 h ago (15377/15377 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | otc-1092876-24874 | 1092876 | route | 0.5 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1285533-30438 | 1285533 | run | 0.5 |  | NO-DATA: empty log |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 4.9 | last meaningful line 0.6 h ago (1439/1439 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | otc-1570842-11814 | 1570842 | route | 0.4 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1806414-3476 | 1806414 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 1.7 | last meaningful line 0.2 h ago (281/281 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-2035160-10374 | 2035160 | drvh | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 1.6 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | merged_1 | 1.5 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 1.0 | last meaningful line 0.1 h ago (400/400 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-4052389-12684 | 4052389 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-4158500-32275 | 4158500 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-48901-27787 | 48901 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-692641-13620 | 692641 | drvh | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-848797-5352 | 848797 | route | 0.6 | last meaningful line 0.2 h ago (121/121 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417 | s2eco-dp_ot_s81sl_leaf__t27 | route | 0.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 2.3 | last meaningful line 0.3 h ago (398/398 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 4.3 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | so_1292856_short_66feaea5ef | so_1292856_short_66feaea5ef | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2957885_ff_3337 | so_2957885_ff_3337 | sta | 1.4 | last meaningful line 0.1 h ago (85360/85360 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | so_2957885_tt_3337 | so_2957885_tt_3337 | sta | 1.4 | last meaningful line 0.1 h ago (85382/85382 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | so_3842388_ff_14889 | so_3842388_ff_14889 | sta | 1.1 | last meaningful line 0.0 h ago (3050/3050 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_3842388_tt_14889 | so_3842388_tt_14889 | sta | 1.1 | last meaningful line 0.1 h ago (3082/3082 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_421234_ff_76787 | so_421234_ff_76787 | sta | 0.8 | last meaningful line 0.2 h ago (1052/1052 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_421234_tt_76787 | so_421234_tt_76787 | sta | 0.8 | last meaningful line 0.2 h ago (1118/1118 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (2189/2189 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 6_report | 4.7 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | pregrt_ff_hold | 5.1 | repair_TNS best 8091.97 last 8091.97 rows 794 | YOUNG: stage 0.4 h < 1 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 59.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3665872-0-check | ot-rb-3665872-0-check | check | 0.4 | last meaningful line 0.0 h ago (9144/9144 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1029622-19770 | 1029622 | shorts | 5.2 |  | NO-DATA: empty log |  |
| intel3 | otc-2532481-12492 | 2532481 | gp | 1.2 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-3265047-22614 | 3265047 | check | 0.7 | last meaningful line 0.5 h ago (163/163 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3702629-20588 | 3702629 | route | 0.4 | last meaningful line 0.1 h ago (137/137 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3780758-12246 | 3780758 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-4139109-7393 | 4139109 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-4174197-16472 | 4174197 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-564552-17001 | 564552 | - | 5.6 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 5.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1513998 | s2eco-slw_su_l0 | route | 2.0 | last meaningful line 0.0 h ago (1403/1403 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | seamrev_7b07499719 | seamrev_7b07499719 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 0.8 | last meaningful line 0.5 h ago (3306/3306 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 0.8 | last meaningful line 0.5 h ago (3308/3308 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_3175732_short_434fbb43a9 | so_3175732_short_434fbb43a9 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_720208_pg_89898 | so_720208_pg_89898 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-73325 | s2eco-dp_col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2831471 | s2eco-dp_col_h9_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-1809759 | s2eco-dp_col_h9_r2__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_ff_86796 | so_1155133_ff_86796 | sta | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_tt_86796 | so_1155133_tt_86796 | sta | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 11.6 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 98978 < best completed total 225904 (in-iter |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 10.5 | last meaningful line 7.0 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 10.5 | last meaningful line 7.5 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 10.3 | last meaningful line 0.0 h ago (535/535 lines) | PROGRESS: log still growing |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 10.1 | last meaningful line 0.5 h ago (1869/1870 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 6.4 | last meaningful line 2.0 h ago (1543/1544 lines) | PROGRESS: log still growing |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 6.3 | last meaningful line 0.2 h ago (606/606 lines) | PROGRESS: log still growing |  |
