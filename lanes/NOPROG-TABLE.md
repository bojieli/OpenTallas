# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 182, 'NO-DATA': 41, 'KEEP': 7, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 12.1 | grt rounds 15 overflow 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 -> 13:10797 -> 14:10095 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-701153 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.319 last 0.319 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-782548 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.5888 last 0.6174 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-529995 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.5 | last meaningful line 0.1 h ago (1032/1032 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2675746 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-rb-565515-0-check | ot-rb-565515-0-check | check | 2.5 | last meaningful line 0.4 h ago (664501/664501 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-120067-5441 | 120067 | route | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-121509-15392 | 121509 | route | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1439264-5141 | 1439264 | route | 1.9 | last meaningful line 0.1 h ago (423/423 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-2860010-15365 | 2860010 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3120087-11672 | 3120087 | run | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3311151-24176 | 3311151 | lb_1995_1995 | 0.7 | last meaningful line 0.7 h ago (120/120 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3319383-25337 | 3319383 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3352031-1099 | 3352031 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3454-13958 | 3454 | route | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3577460-2678 | 3577460 | route | 0.5 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3594792-18574 | 3594792 | route | 0.5 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | seamrev_8410e8e09c | seamrev_8410e8e09c | check | 0.8 | last meaningful line 0.7 h ago (120/120 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_e9f7e1739b | seamrev_e9f7e1739b | check | 0.8 | last meaningful line 0.7 h ago (120/120 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 21.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 21.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pv_v1-3676915 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 2.8 | last meaningful line 0.3 h ago (656/656 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.8757 last 0.8774 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | great_williamson | great_williamson | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 61.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 2.1 | last meaningful line 1.0 h ago (835619/835619 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | ot-rb-2201577-0-check | ot-rb-2201577-0-check | check | 1.4 | last meaningful line 0.1 h ago (12367/12367 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | ot-rb-3031144-3-check_gaps | ot-rb-3031144-3-check_gaps | check_gaps | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | def | 4.9 | last meaningful line 2.8 h ago (5/5 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-1952-28131 | 1952 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2291931-17913 | 2291931 | route | 1.3 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2861886-20781 | 2861886 | merged_1 | 0.9 | last meaningful line 0.0 h ago (767/767 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2873382-28359 | 2873382 | merged_10 | 0.9 | last meaningful line -0.0 h ago (302/302 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3072118-10760 | 3072118 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3323881-21545 | 3323881 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3433805-7183 | 3433805 | check | 0.5 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3435118-4762 | 3435118 | check | 0.5 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-35169-13428 | 35169 | cls | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3538852-11651 | 3538852 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4135525-31641 | 4135525 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4522-31095 | 4522 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-454898-19292 | 454898 | run | 5.7 | last meaningful line 0.2 h ago (1512/1512 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | pr4_995_clip3 | pr4_995_clip3 | clip3 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | clip3 | 3.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3977919 | s2eco-slw_su_l1 | route | 0.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2334567_short_9d13c03eed | so_2334567_short_9d13c03eed | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2555147_short_b353a1f9b2 | so_2555147_short_b353a1f9b2 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_829598_ff_67093 | so_829598_ff_67093 | sta | 2.3 | last meaningful line 0.8 h ago (6543/6543 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | so_829598_tt_67093 | so_829598_tt_67093 | sta | 2.3 | last meaningful line 0.8 h ago (6597/6597 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 5.4 | overflow best 0.597 last 0.6772 rows 58 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 6.0 | overflow best 0.2406 last 0.2852 rows 213 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 1.2 h ago (131/131 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | generate_abstract | 17.2 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | selrange | 2.8 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-976371 | hd_lep0N | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (10412/10412 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-321155 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | generate_abstract | 31.8 | last meaningful line 0.4 h ago (69/69 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (1400/1400 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 2.2 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 2.2 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 60.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-1054386-5905 | 1054386 | route | 1.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1186936-18544 | 1186936 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1212774-3134 | 1212774 | route | 0.9 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1287796-32007 | 1287796 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1426708-27023 | 1426708 | macros_only_7 | 0.7 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1524436-31243 | 1524436 | generate_abstract | 0.6 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1630165-30735 | 1630165 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1647796-22793 | 1647796 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1691455-27088 | 1691455 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (116/116 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | shorts | 7.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-1739012-26594 | 1739012 | lb_1995_1995 | 0.3 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | merged_3 | 5.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1998447-2069 | 1998447 | geom_eol | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-570995-16456 | 570995 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-970764-2914 | 970764 | route | 1.2 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | seamrev_a08c879e33 | seamrev_a08c879e33 | regrid2 | 2.0 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | so_1753998_pg_99642 | so_1753998_pg_99642 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27_a5 | tiles_runs_kit2h_var_tiles_t2_27_a5 | drt | 0.2 | last meaningful line 0.0 h ago (996/996 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.9 | last meaningful line 2.3 h ago (780/1791 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1555262 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9491 last 0.9491 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.3 | last meaningful line 3.3 h ago (88/88 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.1 | last meaningful line 4.8 h ago (71/71 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 6.1 | last meaningful line 4.8 h ago (72/72 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 3.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1467122-30655 | 1467122 | route | 1.2 | last meaningful line 0.1 h ago (415/415 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-3024788-28984 | 3024788 | shorts | 7.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3308594-7812 | 3308594 | lb_997_997 | 0.2 | last meaningful line 0.2 h ago (113/113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3398312-5804 | 3398312 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3446650-523 | 3446650 | route | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3553917-14419 | 3553917 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902-ins | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902-ins | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951-ins | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951-ins | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2930374_ff_58825 | so_2930374_ff_58825 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2930374_tt_58825 | so_2930374_tt_58825 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3034680_ff_60581 | so_3034680_ff_60581 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_3034680_tt_60581 | so_3034680_tt_60581 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_3498732_ff_17169 | so_3498732_ff_17169 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3498732_tt_17169 | so_3498732_tt_17169 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 3_3_place_gp | 5.1 | overflow best 0.3045 last 0.3592 rows 154 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 6.3 | overflow best 0.0983 last 0.0983 rows 283 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 6.2 | last meaningful line 2.5 h ago (492/1511 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | postcts_gate_TT | 4.8 | last meaningful line 0.1 h ago (1907/1907 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (6391/6391 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | tt_setup_repair | 4.4 | repair_TNS best 160129 last 160129 rows 1442 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6402/6402 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (2631/2675 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (9020/9020 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 4.5 | last meaningful line 1.8 h ago (97/97 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 4.3 | last meaningful line 1.5 h ago (99/99 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 46.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-271556-23317 | 271556 | route | 1.3 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-705044-4653 | 705044 | route | 1.1 | last meaningful line 0.1 h ago (437/437 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_3748878_short_2d3912bedd | so_3748878_short_2d3912bedd | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 1.7 | last meaningful line 0.1 h ago (3965/3965 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 1.7 | last meaningful line 0.1 h ago (5087/5087 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_3876608_ff_6037 | so_3876608_ff_6037 | sta | 1.7 | last meaningful line -0.0 h ago (125304/125304 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_3876608_tt_6037 | so_3876608_tt_6037 | sta | 1.7 | last meaningful line -0.0 h ago (107163/107163 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 3.3 | overflow best 0.2898 last 0.7001 rows 243 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 3.3 | overflow best 0.2898 last 0.3794 rows 229 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 4.2 | overflow best 0.2978 last 0.393 rows 525 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3629927 | slw_su_c | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-213745 | slw_su_c | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-3637070 | slw_su_c | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2569727 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 9.0 | last meaningful line 5.5 h ago (99/99 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.2387 last 0.2387 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | elegant_brahmagupta | elegant_brahmagupta | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | hgeo_h30_route | hgeo_h30_route | route | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | hgeo_h31_route | hgeo_h31_route | route | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | hgeo_v1p2_route | hgeo_v1p2_route | route | 0.8 | last meaningful line 0.0 h ago (341/341 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | ot-rb-731173-0-check | ot-rb-731173-0-check | check | 0.7 | last meaningful line 0.1 h ago (432576/432576 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1325028-20971 | 1325028 | route | 0.2 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-140177-4252 | 140177 | route | 1.2 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1421478-25781 | 1421478 | route | 0.1 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1509851-30279 | 1509851 | otrun | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1518767-1672 | 1518767 | route | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1535164-3389 | 1535164 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 3.7 | last meaningful line 0.6 h ago (671/671 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-3642426-766 | 3642426 | macros_only_2 | 1.7 | last meaningful line -0.0 h ago (1028/1028 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_1537703_ff_36423 | so_1537703_ff_36423 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1537703_tt_36423 | so_1537703_tt_36423 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.4 | last meaningful line 1.8 h ago (88/88 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 2.7 | last meaningful line 0.0 h ago (881/881 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | ot-rb-2115845-0-check | ot-rb-2115845-0-check | check | 0.8 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | ot-rb-3840993-0-check | ot-rb-3840993-0-check | check | 0.2 | last meaningful line 0.0 h ago (118766/118766 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-165856-7004 | 165856 | witness_parent | 0.0 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1806414-3476 | 1806414 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 3.7 | last meaningful line 0.2 h ago (418/418 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | otc-2016185-28718 | 2016185 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 3.6 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-2794124-29785 | 2794124 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-394833-23264 | 394833 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3966856-12760 | 3966856 | check | 0.1 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 3.0 | last meaningful line 0.2 h ago (419/419 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | otc-4166780-20519 | 4166780 | geom_eolplaces | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-522690-5267 | 522690 | run | 1.3 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417 | s2eco-dp_ot_s81sl_leaf__t27 | route | 2.2 | last meaningful line 0.1 h ago (424/424 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 4.3 | last meaningful line 0.2 h ago (408/408 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | so_121724_ff_70912 | so_121724_ff_70912 | sta | 0.0 | last meaningful line 0.0 h ago (1657/1657 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_121724_tt_70912 | so_121724_tt_70912 | sta | 0.0 | last meaningful line 0.0 h ago (1673/1673 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_122269_pg_32763 | so_122269_pg_32763 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_123143_ff_99992 | so_123143_ff_99992 | sta | 0.0 | last meaningful line -0.0 h ago (322/322 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_123143_tt_99992 | so_123143_tt_99992 | sta | 0.0 | last meaningful line -0.0 h ago (323/323 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_123612_ff_17631 | so_123612_ff_17631 | sta | 0.0 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_123612_tt_17631 | so_123612_tt_17631 | sta | 0.0 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_124595_ff_84623 | so_124595_ff_84623 | sta | 0.0 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_124595_tt_84623 | so_124595_tt_84623 | sta | 0.0 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_125604_ff_42226 | so_125604_ff_42226 | sta | 0.0 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_125604_tt_42226 | so_125604_tt_42226 | sta | 0.0 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_126571_ff_63657 | so_126571_ff_63657 | sta | 0.0 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_126571_tt_63657 | so_126571_tt_63657 | sta | 0.0 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2290975_ff_67864 | so_2290975_ff_67864 | sta | 0.7 | last meaningful line 0.0 h ago (784/784 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2290975_tt_67864 | so_2290975_tt_67864 | sta | 0.7 | last meaningful line 0.0 h ago (796/796 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2411598_ff_44895 | so_2411598_ff_44895 | sta | 0.7 | last meaningful line 0.2 h ago (1191/1191 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2411598_tt_44895 | so_2411598_tt_44895 | sta | 0.7 | last meaningful line 0.2 h ago (1339/1339 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2904443_ff_11999 | so_2904443_ff_11999 | sta | 0.5 | last meaningful line 0.1 h ago (1237/1237 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_2904443_tt_11999 | so_2904443_tt_11999 | sta | 0.5 | last meaningful line 0.1 h ago (1558/1558 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3604649_short_e8bdca2ee0 | so_3604649_short_e8bdca2ee0 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3712017_pg_88253 | so_3712017_pg_88253 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3897810_ff_98336 | so_3897810_ff_98336 | sta | 0.2 | last meaningful line 0.0 h ago (767/767 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_3897810_tt_98336 | so_3897810_tt_98336 | sta | 0.2 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_3988862_ff_76676 | so_3988862_ff_76676 | sta | 0.1 | last meaningful line 0.0 h ago (757/757 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3988862_tt_76676 | so_3988862_tt_76676 | sta | 0.1 | last meaningful line 0.0 h ago (742/742 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 6.6 | last meaningful line 0.3 h ago (390/390 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 5_1_grt | 7.1 | last meaningful line 0.1 h ago (2477/2477 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 61.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3665872-3-check_gaps | ot-rb-3665872-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1305275-2935 | 1305275 | trial_route | 1.1 | last meaningful line 0.3 h ago (239/239 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-1736690-2763 | 1736690 | run | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2286260-4503 | 2286260 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2385597-12885 | 2385597 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2441555-11452 | 2441555 | go_drc2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2532481-12492 | 2532481 | drc | 3.2 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-2605960-27691 | 2605960 | lb_1995_1995 | 0.3 | last meaningful line 0.2 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2855844-7586 | 2855844 | check | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2877030-10716 | 2877030 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2961127-19793 | 2961127 | core_qfd_qc_su_lane_w_l0 | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3702629-20588 | 3702629 | route | 2.4 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 7.6 |  | NO-DATA: no log found |  |
| intel3 | so_1079662_short_2b1bd399b2 | so_1079662_short_2b1bd399b2 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1189566_ff_74452 | so_1189566_ff_74452 | sta | 1.2 | last meaningful line 0.2 h ago (38745/38745 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | so_1189566_tt_74452 | so_1189566_tt_74452 | sta | 1.2 | last meaningful line 0.2 h ago (38761/38761 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | so_1687661_ff_6347 | so_1687661_ff_6347 | sta | 0.9 | last meaningful line 0.2 h ago (972/972 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | so_1687661_tt_6347 | so_1687661_tt_6347 | sta | 0.9 | last meaningful line 0.2 h ago (988/988 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | so_2194755_short_f7e6717e7a | so_2194755_short_f7e6717e7a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2335737_ff_48858 | so_2335737_ff_48858 | sta | 0.4 | last meaningful line 0.0 h ago (820/820 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2335737_tt_48858 | so_2335737_tt_48858 | sta | 0.4 | last meaningful line 0.0 h ago (836/836 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2891818_pg_89420 | so_2891818_pg_89420 | pg_check | 0.0 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2997363_ff_30807 | so_2997363_ff_30807 | sta | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2997363_tt_30807 | so_2997363_tt_30807 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 2.8 | last meaningful line -0.0 h ago (66908/66908 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 2.8 | last meaningful line -0.0 h ago (61729/61729 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-775314 | s2eco-dp_col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-3866624 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174 | s2eco-dp_col_h9_r1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171-ins | s2eco-dp_col_h9_r0_p5__t1 | drv | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2371602-14680 | 2371602 | lb_1995_1995 | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 13.6 | drt_violations best 65802 last 65802 rows 2 | before-window best 225904, window best 65802 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc14 | dpkit-glue-930262 | glue | pregrt_ff_hold | 6.2 | repair_TNS best 0 last 0 rows 199 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 12.5 | last meaningful line 9.0 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 12.5 | last meaningful line 9.5 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 9.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 12.3 | last meaningful line 0.0 h ago (613/613 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 6.3 | last meaningful line 0.4 h ago (468/468 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 8.4 | last meaningful line 2.5 h ago (1545/1546 lines) | PROGRESS: log still growing |  |
