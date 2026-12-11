# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 44, 'KEEP': 50, 'PROGRESS': 8, 'PAUSED': 74}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 15.7 | last meaningful line 15.5 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL decides; never |
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 21.8 | drt_violations best 551 last 2256 rows 28 | before-window best 551, window best 815 | NO-PROGRESS: drt_violations best 815 vs 551 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 49.7 | overflow best 0.2497 last 0.3638 rows 16701 | before-window best 0.2497, window best 0.3351 | NO-PROGRESS: overflow best 0.3351 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 12.9 | last meaningful line 12.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| intel2 | otc-3165698-11150 | 3165698 | s2close.queue | 15.8 | last meaningful line 15.8 h ago (104/104 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (LEAF-REFUSED decides; n |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2737303 | ot_s81sl_leaf__t22 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:8549 -> 10:4188 | GRT-LABEL: DESIGN-FAIL: overflow 4188 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2733545 | ot_s81sl_leaf__t22 | 5_1_grt | 1.3 | last meaningful line 0.7 h ago (319/1336 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t47-2426852 | ot_s81sl_leaf__t47 | 5_2_route | 4.5 | drt_violations best 58721 last 58721 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2514372 | ot_s81sl_leaf__t54 | 5_2_route | 4.4 | drt_violations best 3094 last 3094 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1884132 | ot_s81sl_leaf__t62 | 5_2_route | 8.2 | drt_violations best 62678 last 62678 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-3541576-5925 | 3541576 | abstract_exact | 0.7 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 7.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-3993732 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_218106_ff_21634 | so_218106_ff_21634 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_218106_tt_21634 | so_218106_tt_21634 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_219924_ff_81650 | so_219924_ff_81650 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_219924_tt_81650 | so_219924_tt_81650 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3406631_short_1789ac1182 | so_3406631_short_1789ac1182 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_84012_short_2501cb7e77 | so_84012_short_2501cb7e77 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | acl-2446350 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4169694 | kv3_pc_v1 | abstract_exact | 6.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-4169717 | kv3_pc_v1 | abstract_exact | 6.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-4169376 | kv3_pc_v1 | abstract_exact | 6.7 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-canary-2565161 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2361778-4904 | 2361778 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-242672-21621 | 242672 | session | 2.6 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-2567308-8782 | 2567308 | short_scan | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3242594-2866 | 3242594 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3546752-26122 | 3546752 | session | 3.6 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-3618740-7150 | 3618740 | session | 3.5 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-3700561-21235 | 3700561 | session | 3.4 | last meaningful line 0.0 h ago (572/572 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-3712856-7721 | 3712856 | session | 3.4 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_spn_end-2461448 | s2eco-dp_hd_spn_end | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1603257_pg_21495 | so_1603257_pg_21495 | abstract_exact | 0.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_1777101_pg_76468 | so_1777101_pg_76468 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2228076_pg_33448 | so_2228076_pg_33448 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 25.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 5.0 | drt_violations best 56198 last 56198 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (7477/7477 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1181265 | cbn_q11 | abstract_exact | 14.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 3.3 | last meaningful line 0.2 h ago (5469/5469 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-3203542 | sle_st_a_v1 | generate_abstract | 12.9 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | postcts_gate_TT | 2.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 1.3 | last meaningful line 0.1 h ago (275/276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | postcts_gate_TT | 3.2 | last meaningful line -0.0 h ago (36724/36724 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-979529 | slw_su_c | 5_2_route | 7.2 | drt_violations best 241534 last 241534 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | dpkit-tt_ctlm-3686254 | tt_ctlm | generate_abstract | 12.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-235535-26690 | 235535 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 18.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3347846-29412 | 3347846 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (12/12 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-2235397 | s2eco-dp_kv3_io_cor_v1 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD_v1-37140 | s2eco-dp_kv3_sys_SD_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v1__clbe630b9c-2790711 | s2eco-dp_sle_stm_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc1__cl68f9248e__cle683a076-3705697 | s2eco-dp_slw_hc1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-978013 | s2eco-dp_slw_sc_v1 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc14 | so_150757_short_ae89509028 | so_150757_short_ae89509028 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_250459_short_1eb06913c0 | so_250459_short_1eb06913c0 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_28240_ff_91530 | so_28240_ff_91530 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_28240_tt_91530 | so_28240_tt_91530 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_28513_ff_95294 | so_28513_ff_95294 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_28513_tt_95294 | so_28513_tt_95294 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_291566_ff_10941 | so_291566_ff_10941 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_291566_tt_10941 | so_291566_tt_10941 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_292641_ff_73276 | so_292641_ff_73276 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_292641_tt_73276 | so_292641_tt_73276 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_4015382_short_e30c314475 | so_4015382_short_e30c314475 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_71589_ff_49770 | so_71589_ff_49770 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | so_71589_tt_49770 | so_71589_tt_49770 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-1581708 | ot_s81sl_leaf__t61 | 3_3_place_gp | 0.4 | overflow best 0.6064 last 0.6064 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | so_1433117_short_791e2d8e4e | so_1433117_short_791e2d8e4e | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_1803124_ff_50084 | so_1803124_ff_50084 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_1803124_tt_50084 | so_1803124_tt_50084 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-751158 | slw_su_c | 5_2_route | 12.5 | drt_violations best 14472 last 14472 rows 3 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3916766-18240 | 3916766 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3916769-21520 | 3916769 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-933521-27474 | 933521 | session | 1.4 | last meaningful line 0.1 h ago (347/347 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbn_q01__clab6e67f2-873752 | s2eco-dp_cbn_q01 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12e-3361433 | s2eco-dp_kv3_pv_v12e | - | 6.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_hc3__clccfc3e6b__pv39aac7a1-1621263 | s2eco-dp_slw_hc3 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_4143210_ff_5630 | so_4143210_ff_5630 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_4143210_tt_5630 | so_4143210_tt_5630 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_ff_79782 | so_654235_ff_79782 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_tt_79782 | so_654235_tt_79782 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1159263-14522 | 1159263 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3726100-24847 | 3726100 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (11/11 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-4000277-29262 | 4000277 | session | 1.9 | last meaningful line 0.1 h ago (354/354 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-616252-15880 | 616252 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-67604 | s2eco-dp_kv3_pc_v1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-384012 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-3705583 | s2eco-dp_ot_s81sl_leaf__t10 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t14-3848189 | s2eco-dp_ot_s81sl_leaf__t14 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-3535202 | s2eco-dp_ot_s81sl_leaf__t57 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2945626 | s2eco-dp_slw_su_c | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | so_1365661_ff_372 | so_1365661_ff_372 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1365661_tt_372 | so_1365661_tt_372 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_984124_short_049a9fcb1a | so_984124_short_049a9fcb1a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.1 | overflow best 0.4488 last 0.4488 rows 23 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-703900 | ot_s81sl_leaf__t8 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-3647899 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-47988 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_447056_ff_65388 | so_447056_ff_65388 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_447056_tt_65388 | so_447056_tt_65388 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_768635_ff_59890 | so_768635_ff_59890 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_768635_tt_59890 | so_768635_tt_59890 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_776968_ff_15437 | so_776968_ff_15437 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_776968_tt_15437 | so_776968_tt_15437 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3799625-27989 | 3799625 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4116111-8516 | 4116111 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-103832 | col_h9_r0_p1__t1 | 5_1_grt | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3594378 | col_h9_r0_p2__t1 | 5_2_route | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-3286294 | col_h9_r0_p3__t1 | 5_1_grt | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2531153-5171 | 2531153 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-330843-20996 | 330843 | s2close.queue | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-3741705 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2449860_short_1cfaaeaefc | so_2449860_short_1cfaaeaefc | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2469603_short_156f113ff0 | so_2469603_short_156f113ff0 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2628663 | col_h9_r0_p3__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2702727 | col_h9_r0_p3__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3372474-4170 | 3372474 | s81.t.col_h9_r0_p6__t1__pv082a7609 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3544743-15718 | 3544743 | extract | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1020716 | col_h9_r1__t1 | 3_5_place_dp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1260778_short_2e14828af1 | so_1260778_short_2e14828af1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1348136_short_b162a9693e | so_1348136_short_b162a9693e | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1367381_short_a8eaee9fbe | so_1367381_short_a8eaee9fbe | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1401139 | col_h9_r0_p1__t1 | 5_2_route | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1841405 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1849945 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2595474 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3914614 | cbn_q01 | 5_2_route | 6.6 | drt_violations best 0 last 0 rows 9 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2785580 | kv3_pc_v1 | generate_abstract | 7.5 | last meaningful line 0.2 h ago (55/55 lines) | PROGRESS: log still growing |  |
| epyc13 | cm_armA_merge | cm_armA_merge | route | 6.5 | last meaningful line 1.7 h ago (79/80 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-1301317 | cbn_q00 | 5_2_route | 14.3 | drt_violations best 70876 last 70876 rows 1 | before-window best 70876, window best 70876 | PROGRESS: drt_violations: active iteration at 10242 < best completed total 70876 (in-itera |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | 5_2_route | 14.2 | last meaningful line 0.2 h ago (290/291 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 9.8 | overflow best 0.2183 last 0.4212 rows 764 | before-window best 0.2976, window best 0.2183 | PROGRESS: overflow improved 26.6 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 12.0 | last meaningful line 0.3 h ago (175/175 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-hd_lep0N-2601628 | hd_lep0N | 5_2_route | 13.7 | drt_violations best 77 last 121 rows 56 | before-window best 93, window best 77 | PROGRESS: drt_violations improved 17.2 % in window |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 37.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-3441895 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 20.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 23.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t53__clb66fa5cb-253889 | s2eco-dp_ot_s81sl_leaf__t53 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t60-252830 | s2eco-dp_ot_s81sl_leaf__t60 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-3289760 | s2eco-dp_ot_s81sl_leaf__t65 | - | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 3_5_place_dp | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 24.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 24.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 24.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD-1986258 | s2eco-dp_kv3_sys_SD | s2close.queue | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 19.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 3_5_place_dp | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 3_5_place_dp | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 82.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 81.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 26.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 27.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 27.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 39.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1319607-14223 | 1319607 | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1443855-3122 | 1443855 | session | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 39.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3735207-29142 | 3735207 | - | 13.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 20.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 23.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 14.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 20.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 22.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 25.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 4_1_cts | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 24.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 24.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 38.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 26.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 24.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 22.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 58.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 54.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-1711061 | s2eco-dp_col_h9_r1__t1 | - | 4.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 6.1 |  | PAUSED: Docker reports the container paused |  |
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
