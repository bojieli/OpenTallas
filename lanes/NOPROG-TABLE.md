# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 04:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 114, 'NO-DATA': 49, 'KEEP': 40, 'PROGRESS': 23, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 24.6 | last meaningful line 20.4 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc14 | otc-3405756-725 | 3405756 | run | 7.6 | repair_TNS best 673656 last 673656 rows 2 | before-window best 675356, window best 673656 | NO-PROGRESS: repair_TNS best 673656 vs 675356 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc7 | otc-2471289-27039 | 2471289 | run | 7.6 | repair_TNS best 1.1345e+06 last 1.1345e+06 rows 4 | before-window best 1.13978e+06, window best 1.1345e+06 | NO-PROGRESS: repair_TNS best 1.1345e+06 vs 1.13978e+06 before window: < 2 % in 7.5 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 38.8 | overflow best 0.2268 last 0.5048 rows 3710 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 31.1 | overflow best 0.2186 last 0.446 rows 2229 | before-window best 0.2186, window best 0.3646 | NO-PROGRESS: overflow best 0.3646 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 75.7 | last meaningful line 75.5 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 75.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:50633 -> 10:43041 | GRT-LABEL: DESIGN-FAIL: overflow 43041 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:61557 -> 10:9282 | GRT-LABEL: DESIGN-FAIL: overflow 9282 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 12.4 | last meaningful line 1.3 h ago (439/440 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (359/361 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1081934-31844 | 1081934 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3751965-12477 | 3751965 | place | 1.5 | last meaningful line 0.0 h ago (767/767 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-746301-23938 | 746301 | hbB.route | 0.7 | last meaningful line 0.1 h ago (195/195 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-760918-6539 | 760918 | route | 0.7 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-859964-17394 | 859964 | route | 0.6 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-869289-27459 | 869289 | route | 0.6 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-874008-22075 | 874008 | route | 0.6 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 9.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 4.2 | last meaningful line 4.0 h ago (7/7 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 4.3 | last meaningful line 4.2 h ago (17/17 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | so_1121557_ff_51333 | so_1121557_ff_51333 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1121557_tt_51333 | so_1121557_tt_51333 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | tiles_chainSb_tiles_t13_29 | tiles_chainSb_tiles_t13_29 | drt | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t17_11 | tiles_chainSb_tiles_t17_11 | drt | 0.2 | last meaningful line 0.0 h ago (433/433 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t20_24 | tiles_chainSb_tiles_t20_24 | drt | 0.3 | last meaningful line 0.1 h ago (649/649 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t7_24 | tiles_chainSb_tiles_t7_24 | drt | 0.9 | last meaningful line 0.0 h ago (918/918 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.74 last 0.74 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.9 | last meaningful line 0.3 h ago (83/83 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3705132 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 8.9 | last meaningful line 3.0 h ago (340/1349 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1427/1433 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 8.8 | last meaningful line 0.8 h ago (330/332 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-1387131 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 6.8 | overflow best 0.1998 last 0.1998 rows 367 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | otc-3737464-20669 | 3737464 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3793815-29390 | 3793815 | apply | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816413-11273 | 3816413 | winroute | 0.1 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3829460-23678 | 3829460 | winroute | 0.1 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3880837-21679 | 3880837 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 1.4 | last meaningful line 0.2 h ago (642/642 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 9.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3184806 | s2eco-dp_ot_s81sl_leaf__t38 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2447463 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1831397_pg_78121 | so_1831397_pg_78121 | pg_check | 0.5 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2904731_ff_75477 | so_2904731_ff_75477 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2904731_tt_75477 | so_2904731_tt_75477 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3247021_short_994883dc1d | so_3247021_short_994883dc1d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3484572_short_f25b6bc9d9 | so_3484572_short_f25b6bc9d9 | abstract_exact | 0.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t12_15 | tiles_chainSb_tiles_t12_15 | drt | 0.0 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t15_13 | tiles_chainSb_tiles_t15_13 | drt | 0.4 | last meaningful line 0.0 h ago (799/799 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_13 | tiles_chainSb_tiles_t20_13 | drt | 0.7 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t25_24 | tiles_chainSb_tiles_t25_24 | drt | 0.2 | last meaningful line 0.0 h ago (661/661 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t3_16 | tiles_chainSb_tiles_t3_16 | drt | 0.1 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 35.9 | drt_violations best 85479 last 85479 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 4.9 | last meaningful line 0.3 h ago (217/217 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 3.1 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 2.5 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 5_2_route | 40.6 | drt_violations best 75465 last 75465 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 5_2_route | 10.4 | drt_violations best 187526 last 187526 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 7.7 | last meaningful line 3.0 h ago (2398/3406 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-1022336-3178 | 1022336 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 5.1 | last meaningful line 0.0 h ago (1908/1908 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-259195-11839 | 259195 | run | 1.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-274210-22208 | 274210 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 55.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2988183-10915 | 2988183 | run | 3.0 | last meaningful line 0.1 h ago (10547/10547 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-2989129-11467 | 2989129 | runG | 2.9 | last meaningful line 0.0 h ago (2402/2402 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-2990869-28425 | 2990869 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2996714-25686 | 2996714 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-436058-13026 | 436058 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-469208-24414 | 469208 | run | 0.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-475776-28777 | 475776 | grt | 0.7 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-492461-13439 | 492461 | lower | 0.7 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-500591-13969 | 500591 | cts | 0.7 | last meaningful line 0.3 h ago (106/106 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-571162-7843 | 571162 | route | 0.6 | last meaningful line 0.3 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-596758-23749 | 596758 | run | 0.6 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-655494-26038 | 655494 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-892918-19041 | 892918 | route | 0.2 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-957051-1408 | 957051 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-971036-24729 | 971036 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-973851-21949 | 973851 | winroute | 0.1 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-862084 | s2eco-dp_ot_s81sl_leaf__t44 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_713277_ff_5280 | so_713277_ff_5280 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_713277_tt_5280 | so_713277_tt_5280 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (1473/1479 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 8.4 | drt_violations best 99806 last 99806 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 8.9 | drt_violations best 84083 last 84083 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 8.9 | drt_violations best 75118 last 75118 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 8.4 | drt_violations best 73573 last 73573 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 8.4 | drt_violations best 76578 last 76578 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 5.3 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | otc-2608432-20657 | 2608432 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-29093-8996 | 29093 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-1465584 | s2eco-dp_kv3_pc_v1 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2599651_short_d6c6ee205b | so_2599651_short_d6c6ee205b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2617416_short_d201d2c183 | so_2617416_short_d201d2c183 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 4.9 | drt_violations best 19005 last 19005 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (354/1365 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-2381583 | kv3_pv_v4ne | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (309/310 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 3.5 | last meaningful line 0.5 h ago (309/310 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 4.9 | drt_violations best 257165 last 257165 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | ot-rb-3428624-0-digest | ot-rb-3428624-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 5.2 | grt_hold_TNS best 1.15674e+06 last 1.15674e+06 rows 3 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 5.1 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-2846957-16253 | 2846957 | s2close.queue | 4.9 | last meaningful line 4.8 h ago (70/70 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | otc-920088-2415 | 920088 | route_mac | 0.7 | last meaningful line 0.1 h ago (1241/1241 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2299527 | s2eco-dp_kv3_pc_v1 | s2close.queue | 5.2 | last meaningful line 5.0 h ago (5/5 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3817413 | s2eco-dp_ot_s81sl_leaf__t51 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t13_10 | tiles_chainSb_tiles_t13_10 | drt | 0.4 | last meaningful line 0.1 h ago (774/774 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t17_15 | tiles_chainSb_tiles_t17_15 | drt | 0.4 | last meaningful line 0.1 h ago (523/523 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_19 | tiles_chainSb_tiles_t19_19 | drt | 0.8 | last meaningful line 0.0 h ago (728/728 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t6_21 | tiles_chainSb_tiles_t6_21 | drt | 0.7 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t7_19 | tiles_chainSb_tiles_t7_19 | drt | 0.8 | last meaningful line 0.0 h ago (793/793 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_18 | tiles_chainSb_tiles_t9_18 | drt | 0.8 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1020556-14343 | 1020556 | drv | 0.5 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 5.8 | last meaningful line 5.3 h ago (13/13 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-2204530-15842 | 2204530 | apply | 0.1 | repair_Violations best 25052 last 25052 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-559464-8797 | 559464 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-560978-16800 | 560978 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 8.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 8.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 9.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 14.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 10.4 |  | NO-DATA: no log found |  |
| epyc9 | so_2896454_short_b2c0a78be6 | so_2896454_short_b2c0a78be6 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t14_21 | tiles_chainSb_tiles_t14_21 | drt | 0.5 | last meaningful line 0.0 h ago (925/925 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t16_26 | tiles_chainSb_tiles_t16_26 | drt | 0.2 | last meaningful line 0.0 h ago (781/781 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t17_22 | tiles_chainSb_tiles_t17_22 | drt | 0.2 | last meaningful line 0.0 h ago (564/564 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t18_10 | tiles_chainSb_tiles_t18_10 | drt | 0.3 | last meaningful line 0.1 h ago (652/652 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t19_22 | tiles_chainSb_tiles_t19_22 | drt | 0.2 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t24_8 | tiles_chainSb_tiles_t24_8 | drt | 0.1 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 5.1 | overflow best 0.6863 last 0.9861 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 5.2 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 5.6 | last meaningful line 3.5 h ago (50/50 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.6 | last meaningful line 1.0 h ago (342/1348 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 25.7 | last meaningful line 0.4 h ago (6/6 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 6_report | 24.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 6_report | 24.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 5_2_route | 5.7 | drt_violations best 61124 last 61124 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.9 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.9 | last meaningful line 0.2 h ago (98/98 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.9 | last meaningful line 1.8 h ago (72/72 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | 4_1_cts | 3.3 | last meaningful line 0.3 h ago (58/58 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | otc-3509015-31785 | 3509015 | s2close.queue | 2.2 | last meaningful line 0.4 h ago (6/6 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-4005693-28733 | 4005693 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-4127014-12371 | 4127014 | trial | 0.0 | last meaningful line 0.0 h ago (937/937 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-4180504-9091 | 4180504 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-459615-16413 | 459615 | 4_1_cts | 4.0 | repair_Violations best 4609 last 4609 rows 12 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | so_3219742_pg_90341 | so_3219742_pg_90341 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | so_3229655_ff_97107 | so_3229655_ff_97107 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_3229655_tt_97107 | so_3229655_tt_97107 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 27.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3268345 | s2eco-col_h9_r2__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 4_2_tapbal_grt | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 4_2_tapbal_grt | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-631612 | s2eco-col_h9_r1__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_1_grt | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2609523-20413 | 2609523 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3028333_short_fe36b61f3c | so_3028333_short_fe36b61f3c | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 54.3 | drt_violations best 90 last 112 rows 19 | before-window best 83429, window best 90 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 12.4 | drt_violations best 7484 last 7484 rows 2 | before-window best 46624, window best 7484 | PROGRESS: drt_violations improved 83.9 % in window |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 25.8 | last meaningful line 9.6 h ago (5/5 lines) | PROGRESS: computing (1.67 cores), quiet 9.56 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 25.8 | last meaningful line 10.6 h ago (4/4 lines) | PROGRESS: computing (3.69 cores), quiet 10.57 h < 12 h: silence is not a stall while the C |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | abstract_exact | 9.4 | last meaningful line 2.4 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 6.0 | drt_violations best 18620 last 18620 rows 2 | before-window best 129586, window best 18620 | PROGRESS: drt_violations improved 85.6 % in window |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 22.8 | drt_violations best 36 last 36 rows 33 | before-window best 102380, window best 36 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 14.6 | last meaningful line 6.5 h ago (12/12 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3499164-12349 | 3499164 | validate | 7.5 | last meaningful line 0.1 h ago (1902/1902 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 9.5 | drt_violations best 116185 last 116185 rows 1 | before-window best 116185, window best 116185 | PROGRESS: drt_violations: active iteration at 56191 < best completed total 116185 (in-iter |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 22.1 | last meaningful line 0.5 h ago (127/127 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 9.5 | drt_violations best 143829 last 143829 rows 1 | before-window best 143829, window best 143829 | PROGRESS: drt_violations: active iteration at 112290 < best completed total 143829 (in-ite |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.8 | last meaningful line 8.2 h ago (1486/2495 lines) | PROGRESS: computing (0.96 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 8.7 | drt_violations best 80973 last 80973 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 8.8 | last meaningful line 7.0 h ago (1451/2461 lines) | PROGRESS: computing (0.95 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_1_grt | 2.0 | grt_overflow best 0 last 92 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 76.8 | last meaningful line 4.9 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 53.6 | overflow best 0.2979 last 0.4627 rows 142 | before-window best 0.8745, window best 0.2979 | PROGRESS: overflow improved 65.9 % in window |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 25.8 | last meaningful line 10.6 h ago (4/4 lines) | PROGRESS: computing (4.76 cores), quiet 10.57 h < 12 h: silence is not a stall while the C |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 25.8 | last meaningful line 10.6 h ago (4/4 lines) | PROGRESS: computing (5.22 cores), quiet 10.57 h < 12 h: silence is not a stall while the C |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 25.8 | last meaningful line 10.6 h ago (4/4 lines) | PROGRESS: computing (5.04 cores), quiet 10.57 h < 12 h: silence is not a stall while the C |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 24.7 | drt_violations best 23 last 24 rows 59 | before-window best 115365, window best 23 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 25.0 | drt_violations best 21 last 31 rows 48 | before-window best 120741, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 31.9 |  | PAUSED: container cgroup is frozen |  |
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
