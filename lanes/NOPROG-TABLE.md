# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 15:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 91, 'NO-DATA': 28, 'KEEP': 1, 'PROGRESS': 12}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2687916 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (2723/2739 lines) | UNSIGNABLE: GRT overflow flat: overflow 387 at iteration 3 -> 238402 at iteration 8: flat fo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc13 | otc-235702-17672 | 235702 | drc | 57.7 | last meaningful line 25.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 20.7 | drt_violations best 6092 last 6092 rows 12 | before-window best 141911, window best 6092 | R5 iteration 10 report: 5902  | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 35.9 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3004951 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (2723/2739 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1449/1449 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1097726-17267 | 1097726 | deck | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1535196-1815 | 1535196 | short | 0.6 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1577538-26855 | 1577538 | deck | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-166111-4629 | 166111 | short | 1.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-1805449-30125 | 1805449 | short | 0.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | short_in | 6.2 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-2101009-20915 | 2101009 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2155622-14602 | 2155622 | short | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2181380-27855 | 2181380 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2246420-2594 | 2246420 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 5.3 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3632207-834 | 3632207 | short | 2.2 | last meaningful line 2.0 h ago (19/19 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 6_report | 15.0 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-2558273 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_4_place_resized | 11.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.1 | overflow best 0.1308 last 0.1308 rows 41 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 165.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2778016-0-check | ot-rb-2778016-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1061581-2147 | 1061581 | short | 1.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1092933-27959 | 1092933 | unit | 1.3 | last meaningful line 0.3 h ago (26/26 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1697459-4749 | 1697459 | plan1 | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-1950119-26380 | 1950119 | short | 0.7 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1987650-21497 | 1987650 | deck | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2407908-19141 | 2407908 | deck | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2505222-2248 | 2505222 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2530615-1844 | 2530615 | beol_new | 0.2 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2622276-27236 | 2622276 | rr | 0.2 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2622776-5025 | 2622776 | short | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2640911-16969 | 2640911 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-2648822-6371 | 2648822 | obs | 0.2 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2822350-18885 | 2822350 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2823278-5822 | 2823278 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2833564-10565 | 2833564 | check | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-295056-7700 | 295056 | short | 1.8 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | short_in | 6.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3156260-15466 | 3156260 | short | 2.8 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | beol_in | 5.9 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 3.6 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 1.0 | overflow best 0.3166 last 0.3166 rows 31 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | intelligent_meninsky | intelligent_meninsky | chk_new | 0.2 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | nice_golick | nice_golick | chk_new | 0.2 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-863495-1-check | ot-rb-863495-1-check | check | 0.6 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1000052-27857 | 1000052 | short | 1.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1428428-20564 | 1428428 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 0.6 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1909921-5094 | 1909921 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-2381239-10610 | 2381239 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2642529-19110 | 2642529 | gds | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3114265-22534 | 3114265 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-875745-30738 | 875745 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | dazzling_pike | dazzling_pike | plant | 0.5 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-coll_core-1923624 | coll_core | 3_3_place_gp | 1.5 | overflow best 0.0986 last 0.0986 rows 48 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3212280 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.5 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | port_bind | 0.4 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 6.0 | drt_violations best 25782 last 25782 rows 2 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 5.4 | drt_violations best 37876 last 37876 rows 3 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9975 last 0.9975 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dreamy_gagarin | dreamy_gagarin | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | epic_meitner | epic_meitner | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | fervent_shockley | fervent_shockley | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | festive_varahamihira | festive_varahamihira | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | inspiring_edison | inspiring_edison | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | ot-rb-2328181-2-check_digest | ot-rb-2328181-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3774894-1-check | ot-rb-3774894-1-check | check | 0.0 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | p_in | 6.6 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2549944-28864 | 2549944 | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2582722-9557 | 2582722 | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3029354-31206 | 3029354 | short | 0.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3409478-6376 | 3409478 | plant | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-3551068-2749 | 3551068 | clk | 0.4 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3628223-10996 | 3628223 | lec | 0.3 | LEC last write 0.3 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc8 | otc-3799178-21311 | 3799178 | check | 0.2 | last meaningful line 0.2 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3901846-4594 | 3901846 | check | 0.2 | last meaningful line 0.1 h ago (187/187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-543240-24763 | 543240 | short | 2.5 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-638579-18340 | 638579 | short | 2.4 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2964934_short_6fafb946a3 | so_2964934_short_6fafb946a3 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | stupefied_lederberg | stupefied_lederberg | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | zealous_pare | zealous_pare | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 4.6 | repair_TNS best 5327 last 5327 rows 454 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 4.5 | repair_TNS best 4242.84 last 4242.84 rows 422 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 67.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1476174-29625 | 1476174 | short | 3.9 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-1912856-13888 | 1912856 | short | 3.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-2865395-24549 | 2865395 | deck | 2.5 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-2934214-22931 | 2934214 | deck | 2.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-3831446-2562 | 3831446 | deck | 1.6 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-4051001-18870 | 4051001 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 4.8 | last meaningful line 0.3 h ago (137/137 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_in | 4.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-937684-7701 | 937684 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 7.5 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (366/366 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 11.6 | last meaningful line 0.5 h ago (436/437 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 165.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1011723-31477 | 1011723 | short_new | 6.2 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | otc-1116743-13244 | 1116743 | short | 1.9 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | short_new | 6.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | short_new | 5.6 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 5.4 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | short_in | 5.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | short_new | 5.3 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | chk_in | 5.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-3425679-23117 | 3425679 | short | 3.7 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-3507601-17477 | 3507601 | short | 3.6 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-3607632-18352 | 3607632 | short | 3.5 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-372382-5812 | 372382 | short | 2.6 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-3029315-12812 | 3029315 | ant | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.33 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.33 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 16.1 | drt_violations best 533 last 701 rows 26 | before-window best 650, window best 533 | PROGRESS: drt_violations improved 18.0 % in window |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443 | dsdv_eng_rr_e_hw16 | 5_1_grt | 2.0 | repair_TNS best 0 last 0 rows 63 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | tt_setup_repair_grt | 3.1 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3975728 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.8 | last meaningful line 2.8 h ago (1600/2619 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 7.1 | last meaningful line 0.3 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 8.1 | last meaningful line 0.5 h ago (1803/1804 lines) | PROGRESS: log still growing |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 7.5 | last meaningful line 6.3 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (66639/66640 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 8.1 | last meaningful line 0.0 h ago (56691/56691 lines) | PROGRESS: log still growing |  |
