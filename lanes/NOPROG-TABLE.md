# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 53, 'NO-DATA': 37, 'KEEP': 51, 'PROGRESS': 6, 'PAUSED': 90}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 13.2 | last meaningful line 13.0 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL decides; never |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 47.2 | overflow best 0.2497 last 0.3548 rows 15203 | before-window best 0.2497, window best 0.339 | NO-PROGRESS: overflow best 0.339 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| intel2 | dpkit-ot_s81sl_leaf__t75-467541 | ot_s81sl_leaf__t75 | 3_3_place_gp | 14.1 | overflow best 0.2163 last 0.3492 rows 1628 | before-window best 0.2163, window best 0.2738 | NO-PROGRESS: overflow best 0.2738 vs 0.2163 before window: < 2 % in 6 h | CANCELLED |
| intel2 | dpkit-ot_s81sl_leaf__t8-1768461 | ot_s81sl_leaf__t8 | 3_3_place_gp | 10.1 | overflow best 0.2998 last 0.6076 rows 1122 | before-window best 0.2998, window best 0.2999 | NO-PROGRESS: overflow best 0.2999 vs 0.2998 before window: < 2 % in 6 h | CANCELLED |
| intel2 | otc-3165698-11150 | 3165698 | s2close.queue | 13.3 | last meaningful line 13.3 h ago (104/104 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (LEAF-REFUSED decides; n |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2785580 | kv3_pc_v1 | 5_2_route | 5.0 | drt_violations best 75925 last 75925 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1884132 | ot_s81sl_leaf__t62 | 5_2_route | 5.7 | last meaningful line 0.2 h ago (296/297 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-253911-15820 | 253911 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-254758-28188 | 254758 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (107/107 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-562309-21604 | 562309 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q00__cl622f65d2-617024 | s2eco-dp_cbn_q00 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 5.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-4024131 | s2eco-dp_slw_st_a_v2 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | serene_gates | serene_gates | lec | 0.0 | LEC last write -0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc13 | cm_armA_merge | cm_armA_merge | route | 4.0 | last meaningful line 3.7 h ago (75/76 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4169694 | kv3_pc_v1 | 5_2_route | 4.2 | drt_violations best 88174 last 88174 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-4169717 | kv3_pc_v1 | 5_2_route | 4.2 | drt_violations best 85238 last 85238 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-4169376 | kv3_pc_v1 | 5_2_route | 4.2 | drt_violations best 86743 last 86743 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-242672-21621 | 242672 | session | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3242594-2866 | 3242594 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3532287-21592 | 3532287 | session | 1.1 | last meaningful line 0.2 h ago (337/337 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3546752-26122 | 3546752 | session | 1.1 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3582442-1703 | 3582442 | session | 1.0 | last meaningful line 0.2 h ago (324/324 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3612233-1052 | 3612233 | session | 1.0 | last meaningful line 0.1 h ago (324/324 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3618740-7150 | 3618740 | session | 1.0 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3623243-23197 | 3623243 | session | 1.0 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3700561-21235 | 3700561 | session | 0.9 | last meaningful line 0.2 h ago (203/203 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3712856-7721 | 3712856 | session | 0.9 | last meaningful line 0.2 h ago (198/198 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-4121864-28186 | 4121864 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_hd_spn_end-2967245 | s2eco-dp_hd_spn_end | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 23.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 2.5 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 4_1_cts | 0.2 | last meaningful line -0.0 h ago (7237/7237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (7055/7055 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-979529 | slw_su_c | 5_2_route | 4.7 | drt_violations best 241534 last 241534 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-1483586-32709 | 1483586 | session | 0.4 | last meaningful line 0.2 h ago (538/538 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1649064-31738 | 1649064 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 15.5 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc1__cl68f9248e__cle683a076-846000 | s2eco-dp_slw_hc1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-978013 | s2eco-dp_slw_sc_v1 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_l1__cla2a78701-739627 | s2eco-dp_slw_su_l1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1643488_short_0c15e0ed28 | so_1643488_short_0c15e0ed28 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_756427_short_946d2cc95e | so_756427_short_946d2cc95e | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 9.5 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | cm_armD_merge | cm_armD_merge | route | 0.4 | last meaningful line 0.2 h ago (73/74 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-32677 | slw_st_a_v2 | postplace_setup | 0.5 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-751158 | slw_su_c | 5_2_route | 10.0 | drt_violations best 257165 last 257165 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-2689979-32517 | 2689979 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3735207-29142 | 3735207 | - | 11.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-423434-30013 | 423434 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-438579-12265 | 438579 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-599331-14475 | 599331 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-873969-28041 | 873969 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-951811-15998 | 951811 | qwen_kvsys.t.kv3_hub_Eo | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-3233560 | s2eco-dp_kv3_hgi_v7 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12e-3361433 | s2eco-dp_kv3_pv_v12e | - | 3.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_hc3__clccfc3e6b__pv39aac7a1-169245 | s2eco-dp_slw_hc3 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_3916293_ff_61150 | so_3916293_ff_61150 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_3916293_tt_61150 | so_3916293_tt_61150 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_654235_ff_79782 | so_654235_ff_79782 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_tt_79782 | so_654235_tt_79782 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_73258_short_dff7c22e02 | so_73258_short_dff7c22e02 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | acl-2761694 | acl | s2close.queue | 3.2 | last meaningful line 3.0 h ago (6/6 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-2904916 | hd_host_e | 5_1_grt | 0.6 | last meaningful line 0.5 h ago (263/1324 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1428526-14173 | 1428526 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-2945751-24812 | 2945751 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3077079-31121 | 3077079 | session | 0.4 | last meaningful line 0.3 h ago (1102/1102 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3158013-31735 | 3158013 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3398760-19897 | 3398760 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-616252-15880 | 616252 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl2456157b-4099780 | s2eco-dp_ot_s81sl_leaf__t24 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t39-1922054 | s2eco-dp_ot_s81sl_leaf__t39 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-3535202 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_2969924_short_ac3cd12f39 | so_2969924_short_ac3cd12f39 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3008459_short_487d12975a | so_3008459_short_487d12975a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3025062_ff_19405 | so_3025062_ff_19405 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3025062_tt_19405 | so_3025062_tt_19405 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2821354 | sle_hc2 | 5_2_route | 8.5 | drt_violations best 67559 last 67559 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-3879554-16752 | 3879554 | s81.t.ot_s81sl_leaf__t15 | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-4183923 | s2eco-dp_sle_st_a_v2 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-399646 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-871865 | s2eco-dp_slw_st_a_v2 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_3669736_ff_96535 | so_3669736_ff_96535 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3669736_tt_96535 | so_3669736_tt_96535 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3685518_ff_29286 | so_3685518_ff_29286 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3685518_tt_29286 | so_3685518_tt_29286 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_69460_ff_17152 | so_69460_ff_17152 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | so_69460_tt_17152 | so_69460_tt_17152 | - | 1.4 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-103832 | col_h9_r0_p1__t1 | 5_1_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3594378 | col_h9_r0_p2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-3286294 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-3741705 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_139168_short_7e6edf9eeb | so_139168_short_7e6edf9eeb | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_306143_short_1cfaaeaefc | so_306143_short_1cfaaeaefc | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_71736_short_156f113ff0 | so_71736_short_156f113ff0 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2628663 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2702727 | col_h9_r0_p3__t1 | 5_2_route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2919157_short_00f95409a0 | so_2919157_short_00f95409a0 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3793698 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_869783_short_a31e6a0076 | so_869783_short_a31e6a0076 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-871758 | col_h9_r0_p2__t1 | 6_report | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-815425 | col_h9_r1__t1 | generate_abstract | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3247232_short_a8eaee9fbe | so_3247232_short_a8eaee9fbe | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3262307_short_b162a9693e | so_3262307_short_b162a9693e | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3453482_short_d637d4c0ff | so_3453482_short_d637d4c0ff | generate_abstract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3462768_short_2e14828af1 | so_3462768_short_2e14828af1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1401139 | col_h9_r0_p1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2890114-22716 | 2890114 | abstract_exact | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2595474 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_4193746_ff_5798 | so_4193746_ff_5798 | abstract_exact | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_4193746_tt_5798 | so_4193746_tt_5798 | abstract_exact | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | dpkit-cbn_q11__cl49ae4555-1181265 | cbn_q11 | 5_2_route | 11.8 | drt_violations best 70293 last 70293 rows 1 | before-window best 70293, window best 70293 | PROGRESS: drt_violations: active iteration at 36959 < best completed total 70293 (in-itera |  |
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 19.3 | drt_violations best 551 last 5093 rows 26 | before-window best 551, window best 815 | PROGRESS: drt_violations: falling inside the active iteration (5093 -> 4935) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3180485 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 10.5 | last meaningful line 6.3 h ago (1487/2496 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 11.7 | last meaningful line 11.5 h ago (8/8 lines) | PROGRESS: computing (1 cores), quiet 11.52 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | dpkit-hd_lep0N-2601628 | hd_lep0N | 5_2_route | 11.2 | drt_violations best 77 last 121 rows 48 | before-window best 11903, window best 77 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 10.4 | last meaningful line 10.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3634318 | cbf_q00 | 5_2_route | 4.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3914614 | cbn_q01 | 5_2_route | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 22.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 22.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 22.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 35.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t47-2426852 | ot_s81sl_leaf__t47 | 5_2_route | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2514372 | ot_s81sl_leaf__t54 | 5_2_route | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-1507838 | s2eco-dp_kv3_pc | - | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-2523053 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 17.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 20.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-3289760 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-3472770 | s2eco-dp_ot_s81sl_leaf__t71 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 3_5_place_dp | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q01-1439062 | cbf_q01 | 5_2_route | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-1301317 | cbn_q00 | 5_2_route | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbx_q10__cl89936551_h-3577833 | cbx_q10 | 5_2_route | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 21.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 21.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 21.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 21.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 22.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 21.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 22.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 22.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-3203542 | sle_st_a_v1 | 5_2_route | 10.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3596639 | sle_st_a_v2 | 5_2_route | 6.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | 5_2_route | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-2310061 | slw_hc2 | 5_2_route | 11.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-tt_ctlm-3686254 | tt_ctlm | 5_2_route | 10.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1310466-6029 | 1310466 | s2close.queue | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1689065-3216 | 1689065 | abstract_exact | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-2235397 | s2eco-dp_kv3_io_cor_v1 | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_ft_v1-3959856 | s2eco-dp_kv3_io_ft_v1 | s2close.queue | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD_v1-3967075 | s2eco-dp_kv3_sys_SD_v1 | s2close.queue | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 17.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | ta_baseline | ta_baseline | diag | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 3_5_place_dp | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 3_5_place_dp | 11.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 79.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 79.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 7.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 24.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 24.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 24.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 36.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 37.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 17.7 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 20.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 18.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 22.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 4_1_cts | 11.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 11.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 11.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 21.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 21.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 35.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-2656811 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-2372706 | s2eco-dp_ot_s81sl_leaf__t10 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 17.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 23.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 22.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 17.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 20.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 56.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 52.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-1711061 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 3.6 |  | PAUSED: Docker reports the container paused |  |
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
