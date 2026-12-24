# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 08:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 172, 'NO-DATA': 40, 'KEEP': 6, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 6.9 | grt rounds 11 overflow 5:31851 -> 6:25568 -> 7:16167 -> 8:5585 -> 9:4299 -> 10:3624 | GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000 |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 12.8 | grt rounds 16 overflow 10:15064 -> 11:12992 -> 12:11776 -> 13:10797 -> 14:10095 -> 15:9657 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-701153 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.1 | overflow best 0.5028 last 0.6215 rows 78 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-782548 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 3.1 | overflow best 0.637 last 0.9562 rows 36 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-529995 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 3.2 | last meaningful line 0.1 h ago (1227/1227 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2675746 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.2187 last 0.2187 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | ot-rb-1238782-0-check | ot-rb-1238782-0-check | check | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1036628-2229 | 1036628 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1117716-27962 | 1117716 | route | 0.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-121509-15392 | 121509 | route | 0.8 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1290667-20046 | 1290667 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1307433-29156 | 1307433 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1318154-8048 | 1318154 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1439264-5141 | 1439264 | route | 2.7 | last meaningful line 0.2 h ago (470/470 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-2860010-15365 | 2860010 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3120087-11672 | 3120087 | run | 1.5 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-3454-13958 | 3454 | route | 0.9 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-403293-21841 | 403293 | route | 0.6 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-416512-27128 | 416512 | route | 0.6 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-418888-20348 | 418888 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-604731-14038 | 604731 | route | 0.5 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-616220-1049 | 616220 | route | 0.5 | last meaningful line 0.1 h ago (205/205 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-920946-1739 | 920946 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 22.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 22.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pv_v1-3676915 | kv3_pv_v1 | 3_2_place_iop | 1.1 | last meaningful line -0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-377033 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 3.5 | overflow best 0.6875 last 0.6875 rows 22 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 3.6 | overflow best 0.1971 last 0.1971 rows 47 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 61.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 2.8 | last meaningful line 0.6 h ago (835621/835621 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | ot-rb-565706-0-check | ot-rb-565706-0-check | check | 0.3 | last meaningful line 0.1 h ago (11662/11662 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ot-rb-612960-0-check | ot-rb-612960-0-check | check | 0.3 | last meaningful line 0.0 h ago (5571/5571 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ot-rb-696520-0-check | ot-rb-696520-0-check | check | 0.3 | last meaningful line 0.0 h ago (12346/12346 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1007341-18277 | 1007341 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1024302-21922 | 1024302 | route | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | shorts | 5.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-1952-28131 | 1952 | lb_1995_1995 | 0.8 | last meaningful line 0.8 h ago (117/117 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2291931-17913 | 2291931 | route | 2.1 | last meaningful line 0.2 h ago (422/422 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-327683-18290 | 327683 | run | 0.5 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-352466-30410 | 352466 | run | 0.5 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 0.9 | last meaningful line 0.2 h ago (257/257 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 0.8 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-571764-4492 | 571764 | run | 0.4 | last meaningful line -0.0 h ago (1491308/1491308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-619220-19377 | 619220 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-665478-23919 | 665478 | lb_1995_1995 | 0.3 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-724977-7672 | 724977 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-731634-31955 | 731634 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-899478-32280 | 899478 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-90863-19293 | 90863 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3977919 | s2eco-slw_su_l1 | route | 0.9 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_409493_ff_44498 | so_409493_ff_44498 | sta | 0.5 | last meaningful line 0.2 h ago (1397/1397 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_409493_tt_44498 | so_409493_tt_44498 | sta | 0.5 | last meaningful line 0.2 h ago (1397/1397 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_618848_ff_5681 | so_618848_ff_5681 | sta | 0.3 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_618848_tt_5681 | so_618848_tt_5681 | sta | 0.3 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_829598_ff_67093 | so_829598_ff_67093 | sta | 3.0 | last meaningful line 0.2 h ago (82778/82778 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | so_829598_tt_67093 | so_829598_tt_67093 | sta | 3.0 | last meaningful line 0.2 h ago (82832/82832 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 6.2 | overflow best 0.227 last 0.227 rows 147 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 6.8 | overflow best 0.2406 last 0.3305 rows 335 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | 1_synth | 3.5 | last meaningful line 0.2 h ago (55/55 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 17.9 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 1_2_yosys | 3.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 1_2_yosys | 3.6 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-976371 | hd_lep0N | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (10629/10629 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | generate_abstract | 32.5 | last meaningful line 1.1 h ago (69/69 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (1434/1434 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 61.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1054386-5905 | 1054386 | route | 1.9 | last meaningful line 0.1 h ago (390/390 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-1186936-18544 | 1186936 | gen_lint_yosys | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1212774-3134 | 1212774 | route | 1.7 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1287796-32007 | 1287796 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-1426708-27023 | 1426708 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1524436-31243 | 1524436 | generate_abstract | 1.3 | last meaningful line 0.8 h ago (69/69 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | parent_only_0 | 5.9 | last meaningful line -0.0 h ago (1289/1289 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2133085-27218 | 2133085 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-2153279-17774 | 2153279 | lb_997_997 | 0.6 | last meaningful line 0.5 h ago (116/116 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-570995-16456 | 570995 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-970764-2914 | 970764 | route | 2.0 | last meaningful line 0.2 h ago (418/418 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | seamrev_5e527e0a7a | seamrev_5e527e0a7a | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 4.6 | last meaningful line 3.0 h ago (780/1793 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.1 | last meaningful line 4.0 h ago (88/88 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.9 | last meaningful line 5.5 h ago (71/71 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 6.8 | last meaningful line 5.5 h ago (72/72 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-116421-6830 | 116421 | check | 0.3 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1467122-30655 | 1467122 | route | 1.9 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3446650-523 | 3446650 | route | 0.9 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3843935-20820 | 3843935 | route | 0.6 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3917587-30337 | 3917587 | route | 0.6 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-577401-6194 | 577401 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951-ins | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951-ins | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3498732_ff_17169 | so_3498732_ff_17169 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3498732_tt_17169 | so_3498732_tt_17169 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_4013452_short_a255188a07 | so_4013452_short_a255188a07 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_453050_ff_96144 | so_453050_ff_96144 | sta | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_453050_tt_96144 | so_453050_tt_96144 | sta | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 3_3_place_gp | 5.8 | overflow best 0.3045 last 0.305 rows 277 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_5_place_dp | 7.1 | repair_Remaining best 879326 last 879326 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | postcts_gate_FF | 5.5 | last meaningful line -0.0 h ago (83227/83227 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | tt_setup_repair | 4.8 | repair_TNS best 138898 last 138898 rows 573 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | pregrt_ff_hold | 5.1 | repair_TNS best 47599.2 last 47599.2 rows 484 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (6544/6544 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | hat_gate_before_TT | 8.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | tt_setup_repair | 3.8 | repair_TNS best 10535.5 last 10535.5 rows 858 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.3 | last meaningful line 2.5 h ago (97/97 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.1 | last meaningful line 2.3 h ago (99/99 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 46.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-2379347-28660 | 2379347 | route | 0.7 | last meaningful line 0.1 h ago (415/415 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2381110-29242 | 2381110 | route | 0.7 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-271556-23317 | 271556 | route | 2.1 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-3344721-19636 | 3344721 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-705044-4653 | 705044 | route | 1.8 | last meaningful line 0.0 h ago (485/485 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 2.5 | last meaningful line 0.1 h ago (3971/3971 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 2.5 | last meaningful line 0.1 h ago (5093/5093 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | so_3876608_short_e27a4a4b96 | so_3876608_short_e27a4a4b96 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 4.1 | overflow best 0.2831 last 0.3006 rows 373 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 4.0 | overflow best 0.2831 last 0.2992 rows 355 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (10291/10291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 4.9 | overflow best 0.2978 last 0.6021 rows 649 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | hgeo_h30_route | hgeo_h30_route | route | 0.9 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | lucid_morse | lucid_morse | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-731173-0-check | ot-rb-731173-0-check | check | 1.5 | last meaningful line 0.1 h ago (432582/432582 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-140177-4252 | 140177 | route | 1.9 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-1421478-25781 | 1421478 | route | 0.9 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1518767-1672 | 1518767 | route | 0.8 | last meaningful line 0.1 h ago (414/414 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 4.4 | last meaningful line 0.6 h ago (673/673 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-1648289-6039 | 1648289 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-1827180-796 | 1827180 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2283817-11574 | 2283817 | run | 0.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3642426-766 | 3642426 | merged_0 | 2.4 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_1874771_short_9d13c03eed | so_1874771_short_9d13c03eed | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2283487_ff_82875 | so_2283487_ff_82875 | sta | 0.1 | last meaningful line 0.0 h ago (734/734 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2283487_tt_82875 | so_2283487_tt_82875 | sta | 0.1 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2286862_ff_11645 | so_2286862_ff_11645 | sta | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2286862_tt_11645 | so_2286862_tt_11645 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2323563_ff_62848 | so_2323563_ff_62848 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2323563_tt_62848 | so_2323563_tt_62848 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | stupefied_sutherland | stupefied_sutherland | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.2 | last meaningful line 2.5 h ago (88/88 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-672680 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9029 last 0.9191 rows 19 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.8061 last 0.8061 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 0.4 | last meaningful line 0.1 h ago (9030/9030 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-250904-0-check | ot-rb-250904-0-check | check | 0.7 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-3840993-0-check | ot-rb-3840993-0-check | check | 0.9 | last meaningful line 0.1 h ago (118911/118911 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1403219-380 | 1403219 | route | 0.3 | last meaningful line 0.3 h ago (14/14 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 4.5 | last meaningful line 0.4 h ago (420/420 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-2016185-28718 | 2016185 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-2114506-14919 | 2114506 | geom_eolplaces | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 4.3 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | otc-2794124-29785 | 2794124 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3966856-12760 | 3966856 | check | 0.9 | last meaningful line 0.8 h ago (111/111 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 3.8 | last meaningful line 0.4 h ago (423/423 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | otc-522690-5267 | 522690 | run | 2.0 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417 | s2eco-dp_ot_s81sl_leaf__t27 | route | 2.9 | last meaningful line 0.1 h ago (476/476 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 5.1 | last meaningful line 0.6 h ago (410/410 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | so_1350315_short_3bc2808210 | so_1350315_short_3bc2808210 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1630297_ff_39820 | so_1630297_ff_39820 | sta | 0.2 | last meaningful line 0.0 h ago (42505/42505 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1630297_tt_39820 | so_1630297_tt_39820 | sta | 0.2 | last meaningful line 0.0 h ago (42491/42491 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1649564_ff_91326 | so_1649564_ff_91326 | sta | 0.2 | last meaningful line 0.0 h ago (42505/42505 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1649564_tt_91326 | so_1649564_tt_91326 | sta | 0.2 | last meaningful line 0.0 h ago (42491/42491 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1698396_ff_87133 | so_1698396_ff_87133 | sta | 0.2 | last meaningful line -0.0 h ago (3668/3668 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1698396_tt_87133 | so_1698396_tt_87133 | sta | 0.2 | last meaningful line -0.0 h ago (9562/9562 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1823450_ff_3820 | so_1823450_ff_3820 | sta | 0.2 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1823450_tt_3820 | so_1823450_tt_3820 | sta | 0.2 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1847481_ff_14959 | so_1847481_ff_14959 | sta | 0.2 | last meaningful line 0.0 h ago (768/768 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1847481_tt_14959 | so_1847481_tt_14959 | sta | 0.2 | last meaningful line 0.0 h ago (754/754 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2290975_ff_67864 | so_2290975_ff_67864 | sta | 1.5 | last meaningful line 0.5 h ago (790/790 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_2904443_short_dc021ef13c | so_2904443_short_dc021ef13c | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 7.4 | last meaningful line 0.4 h ago (393/394 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-4162456 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 1_1_yosys_canonicalize | 0.1 | last meaningful line -0.0 h ago (1993/1993 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-3474605 | kv3_pv_v12 | 2_1_floorplan | 0.4 | last meaningful line 0.2 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8521 last 0.8521 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3n-3358114 | kv3_pv_v3n | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 5_1_grt | 7.8 | last meaningful line 0.1 h ago (2498/2498 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 61.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2532481-12492 | 2532481 | drc | 4.0 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | otc-2855844-7586 | 2855844 | check | 0.8 | last meaningful line 0.8 h ago (125/125 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2961127-19793 | 2961127 | macros_only_1 | 0.8 |  | NO-DATA: empty log |  |
| intel3 | otc-3147203-24916 | 3147203 | check | 0.7 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3453532-15519 | 3453532 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-3458626-3842 | 3458626 | lb_997_997 | 0.5 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3702629-20588 | 3702629 | route | 3.1 | last meaningful line 0.1 h ago (460/460 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-3884994-14732 | 3884994 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3885555-27068 | 3885555 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-4053070-24491 | 4053070 | route | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-4055097-8116 | 4055097 | route | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-4163058-30720 | 4163058 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-4163059-24042 | 4163059 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 8.3 |  | NO-DATA: no log found |  |
| intel3 | so_1687661_short_69ca93e519 | so_1687661_short_69ca93e519 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_2997363_ff_30807 | so_2997363_ff_30807 | sta | 0.8 | last meaningful line 0.0 h ago (810/810 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_2997363_tt_30807 | so_2997363_tt_30807 | sta | 0.8 | last meaningful line 0.1 h ago (834/834 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_3085873_pg_64968 | so_3085873_pg_64968 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3782221_ff_90670 | so_3782221_ff_90670 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | so_3782221_tt_90670 | so_3782221_tt_90670 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | so_3856966_ff_65066 | so_3856966_ff_65066 | sta | 0.2 | last meaningful line 0.1 h ago (553/553 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3856966_tt_65066 | so_3856966_tt_65066 | sta | 0.2 | last meaningful line 0.1 h ago (570/570 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3887368_ff_50003 | so_3887368_ff_50003 | sta | 0.2 | last meaningful line 0.0 h ago (563/563 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3887368_tt_50003 | so_3887368_tt_50003 | sta | 0.2 | last meaningful line 0.0 h ago (563/563 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-775314 | s2eco-dp_col_h9_r1__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2296207-9968 | 2296207 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171-ins | s2eco-dp_col_h9_r0_p5__t1 | drv | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3879570-5701 | 3879570 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-454898-19292 | 454898 | run | 6.5 | last meaningful line -0.0 h ago (1631/1631 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 14.3 | drt_violations best 54379 last 54379 rows 3 | before-window best 225904, window best 54379 | PROGRESS: drt_violations improved 75.9 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 13.3 | last meaningful line 0.0 h ago (126/126 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 13.3 | last meaningful line 10.3 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 13.0 | last meaningful line 0.0 h ago (650/650 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 9.8 | last meaningful line 6.3 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 7.0 | last meaningful line 0.2 h ago (472/472 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 9.1 | last meaningful line 3.3 h ago (1545/1546 lines) | PROGRESS: log still growing |  |
