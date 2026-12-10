# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 77, 'NO-DATA': 52, 'KEEP': 58, 'PROGRESS': 6, 'PAUSED': 64}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 21.2 | overflow best 0.2497 last 0.3638 rows 6927 | before-window best 0.2497, window best 0.3245 | NO-PROGRESS: overflow best 0.3245 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 21.1 | drt_violations best 3469 last 3469 rows 10 | before-window best 70316, window best 3469 | R5 iteration 5 report: 2731 of | DRT-BOX-STALL: iteration 5 report: 2731 of 5019 markers inside one 100 um box at x800 y250 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-317194 | ot_s81sl_leaf__t24 | 5_2_route | 2.7 | drt_violations best 31046 last 31046 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3222219 | ot_s81sl_leaf__t44 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2439242 | ot_s81sl_leaf__t60 | abstract_exact | 7.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-567489 | ot_s81sl_leaf__t71 | 5_2_route | 2.5 | drt_violations best 39002 last 39002 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-3199980-28685 | 3199980 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-4188560-16848 | 4188560 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-3674174 | s2eco-dp_serdes__t1 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2862781_ff_23624 | so_2862781_ff_23624 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_2862781_tt_23624 | so_2862781_tt_23624 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3040684_ff_33811 | so_3040684_ff_33811 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_3040684_tt_33811 | so_3040684_tt_33811 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | coord-gunit-t1-native-pg-1210-scoped-pad-drt | coord-gunit-t1-native-pg-1210-scoped-pad-drt | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-2366748 | cbx_q10 | 5_2_route | 3.2 | drt_violations best 63036 last 63036 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-554040 | dsdv_slice_iq_C__t1 | 5_1_grt | 4.7 | last meaningful line 3.3 h ago (346/1356 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-2736704 | ot_s81sl_leaf__t3 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t66-3361118 | ot_s81sl_leaf__t66 | 6_report | 5.9 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 14.3 | last meaningful line 1.8 h ago (1418/1420 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-2858601-13341 | 2858601 | merged_0 | 2.8 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-940029-29733 | 940029 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-3637552 | s2eco-dp_hd_lep0N_w | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_hd_st_n3_turn-255919 | s2eco-dp_hd_st_n3_turn | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 1.8 | last meaningful line 0.1 h ago (852/852 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t17_24 | tiles_qc8r_tiles_t17_24 | drt | 1.8 | last meaningful line 0.2 h ago (827/827 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 1.8 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 1.8 | last meaningful line 0.1 h ago (736/736 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 1.8 | last meaningful line 0.1 h ago (1015/1015 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | coord-pve3ab90e7-pad-eco-1210 | coord-pve3ab90e7-pad-eco | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-13931-23969 | 13931 | access | 2.6 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-1661163-7229 | 1661163 | drt | 1.1 | last meaningful line 0.1 h ago (560/560 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2301767-13677 | 2301767 | drt | 0.5 | last meaningful line 0.1 h ago (311/311 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2313057-26353 | 2313057 | drt | 0.5 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2536023-3978 | 2536023 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2537095-443 | 2537095 | drt | 0.3 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2754744-22794 | 2754744 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-925380-19469 | 925380 | drt | 1.9 | last meaningful line 0.0 h ago (690/690 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-1999582 | s2eco-dp_slw_sc_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-2126062 | s2eco-dp_slw_sc_v3 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 0.5 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 0.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 0.2 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 0.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_38 | tiles_qc8r_tiles_t13_38 | drt | 0.5 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 0.2 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_2 | tiles_qc8r_tiles_t17_2 | drt | 0.2 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 0.2 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 1.8 | last meaningful line 0.1 h ago (1012/1012 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t38_20 | tiles_qc8r_tiles_t38_20 | drt | 1.7 | last meaningful line 0.0 h ago (1016/1016 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | colcredit_merge | colcredit_merge | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Wi-3534361 | kv3_hub_Wi | 3_5_place_dp | 5.6 | last meaningful line 0.5 h ago (162/162 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_2_route | 8.9 | last meaningful line 1.0 h ago (286/287 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_1_grt | 8.9 | last meaningful line 1.0 h ago (322/1332 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_1_grt | 8.8 | last meaningful line 0.2 h ago (318/1329 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-2530595 | s2eco-dp_hd_lep0N_w | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__clc6d66f5b-1375893 | s2eco-dp_sle_su_l1 | route | 4.6 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1376551 | s2eco-dp_slw_su_l1 | route | 4.6 | last meaningful line 0.0 h ago (529/529 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | so_262910_short_b9651139e8 | so_262910_short_b9651139e8 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_365058_ff_35862 | so_365058_ff_35862 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_365058_tt_35862 | so_365058_tt_35862 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_384474_ff_67279 | so_384474_ff_67279 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_384474_tt_67279 | so_384474_tt_67279 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_608033_ff_72100 | so_608033_ff_72100 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_608033_tt_72100 | so_608033_tt_72100 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_621660_ff_17122 | so_621660_ff_17122 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_621660_tt_17122 | so_621660_tt_17122 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_636253_ff_1937 | so_636253_ff_1937 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_636253_tt_1937 | so_636253_tt_1937 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_651608_ff_13183 | so_651608_ff_13183 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_651608_tt_13183 | so_651608_tt_13183 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_654330_ff_96978 | so_654330_ff_96978 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_654330_tt_96978 | so_654330_tt_96978 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_plan | tiles_chainSb_tiles_plan | plan | 2.2 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t0_21 | tiles_chainSb_tiles_t0_21 | drt | 0.0 | last meaningful line 0.0 h ago (499/499 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 1.9 | last meaningful line 0.0 h ago (919/919 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_6 | tiles_qc8r_tiles_t11_6 | drt | 0.2 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 1.9 | last meaningful line 0.0 h ago (912/912 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 0.2 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3534507 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 2755 last 2755 rows 629 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Wi-699794 | kv3_hub_Wi | 3_3_place_gp | 2.9 | overflow best 0.6406 last 0.6406 rows 20 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3552449 | kv3_hub_Wo | 2_1_floorplan | 0.5 | last meaningful line 0.3 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | 5_2_route | 3.8 | drt_violations best 102499 last 102499 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | stage1 | 12.4 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-1010102-18964 | 1010102 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-2782037-20605 | 2782037 | stage1 | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3254574-3260 | 3254574 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3956748-1407 | 3956748 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-595809-1728 | 595809 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-96875-22628 | 96875 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2586062 | s2eco-dp_ot_s81sl_leaf__t1 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-403847 | s2eco-dp_ot_s81sl_leaf__t11 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3487874 | s2eco-dp_ot_s81sl_leaf__t51 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3347380 | s2eco-dp_ot_s81sl_leaf__t58 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2704963_ff_78585 | so_2704963_ff_78585 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_2704963_tt_78585 | so_2704963_tt_78585 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_2851532_pg_89298 | so_2851532_pg_89298 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2852670_short_16d08a7632 | so_2852670_short_16d08a7632 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_646134_ff_36488 | so_646134_ff_36488 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | so_646134_tt_36488 | so_646134_tt_36488 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | generate_abstract | 14.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3994846-874 | 3994846 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-863145 | s2eco-dp_hd_spn_end | s2close.queue | 1.7 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-703135 | s2eco-dp_hd_st_n3_turn | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2414416 | s2eco-dp_ot_s81sl_leaf__t37 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-347491 | s2eco-dp_ot_s81sl_leaf__t57 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | so_104893_ff_47143 | so_104893_ff_47143 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_104893_tt_47143 | so_104893_tt_47143 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_170963_short_e993ad3343 | so_170963_short_e993ad3343 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3949681_ff_16692 | so_3949681_ff_16692 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3949681_tt_16692 | so_3949681_tt_16692 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_18 | tiles_qc8r_tiles_t14_18 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 0.3 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 1.5 | last meaningful line 0.1 h ago (699/699 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3133589 | ot_s81sl_leaf__t8 | 3_3_place_gp | 3.6 | overflow best 0.2986 last 0.5296 rows 605 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1207435 | serdes__t3 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (1433/1497 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3583065 | s2eco-dp_kv3_pc_v1 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-1539888 | s2eco-dp_serdes__t12 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-907119 | s2eco-dp_serdes__t16 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-100732 | s2eco-dp_serdes__t2 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4157509-22188 | 4157509 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_14084_short_e2709e3f3c | so_14084_short_e2709e3f3c | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_3951811_short_90d5c5f8a8 | so_3951811_short_90d5c5f8a8 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1360710-6047 | 1360710 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1591611-29004 | 1591611 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-196850-25002 | 196850 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-3150415 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1818580_short_7e6edf9eeb | so_1818580_short_7e6edf9eeb | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2175208-19100 | 2175208 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2637354-21086 | 2637354 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2569036_short_e09ed8e08b | so_2569036_short_e09ed8e08b | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2578344_short_4ed2203f9e | so_2578344_short_4ed2203f9e | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2596477_short_74d82dddd4 | so_2596477_short_74d82dddd4 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-308602 | col_h9_r2__t1 | 5_2_route | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-648683-29936 | 648683 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_581803_short_f28f5b6525 | so_581803_short_f28f5b6525 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-282466-1100 | 282466 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3766146_pg_96661 | so_3766146_pg_96661 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-139554-24204 | 139554 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-224722-6576 | 224722 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3189021-18793 | 3189021 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4080640-25971 | 4080640 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_134845_short_9c356b8913 | so_134845_short_9c356b8913 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_4112634_short_2e14828af1 | so_4112634_short_2e14828af1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 15.1 | drt_violations best 86 last 169 rows 49 | before-window best 114, window best 86 | PROGRESS: drt_violations improved 24.6 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 15.7 | last meaningful line 6.4 h ago (1533/2542 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 9.5 | drt_violations best 126078 last 126078 rows 1 | before-window best 126078, window best 126078 | PROGRESS: drt_violations: active iteration at 91164 < best completed total 126078 (in-iter |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 11.0 | last meaningful line 11.0 h ago (62/62 lines) | PROGRESS: computing (0.87 cores), quiet 11 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 16.6 | drt_violations best 52168 last 52168 rows 1 | before-window best 52168, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 9.9 | last meaningful line 9.8 h ago (66/66 lines) | PROGRESS: computing (0.96 cores), quiet 9.75 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | acl-2110705 | acl | s2close.queue | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | acl-3315462 | acl | s2close.queue | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 5_2_route | 8.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1073999 | kv3_pc | 3_5_place_dp | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 4_1_cts | 7.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 4_1_cts | 7.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-2343607 | ot_s81sl_leaf__t16 | 5_2_route | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 9.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-3538070 | ot_s81sl_leaf__t68 | 5_2_route | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2418162-19855 | 2418162 | s2close.queue | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1738204-10453 | 1738204 | session | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | coord-pv91095415-one-data-eco-1210 | coord-pv91095415-one-data-eco | eco.otrun | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 53.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 53.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 7.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 6.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 6.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-256836-7357 | 256836 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3994253-29632 | 3994253 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 10.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | acl-194613 | acl | s2close.queue | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-140141-2935637 | ap-render-dpkit-ot_s81sl_leaf__t57-140141 | s2close.queue | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387-830732 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387 | s2close.queue | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-so_104893_tt_47143-4138373 | ap-render-so_104893_tt_47143 | dump | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 3_1_place_gp_skip_io | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_3_place_gp | 14.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 14.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_5_place_dp | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_2_route | 9.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4127577 | ot_s81sl_leaf__t32 | selrange | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 14.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_2_route | 13.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 14.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_4_place_resized | 15.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_3_place_gp | 12.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-3510967-0-digest | ot-rb-3510967-0-digest | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-153487-20136 | 153487 | session | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1684968-5332 | 1684968 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-173203-30275 | 173203 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2467747-31900 | 2467747 | s2close.queue | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3952619-26613 | 3952619 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-796005-9445 | 796005 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 30.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 26.0 |  | PAUSED: Docker reports the container paused |  |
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
