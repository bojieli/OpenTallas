# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 4, 'NO-DATA': 53, 'YOUNG': 59, 'KEEP': 63, 'PROGRESS': 2, 'PAUSED': 64}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 14.5 | overflow best 0.2268 last 0.453 rows 1364 | before-window best 0.2268, window best 0.3774 | NO-PROGRESS: overflow best 0.3774 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 27.2 | last meaningful line 27.0 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 27.0 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_1_grt | 1.5 | grt rounds 1 overflow 5:1011 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-759825 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 1.0 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-1292515 | kv3_hg_v1__r8dffc461a | 5_1_grt | 0.7 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_1_grt | 0.7 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | agitated_cannon | agitated_cannon | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 0.5 | last meaningful line 0.3 h ago (73/74 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 4.3 | drt_violations best 102 last 102 rows 14 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2622874 | kv3_pc_v1 | 5_2_route | 1.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-337501 | ot_s81sl_leaf__t52 | abstract_exact | 10.1 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | ot-rb-794231-0-digest | ot-rb-794231-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-441464 | s2eco-dp_kv3_pc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-3504510 | s2eco-dp_ot_s81sl_leaf__t26 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3955922 | s2eco-dp_ot_s81sl_leaf__t47 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-3296375 | s2eco-dp_ot_s81sl_leaf__t54 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-858993 | s2eco-dp_ot_s81sl_leaf__t62 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-3589010 | s2eco-dp_ot_s81sl_leaf__t71 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_173359_short_14ab45cae1 | so_173359_short_14ab45cae1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_290207_ff_66388 | so_290207_ff_66388 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_290207_tt_66388 | so_290207_tt_66388 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_3362138_ff_40294 | so_3362138_ff_40294 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_3362138_tt_40294 | so_3362138_tt_40294 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t12_25 | tiles_chainSb_tiles_t12_25 | drt | 0.0 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t19_12 | tiles_chainSb_tiles_t19_12 | drt | 0.1 | last meaningful line 0.0 h ago (714/714 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t19_24 | tiles_chainSb_tiles_t19_24 | drt | 0.1 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t24_19 | tiles_chainSb_tiles_t24_19 | drt | 0.1 | last meaningful line 0.0 h ago (600/600 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | acl-3959683 | acl | s2close.queue | 1.5 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | acl-3959822 | acl | s2close.queue | 1.5 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_serdes-2310484 | hd_serdes | 6_1_fill | 3.2 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 5_2_route | 19.8 | drt_violations best 75 last 75 rows 54 | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1902175 | ot_s81sl_leaf__t8 | 3_3_place_gp | 3.6 | overflow best 0.2986 last 0.6147 rows 667 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | focused_mcnulty | focused_mcnulty | pg | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1795237-2394 | 1795237 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3481033-30392 | 3481033 | session | 2.0 | last meaningful line 0.1 h ago (784/784 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-111057 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | qccg2_fix2_t15_14 | qccg2_fix2_t15_14 | drt_fix | 0.5 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1321925_ff_51493 | so_1321925_ff_51493 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1321925_tt_51493 | so_1321925_tt_51493 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1322010_ff_91099 | so_1322010_ff_91099 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1322010_tt_91099 | so_1322010_tt_91099 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_4079495_pg_93810 | so_4079495_pg_93810 | pg_check | 0.2 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 38.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-3387801 | slw_su_c | 5_2_route | 2.9 | drt_violations best 235251 last 235251 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-125574-2830 | 125574 | drt | 2.0 | last meaningful line 1.8 h ago (336/336 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-2064367-7496 | 2064367 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t58-1905860 | s2eco-dp_ot_s81sl_leaf__t58 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t59-1659263 | s2eco-dp_ot_s81sl_leaf__t59 | route | 0.4 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-4005300 | cbf_q00_s2 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (20/20 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | generate_abstract | 26.7 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-3706423 | ot_s81sl_leaf__t33 | 5_2_route | 5.0 | drt_violations best 68 last 103 rows 53 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-3707596 | ot_s81sl_leaf__t61 | 5_3_fillcell | 5.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 3_4_place_resized | 4.9 | last meaningful line 0.1 h ago (447/447 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-655886 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 6.9 | last meaningful line 2.0 h ago (2398/3405 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | ot-rb-2939983-0-digest | ot-rb-2939983-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3340711-0-digest | ot-rb-3340711-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1158383-20436 | 1158383 | merge | 4.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-499848-14716 | 499848 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-579393-13363 | 579393 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-640738 | s2eco-dp_kv3_pc_v1 | signoff_launch | 2.5 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-385676 | s2eco-dp_kv3_pc_v1 | signoff_launch | 2.4 |  | NO-DATA: empty log |  |
| epyc7 | so_4181995_ff_1521 | so_4181995_ff_1521 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4181995_tt_1521 | so_4181995_tt_1521 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4182294_ff_89587 | so_4182294_ff_89587 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4182294_tt_89587 | so_4182294_tt_89587 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4182664_ff_79866 | so_4182664_ff_79866 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4182664_tt_79866 | so_4182664_tt_79866 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4183464_ff_44811 | so_4183464_ff_44811 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4183464_tt_44811 | so_4183464_tt_44811 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4183819_ff_18376 | so_4183819_ff_18376 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4183819_tt_18376 | so_4183819_tt_18376 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4184201_ff_34358 | so_4184201_ff_34358 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4184201_tt_34358 | so_4184201_tt_34358 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4184412_ff_48753 | so_4184412_ff_48753 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | so_4184412_tt_48753 | so_4184412_tt_48753 | signoff_launch | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | ot-rb-3095066-0-digest | ot-rb-3095066-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 2.6 | last meaningful line 2.5 h ago (8/8 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-54770-29597 | 54770 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbn_q01__clab6e67f2-4118417 | s2eco-dp_cbn_q01 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-4053262 | s2eco-dp_ot_s81sl_leaf__t39 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2646687 | s2eco-dp_ot_s81sl_leaf__t51 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t15_29 | tiles_chainSb_tiles_t15_29 | drt | 0.0 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t18_9 | tiles_chainSb_tiles_t18_9 | drt | 0.1 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t25_16 | tiles_chainSb_tiles_t25_16 | drt | 0.1 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t25_6 | tiles_chainSb_tiles_t25_6 | drt | 0.0 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t26_18 | tiles_chainSb_tiles_t26_18 | drt | 0.0 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t8_22 | tiles_chainSb_tiles_t8_22 | drt | 0.2 | last meaningful line 0.0 h ago (596/596 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-2902614 | ot_s81sl_leaf__t67 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 6.8 | overflow best 0.2976 last 0.3956 rows 271 | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3223108-18657 | 3223108 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3242863-537 | 3242863 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3313844-1314 | 3313844 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3681764-1887 | 3681764 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-616252-15880 | 616252 | - | 17.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 9.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3054157 | s2eco-dp_slw_su_c | - | 8.5 |  | NO-DATA: no log found |  |
| epyc9 | so_2596809_short_b05eed1e63 | so_2596809_short_b05eed1e63 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2663920_short_5ea954cdeb | so_2663920_short_5ea954cdeb | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t10_13 | tiles_chainSb_tiles_t10_13 | drt | 0.0 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t13_20 | tiles_chainSb_tiles_t13_20 | drt | 0.0 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t14_17 | tiles_chainSb_tiles_t14_17 | drt | 0.2 | last meaningful line 0.0 h ago (1125/1125 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t24_14 | tiles_chainSb_tiles_t24_14 | drt | 0.1 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t5_3 | tiles_chainSb_tiles_t5_3 | drt | 0.1 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t9_21 | tiles_chainSb_tiles_t9_21 | drt | 0.2 | last meaningful line 0.0 h ago (673/673 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3761695 | kv3_hg_v1__r889141819 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (9554/9554 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p4-4086477 | kv3_hg_v1p4 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 4_1_cts | 14.1 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t45-3287653 | s2eco-dp_ot_s81sl_leaf__t45 | - | 1.5 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3593080-11923 | 3593080 | - | 0.8 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | otc-3604871-15210 | 3604871 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv74ebbc00-3484261 | s2eco-col_h10_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-3485318 | s2eco-col_h10_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1078697-18128 | 1078697 | apply | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1124998-15551 | 1124998 | reduce | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1665398-21018 | 1665398 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-4130407 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-385541 | s2eco-dp_col_h9_r0_p5__t1 | s2close.queue | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14-355600 | s2eco-dp_col_h9_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_696701_ff_51148 | so_696701_ff_51148 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_696701_tt_51148 | so_696701_tt_51148 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1466360-29346 | 1466360 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r0_p4__t1__pvcc166a6d-1359122 | s2eco-col_h10_r0_p4__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-399979 | col_h10_r0_p4__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-395862 | col_h10_r0_p4__t1 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-735928-16916 | 735928 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv69c7e9a6-4116145 | s2eco-col_h10_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3951536 | s2eco-col_h10_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3376627-8529 | 3376627 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3386544-6868 | 3386544 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3481908-21258 | 3481908 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3726944-1237 | 3726944 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2675876 | col_h10_r0_p4__t1 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r2__t1__cl8b686b3e-2147840 | col_h10_r2__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3188990-19802 | 3188990 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r0_p4__t1__pv07945c1e-2620005 | s2eco-col_h10_r0_p4__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r2__t1__clac068e56-2588751 | s2eco-col_h10_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3063673_short_b162a9693e | so_3063673_short_b162a9693e | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3329494_short_2e14828af1 | so_3329494_short_2e14828af1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-1914176 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1786512 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-214577 | s2eco-dp_col_h9_r0_p2__t1 | s2close.queue | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1897451 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 5_2_route | 26.8 | drt_violations best 75 last 75 rows 49 | before-window best 110886, window best 75 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 5_2_route | 26.8 | drt_violations best 104018 last 104018 rows 1 | before-window best 104018, window best 104018 | PROGRESS: drt_violations: active iteration at 47431 < best completed total 104018 (in-iter |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 30.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 38.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 50.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 7.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 12.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 18.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 37.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 37.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 16.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 15.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 14.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | stage1 | 27.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 11.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 31.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 12.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 32.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 26.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 95.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 94.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 32.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 6.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 52.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 10.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 52.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 33.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 36.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 26.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 26.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 26.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 29.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 37.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 37.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 51.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 4.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 4.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 71.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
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
