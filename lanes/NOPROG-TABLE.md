# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'YOUNG': 53, 'NO-DATA': 38, 'KEEP': 50, 'PROGRESS': 7, 'PAUSED': 83}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3596639 | sle_st_a_v2 | 5_2_route | 6.8 | drt_violations best 886 last 886 rows 10 | R5 iteration 5 report: 1235 of 1454 markers inside one 100 um box at x200 y20 | DRT-BOX-STALL: iteration 5 report: 1235 of 1454 markers inside one 100 um box at x200 y200 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 13.7 | last meaningful line 13.5 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL decides; never |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 47.7 | overflow best 0.2497 last 0.3554 rows 15516 | before-window best 0.2497, window best 0.339 | NO-PROGRESS: overflow best 0.339 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 12.2 | last meaningful line 12.0 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| intel2 | dpkit-ot_s81sl_leaf__t75-467541 | ot_s81sl_leaf__t75 | 3_3_place_gp | 14.6 | overflow best 0.2163 last 0.5788 rows 1694 | before-window best 0.2163, window best 0.2738 | NO-PROGRESS: overflow best 0.2738 vs 0.2163 before window: < 2 % in 6 h | CANCELLED |
| intel2 | dpkit-ot_s81sl_leaf__t8-1768461 | ot_s81sl_leaf__t8 | 3_3_place_gp | 10.6 | overflow best 0.2991 last 0.6082 rows 1176 | before-window best 0.2998, window best 0.2991 | NO-PROGRESS: overflow best 0.2991 vs 0.2998 before window: < 2 % in 6 h | CANCELLED |
| intel2 | otc-3165698-11150 | 3165698 | s2close.queue | 13.8 | last meaningful line 13.8 h ago (104/104 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (LEAF-REFUSED decides; n |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3634318 | cbf_q00 | 5_2_route | 4.8 | drt_violations best 7791 last 7791 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3914614 | cbn_q01 | 5_2_route | 4.6 | drt_violations best 61402 last 61402 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2785580 | kv3_pc_v1 | 5_2_route | 5.5 | drt_violations best 75925 last 75925 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-1062108 | ot_s81sl_leaf__t22 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-1077142 | ot_s81sl_leaf__t22 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t47-2426852 | ot_s81sl_leaf__t47 | 5_2_route | 2.5 | last meaningful line 0.6 h ago (311/312 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2514372 | ot_s81sl_leaf__t54 | 5_2_route | 2.4 | drt_violations best 25777 last 25777 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1884132 | ot_s81sl_leaf__t62 | 5_2_route | 6.2 | last meaningful line 0.5 h ago (298/299 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-254758-28188 | 254758 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (107/107 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q00__cl622f65d2-617024 | s2eco-dp_cbn_q00 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 5.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-1507838 | s2eco-dp_kv3_pc | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-4024131 | s2eco-dp_slw_st_a_v2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | cm_armA_merge | cm_armA_merge | route | 4.5 | last meaningful line 4.2 h ago (75/76 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4169694 | kv3_pc_v1 | 5_2_route | 4.7 | drt_violations best 6069 last 6069 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-4169717 | kv3_pc_v1 | 5_2_route | 4.7 | drt_violations best 2942 last 2942 rows 3 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-4169376 | kv3_pc_v1 | 5_2_route | 4.7 | drt_violations best 6360 last 6360 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-242672-21621 | 242672 | session | 0.6 | last meaningful line 0.2 h ago (200/200 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3242594-2866 | 3242594 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3532287-21592 | 3532287 | session | 1.6 | last meaningful line 0.1 h ago (343/343 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3546752-26122 | 3546752 | session | 1.6 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3582442-1703 | 3582442 | session | 1.5 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3612233-1052 | 3612233 | session | 1.5 | last meaningful line 0.2 h ago (328/328 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3618740-7150 | 3618740 | session | 1.5 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3623243-23197 | 3623243 | session | 1.5 | last meaningful line 0.2 h ago (340/340 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3700561-21235 | 3700561 | session | 1.4 | last meaningful line 0.2 h ago (334/334 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-3712856-7721 | 3712856 | session | 1.4 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-4121864-28186 | 4121864 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-747556-31782 | 747556 | s81_head.t.hd_spn_wshim_rx | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-763079-25262 | 763079 | s81_head.t.hd_spn_wshim_tx | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_spn_end-2967245 | s2eco-dp_hd_spn_end | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 23.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7444/7444 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (958/1009 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7199/7199 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-979529 | slw_su_c | 5_2_route | 5.2 | drt_violations best 241534 last 241534 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-1649064-31738 | 1649064 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-2092338-23111 | 2092338 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2214394-28061 | 2214394 | short_scan | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2384865-11382 | 2384865 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2412428-16453 | 2412428 | route | 0.0 | last meaningful line 0.0 h ago (852/852 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 16.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-978013 | s2eco-dp_slw_sc_v1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_l1__cla2a78701-739627 | s2eco-dp_slw_su_l1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | s2wide_535229 | s2wide_535229 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-slw_st_a_v2__cl9f076a5c-3812593 | slw_st_a_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (7863/7863 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3945206-16939 | 3945206 | qwen_compute.t.sle_hc0__cl05696ed1 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | cm_armD_merge | cm_armD_merge | route | 0.9 | last meaningful line 0.7 h ago (73/74 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-751158 | slw_su_c | 5_2_route | 10.5 | drt_violations best 257165 last 257165 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-1319607-14223 | 1319607 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1413127-16079 | 1413127 | session | 0.3 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1443855-3122 | 1443855 | session | 0.3 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2689979-32517 | 2689979 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3735207-29142 | 3735207 | - | 11.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-951811-15998 | 951811 | extract | 0.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbn_q01__clab6e67f2-873752 | s2eco-dp_cbn_q01 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_glue-1159134 | s2eco-dp_glue | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-3233560 | s2eco-dp_kv3_hgi_v7 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12e-3361433 | s2eco-dp_kv3_pv_v12e | - | 4.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_st_a_v2__pv30dda31f__pv88773f93-1288851 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_hc3__clccfc3e6b__pv39aac7a1-169245 | s2eco-dp_slw_hc3 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_ff_79782 | so_654235_ff_79782 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_tt_79782 | so_654235_tt_79782 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-2761694 | acl | s2close.queue | 3.7 | last meaningful line 3.5 h ago (6/6 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-2904916 | hd_host_e | 5_1_grt | 1.1 | last meaningful line 1.0 h ago (263/1378 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3629213-21934 | 3629213 | session | 0.3 | last meaningful line 0.3 h ago (576/576 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3647866-11398 | 3647866 | short_scan | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3726100-24847 | 3726100 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3766756-25340 | 3766756 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3848202-17241 | 3848202 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-616252-15880 | 616252 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-2656811 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-2372706 | s2eco-dp_ot_s81sl_leaf__t10 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-3705583 | s2eco-dp_ot_s81sl_leaf__t10 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl2456157b-4099780 | s2eco-dp_ot_s81sl_leaf__t24 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t39-1922054 | s2eco-dp_ot_s81sl_leaf__t39 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-3535202 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2945626 | s2eco-dp_slw_su_c | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2821354 | sle_hc2 | 5_2_route | 9.0 | drt_violations best 6164 last 6164 rows 2 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-4183923 | s2eco-dp_sle_st_a_v2 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-615635 | s2eco-dp_sle_st_a_v2 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-399646 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-871865 | s2eco-dp_slw_st_a_v2 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | so_69460_pg_17152 | so_69460_pg_17152 | pg_check | 0.2 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-103832 | col_h9_r0_p1__t1 | 5_1_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3594378 | col_h9_r0_p2__t1 | 5_2_route | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-3286294 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-330843-20996 | 330843 | s2close.queue | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-697827-7433 | 697827 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-3741705 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_535950_pg_8022 | so_535950_pg_8022 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_677754_short_156f113ff0 | so_677754_short_156f113ff0 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2628663 | col_h9_r0_p3__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2702727 | col_h9_r0_p3__t1 | 5_2_route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3734905_tt_61784 | so_3734905_tt_61784 | flow_resume_launch | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-871758 | col_h9_r0_p2__t1 | stage1 | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-815425 | col_h9_r1__t1 | abstract_exact | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3801885-28514 | 3801885 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3662305_pg_76194 | so_3662305_pg_76194 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3663326_pg_32608 | so_3663326_pg_32608 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1401139 | col_h9_r0_p1__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2595474 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1006596_ff_32314 | so_1006596_ff_32314 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1006596_tt_32314 | so_1006596_tt_32314 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_995535_ff_27954 | so_995535_ff_27954 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_995535_tt_27954 | so_995535_tt_27954 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | dpkit-cbn_q11__cl49ae4555-1181265 | cbn_q11 | 5_2_route | 12.3 | drt_violations best 70293 last 70293 rows 1 | before-window best 70293, window best 70293 | PROGRESS: drt_violations: active iteration at 16258 < best completed total 70293 (in-itera |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-2310061 | slw_hc2 | 5_2_route | 11.6 | drt_violations best 85396 last 85396 rows 1 | before-window best 85396, window best 85396 | PROGRESS: drt_violations: active iteration at 45254 < best completed total 85396 (in-itera |  |
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 19.8 | drt_violations best 551 last 5093 rows 26 | before-window best 551, window best 815 | PROGRESS: drt_violations: falling inside the active iteration (5093 -> 4935) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3180485 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 11.0 | last meaningful line 6.8 h ago (1487/2497 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 10.0 | last meaningful line 0.3 h ago (164/164 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-hd_lep0N-2601628 | hd_lep0N | 5_2_route | 11.7 | drt_violations best 77 last 121 rows 48 | before-window best 129, window best 77 | PROGRESS: drt_violations improved 40.3 % in window |  |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 10.9 | last meaningful line 10.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.76 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 15.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 23.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 23.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 23.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 35.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-2523053 | s2eco-dp_kv3_pc_v1 | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 18.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 21.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t60-252830 | s2eco-dp_ot_s81sl_leaf__t60 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-3289760 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-3472770 | s2eco-dp_ot_s81sl_leaf__t71 | - | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 3_5_place_dp | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q01-1439062 | cbf_q01 | 5_2_route | 12.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-1301317 | cbn_q00 | 5_2_route | 12.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbx_q10__cl89936551_h-3577833 | cbx_q10 | 5_2_route | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-3203542 | sle_st_a_v1 | 5_2_route | 10.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | 5_2_route | 12.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-tt_ctlm-3686254 | tt_ctlm | 5_2_route | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1310466-6029 | 1310466 | s2close.queue | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1689065-3216 | 1689065 | abstract_exact | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-2235397 | s2eco-dp_kv3_io_cor_v1 | - | 3.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_kv3_io_ft_v1-3959856 | s2eco-dp_kv3_io_ft_v1 | s2close.queue | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD-1986258 | s2eco-dp_kv3_sys_SD | s2close.queue | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD_v1-3967075 | s2eco-dp_kv3_sys_SD_v1 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 17.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | ta_baseline | ta_baseline | diag | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 3_5_place_dp | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 3_5_place_dp | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 80.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 79.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 17.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 7.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 24.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 25.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 37.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 37.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 18.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 21.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 18.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 20.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 23.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 4_1_cts | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 14.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 22.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 22.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 36.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 17.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 24.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 22.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 18.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 20.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 56.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 52.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-1711061 | s2eco-dp_col_h9_r1__t1 | - | 2.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 4.1 |  | PAUSED: Docker reports the container paused |  |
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
