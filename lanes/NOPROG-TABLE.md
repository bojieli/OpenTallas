# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'NO-DATA': 42, 'YOUNG': 156, 'KEEP': 8, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 11.0 | overflow best 0.2938 last 0.3368 rows 2095 | before-window best 0.2938, window best 0.2973 | NO-PROGRESS: overflow best 0.2973 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 24.3 | last meaningful line 15.1 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 15.1 h | REPORT-ONLY: lane-own kit (S81-DSDV-LIVE decides;  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 11.9 | grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776 | GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-701153 | dsdv_slice_c1x_C__t10 | selrange | 0.9 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-782548 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-529995 | ot_s81sl_kv_leaf__t2 | synth_odb_v | 1.0 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1491102 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (526/526 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-rb-565515-0-check | ot-rb-565515-0-check | check | 1.0 | last meaningful line 0.2 h ago (664491/664491 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1015859-6482 | 1015859 | check | 0.7 | last meaningful line 0.7 h ago (164/164 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1192443-4405 | 1192443 | route | 0.6 | last meaningful line 0.2 h ago (145/145 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1213933-13720 | 1213933 | drc_truth | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-1236952-23420 | 1236952 | run | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1245589-31813 | 1245589 | otrun | 0.5 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1247229-30871 | 1247229 | otrun | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1268955-13014 | 1268955 | drc_truth | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-1366109-16670 | 1366109 | check | 0.4 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1439264-5141 | 1439264 | route | 0.4 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1440053-21598 | 1440053 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1454628-16636 | 1454628 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1668459-32681 | 1668459 | route | 0.2 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1840289-283 | 1840289 | run | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1910398-4298 | 1910398 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1925181-10711 | 1925181 | check | 0.1 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1941659-20750 | 1941659 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3880159-14985 | 3880159 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_21a0fe0baf | seamrev_21a0fe0baf | check | 0.5 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | seamrev_cd57e1a9ec | seamrev_cd57e1a9ec | regrid2 | 0.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | seamrev_d29c6ba5e1 | seamrev_d29c6ba5e1 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 20.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 20.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-glue-1790887 | glue | pregrt_ff_hold | 6.0 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.6 h < 2.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-117233 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.3 | repair_Viol best 4030 last 4030 rows 278 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 1.3 | repair_Viol best 4037 last 4037 rows 622 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 59.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 0.6 | last meaningful line 0.1 h ago (835464/835464 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | ot-rb-1538642-3-check_gaps | ot-rb-1538642-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1432592-13755 | 1432592 | merged_0 | 3.4 | last meaningful line -0.0 h ago (218/218 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1553860-4483 | 1553860 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-1724917-4499 | 1724917 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1757769-12359 | 1757769 | check | 0.1 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1775872-3394 | 1775872 | landing | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1867604-10845 | 1867604 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1907590-28918 | 1907590 | witness_parent | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-333580-19947 | 333580 | route | 1.1 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-454898-19292 | 454898 | run | 4.2 | last meaningful line 0.2 h ago (1502/1502 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | pr4_995_clip2 | pr4_995_clip2 | clip2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | pr4_995_dbg2 | pr4_995_dbg2 | clip2 | 2.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3309563 | s2eco-slw_su_l1 | route | 2.0 | last meaningful line 0.1 h ago (497/497 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | so_1121014_ff_59075 | so_1121014_ff_59075 | sta | 3.7 | last meaningful line -0.0 h ago (130324/130324 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | so_1121014_tt_59075 | so_1121014_tt_59075 | sta | 3.7 | last meaningful line -0.0 h ago (49145/49145 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | so_1537028_ff_46130 | so_1537028_ff_46130 | sta | 0.3 | last meaningful line 0.1 h ago (927/927 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_1537028_tt_46130 | so_1537028_tt_46130 | sta | 0.3 | last meaningful line 0.1 h ago (927/927 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_419320_pg_97801 | so_419320_pg_97801 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_829598_ff_67093 | so_829598_ff_67093 | sta | 0.8 | last meaningful line 0.2 h ago (3306/3306 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_829598_tt_67093 | so_829598_tt_67093 | sta | 0.8 | last meaningful line 0.2 h ago (3308/3308 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 3.9 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.5 | last meaningful line 0.1 h ago (219/219 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-3823810 | dsdv_slice_c1x_C__t8 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-glue-930262 | glue | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (6619/6619 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-103951 | hd_lep0N | 3_3_place_gp | 0.7 | overflow best 0.4395 last 0.4395 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-321155 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1512/1512 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 6_report | 30.3 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-2246492 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (1375/1375 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 59.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-0-check | ot-rb-488349-0-check | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-170565-25749 | 170565 | deck_pin | 5.6 | last meaningful line 5.5 h ago (1/1 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-1793935-23209 | 1793935 | merged_1 | 3.7 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-535270-25823 | 535270 | route | 0.2 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-570995-16456 | 570995 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-644064-3955 | 644064 | route | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-657703-23742 | 657703 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-670310-30372 | 670310 | check | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-713209-17170 | 713209 | geom_eol_batch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_a08c879e33 | seamrev_a08c879e33 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t2_27_a2 | tiles_runs_kit2h_var_tiles_t2_27_a2 | drt | 0.1 | last meaningful line 0.0 h ago (989/989 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_var_tiles_t3_27_a3 | tiles_runs_kit2h_var_tiles_t3_27_a3 | drt | 0.1 | last meaningful line 0.0 h ago (1055/1055 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 2.4 | last meaningful line 0.8 h ago (780/784 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2600351 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (527/527 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.8 | last meaningful line 1.8 h ago (88/88 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2045541 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.2312 last 0.2312 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | abstract_exact | 28.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.6 | last meaningful line 3.3 h ago (71/71 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.6 | last meaningful line 3.3 h ago (72/72 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dproto-KV-q8proof6-kit | dproto-KV-q8proof6-kit | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-1773304-0-check | ot-rb-1773304-0-check | check | 1.8 | last meaningful line 0.2 h ago (21425/21425 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-160141-26137 | 160141 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3024788-28984 | 3024788 | merged_2 | 5.6 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-3398312-5804 | 3398312 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-394510-25035 | 394510 | route | 0.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-715829-13539 | 715829 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-724304-28265 | 724304 | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-749030-16695 | 749030 | openroad | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-752563-23998 | 752563 | openroad | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-765590-9272 | 765590 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-1120957 | s2eco-dp_kv3_io_ft | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 9.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-1007214 | s2eco-slw_su_l0 | route | 2.1 | last meaningful line 0.1 h ago (462/462 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | seamrev_fa932749b1 | seamrev_fa932749b1 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2874696 | cbf_q00_s2 | 3_4_place_resized | 0.7 | last meaningful line 0.2 h ago (30/30 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-2907288 | coll_core | 3_3_place_gp | 0.7 | overflow best 0.233 last 0.2485 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-2833686 | kv3_pv_v1n | 3_3_place_gp | 3.6 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 3_3_place_gp | 4.8 | overflow best 0.2992 last 0.4882 rows 142 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 4.7 | last meaningful line 1.0 h ago (492/1503 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-3365817 | kv3_pv_v3 | 3_3_place_gp | 1.8 | overflow best 0.3036 last 0.3036 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_fe_v2-3338653 | sle_fe_v2 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (2041/2041 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (5811/5812 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (6031/6031 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3434745 | slw_fe_v1 | 3_3_place_gp | 0.5 | overflow best 0.3925 last 0.3925 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3560494 | slw_sc_v1 | 3_3_place_gp | 0.4 | overflow best 0.3094 last 0.3115 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (1432/1494 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8773/8773 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3689711 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 3.0 | last meaningful line 0.3 h ago (97/97 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-4090523 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 2.8 | last meaningful line 0.1 h ago (99/99 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 44.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3466296-31219 | 3466296 | route | 0.4 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3557402-26125 | 3557402 | check | 0.4 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3598866-5576 | 3598866 | shorts | 5.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-3843902-4779 | 3843902 | route | 0.2 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4014613-26376 | 4014613 | route | 0.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4065929-21377 | 4065929 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_594be99d4e | seamrev_594be99d4e | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3239690_short_a0a3c82108 | so_3239690_short_a0a3c82108 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3748878_ff_53559 | so_3748878_ff_53559 | sta | 0.3 | last meaningful line 0.0 h ago (883/883 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3748878_tt_53559 | so_3748878_tt_53559 | sta | 0.3 | last meaningful line 0.0 h ago (890/890 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3821_pg_70957 | so_3821_pg_70957 | pg_check | 0.6 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3842765_ff_13395 | so_3842765_ff_13395 | sta | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3876608_ff_6037 | so_3876608_ff_6037 | sta | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3876608_tt_6037 | so_3876608_tt_6037 | sta | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q01_s2-3036459 | cbf_q01_s2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1938463 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 1.8 | overflow best 0.6059 last 0.9809 rows 14 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1951644 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 1.8 | overflow best 0.6778 last 0.991 rows 2 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 2.7 | overflow best 0.3012 last 0.411 rows 265 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.3 | last meaningful line 0.0 h ago (1224/1224 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3629927 | slw_su_c | 2_2_floorplan_macro | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-3637070 | slw_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2569727 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.5 | last meaningful line 4.0 h ago (99/99 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2374280 | svc_lo_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 2.2 | last meaningful line 0.6 h ago (667/667 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-3587833-7940 | 3587833 | route | 0.2 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3642426-766 | 3642426 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-3843450-21703 | 3843450 | lb_997_997 | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2039621 | s2eco-dp_phy_bridge__8_12 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | qp-msG | qp-msG | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_w3_tt_81575 | so_w3_tt_81575 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-glue-1854155 | glue | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.9 | last meaningful line 0.3 h ago (88/88 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-638770 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 1.2 | repair_Viol best 4032 last 4032 rows 212 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | ot-rb-3677604-2-check_digest | ot-rb-3677604-2-check_digest | check_digest | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1092876-24874 | 1092876 | route | 1.0 | last meaningful line 0.0 h ago (370/370 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1285533-30438 | 1285533 | run | 1.0 |  | NO-DATA: empty log |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 5.4 | last meaningful line 0.2 h ago (1441/1441 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | otc-1570842-11814 | 1570842 | route | 0.9 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1806414-3476 | 1806414 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 2.2 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-2035160-10374 | 2035160 | drvh | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-2394190-25036 | 2394190 | route | 2.1 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | otc-2681950-9042 | 2681950 | shorts | 2.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3969725-17326 | 3969725 | route | 1.5 | last meaningful line 0.2 h ago (409/409 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-4052389-12684 | 4052389 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-4158500-32275 | 4158500 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-48901-27787 | 48901 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-692641-13620 | 692641 | drvh | 1.2 | last meaningful line 1.0 h ago (11/11 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-848797-5352 | 848797 | route | 1.1 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t27-1504417 | s2eco-dp_ot_s81sl_leaf__t27 | route | 0.7 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 2.8 | last meaningful line 0.4 h ago (400/400 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 4.8 | last meaningful line 0.2 h ago (424/424 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | so_1292856_short_66feaea5ef | so_1292856_short_66feaea5ef | scan | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_2957885_short_2a0b115038 | so_2957885_short_2a0b115038 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_3842388_ff_14889 | so_3842388_ff_14889 | sta | 1.6 | last meaningful line 0.1 h ago (104245/104245 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_3842388_tt_14889 | so_3842388_tt_14889 | sta | 1.6 | last meaningful line 0.1 h ago (104277/104277 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_421234_short_0e530f716b | so_421234_short_0e530f716b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_1_grt | 5.1 | last meaningful line 0.1 h ago (2273/2312 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | abstract_exact_cuts | 5.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | pregrt_ff_hold | 5.6 | last meaningful line 0.0 h ago (1943/1943 lines) | YOUNG: evidence 0.9 h < 2.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 59.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3665872-0-check | ot-rb-3665872-0-check | check | 0.9 | last meaningful line 0.1 h ago (9157/9157 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-1029622-19770 | 1029622 | shorts | 5.7 |  | NO-DATA: empty log |  |
| intel3 | otc-2532481-12492 | 2532481 | gp | 1.7 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-3702629-20588 | 3702629 | route | 0.9 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-4139109-7393 | 4139109 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-446116-31810 | 446116 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-564552-17001 | 564552 | - | 6.1 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 6.0 |  | NO-DATA: no log found |  |
| intel3 | otc-613159-13363 | 613159 | route | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-732796-30822 | 732796 | check | 0.0 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_788e5b5efb | seamrev_788e5b5efb | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_151098_short_11b770b617 | so_151098_short_11b770b617 | abstract_exact_cuts | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_250876_pg_89041 | so_250876_pg_89041 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3085873_ff_64968 | so_3085873_ff_64968 | sta | 1.3 | last meaningful line 0.2 h ago (6534/6534 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_3085873_tt_64968 | so_3085873_tt_64968 | sta | 1.3 | last meaningful line 0.2 h ago (6588/6588 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494-ins | s2eco-dp_col_h9_r0_p6__t1 | drv | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763-ins | s2eco-dp_col_h9_r0_p6__t1 | drv | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-73325 | s2eco-dp_col_h9_r2__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-3866624 | s2eco-dp_col_h9_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2326174 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2831471 | s2eco-dp_col_h9_r2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-1809759 | s2eco-dp_col_h9_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1155133_short_840057f96a | so_1155133_short_840057f96a | scan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 12.1 | drt_violations best 225904 last 225904 rows 1 | before-window best 225904, window best 225904 | PROGRESS: drt_violations: active iteration at 68328 < best completed total 225904 (in-iter |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 15.7 | drt_violations best 719 last 719 rows 11 | before-window best 218585, window best 719 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 11.0 | last meaningful line 7.5 h ago (75/75 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 11.0 | last meaningful line 8.0 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 10.8 | last meaningful line 0.1 h ago (552/552 lines) | PROGRESS: log still growing |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 10.6 | last meaningful line 1.0 h ago (1869/1870 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 6.9 | last meaningful line 1.0 h ago (1545/1546 lines) | PROGRESS: log still growing |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 6.8 | last meaningful line 0.1 h ago (610/610 lines) | PROGRESS: log still growing |  |
