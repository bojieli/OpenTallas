# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 84, 'NO-DATA': 41, 'KEEP': 1, 'PROGRESS': 12, 'PAUSED': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 58.2 | last meaningful line 25.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 21.2 | drt_violations best 4898 last 4898 rows 13 | before-window best 101437, window best 4898 | R5 iteration 10 report: 5902  | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 36.4 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2687916 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.1 | last meaningful line 0.5 h ago (2740/3749 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3004951 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (2740/3749 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1455/1455 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | ot-rb-2301786-0-check | ot-rb-2301786-0-check | check | 0.5 | last meaningful line 0.0 h ago (11798/11798 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | ot-rb-2573607-0-check | ot-rb-2573607-0-check | check | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | short_new | 6.7 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-2246420-2594 | 2246420 | deck | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2769974-10461 | 2769974 | rr | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2817126-10494 | 2817126 | rr | 0.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 5.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | agitated_noether | agitated_noether | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 6_report | 15.5 | last meaningful line 0.3 h ago (160/160 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-2558273 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (506/506 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_1_place_gp_skip_io | 2.3 | overflow best 0.5429 last 0.5429 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_4_place_resized | 12.4 | last meaningful line 0.3 h ago (56/56 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 5.6 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | flamboyant_herschel | flamboyant_herschel | sta_new | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | keen_austin | keen_austin | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 165.7 |  | NO-DATA: no log found |  |
| epyc13 | lucid_wing | lucid_wing | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | ot-rb-3367954-0-check | ot-rb-3367954-0-check | check | 0.1 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1061581-2147 | 1061581 | short | 1.8 | last meaningful line 0.1 h ago (25/25 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1092933-27959 | 1092933 | unit | 1.8 | last meaningful line 0.6 h ago (26/26 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1950119-26380 | 1950119 | short | 1.2 | last meaningful line 0.1 h ago (25/25 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1987650-21497 | 1987650 | deck | 1.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2622776-5025 | 2622776 | short | 0.7 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2640911-16969 | 2640911 | deck | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2894902-28382 | 2894902 | planted | 0.5 | last meaningful line 0.0 h ago (713/713 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-295056-7700 | 295056 | short | 2.3 | last meaningful line 0.1 h ago (25/25 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | short_new | 6.7 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3088124-21505 | 3088124 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | beol_in | 6.4 | last meaningful line 0.0 h ago (1610/1610 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3362756-14519 | 3362756 | rr | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3428063-4992 | 3428063 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3464081-6260 | 3464081 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3468405-10854 | 3468405 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | suspicious_wu | suspicious_wu | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-850448 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.4 | last meaningful line 0.2 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 165.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1436119-0-check | ot-rb-1436119-0-check | check | 0.2 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-1543623-0-check | ot-rb-1543623-0-check | check | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-922513-2-check_digest | ot-rb-922513-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1080032-18001 | 1080032 | plant | 1.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1464245-23142 | 1464245 | gds | 0.2 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1500100-21975 | 1500100 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1553195-13478 | 1553195 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1573541-14933 | 1573541 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 4.1 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2920-22095 | 2920 | short | 2.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-336273-410 | 336273 | short | 1.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 3.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3567043-23481 | 3567043 | short | 3.0 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_in | 6.3 | last meaningful line 0.0 h ago (913/913 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-683205-29689 | 683205 | deck | 1.5 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1559285_ff_30752 | so_1559285_ff_30752 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_1559285_tt_30752 | so_1559285_tt_30752 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_1_place_gp_skip_io | 1.5 | overflow best 0.4345 last 0.4345 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (1571/1571 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (885/885 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-863495-2-check | ot-rb-863495-2-check | check | 0.5 | last meaningful line 0.1 h ago (321/321 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 1.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 1.1 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3110606-10275 | 3110606 | rr | 0.2 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3213248-14036 | 3213248 | rr | 0.2 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3328921-15431 | 3328921 | run6 | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3390192-24012 | 3390192 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-3390397-20129 | 3390397 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-3407296-12003 | 3407296 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc8 | dazzling_pike | dazzling_pike | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | dreamy_gagarin | dreamy_gagarin | plant | 1.2 |  | NO-DATA: empty log |  |
| epyc8 | epic_meitner | epic_meitner | plant | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | fervent_shockley | fervent_shockley | plant | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | inspiring_edison | inspiring_edison | plant | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | intelligent_yalow | intelligent_yalow | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-17246-16861 | 17246 | sta_new | 7.1 | last meaningful line 0.7 h ago (960/960 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-178328-20655 | 178328 | deck | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2549944-28864 | 2549944 | plant | 1.5 |  | NO-DATA: empty log |  |
| epyc8 | otc-2582722-9557 | 2582722 | plant | 1.5 |  | NO-DATA: empty log |  |
| epyc8 | otc-327369-23406 | 327369 | run2 | 0.1 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3409478-6376 | 3409478 | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-418924-17743 | 418924 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-423495-32329 | 423495 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-460903-18606 | 460903 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-484799-18737 | 484799 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | pedantic_hellman | pedantic_hellman | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | zealous_pare | zealous_pare | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 5.1 | repair_TNS best 3004.11 last 3004.11 rows 613 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 5.0 | repair_TNS best 2169.44 last 2169.44 rows 585 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 67.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-995153-0-check | ot-rb-995153-0-check | check | 0.5 | last meaningful line 0.0 h ago (11310/11310 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 0.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1912856-13888 | 1912856 | short | 4.0 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2934214-22931 | 2934214 | deck | 3.0 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-4051001-18870 | 4051001 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 5.3 | last meaningful line 0.8 h ago (137/137 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_in | 5.1 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-937684-7701 | 937684 | deck | 0.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 8.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 8.0 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (487/1494 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 12.1 | last meaningful line 0.4 h ago (440/441 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 165.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1011723-31477 | 1011723 | short_new | 6.7 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | short_in | 6.5 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | short_in | 6.1 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 5.9 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | short_new | 5.9 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | short_new | 5.8 | last meaningful line 0.7 h ago (86/86 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 5.7 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | otc-3166108-31130 | 3166108 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 6.9 | last meaningful line 6.8 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.83 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 6.9 | last meaningful line 6.8 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.83 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 16.6 | drt_violations best 533 last 590 rows 27 | before-window best 620, window best 533 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443 | dsdv_eng_rr_e_hw16 | 5_1_grt | 2.5 | repair_TNS best 0 last 0 rows 190 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-569625 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 14.1 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best 708968 | PROGRESS: drt_violations: active iteration at 439075 < best completed total 708968 (in-ite |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 7.0 | last meaningful line 0.0 h ago (57865/57866 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 7.6 | last meaningful line 0.8 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 8.6 | last meaningful line 1.0 h ago (1803/1804 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 7.9 | last meaningful line 0.2 h ago (66694/66694 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 8.6 | last meaningful line 0.0 h ago (56949/56949 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-coll_core-1923624 | coll_core | 3_3_place_gp | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3212280 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_1_grt | 3.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | synth_odb_v | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3975728 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 7.3 |  | PAUSED: Docker reports the container paused |  |
