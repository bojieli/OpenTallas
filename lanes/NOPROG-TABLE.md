# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 87, 'NO-DATA': 38, 'KEEP': 56, 'PROGRESS': 5, 'PAUSED': 79}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 22.1 | drt_violations best 2915 last 2915 rows 11 | before-window best 51771, window best 2915 | R5 iteration 10 report: 1741 o | DRT-BOX-STALL: iteration 10 report: 1741 of 2915 markers inside one 100 um box at x800 y250 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 12.0 | last meaningful line 12.0 h ago (62/62 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-554040 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:57121 -> 10:15677 | GRT-LABEL: DESIGN-FAIL: overflow 15677 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v12-988263 | kv3_pv_v12 | 2_2_floorplan_macro | 0.2 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-2343607 | ot_s81sl_leaf__t16 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (303/304 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-317194 | ot_s81sl_leaf__t24 | 5_2_route | 3.7 | drt_violations best 31046 last 31046 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-3538070 | ot_s81sl_leaf__t68 | abstract_exact | 4.4 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-567489 | ot_s81sl_leaf__t71 | 5_2_route | 3.5 | drt_violations best 39002 last 39002 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | ot-rb-114466-0-digest | ot-rb-114466-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1197604-19649 | 1197604 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-856291-11414 | 856291 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-1175464 | s2eco-dp_cbn_q01 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbx_q10__cl89936551_h-762998 | s2eco-dp_cbx_q10 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-3674174 | s2eco-dp_serdes__t1 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | so_818286_pg_67331 | so_818286_pg_67331 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | coord-gunit-t1-native-pg-1210-scoped-pad-drt | coord-gunit-t1-native-pg-1210-scoped-pad-drt | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-2366748 | cbx_q10 | 5_2_route | 4.2 | drt_violations best 1791 last 1791 rows 4 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 15.3 | last meaningful line 2.8 h ago (1418/2422 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-2858601-13341 | 2858601 | parent_only_0 | 3.9 | last meaningful line 0.2 h ago (2041/2041 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | so_2423807_ff_43644 | so_2423807_ff_43644 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_2423807_tt_43644 | so_2423807_tt_43644 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 0.9 | last meaningful line 0.1 h ago (838/838 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t17_24 | tiles_qc8r_tiles_t17_24 | drt | 0.9 | last meaningful line 0.1 h ago (642/642 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 0.9 | last meaningful line 0.2 h ago (695/695 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 0.9 | last meaningful line 0.2 h ago (618/618 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 0.9 | last meaningful line 0.0 h ago (897/897 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | coord-pv91095415-one-data-eco-1210 | coord-pv91095415-one-data-eco | eco.otrun | 5.5 | last meaningful line 0.3 h ago (1472/1472 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | coord-pve3ab90e7-pad-eco-1210 | coord-pve3ab90e7-pad-eco | - | 4.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-13931-23969 | 13931 | access | 3.6 | last meaningful line 3.5 h ago (5/5 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-1661163-7229 | 1661163 | drt | 2.1 | last meaningful line 0.1 h ago (684/684 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-3094746-10478 | 3094746 | drt | 0.7 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3094981-24342 | 3094981 | drt | 0.7 | last meaningful line 0.0 h ago (562/562 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3095036-27613 | 3095036 | drt | 0.7 | last meaningful line 0.0 h ago (330/330 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-1999582 | s2eco-dp_slw_sc_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-2126062 | s2eco-dp_slw_sc_v3 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 1.5 | last meaningful line 0.0 h ago (983/983 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 1.2 | last meaningful line 0.0 h ago (723/723 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 1.2 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 1.2 | last meaningful line 0.0 h ago (834/834 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 1.2 | last meaningful line 0.2 h ago (974/974 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_38 | tiles_qc8r_tiles_t13_38 | drt | 1.5 | last meaningful line 0.0 h ago (979/979 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 1.2 | last meaningful line 0.1 h ago (780/780 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 1.2 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_2 | tiles_qc8r_tiles_t17_2 | drt | 1.2 | last meaningful line 0.1 h ago (714/714 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 1.2 | last meaningful line 0.1 h ago (708/708 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 0.7 | last meaningful line 0.0 h ago (819/819 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-996002-2375 | 996002 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-2530595 | s2eco-dp_hd_lep0N_w | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-hc_qkd_hr_core_tx__164_16x164_16-1798165 | s2eco-hc_qkd_hr_core_tx__164_16x164_16 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_651608_short_88fece03e6 | so_651608_short_88fece03e6 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_654330_short_b61f57924a | so_654330_short_b61f57924a | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_838346_short_ea27efdbc3 | so_838346_short_ea27efdbc3 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chainSb_tiles_plan | tiles_chainSb_tiles_plan | plan | 3.2 | last meaningful line 0.0 h ago (972/972 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t12_20 | tiles_chainSb_tiles_t12_20 | drt | 0.0 | last meaningful line 0.0 h ago (342/342 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t12_27 | tiles_chainSb_tiles_t12_27 | drt | 0.1 | last meaningful line 0.0 h ago (618/618 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_19 | tiles_chainSb_tiles_t16_19 | drt | 0.2 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t17_27 | tiles_chainSb_tiles_t17_27 | drt | 0.2 | last meaningful line 0.0 h ago (958/958 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t17_9 | tiles_chainSb_tiles_t17_9 | drt | 0.1 | last meaningful line 0.0 h ago (490/490 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t18_9 | tiles_chainSb_tiles_t18_9 | drt | 0.0 | last meaningful line 0.0 h ago (527/527 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t19_10 | tiles_chainSb_tiles_t19_10 | drt | 0.1 | last meaningful line 0.0 h ago (625/625 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t19_12 | tiles_chainSb_tiles_t19_12 | drt | 0.0 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_19 | tiles_chainSb_tiles_t21_19 | drt | 0.1 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_24 | tiles_chainSb_tiles_t21_24 | drt | 0.3 | last meaningful line 0.0 h ago (656/656 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t23_19 | tiles_chainSb_tiles_t23_19 | drt | 0.2 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t24_5 | tiles_chainSb_tiles_t24_5 | drt | 0.2 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_14 | tiles_e7fq_t10_14 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_17 | tiles_e7fq_t10_17 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_19 | tiles_e7fq_t10_19 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_20 | tiles_e7fq_t10_20 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_21 | tiles_e7fq_t10_21 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_23 | tiles_e7fq_t10_23 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t10_28 | tiles_e7fq_t10_28 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t29_17 | tiles_e7fq_t29_17 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t29_5 | tiles_e7fq_t29_5 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_e7fq_t29_9 | tiles_e7fq_t29_9 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.9 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 0.9 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 1.2 | last meaningful line 0.2 h ago (963/963 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3534507 | kv3_hub_Wi | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-699794 | kv3_hub_Wi | 3_3_place_gp | 3.9 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3552449 | kv3_hub_Wo | 3_1_place_gp_skip_io | 1.5 | overflow best 0.719 last 0.719 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-426032 | kv3_pv | 3_3_place_gp | 0.9 | overflow best 0.6458 last 0.6458 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1-473902 | kv3_pv_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6656 last 0.6656 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12-1374729 | kv3_pv_v12 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | 5_2_route | 4.8 | drt_violations best 102499 last 102499 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | stage1 | 13.4 | last meaningful line 1.7 h ago (2/2 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-531830 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.5271 last 0.5271 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-979038 | kv3_pv_v4ne | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6-923448 | kv3_pv_v6 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v7-1090388 | kv3_pv_v7 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1010102-18964 | 1010102 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-1398699-21639 | 1398699 | stage1 | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-595809-1728 | 595809 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-3955567 | s2eco-dp_kv3_hgi_v6 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-1357017 | s2eco-dp_kv3_hgi_v7 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2586062 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-1459518 | s2eco-dp_ot_s81sl_leaf__t11 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-403847 | s2eco-dp_ot_s81sl_leaf__t11 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3487874 | s2eco-dp_ot_s81sl_leaf__t51 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3347380 | s2eco-dp_ot_s81sl_leaf__t58 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1674333 | s2eco-dp_slw_fe_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | abstract_exact | 15.4 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1280331-22861 | 1280331 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1305332-15512 | 1305332 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_host_e-3992011 | s2eco-dp_hd_host_e | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-863145 | s2eco-dp_hd_spn_end | s2close.queue | 2.7 | last meaningful line 2.5 h ago (7/7 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_spn_wshim_rx-619950 | s2eco-dp_hd_spn_wshim_rx | s2close.queue | 0.6 | last meaningful line 0.5 h ago (73/73 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-347491 | s2eco-dp_ot_s81sl_leaf__t57 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | so_878498_short_cf3d247c43 | so_878498_short_cf3d247c43 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 1.1 | last meaningful line 0.1 h ago (769/769 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 1.1 | last meaningful line 0.2 h ago (716/716 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 1.3 | last meaningful line 0.0 h ago (903/903 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 0.5 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3133589 | ot_s81sl_leaf__t8 | 3_3_place_gp | 4.6 | overflow best 0.2986 last 0.6027 rows 768 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1207435 | serdes__t3 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (376/377 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-2960232 | s2eco-dp_cbf_q00_s2 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-1539888 | s2eco-dp_serdes__t12 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-907119 | s2eco-dp_serdes__t16 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-100732 | s2eco-dp_serdes__t2 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | so_3922172_ff_65894 | so_3922172_ff_65894 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | so_3922172_tt_65894 | so_3922172_tt_65894 | - | 0.8 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1238393-26850 | 1238393 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-162530-24022 | 162530 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-483676-9550 | 483676 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1110348_short_131e3cd792 | so_1110348_short_131e3cd792 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2575305-12940 | 2575305 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2624094-32729 | 2624094 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2625787-23849 | 2625787 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2645233-1962 | 2645233 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2901095-2568 | 2901095 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2901479-14819 | 2901479 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2912584-10712 | 2912584 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3687625-18790 | 3687625 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-308602 | col_h9_r2__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1640935_short_6be730b5e5 | so_1640935_short_6be730b5e5 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1725858_short_32da61da9a | so_1725858_short_32da61da9a | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-432707-30911 | 432707 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1218551-24027 | 1218551 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1256746-7841 | 1256746 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1268881-32508 | 1268881 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-377995-31998 | 377995 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-487427-27432 | 487427 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1289328_short_cbdcf3cf03 | so_1289328_short_cbdcf3cf03 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 16.1 | drt_violations best 86 last 101 rows 50 | before-window best 114, window best 86 | PROGRESS: drt_violations improved 24.6 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 16.7 | last meaningful line 7.4 h ago (1533/2542 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 10.5 | drt_violations best 126078 last 126078 rows 1 | before-window best 126078, window best 126078 | PROGRESS: drt_violations: active iteration at 77536 < best completed total 126078 (in-iter |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 17.6 | drt_violations best 52168 last 52168 rows 1 | before-window best 52168, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 10.9 | last meaningful line 10.8 h ago (66/66 lines) | PROGRESS: computing (1 cores), quiet 10.75 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | abstract_exact | 9.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1073999 | kv3_pc | 5_1_grt | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 5_1_grt | 8.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 4_1_cts | 8.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3222219 | ot_s81sl_leaf__t44 | 3_4_place_resized | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-161399 | ot_s81sl_leaf__t65 | 5_2_route | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4188560-16848 | 4188560 | abstract_exact | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t17-2417544 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 22.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_2_route | 9.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_2_route | 9.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_2_route | 9.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 54.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 54.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1290310-4368 | 1290310 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 7.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 7.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1503946-26608 | 1503946 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2094390-30842 | 2094390 | s2close.queue | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-838828-19198 | 838828 | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-866955-9506 | 866955 | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__clc6d66f5b-1375893 | s2eco-dp_sle_su_l1 | route | 5.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1376551 | s2eco-dp_slw_su_l1 | route | 5.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-hc_qkd_kvs_ctl__371_52x371_52-827056 | s2eco-hc_qkd_kvs_ctl__371_52x371_52 | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1355726-3280 | 1355726 | stage1 | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | acl-194613 | acl | s2close.queue | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-140141-2935637 | ap-render-dpkit-ot_s81sl_leaf__t57-140141 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387-830732 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387 | s2close.queue | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-so_104893_tt_47143-4138373 | ap-render-so_104893_tt_47143 | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 3_1_place_gp_skip_io | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_3_place_gp | 15.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 15.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_5_place_dp | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_2_route | 10.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 15.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_4_place_resized | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4127577 | ot_s81sl_leaf__t32 | selrange | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 15.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 15.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 15.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_2_route | 14.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 15.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_5_place_dp | 16.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_5_place_dp | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ot-rb-3949681-0-digest | ot-rb-3949681-0-digest | - | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1087750-22682 | 1087750 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1230683-18979 | 1230683 | s2close.queue | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1248125-22479 | 1248125 | s2close.queue | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1684968-5332 | 1684968 | s2close.queue | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2467747-31900 | 2467747 | s2close.queue | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3952619-26613 | 3952619 | - | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-662923-26214 | 662923 | abstract_exact | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-732248-28926 | 732248 | session | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-963638-4603 | 963638 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_wshim_rx-1003156 | s2eco-dp_hd_spn_wshim_rx | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-1198349 | s2eco-dp_hd_st_n3_turn | s2close.queue | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-766971 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 31.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 27.0 |  | PAUSED: Docker reports the container paused |  |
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
