# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 17:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 100, 'NO-DATA': 22, 'KEEP': 3, 'PROGRESS': 9, 'PAUSED': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 58.9 | last meaningful line 25.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 6.6 | drt_violations best 3739 last 3739 rows 6 | R5 iteration 5 report: 3676 of 3739 markers inside one 100 um box at x1250 y | DRT-BOX-STALL: iteration 5 report: 3676 of 3739 markers inside one 100 um box at x1250 y850 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 21.9 | drt_violations best 4898 last 4898 rows 13 | before-window best 37754, window best 4898 | R5 iteration 10 report: 5902 o | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 37.2 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.4 | last meaningful line 0.5 h ago (1475/1475 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | ot-rb-3519024-3-check_gaps | ot-rb-3519024-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 1.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 7.4 | last meaningful line 0.2 h ago (958/958 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 6.5 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-3313409-1516 | 3313409 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3356722-10264 | 3356722 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3681407-7964 | 3681407 | r1.cdrc | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3718808-635 | 3718808 | r1.cdrc | 0.1 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-4164723 | dsdv_slice_c1x_C__t5 | port_bind | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_3_place_gp | 3.0 | overflow best 0.4244 last 0.4244 rows 26 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_4_place_resized | 13.2 | last meaningful line 0.2 h ago (1490/1490 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 6.4 | repair_Remaining best 832801 last 832801 rows 1174 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | heuristic_zhukovsky | heuristic_zhukovsky | chk_new | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-319792 | dsdv_eng_rr_e_hw16 | face_guard_raw | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 166.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-130844-0-check | ot-rb-130844-0-check | check | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2640911-16969 | 2640911 | deck | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-268208-30222 | 268208 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-27496-2901 | 27496 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | short_new | 7.5 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-299202-22978 | 299202 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 1.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_in | 7.2 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-331599-6141 | 331599 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-341760-15827 | 341760 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-3468405-10854 | 3468405 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-87715-24574 | 87715 | beol_new | 0.2 | last meaningful line 0.0 h ago (809/809 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 4.9 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | so_3988433_short_d221694fec | so_3988433_short_d221694fec | generate_abstract | 0.4 | last meaningful line 0.3 h ago (63/63 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | unruffled_elgamal | unruffled_elgamal | sta_new | 0.5 | last meaningful line 0.0 h ago (902/902 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.2 | last meaningful line 0.0 h ago (1403/1403 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 165.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1864466-1-check | ot-rb-1864466-1-check | check | 0.3 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | ot-rb-2190785-0-check | ot-rb-2190785-0-check | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1080032-18001 | 1080032 | plant | 1.8 |  | NO-DATA: empty log |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 1.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1553195-13478 | 1553195 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2030773-17756 | 2030773 | deck | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2122005-12557 | 2122005 | gds | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2136368-24409 | 2136368 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 4.9 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-2920-22095 | 2920 | short | 3.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 3.9 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 7.1 | last meaningful line 0.3 h ago (960/960 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-683205-29689 | 683205 | deck | 2.3 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | short | 4.9 | last meaningful line 2.0 h ago (75/75 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | angry_lamport | angry_lamport | chk_new | 0.2 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | competent_bose | competent_bose | chk_new | 0.3 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3775523 | dsdv_slice_c1x_C__t8 | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 2.2 | overflow best 0.6587 last 0.6587 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7362 last 0.7362 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (1791/1791 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (1522/1522 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ecstatic_matsumoto | ecstatic_matsumoto | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | keen_tu | keen_tu | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | mystifying_tesla | mystifying_tesla | chk_in | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-659551-0-check | ot-rb-659551-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-863495-2-check | ot-rb-863495-2-check | check | 1.2 | last meaningful line 0.2 h ago (331/331 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 2.0 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 1.9 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-240995-27208 | 240995 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-293987-22584 | 293987 | base.cdrc | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-297883-27013 | 297883 | eco | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3696685-1784 | 3696685 | run5 | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-434526-18367 | 434526 | rr | 0.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-456226-23371 | 456226 | rr | 0.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-553485-13358 | 553485 | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-600711-30604 | 600711 | eco | 0.0 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-677596-12824 | 677596 | base.cdrc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | relaxed_cannon | relaxed_cannon | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | relaxed_keldysh | relaxed_keldysh | chk_new | 0.2 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 0.5 | last meaningful line 0.3 h ago (53/54 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 0.3 | last meaningful line 0.1 h ago (55/56 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dazzling_pike | dazzling_pike | plant | 1.8 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | hold_gate | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (1921/1921 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.933 last 0.9465 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.7007 last 0.7007 rows 23 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-1011465-10284 | 1011465 | lb_997_997 | 0.3 | last meaningful line 0.2 h ago (177/177 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_in | 7.9 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-178328-20655 | 178328 | deck | 1.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2582722-9557 | 2582722 | plant | 2.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-327369-23406 | 327369 | run2 | 0.9 | last meaningful line 0.8 h ago (13/13 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-846935-14967 | 846935 | route | 0.5 | last meaningful line 0.1 h ago (367/367 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 9.1 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 1.8 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 5.9 | repair_TNS best 1105.32 last 1105.32 rows 836 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 5.7 | repair_TNS best 562.068 last 562.068 rows 805 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 68.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1511205-0-check | ot-rb-1511205-0-check | check | 0.6 | last meaningful line 0.1 h ago (118744/118744 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | gds | 1.1 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | gds | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 6.0 | last meaningful line 1.5 h ago (137/137 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_in | 5.9 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-937684-7701 | 937684 | deck | 1.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 8.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 8.7 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 2.0 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 2.0 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.4 | last meaningful line 1.0 h ago (487/1506 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 12.9 | last meaningful line 0.3 h ago (446/447 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 166.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3617940-3-check_digest | ot-rb-3617940-3-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-4030101-0-check | ot-rb-4030101-0-check | check | 0.2 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-4065246-0-check | ot-rb-4065246-0-check | check | 0.2 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-4118896-0-check | ot-rb-4118896-0-check | check | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 6.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | short_in | 6.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 6.4 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-4091057 | s2eco-dp_col_h10_r0_p1__t1 | route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3743573-2148 | 3743573 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3744486-21005 | 3744486 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 7.7 | last meaningful line 7.6 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 7.59 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | generate_abstract | 16.3 | last meaningful line 0.5 h ago (63/63 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 17.4 | drt_violations best 510 last 510 rows 29 | before-window best 577, window best 510 | PROGRESS: drt_violations improved 11.6 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 14.8 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best 708968 | PROGRESS: drt_violations: active iteration at 439075 < best completed total 708968 (in-ite |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 7.8 | last meaningful line 0.0 h ago (58030/58030 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 8.4 | last meaningful line 0.4 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 9.3 | last meaningful line 1.3 h ago (1805/1806 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 8.6 | last meaningful line 0.9 h ago (66694/66694 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 7.2 |  | PAUSED: Docker reports the container paused |  |
