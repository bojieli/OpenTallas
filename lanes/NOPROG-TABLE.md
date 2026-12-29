# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 16:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 89, 'NO-DATA': 34, 'PROGRESS': 10, 'PAUSED': 3}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 57.9 | last meaningful line 25.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 20.9 | drt_violations best 6092 last 6092 rows 12 | before-window best 141911, window best 6092 | R5 iteration 10 report: 5902  | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 36.2 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2687916 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (2740/2746 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3004951 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.9 | last meaningful line 0.3 h ago (2740/2746 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (1452/1452 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | ot-canary-2540793 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2301786-0-check | ot-rb-2301786-0-check | check | 0.2 | last meaningful line 0.0 h ago (11788/11788 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-2469019-0-check | ot-rb-2469019-0-check | check | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2518388-0-check | ot-rb-2518388-0-check | check | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1535196-1815 | 1535196 | short | 0.9 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1577538-26855 | 1577538 | deck | 0.8 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-166111-4629 | 166111 | short | 1.9 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1805449-30125 | 1805449 | short | 0.7 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | short_in | 6.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-2155622-14602 | 2155622 | short | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2246420-2594 | 2246420 | deck | 0.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 5.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3632207-834 | 3632207 | short | 2.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | beautiful_volhard | beautiful_volhard | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 6_report | 15.3 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-2558273 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_1_place_gp_skip_io | 2.0 | overflow best 0.9159 last 0.9159 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_4_place_resized | 12.2 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.4 | overflow best 0.0997 last 0.0997 rows 44 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | focused_cartwright | focused_cartwright | chk_in | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 165.4 |  | NO-DATA: no log found |  |
| epyc13 | nervous_robinson | nervous_robinson | chk_in | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2932287-0-check | ot-rb-2932287-0-check | check | 0.2 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-2946505-0-check | ot-rb-2946505-0-check | check | 0.2 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1061581-2147 | 1061581 | short | 1.6 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1092933-27959 | 1092933 | unit | 1.5 | last meaningful line 0.3 h ago (26/26 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1950119-26380 | 1950119 | short | 1.0 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1987650-21497 | 1987650 | deck | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2622776-5025 | 2622776 | short | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2640911-16969 | 2640911 | deck | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-2648822-6371 | 2648822 | obs | 0.4 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2823278-5822 | 2823278 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2894902-28382 | 2894902 | m1v1 | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-295056-7700 | 295056 | short | 2.1 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | short_new | 6.5 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2979228-30031 | 2979228 | rr | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3052176-11921 | 3052176 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3088124-21505 | 3088124 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3125213-11957 | 3125213 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3156260-15466 | 3156260 | short | 3.0 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | beol_new | 6.2 | last meaningful line 0.0 h ago (938/938 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | practical_mestorf | practical_mestorf | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | practical_yalow | practical_yalow | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | stoic_chandrasekhar | stoic_chandrasekhar | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 1.2 | overflow best 0.3166 last 0.4018 rows 63 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (1176/1176 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | intelligent_meninsky | intelligent_meninsky | plant | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | ot-rb-2907834-0-check | ot-rb-2907834-0-check | check | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-863495-2-check | ot-rb-863495-2-check | check | 0.2 | last meaningful line 0.1 h ago (317/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1428428-20564 | 1428428 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 1.0 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 0.9 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1909921-5094 | 1909921 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-3114265-22534 | 3114265 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-875745-30738 | 875745 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | dazzling_pike | dazzling_pike | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3212280 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7859 last 0.7859 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | hat_gate_before_FF | 3.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 6.2 | drt_violations best 15621 last 15621 rows 3 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 5.6 | drt_violations best 7871 last 7871 rows 4 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dreamy_gagarin | dreamy_gagarin | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | epic_meitner | epic_meitner | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | fervent_shockley | fervent_shockley | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | festive_varahamihira | festive_varahamihira | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | inspiring_edison | inspiring_edison | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | intelligent_yalow | intelligent_yalow | chk_in | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3774894-1-check | ot-rb-3774894-1-check | check | 0.3 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | p_in | 6.9 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-178328-20655 | 178328 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2549944-28864 | 2549944 | plant | 1.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-2582722-9557 | 2582722 | plant | 1.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3029354-31206 | 3029354 | short | 0.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3409478-6376 | 3409478 | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | otc-3628223-10996 | 3628223 | lec | 0.6 | LEC last write 0.6 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc8 | otc-3799178-21311 | 3799178 | check | 0.5 | last meaningful line 0.3 h ago (197/197 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3901846-4594 | 3901846 | check | 0.4 | last meaningful line 0.3 h ago (187/187 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-543240-24763 | 543240 | short | 2.8 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-638579-18340 | 638579 | short | 2.7 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | pedantic_hellman | pedantic_hellman | chk_in | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | zealous_pare | zealous_pare | plant | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 4.9 | repair_TNS best 4015.48 last 4015.48 rows 535 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 4.7 | repair_TNS best 3062.3 last 3062.3 rows 506 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 67.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-995153-0-check | ot-rb-995153-0-check | check | 0.2 | last meaningful line 0.0 h ago (11300/11300 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1912856-13888 | 1912856 | short | 3.8 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2865395-24549 | 2865395 | deck | 2.8 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-2934214-22931 | 2934214 | deck | 2.7 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-4051001-18870 | 4051001 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 5.0 | last meaningful line 0.5 h ago (137/137 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_in | 4.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-937684-7701 | 937684 | deck | 0.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 7.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 7.7 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (470/486 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 11.9 | last meaningful line 0.1 h ago (440/441 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 165.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1011723-31477 | 1011723 | short_new | 6.5 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-1116743-13244 | 1116743 | short | 2.2 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | short_in | 6.3 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | short_in | 5.9 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 5.6 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | short_new | 5.6 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | beol_in | 5.5 | last meaningful line 0.0 h ago (1445/1445 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 5.4 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | otc-3166108-31130 | 3166108 | check | 0.2 | last meaningful line 0.2 h ago (171/171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3425679-23117 | 3425679 | short | 3.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | otc-3507601-17477 | 3507601 | short | 3.8 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | otc-3607632-18352 | 3607632 | short | 3.7 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-372382-5812 | 372382 | short | 2.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 6.7 | last meaningful line 6.6 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.59 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 6.7 | last meaningful line 6.6 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.59 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 16.4 | drt_violations best 533 last 590 rows 27 | before-window best 620, window best 533 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443 | dsdv_eng_rr_e_hw16 | 5_1_grt | 2.3 | repair_TNS best 0 last 0 rows 121 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3975728 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 7.1 | last meaningful line 3.0 h ago (1600/2621 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 7.4 | last meaningful line 0.5 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 8.3 | last meaningful line 0.7 h ago (1803/1804 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (66691/66692 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 8.4 | last meaningful line 0.0 h ago (56774/56774 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-coll_core-1923624 | coll_core | 3_3_place_gp | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | synth_odb_v | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.4 |  | PAUSED: Docker reports the container paused |  |
