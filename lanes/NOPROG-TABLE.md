# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 96, 'NO-DATA': 37, 'KEEP': 69, 'PROGRESS': 2, 'PAUSED': 39}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 9.0 | drt_violations best 712 last 712 rows 14 | before-window best 85179, window best 712 | R5 iteration 10 report: 1164 of 1 | DRT-BOX-STALL: iteration 10 report: 1164 of 1164 markers inside one 100 um box at x2300 y300 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-2893343 | acl | s2close.queue | 3.2 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | colcredit_merge | colcredit_merge | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2912577 | hd_lep0N | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-hd_lep0N-3723593 | hd_lep0N | 5_2_route | 2.6 | drt_violations best 46 last 48 rows 35 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3684886 | ot_s81sl_leaf__t8 | 3_4_place_resized | 10.4 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.852 last 0.852 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8604 last 0.8604 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | magical_elion | magical_elion | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1409374-5827 | 1409374 | s2close.queue | 1.1 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2783564-23768 | 2783564 | eco_finish | 4.5 | last meaningful line 3.0 h ago (80/80 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-2003493 | s2eco-dp_cbn_q01 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-2874926 | s2eco-dp_cbn_q01 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-2178683 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_1145731_pg_59883 | so_1145731_pg_59883 | pg_check | 3.1 | last meaningful line 1.8 h ago (1041/1041 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | so_2614571_short_6ec4ac79ec | so_2614571_short_6ec4ac79ec | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-3448358 | cbn_q00 | 3_3_place_gp | 0.5 | overflow best 0.2998 last 0.6242 rows 58 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | so_3654302_pg_98404 | so_3654302_pg_98404 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2128552-5192 | 2128552 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-2608076-7743 | 2608076 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_ctl-988109 | s2eco-dp_hd_ctl | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 2.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-670216 | s2eco-dp_hd_lep0N_w | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | so_1592590_ff_36890 | so_1592590_ff_36890 | s2close.queue | 0.9 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_m8o_t45_12 | tiles_qc8r_m8o_t45_12 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t45_13 | tiles_qc8r_m8o_t45_13 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t45_14 | tiles_qc8r_m8o_t45_14 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t45_15 | tiles_qc8r_m8o_t45_15 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t45_16 | tiles_qc8r_m8o_t45_16 | plan | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_m8o_t45_19 | tiles_qc8r_m8o_t45_19 | plan | 0.0 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_re_plan | tiles_qc8r_tiles_re_plan | plan | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_24 | tiles_qc8r_tiles_t15_24 | drt | 1.1 | last meaningful line 0.0 h ago (921/921 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t18_9 | tiles_qc8r_tiles_t18_9 | drt | 0.4 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t19_21 | tiles_qc8r_tiles_t19_21 | drt | 0.4 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t1_16 | tiles_qc8r_tiles_t1_16 | drt | 0.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t1_22 | tiles_qc8r_tiles_t1_22 | drt | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_18 | tiles_qc8r_tiles_t20_18 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_2 | tiles_qc8r_tiles_t20_2 | drt | 0.4 | last meaningful line 0.0 h ago (671/671 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_21 | tiles_qc8r_tiles_t20_21 | drt | 0.4 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_22 | tiles_qc8r_tiles_t20_22 | drt | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_34 | tiles_qc8r_tiles_t20_34 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_38 | tiles_qc8r_tiles_t20_38 | drt | 0.3 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_39 | tiles_qc8r_tiles_t20_39 | drt | 0.3 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_4 | tiles_qc8r_tiles_t20_4 | drt | 0.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_6 | tiles_qc8r_tiles_t20_6 | drt | 0.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t21_11 | tiles_qc8r_tiles_t21_11 | drt | 0.3 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t21_40 | tiles_qc8r_tiles_t21_40 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t22_0 | tiles_qc8r_tiles_t22_0 | drt | 0.0 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t25_2 | tiles_qc8r_tiles_t25_2 | drt | 0.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_25 | tiles_qc8r_tiles_t26_25 | drt | 0.0 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t27_3 | tiles_qc8r_tiles_t27_3 | drt | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t27_39 | tiles_qc8r_tiles_t27_39 | drt | 0.2 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t2_42 | tiles_qc8r_tiles_t2_42 | drt | 0.1 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_12 | tiles_qc8r_tiles_t32_12 | drt | 0.4 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_15 | tiles_qc8r_tiles_t32_15 | drt | 0.3 | last meaningful line 0.1 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_32 | tiles_qc8r_tiles_t32_32 | drt | 0.2 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t35_12 | tiles_qc8r_tiles_t35_12 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t37_3 | tiles_qc8r_tiles_t37_3 | drt | 0.2 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t41_15 | tiles_qc8r_tiles_t41_15 | drt | 0.5 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | charming_chebyshev | charming_chebyshev | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 6.2 | overflow best 0.2497 last 0.3285 rows 1858 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-1043052 | svc_hi_dsdv_svc_rs__t2 | 6_report | 11.7 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvcore-qkd_hr_core_tx__164.16x164.16_-1840079 | kvcore-qkd_hr_core_tx__164.16x164.16_ | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2266675-17428 | 2266675 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-1055028 | s2eco-dp_kv3_hgi_v4 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2366927_ff_36049 | so_2366927_ff_36049 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2366927_tt_36049 | so_2366927_tt_36049 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | thirsty_jang | thirsty_jang | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t1_18 | tiles_qc8r_tiles_t1_18 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t1_19 | tiles_qc8r_tiles_t1_19 | drt | 0.3 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t1_8 | tiles_qc8r_tiles_t1_8 | drt | 0.2 | last meaningful line 0.0 h ago (544/544 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t20_0 | tiles_qc8r_tiles_t20_0 | drt | 0.3 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t20_24 | tiles_qc8r_tiles_t20_24 | drt | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t20_36 | tiles_qc8r_tiles_t20_36 | drt | 0.2 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t20_40 | tiles_qc8r_tiles_t20_40 | drt | 0.3 | last meaningful line 0.0 h ago (625/625 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t20_8 | tiles_qc8r_tiles_t20_8 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t21_2 | tiles_qc8r_tiles_t21_2 | drt | 0.2 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t21_24 | tiles_qc8r_tiles_t21_24 | drt | 0.2 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t21_35 | tiles_qc8r_tiles_t21_35 | drt | 0.2 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2278839 | kv3_hub_Wi | 2_1_floorplan | 0.9 | last meaningful line 0.5 h ago (1421/1421 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2351573 | kv3_hub_Wi | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1433458 | kv3_pv_v12e | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-223017-31081 | 223017 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3331005-14498 | 3331005 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-1984640 | s2eco-dp_ot_s81sl_leaf__t42 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-1859000 | s2eco-dp_ot_s81sl_leaf__t58 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_st_a_v1__clb036e152-2896702 | s2eco-dp_slw_st_a_v1 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_3061702_short_c9f4a865d3 | so_3061702_short_c9f4a865d3 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_lep0N_w-2153385 | hd_lep0N_w | 5_2_route | 3.9 | drt_violations best 14828 last 14828 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 2.9 | last meaningful line 0.5 h ago (311/312 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-2474885 | ot_s81sl_leaf__t21 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3500407 | ot_s81sl_leaf__t37 | 5_2_route | 2.8 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-2316989 | ot_s81sl_leaf__t43 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 1.6 | last meaningful line 0.5 h ago (306/307 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | 5_2_route | 2.2 | last meaningful line 0.2 h ago (313/314 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3676405 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 4.4 | last meaningful line 1.8 h ago (384/1392 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | epic_raman | epic_raman | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1684522-3308 | 1684522 | stage1 | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2437807-3848 | 2437807 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_1452374_pg_49424 | so_1452374_pg_49424 | pg_check | 1.0 | last meaningful line 0.4 h ago (15/15 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | so_1835624_short_286ee64f14 | so_1835624_short_286ee64f14 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3077808_ff_83413 | so_3077808_ff_83413 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3077808_tt_83413 | so_3077808_tt_83413 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t19_9 | tiles_qc8r_tiles_t19_9 | drt | 0.2 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t20_17 | tiles_qc8r_tiles_t20_17 | drt | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t20_23 | tiles_qc8r_tiles_t20_23 | drt | 0.2 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t20_41 | tiles_qc8r_tiles_t20_41 | drt | 0.3 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t20_42 | tiles_qc8r_tiles_t20_42 | drt | 0.2 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t21_34 | tiles_qc8r_tiles_t21_34 | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t21_36 | tiles_qc8r_tiles_t21_36 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t21_4 | tiles_qc8r_tiles_t21_4 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t21_6 | tiles_qc8r_tiles_t21_6 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t21_7 | tiles_qc8r_tiles_t21_7 | drt | 0.0 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t21_8 | tiles_qc8r_tiles_t21_8 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 5_2_route | 11.3 | last meaningful line 0.2 h ago (384/385 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-3222920-28782 | 3222920 | - | 3.8 |  | NO-DATA: no log found |  |
| intel2 | otc-504546-24401 | 504546 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-1008320 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-1891515 | s2eco-dp_ot_s81sl_leaf__t1 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-1517684 | s2eco-dp_serdes__t12 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-3825814 | s2eco-dp_serdes__t2 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | so_1191469_ff_94946 | so_1191469_ff_94946 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_1191469_tt_94946 | so_1191469_tt_94946 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_22239_pg_10443 | so_22239_pg_10443 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2630227_short_14355a868a | so_2630227_short_14355a868a | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2701924_short_14355a868a | so_2701924_short_14355a868a | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2811871_short_410ee0a9ec | so_2811871_short_410ee0a9ec | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2813155_short_7365be64b7 | so_2813155_short_7365be64b7 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2850017_short_410ee0a9ec | so_2850017_short_410ee0a9ec | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2850522_short_6a2480d077 | so_2850522_short_6a2480d077 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2859806_short_7365be64b7 | so_2859806_short_7365be64b7 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2862181_short_6a2480d077 | so_2862181_short_6a2480d077 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-763993 | col_h9_r0_p1__t1 | 5_2_route | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3695695_pg_78971 | so_3695695_pg_78971 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3740591_short_7e6edf9eeb | so_3740591_short_7e6edf9eeb | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3746764_short_ce318e14f2 | so_3746764_short_ce318e14f2 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3748194_short_f765c97fab | so_3748194_short_f765c97fab | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3756273_short_9322fba901 | so_3756273_short_9322fba901 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3764128_short_9dfb925d7a | so_3764128_short_9dfb925d7a | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3778772_short_156f113ff0 | so_3778772_short_156f113ff0 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3781076_short_1cfaaeaefc | so_3781076_short_1cfaaeaefc | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2409128-25664 | 2409128 | winroute | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2437403-19097 | 2437403 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1409736 | s2eco-dp_col_h9_r1__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2398414_short_ccba8fb3b1 | so_2398414_short_ccba8fb3b1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2431157_short_ccba8fb3b1 | so_2431157_short_ccba8fb3b1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2304215_short_5306ee5ea9 | so_2304215_short_5306ee5ea9 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2335612_short_a9b783df5e | so_2335612_short_a9b783df5e | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2356458_short_5306ee5ea9 | so_2356458_short_5306ee5ea9 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2371711_short_a9b783df5e | so_2371711_short_a9b783df5e | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3141353_short_53a3020894 | so_3141353_short_53a3020894 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3362683_short_53a3020894 | so_3362683_short_53a3020894 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3986975_short_565df11e90 | so_3986975_short_565df11e90 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3995375_short_a31e6a0076 | so_3995375_short_a31e6a0076 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_4060567_short_062c263762 | so_4060567_short_062c263762 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_4126853_short_565df11e90 | so_4126853_short_565df11e90 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_4157386_short_a31e6a0076 | so_4157386_short_a31e6a0076 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_4164010_short_062c263762 | so_4164010_short_062c263762 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2861023-11514 | 2861023 | winroute | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2907399-9746 | 2907399 | winroute | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3187201-17328 | 3187201 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3223693-15078 | 3223693 | defswap | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3109150_short_199d17ced6 | so_3109150_short_199d17ced6 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3163727_short_cbdcf3cf03 | so_3163727_short_cbdcf3cf03 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_5_place_dp | 31.5 | last meaningful line 8.8 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 8.75 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-4021739 | kv3_pc_v1 | abstract_exact | 8.7 | last meaningful line 0.2 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 9.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-295960 | col_h9_r1__t1 | abstract_exact | 10.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 5_2_route | 10.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 5_2_route | 10.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | 5_2_route | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 5_2_route | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 9.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | 5_2_route | 9.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-192849 | col_h9_r2__t1 | 5_2_route | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1496456-10934 | 1496456 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2476849-26455 | 2476849 | s2close.queue | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2477310-21691 | 2477310 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2477688-31350 | 2477688 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3908676-29028 | 3908676 | s2close.queue | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 38.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 38.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-2697831 | ot_s81sl_leaf__t27 | 3_3_place_gp | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_2_place_iop | 0.4 | last meaningful line 0.0 h ago (47/47 lines) | PAUSED: container cgroup froze during the scan |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 15.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 11.0 |  | PAUSED: Docker reports the container paused |  |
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
