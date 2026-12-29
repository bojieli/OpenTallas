# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 106, 'NO-DATA': 24, 'KEEP': 3, 'PROGRESS': 12, 'PAUSED': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 58.7 | last meaningful line 25.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 21.7 | drt_violations best 4898 last 4898 rows 13 | before-window best 101437, window best 4898 | R5 iteration 10 report: 5902  | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 36.9 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.1 | last meaningful line 0.3 h ago (1475/1475 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 1.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_in | 7.2 | last meaningful line 0.0 h ago (914/914 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2246420-2594 | 2246420 | deck | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 6.3 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-3313409-1516 | 3313409 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3356722-10264 | 3356722 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3420749-10073 | 3420749 | base.cdrc | 0.0 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3432414-30450 | 3432414 | base.cdrc | 0.0 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-4164723 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_3_place_gp | 2.8 | overflow best 0.6463 last 0.6463 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_4_place_resized | 12.9 | repair_Remaining best 219523 last 219523 rows 1192 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | net_load | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 6.1 | last meaningful line 0.4 h ago (69/69 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | heuristic_dijkstra | heuristic_dijkstra | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443 | dsdv_eng_rr_e_hw16 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (2580/2787 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 166.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-4066478-1-seed.drc | ot-rb-4066478-1-seed.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-4092034-0-check | ot-rb-4092034-0-check | check | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1987650-21497 | 1987650 | deck | 1.7 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2640911-16969 | 2640911 | deck | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | short_new | 7.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 0.9 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_in | 6.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3468405-10854 | 3468405 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3869530-15862 | 3869530 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3891040-19401 | 3891040 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3938379-11092 | 3938379 | beol_in | 0.2 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4186197-17611 | 4186197 | core | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | pensive_euler | pensive_euler | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 4.6 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | so_3988433_short_d221694fec | so_3988433_short_d221694fec | generate_abstract | 0.2 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | unruffled_elgamal | unruffled_elgamal | chk_new | 0.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | vigorous_murdock | vigorous_murdock | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | zen_dubinsky | zen_dubinsky | gen | 0.3 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-850448 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.9 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.9 | last meaningful line 0.5 h ago (178/178 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 165.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1864466-1-check | ot-rb-1864466-1-check | check | 0.0 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1080032-18001 | 1080032 | plant | 1.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 1.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 0.7 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 0.7 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1553195-13478 | 1553195 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1742657-28174 | 1742657 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1817693-28847 | 1817693 | flat | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1828579-10097 | 1828579 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1851416-31065 | 1851416 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1889626-11449 | 1889626 | flat | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2017589-10982 | 2017589 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 4.6 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-2920-22095 | 2920 | short | 2.8 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 3.7 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 6.8 | last meaningful line 0.4 h ago (960/960 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-683205-29689 | 683205 | deck | 2.0 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | short | 4.6 | last meaningful line 1.8 h ago (75/75 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | competent_bose | competent_bose | pg_new | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-3892036 | dsdv_slice_c1x_C__t7 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3775523 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 0.3 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 2.0 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8284 last 0.8284 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 1.2 | last meaningful line 0.2 h ago (1787/1787 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1519/1519 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | epic_ramanujan | epic_ramanujan | m8w | 0.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | focused_moore | focused_moore | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | hardcore_clarke | hardcore_clarke | sta_new | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | keen_tu | keen_tu | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | lucid_herschel | lucid_herschel | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-863495-2-check | ot-rb-863495-2-check | check | 1.0 | last meaningful line 0.2 h ago (329/329 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-161407-30963 | 161407 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 1.8 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-174313-5325 | 174313 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 1.6 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3452751-8962 | 3452751 | deck | 0.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-35315-10232 | 35315 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3696685-1784 | 3696685 | run5 | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | peaceful_fermat | peaceful_fermat | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | relaxed_cannon | relaxed_cannon | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | stoic_bardeen | stoic_bardeen | m8w | 0.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 0.2 | last meaningful line 0.1 h ago (51/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 0.1 | last meaningful line 0.0 h ago (48/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dazzling_pike | dazzling_pike | plant | 1.5 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-coll_core-1923624 | coll_core | 3_4_place_resized | 2.5 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2672/2673 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (1299/1299 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.8062 last 0.8062 rows 8 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dreamy_gagarin | dreamy_gagarin | plant | 1.7 |  | NO-DATA: empty log |  |
| epyc8 | otc-1011465-10284 | 1011465 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_in | 7.6 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-178328-20655 | 178328 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2549944-28864 | 2549944 | plant | 2.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2582722-9557 | 2582722 | plant | 2.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-327369-23406 | 327369 | run2 | 0.6 | last meaningful line 0.5 h ago (13/13 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-846935-14967 | 846935 | route | 0.2 | last meaningful line 0.1 h ago (361/361 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 1.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 5.6 | repair_TNS best 1606.68 last 1606.68 rows 759 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 5.4 | repair_TNS best 974.872 last 974.872 rows 729 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 68.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1511205-0-check | ot-rb-1511205-0-check | check | 0.4 | last meaningful line 0.1 h ago (118740/118740 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 0.9 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 0.7 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1912856-13888 | 1912856 | short | 4.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 5.8 | last meaningful line 1.3 h ago (137/137 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_in | 5.6 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-937684-7701 | 937684 | deck | 1.1 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | svchi-dplsa | svchi-dplsa | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 8.5 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.1 | last meaningful line 0.7 h ago (487/1502 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 12.6 | last meaningful line 0.2 h ago (444/445 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 166.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3617940-1-check | ot-rb-3617940-1-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | short_in | 7.0 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | short_in | 6.6 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 6.4 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | short_new | 6.4 | last meaningful line 3.0 h ago (86/86 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | short_in | 6.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 6.2 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-4091057 | s2eco-dp_col_h10_r0_p1__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3743573-2148 | 3743573 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3744486-21005 | 3744486 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 7.4 | last meaningful line 7.3 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 7.33 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 7.4 | last meaningful line 7.3 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 7.33 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | generate_abstract | 16.0 | last meaningful line 0.3 h ago (63/63 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 17.1 | drt_violations best 530 last 530 rows 28 | before-window best 577, window best 530 | PROGRESS: drt_violations improved 8.1 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 14.6 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best 708968 | PROGRESS: drt_violations: active iteration at 439075 < best completed total 708968 (in-ite |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 7.5 | last meaningful line 0.0 h ago (57977/57977 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 8.1 | last meaningful line 0.2 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 9.1 | last meaningful line 1.0 h ago (1805/1806 lines) | PROGRESS: log still growing |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 8.5 | last meaningful line 4.5 h ago (670/670 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 8.4 | last meaningful line 0.6 h ago (66694/66694 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 9.1 | last meaningful line 0.0 h ago (56992/56992 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3212280 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 6.4 |  | PAUSED: Docker reports the container paused |  |
