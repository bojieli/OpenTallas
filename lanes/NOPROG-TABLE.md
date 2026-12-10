# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'YOUNG': 70, 'NO-DATA': 33, 'KEEP': 52, 'PROGRESS': 6, 'PAUSED': 84}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 22.6 | drt_violations best 2105 last 2105 rows 12 | before-window best 51771, window best 2105 | R5 iteration 10 report: 1741 o | DRT-BOX-STALL: iteration 10 report: 1741 of 2915 markers inside one 100 um box at x800 y250 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 12.5 | last meaningful line 12.5 h ago (62/62 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc10 | acl-1669263 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-2343607 | ot_s81sl_leaf__t16 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (307/308 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-317194 | ot_s81sl_leaf__t24 | 5_2_route | 4.2 | drt_violations best 31046 last 31046 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-161399 | ot_s81sl_leaf__t65 | 5_2_route | 1.4 | last meaningful line 0.0 h ago (308/309 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-3538070 | ot_s81sl_leaf__t68 | abstract_exact | 4.9 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-567489 | ot_s81sl_leaf__t71 | 5_2_route | 4.0 | drt_violations best 5403 last 5403 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-1781534-22580 | 1781534 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-1175464 | s2eco-dp_cbn_q01 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-1197386 | s2eco-dp_kv3_hgi_v5 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | coord-gunit-t1-native-pg-1210-scoped-pad-drt | coord-gunit-t1-native-pg-1210-scoped-pad-drt | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-2366748 | cbx_q10 | 5_2_route | 4.7 | drt_violations best 106 last 106 rows 14 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 15.8 | last meaningful line 3.3 h ago (1418/2422 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-2858601-13341 | 2858601 | run | 4.4 | last meaningful line 4.4 h ago (1/1 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | so_2423807_short_c625ce53c3 | so_2423807_short_c625ce53c3 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 1.4 | last meaningful line 0.1 h ago (848/848 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t17_24 | tiles_qc8r_tiles_t17_24 | drt | 1.4 | last meaningful line 0.0 h ago (827/827 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 1.4 | last meaningful line 0.1 h ago (707/707 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 1.4 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 1.4 | last meaningful line 0.2 h ago (1011/1011 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | coord-pve3ab90e7-pad-eco-1210 | coord-pve3ab90e7-pad-eco | - | 5.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-13931-23969 | 13931 | access | 4.1 | last meaningful line 4.0 h ago (5/5 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-1661163-7229 | 1661163 | drt | 2.6 | last meaningful line 0.1 h ago (798/798 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-1999582 | s2eco-dp_slw_sc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-2126062 | s2eco-dp_slw_sc_v3 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 1.7 | last meaningful line 0.1 h ago (787/787 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 1.7 | last meaningful line 0.0 h ago (1022/1022 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 1.7 | last meaningful line 0.0 h ago (964/964 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 1.7 | last meaningful line 0.1 h ago (984/984 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 1.7 | last meaningful line 0.0 h ago (1030/1030 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 1.7 | last meaningful line 0.0 h ago (952/952 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_2 | tiles_qc8r_tiles_t17_2 | drt | 1.7 | last meaningful line 0.0 h ago (899/899 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 1.7 | last meaningful line 0.1 h ago (820/820 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 1.3 | last meaningful line 0.0 h ago (1006/1006 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_2_route | 10.4 | last meaningful line 0.9 h ago (290/291 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_2_route | 10.4 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_2_route | 10.3 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-996002-2375 | 996002 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-2530595 | s2eco-dp_hd_lep0N_w | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | so_2507673_ff_76173 | so_2507673_ff_76173 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2507673_tt_76173 | so_2507673_tt_76173 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chainSb_tiles_t10_22 | tiles_chainSb_tiles_t10_22 | drt | 0.1 | last meaningful line 0.0 h ago (608/608 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t12_1 | tiles_chainSb_tiles_t12_1 | drt | 0.1 | last meaningful line 0.0 h ago (714/714 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t12_26 | tiles_chainSb_tiles_t12_26 | drt | 0.2 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t18_17 | tiles_chainSb_tiles_t18_17 | drt | 0.0 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t18_22 | tiles_chainSb_tiles_t18_22 | drt | 0.3 | last meaningful line 0.0 h ago (649/649 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t1_5 | tiles_chainSb_tiles_t1_5 | drt | 0.2 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t20_22 | tiles_chainSb_tiles_t20_22 | drt | 0.3 | last meaningful line 0.0 h ago (683/683 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t21_16 | tiles_chainSb_tiles_t21_16 | drt | 0.0 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t28_10 | tiles_chainSb_tiles_t28_10 | drt | 0.2 | last meaningful line 0.0 h ago (666/666 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t28_7 | tiles_chainSb_tiles_t28_7 | drt | 0.2 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t7_13 | tiles_chainSb_tiles_t7_13 | drt | 0.1 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t8_2 | tiles_chainSb_tiles_t8_2 | drt | 0.3 | last meaningful line 0.0 h ago (893/893 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 1.4 | last meaningful line 0.0 h ago (715/715 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 1.4 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 1.7 | last meaningful line 0.1 h ago (969/969 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3534507 | kv3_hub_Wi | 3_1_place_gp_skip_io | 2.0 | overflow best 0.9009 last 0.916 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Wi-699794 | kv3_hub_Wi | 3_4_place_resized | 4.4 | last meaningful line 0.2 h ago (689/689 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3552449 | kv3_hub_Wo | 3_3_place_gp | 2.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-426032 | kv3_pv | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-473902 | kv3_pv_v1 | 3_3_place_gp | 1.4 | overflow best 0.3449 last 0.3449 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12-1374729 | kv3_pv_v12 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.4314 last 0.4314 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | 5_2_route | 5.3 | drt_violations best 102499 last 102499 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | stage1 | 13.9 | last meaningful line 2.2 h ago (2/2 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-531830 | kv3_pv_v2 | 3_3_place_gp | 1.4 | overflow best 0.2805 last 0.2805 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-979038 | kv3_pv_v4ne | 3_1_place_gp_skip_io | 1.2 | overflow best 0.4998 last 0.4998 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v6-923448 | kv3_pv_v6 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.0993 last 0.0993 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v7-1090388 | kv3_pv_v7 | 3_2_place_iop | 1.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1010102-18964 | 1010102 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (4/4 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-1398699-21639 | 1398699 | stage1 | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-595809-1728 | 595809 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-3955567 | s2eco-dp_kv3_hgi_v6 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-1357017 | s2eco-dp_kv3_hgi_v7 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2586062 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-1459518 | s2eco-dp_ot_s81sl_leaf__t11 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-403847 | s2eco-dp_ot_s81sl_leaf__t11 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3487874 | s2eco-dp_ot_s81sl_leaf__t51 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3347380 | s2eco-dp_ot_s81sl_leaf__t58 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1674333 | s2eco-dp_slw_fe_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | acl-1678668 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | abstract_exact | 15.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-1814001-30739 | 1814001 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_host_e-1654334 | s2eco-dp_hd_host_e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-347491 | s2eco-dp_ot_s81sl_leaf__t57 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | so_1573337_short_285157d23e | so_1573337_short_285157d23e | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 1.6 | last meaningful line 0.0 h ago (843/843 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 1.6 | last meaningful line 0.1 h ago (960/960 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 1.0 | last meaningful line 0.3 h ago (689/689 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3133589 | ot_s81sl_leaf__t8 | 3_3_place_gp | 5.1 | overflow best 0.2986 last 0.6008 rows 852 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1207435 | serdes__t3 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (380/381 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-2960232 | s2eco-dp_cbf_q00_s2 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-1539888 | s2eco-dp_serdes__t12 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-100732 | s2eco-dp_serdes__t2 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | so_1187401_ff_88757 | so_1187401_ff_88757 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_1187401_tt_88757 | so_1187401_tt_88757 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_3922172_pg_65894 | so_3922172_pg_65894 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_2_route | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1747597-28863 | 1747597 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1555296_pg_51711 | so_1555296_pg_51711 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1843163_short_9087aaab17 | so_1843163_short_9087aaab17 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2575305-12940 | 2575305 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2888123-31106 | 2888123 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2933315-19440 | 2933315 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 5_2_route | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3943852-31167 | 3943852 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-4093772-27105 | 4093772 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3970559_short_4ed2203f9e | so_3970559_short_4ed2203f9e | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3971890_short_e09ed8e08b | so_3971890_short_e09ed8e08b | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-308602 | col_h9_r2__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2637692_short_a31e6a0076 | so_2637692_short_a31e6a0076 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1218551-24027 | 1218551 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1256746-7841 | 1256746 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1641945-24513 | 1641945 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1777400-7206 | 1777400 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1493807_pg_40592 | so_1493807_pg_40592 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1580409_short_9c356b8913 | so_1580409_short_9c356b8913 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 16.6 | drt_violations best 86 last 92 rows 53 | before-window best 114, window best 86 | PROGRESS: drt_violations improved 24.6 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 17.2 | last meaningful line 7.9 h ago (1533/2543 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 11.0 | drt_violations best 126078 last 126078 rows 1 | before-window best 126078, window best 126078 | PROGRESS: drt_violations: active iteration at 69150 < best completed total 126078 (in-iter |  |
| epyc14 | coord-pv91095415-one-data-eco-1210 | coord-pv91095415-one-data-eco | eco.otrun | 6.0 | last meaningful line 0.1 h ago (1478/1478 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 18.1 | drt_violations best 52168 last 52168 rows 1 | before-window best 52168, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 11.4 | last meaningful line 11.3 h ago (66/66 lines) | PROGRESS: computing (0.99 cores), quiet 11.25 h < 12 h: silence is not a stall while the C |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | abstract_exact | 10.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1073999 | kv3_pc | 5_2_route | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 5_2_route | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 4_1_cts | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v12-988263 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1545188 | ot_s81sl_leaf__t44 | 5_1_grt | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1354127-32755 | 1354127 | abstract_exact | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-1704376-9293 | 1704376 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-1787745-14889 | 1787745 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_cbx_q10__cl89936551_h-762998 | s2eco-dp_cbx_q10 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t17-2417544 | s2eco-dp_ot_s81sl_leaf__t17 | - | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 22.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 55.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 54.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1290310-4368 | 1290310 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 8.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 8.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1503946-26608 | 1503946 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2515600-23414 | 2515600 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2789532-21152 | 2789532 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2900174-27995 | 2900174 | s2close.queue | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-3203418-30550 | 3203418 | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-838828-19198 | 838828 | s2close.queue | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-866955-9506 | 866955 | s2close.queue | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__clc6d66f5b-1375893 | s2eco-dp_sle_su_l1 | route | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1376551 | s2eco-dp_slw_su_l1 | route | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-hc_qkd_hr_core_tx__164_16x164_16-1798165 | s2eco-hc_qkd_hr_core_tx__164_16x164_16 | - | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-hc_qkd_kvs_ctl__371_52x371_52-827056 | s2eco-hc_qkd_kvs_ctl__371_52x371_52 | s2close.queue | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 12.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1355726-3280 | 1355726 | stage1 | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-194613 | acl | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-ageom-kw-ot-s81sl-leaf--t16-dump-1812630 | ot-s81sl-leaf--t16-dump | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-140141-2935637 | ap-render-dpkit-ot_s81sl_leaf__t57-140141 | s2close.queue | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387-830732 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387 | s2close.queue | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-so_104893_tt_47143-4138373 | ap-render-so_104893_tt_47143 | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 3_3_place_gp | 10.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_3_place_gp | 16.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 16.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_2_route | 11.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 16.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_5_place_dp | 16.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4127577 | ot_s81sl_leaf__t32 | synth_odb_v | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 16.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 16.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_2_route | 14.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 16.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-1784570 | ot_s81sl_leaf__t47 | reg_fanout | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_5_place_dp | 14.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1087750-22682 | 1087750 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1230683-18979 | 1230683 | s2close.queue | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1248125-22479 | 1248125 | s2close.queue | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1305332-15512 | 1305332 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1319663-11833 | 1319663 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1672441-25825 | 1672441 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1684968-5332 | 1684968 | s2close.queue | 6.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2467747-31900 | 2467747 | s2close.queue | 5.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3952619-26613 | 3952619 | - | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-662923-26214 | 662923 | abstract_exact | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_wshim_rx-1003156 | s2eco-dp_hd_spn_wshim_rx | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-1198349 | s2eco-dp_hd_st_n3_turn | s2close.queue | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-766971 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 31.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 27.5 |  | PAUSED: Docker reports the container paused |  |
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
