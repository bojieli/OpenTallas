# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 11:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 95, 'NO-DATA': 46, 'KEEP': 55, 'PROGRESS': 6, 'PAUSED': 74}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 21.8 | drt_violations best 2915 last 2915 rows 11 | before-window best 51771, window best 2915 | R5 iteration 10 report: 1741 o | DRT-BOX-STALL: iteration 10 report: 1741 of 2915 markers inside one 100 um box at x800 y250 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-554040 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.5 | grt rounds 2 overflow 5:57121 -> 10:15677 | GRT-LABEL: DESIGN-FAIL: overflow 15677 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-2343607 | ot_s81sl_leaf__t16 | 5_2_route | 1.9 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-317194 | ot_s81sl_leaf__t24 | 5_2_route | 3.4 | drt_violations best 31046 last 31046 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2439242 | ot_s81sl_leaf__t60 | abstract_exact | 8.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-3538070 | ot_s81sl_leaf__t68 | generate_abstract | 4.2 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-567489 | ot_s81sl_leaf__t71 | 5_2_route | 3.2 | drt_violations best 39002 last 39002 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | ot-rb-114466-0-digest | ot-rb-114466-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-763005-32129 | 763005 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-856291-11414 | 856291 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-3674174 | s2eco-dp_serdes__t1 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2862781_short_051895d424 | so_2862781_short_051895d424 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3040684_short_018bd1c593 | so_3040684_short_018bd1c593 | scan | 0.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_818286_short_349427e3c7 | so_818286_short_349427e3c7 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | coord-gunit-t1-native-pg-1210-scoped-pad-drt | coord-gunit-t1-native-pg-1210-scoped-pad-drt | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | - | 3.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-2366748 | cbx_q10 | 5_2_route | 4.0 | drt_violations best 9287 last 9287 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 15.1 | last meaningful line 2.5 h ago (1418/2422 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-2858601-13341 | 2858601 | parent_only_0 | 3.6 | last meaningful line 0.2 h ago (1999/1999 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_2398651_ff_42916 | so_2398651_ff_42916 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2398651_tt_42916 | so_2398651_tt_42916 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2423807_ff_43644 | so_2423807_ff_43644 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2423807_tt_43644 | so_2423807_tt_43644 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 0.7 | last meaningful line 0.0 h ago (834/834 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t17_24 | tiles_qc8r_tiles_t17_24 | drt | 0.6 | last meaningful line 0.1 h ago (636/636 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 0.6 | last meaningful line 0.1 h ago (693/693 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 0.7 | last meaningful line 0.1 h ago (616/616 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 0.6 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | coord-pv91095415-one-data-eco-1210 | coord-pv91095415-one-data-eco | eco.otrun | 5.3 | last meaningful line 0.1 h ago (1472/1472 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | coord-pve3ab90e7-pad-eco-1210 | coord-pve3ab90e7-pad-eco | - | 4.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-13931-23969 | 13931 | run | 3.4 | last meaningful line 0.1 h ago (349/349 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1661163-7229 | 1661163 | drt | 1.9 | last meaningful line 0.1 h ago (674/674 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-3094746-10478 | 3094746 | drt | 0.5 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3094863-18164 | 3094863 | drt | 0.5 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3094981-24342 | 3094981 | drt | 0.5 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3095036-27613 | 3095036 | drt | 0.5 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-1999582 | s2eco-dp_slw_sc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-2126062 | s2eco-dp_slw_sc_v3 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 1.2 | last meaningful line 0.0 h ago (855/855 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.9 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 0.9 | last meaningful line 0.0 h ago (713/713 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 0.9 | last meaningful line 0.0 h ago (766/766 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 0.9 | last meaningful line 0.0 h ago (972/972 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_38 | tiles_qc8r_tiles_t13_38 | drt | 1.2 | last meaningful line 0.1 h ago (969/969 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 0.9 | last meaningful line 0.2 h ago (774/774 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 0.9 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_2 | tiles_qc8r_tiles_t17_2 | drt | 0.9 | last meaningful line 0.1 h ago (708/708 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 0.9 | last meaningful line 0.1 h ago (696/696 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 0.5 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-996002-2375 | 996002 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-2530595 | s2eco-dp_hd_lep0N_w | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | so_1533506_ff_10253 | so_1533506_ff_10253 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1533506_tt_10253 | so_1533506_tt_10253 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_365058_short_4a95f6eaca | so_365058_short_4a95f6eaca | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_608033_short_a203536e1e | so_608033_short_a203536e1e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_651608_short_88fece03e6 | so_651608_short_88fece03e6 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_654330_short_b61f57924a | so_654330_short_b61f57924a | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_838346_short_ea27efdbc3 | so_838346_short_ea27efdbc3 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chainSb_tiles_plan | tiles_chainSb_tiles_plan | plan | 2.9 | last meaningful line 0.0 h ago (900/900 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_18 | tiles_chainSb_tiles_t16_18 | drt | 0.0 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_21 | tiles_chainSb_tiles_t16_21 | drt | 0.2 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t17_10 | tiles_chainSb_tiles_t17_10 | drt | 0.2 | last meaningful line 0.0 h ago (713/713 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t18_21 | tiles_chainSb_tiles_t18_21 | drt | 0.2 | last meaningful line 0.0 h ago (682/682 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t19_18 | tiles_chainSb_tiles_t19_18 | drt | 0.0 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t20_17 | tiles_chainSb_tiles_t20_17 | drt | 0.1 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t20_20 | tiles_chainSb_tiles_t20_20 | drt | 0.1 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t20_6 | tiles_chainSb_tiles_t20_6 | drt | 0.2 | last meaningful line 0.0 h ago (438/438 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_24 | tiles_chainSb_tiles_t21_24 | drt | 0.0 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_25 | tiles_chainSb_tiles_t21_25 | drt | 0.2 | last meaningful line 0.0 h ago (1179/1179 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_27 | tiles_chainSb_tiles_t21_27 | drt | 0.4 | last meaningful line 0.0 h ago (1044/1044 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_9 | tiles_chainSb_tiles_t21_9 | drt | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_17 | tiles_e7fq_t13_17 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_21 | tiles_e7fq_t13_21 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_22 | tiles_e7fq_t13_22 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_23 | tiles_e7fq_t13_23 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_24 | tiles_e7fq_t13_24 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_27 | tiles_e7fq_t13_27 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t13_28 | tiles_e7fq_t13_28 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t14_3 | tiles_e7fq_t14_3 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t14_4 | tiles_e7fq_t14_4 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t26_25 | tiles_e7fq_t26_25 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.7 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 0.7 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 0.9 | last meaningful line 0.1 h ago (961/961 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3534507 | kv3_hub_Wi | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (1422/1422 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-699794 | kv3_hub_Wi | 3_3_place_gp | 3.7 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3552449 | kv3_hub_Wo | 3_1_place_gp_skip_io | 1.2 | overflow best 0.9955 last 0.9955 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-426032 | kv3_pv | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6276 last 0.6285 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1-473902 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-1374729 | kv3_pv_v12 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | 5_2_route | 4.6 | drt_violations best 102499 last 102499 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | stage1 | 13.1 | last meaningful line 1.5 h ago (2/2 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-531830 | kv3_pv_v2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-979038 | kv3_pv_v4ne | 2_1_floorplan | 0.4 | last meaningful line 0.3 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6-923448 | kv3_pv_v6 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v7-1090388 | kv3_pv_v7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1010102-18964 | 1010102 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-1355726-3280 | 1355726 | stage1 | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1398699-21639 | 1398699 | stage1 | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1674532-30986 | 1674532 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-404911-4444 | 404911 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-595809-1728 | 595809 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-3955567 | s2eco-dp_kv3_hgi_v6 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-1357017 | s2eco-dp_kv3_hgi_v7 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2586062 | s2eco-dp_ot_s81sl_leaf__t1 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-1459518 | s2eco-dp_ot_s81sl_leaf__t11 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-403847 | s2eco-dp_ot_s81sl_leaf__t11 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3487874 | s2eco-dp_ot_s81sl_leaf__t51 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3347380 | s2eco-dp_ot_s81sl_leaf__t58 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | amazing_goldstine | amazing_goldstine | truth | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | stage1 | 15.1 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | musing_tu | musing_tu | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-732248-28926 | 732248 | session | 0.3 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-901102-27939 | 901102 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-901268-2661 | 901268 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-963638-4603 | 963638 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_host_e-3992011 | s2eco-dp_hd_host_e | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-863145 | s2eco-dp_hd_spn_end | s2close.queue | 2.4 | last meaningful line 2.3 h ago (7/7 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_spn_wshim_rx-619950 | s2eco-dp_hd_spn_wshim_rx | s2close.queue | 0.4 | last meaningful line 0.3 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-347491 | s2eco-dp_ot_s81sl_leaf__t57 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | so_878498_ff_57989 | so_878498_ff_57989 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_878498_tt_57989 | so_878498_tt_57989 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_908636_short_9d2d889126 | so_908636_short_9d2d889126 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_960715_ff_12246 | so_960715_ff_12246 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_960715_tt_12246 | so_960715_tt_12246 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 0.8 | last meaningful line 0.1 h ago (765/765 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.8 | last meaningful line 0.1 h ago (712/712 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 1.1 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 0.3 | last meaningful line 0.1 h ago (451/451 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3133589 | ot_s81sl_leaf__t8 | 3_3_place_gp | 4.3 | overflow best 0.2986 last 0.6033 rows 730 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1207435 | serdes__t3 | 5_2_route | 3.3 | last meaningful line 0.3 h ago (374/375 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-2960232 | s2eco-dp_cbf_q00_s2 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-1539888 | s2eco-dp_serdes__t12 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-907119 | s2eco-dp_serdes__t16 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-100732 | s2eco-dp_serdes__t2 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | so_3922172_ff_65894 | so_3922172_ff_65894 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_3922172_tt_65894 | so_3922172_tt_65894 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-162530-24022 | 162530 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-384879-16803 | 384879 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-483676-9550 | 483676 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-892119-1091 | 892119 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2050434-17439 | 2050434 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2405337-25175 | 2405337 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-3150415 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2257761_short_156f113ff0 | so_2257761_short_156f113ff0 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 5_2_route | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2637354-21086 | 2637354 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2901095-2568 | 2901095 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2901479-14819 | 2901479 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2912584-10712 | 2912584 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-308602 | col_h9_r2__t1 | 5_2_route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1640935_short_6be730b5e5 | so_1640935_short_6be730b5e5 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-282466-1100 | 282466 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-432707-30911 | 432707 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-139554-24204 | 139554 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-377995-31998 | 377995 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-487427-27432 | 487427 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_873416_short_b162a9693e | so_873416_short_b162a9693e | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_888376_short_199d17ced6 | so_888376_short_199d17ced6 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 15.8 | drt_violations best 86 last 101 rows 50 | before-window best 114, window best 86 | PROGRESS: drt_violations improved 24.6 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 16.4 | last meaningful line 7.1 h ago (1533/2542 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 10.2 | drt_violations best 126078 last 126078 rows 1 | before-window best 126078, window best 126078 | PROGRESS: drt_violations: active iteration at 77536 < best completed total 126078 (in-iter |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 11.8 | last meaningful line 11.8 h ago (62/62 lines) | PROGRESS: computing (0.98 cores), quiet 11.75 h < 12 h: silence is not a stall while the C |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 17.4 | drt_violations best 52168 last 52168 rows 1 | before-window best 52168, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 10.7 | last meaningful line 10.5 h ago (66/66 lines) | PROGRESS: computing (0.93 cores), quiet 10.5 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 6_report | 9.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1073999 | kv3_pc | 5_1_grt | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 5_1_grt | 8.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 4_1_cts | 8.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 9.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3222219 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-161399 | ot_s81sl_leaf__t65 | 5_1_grt | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4188560-16848 | 4188560 | abstract_exact | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t17-2417544 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 22.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_2_route | 9.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_2_route | 9.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_2_route | 9.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 54.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 53.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 7.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1290310-4368 | 1290310 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 7.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 7.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1503946-26608 | 1503946 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1677130-30966 | 1677130 | defswap | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-838828-19198 | 838828 | s2close.queue | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-866955-9506 | 866955 | s2close.queue | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__clc6d66f5b-1375893 | s2eco-dp_sle_su_l1 | route | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1376551 | s2eco-dp_slw_su_l1 | route | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-hc_qkd_kvs_ctl__371_52x371_52-827056 | s2eco-hc_qkd_kvs_ctl__371_52x371_52 | s2close.queue | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 11.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | acl-194613 | acl | s2close.queue | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-140141-2935637 | ap-render-dpkit-ot_s81sl_leaf__t57-140141 | s2close.queue | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387-830732 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-so_104893_tt_47143-4138373 | ap-render-so_104893_tt_47143 | dump | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 3_1_place_gp_skip_io | 9.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_3_place_gp | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_5_place_dp | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_2_route | 10.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_4_place_resized | 16.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4127577 | ot_s81sl_leaf__t32 | selrange | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_2_route | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_5_place_dp | 15.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_5_place_dp | 13.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ot-rb-191992-0-digest | ot-rb-191992-0-digest | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ot-rb-3602473-0-digest | ot-rb-3602473-0-digest | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ot-rb-3949681-0-digest | ot-rb-3949681-0-digest | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1003431-21469 | 1003431 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1684968-5332 | 1684968 | s2close.queue | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2467747-31900 | 2467747 | s2close.queue | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3952619-26613 | 3952619 | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-662923-26214 | 662923 | stage1 | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-767192-14821 | 767192 | s2close.queue | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 31.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 26.7 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
