# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 85, 'NO-DATA': 15, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 60.2 | last meaningful line 25.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 7.9 | drt_violations best 1719 last 1719 rows 12 | before-window best 214173, window best 1719 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 23.2 | drt_violations best 3386 last 3386 rows 15 | before-window best 19711, window best 3386 | R5 iteration 10 report: 5902 o | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 38.4 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | NO-PROGRESS: drt_violations best 8111 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.6 | last meaningful line 0.7 h ago (1596/2607 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | ot-rb-337834-2-check_digest | ot-rb-337834-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-856290-3-check_gaps | ot-rb-856290-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 3.0 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 8.7 | last meaningful line 1.2 h ago (958/958 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | chk_new | 7.8 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-736574-8801 | 736574 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490-ins | s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490-ins | s2close.queue | 0.5 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | competent_pare | competent_pare | chk_in | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | kit_views | 17.5 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_4_place_resized | 4.3 | last meaningful line 0.2 h ago (719/719 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_5_place_dp | 14.4 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (1577/1577 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.6 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 167.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1907559-0-check | ot-rb-1907559-0-check | check | 0.0 | last meaningful line 0.0 h ago (5929/5929 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-593678-0-check | ot-rb-593678-0-check | check | 1.1 | last meaningful line 0.1 h ago (2653/2653 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1093191-7581 | 1093191 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1498198-17362 | 1498198 | deck | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1802328-16039 | 1802328 | deck | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1872215-31757 | 1872215 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1873757-24586 | 1873757 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1884693-3507 | 1884693 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 8.7 | last meaningful line 0.5 h ago (976/976 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_new | 8.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-341760-15827 | 341760 | deck | 1.3 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | suspicious_swanson | suspicious_swanson | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (26396/26396 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-2983739 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.4 | overflow best 0.1977 last 0.1977 rows 37 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 167.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3133127-0-check | ot-rb-3133127-0-check | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 2.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 2.2 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 2.2 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 1.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 1.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2269716-4145 | 2269716 | deck | 1.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 6.1 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-2625077-3102 | 2625077 | det | 0.7 | last meaningful line 0.5 h ago (233/233 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3051069-19476 | 3051069 | deck | 0.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3143842-21243 | 3143842 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3159640-18900 | 3159640 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 5.2 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | chk_in | 8.3 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_3066760_short_bb81379c5e | so_3066760_short_bb81379c5e | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_brown | admiring_brown | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | clever_antonelli | clever_antonelli | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | competent_elgamal | competent_elgamal | chk_new | 0.5 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | cool_wozniak | cool_wozniak | pg_in | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2539128 | dsdv_slice_c1x_C__t7 | 2_1_floorplan | 0.1 | repair_Viol best 284 last 284 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1321183 | dsdv_slice_c1x_C__t8 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_4_place_resized | 3.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.8 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 2.7 | last meaningful line 1.1 h ago (1795/1795 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.5 | last meaningful line 0.8 h ago (1543/1543 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dreamy_morse | dreamy_morse | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | hopeful_moore | hopeful_moore | chk_new | 0.5 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | jovial_galileo | jovial_galileo | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | nervous_chebyshev | nervous_chebyshev | chk_plant | 0.4 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-2647031-0-check | ot-rb-2647031-0-check | check | 0.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 3.3 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-1769897-30010 | 1769897 | m1v1 | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 3.1 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-2031847-23767 | 2031847 | mdrc | 0.4 | last meaningful line 0.3 h ago (33/33 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2253105-5795 | 2253105 | gds | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2256956-26107 | 2256956 | planted | 0.3 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-553485-13358 | 553485 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 1.7 | last meaningful line 0.2 h ago (63/64 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 1.6 | last meaningful line 0.1 h ago (81/82 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | 5_2_route | 1.6 | drt_violations best 27037 last 27037 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (1435/1436 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | kit_views | 8.5 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.7 | overflow best 0.4031 last 0.4031 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | ot-rb-2060687-0-check | ot-rb-2060687-0-check | check | 0.6 | last meaningful line 0.1 h ago (11309/11309 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_in | 9.1 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-2647963-10483 | 2647963 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-846935-14967 | 846935 | route | 1.7 | last meaningful line 0.1 h ago (447/447 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 7.1 | repair_TNS best 537.96 last 537.96 rows 1233 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 7.0 | repair_TNS best 154.12 last 154.12 rows 1208 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 69.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 2.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 2.2 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 1.6 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 1.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2800947-27934 | 2800947 | deck | 0.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3028129-20813 | 3028129 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 7.3 | last meaningful line 2.8 h ago (137/137 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 7.1 | last meaningful line 1.0 h ago (950/950 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 10.0 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 14.1 | drt_violations best 214165 last 214165 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 167.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 18.6 | drt_violations best 496 last 496 rows 30 | before-window best 577, window best 496 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 16.1 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 9.0 | last meaningful line 0.0 h ago (61870/61870 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 9.6 | last meaningful line 1.6 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 10.6 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 408682 < best completed total 462674 (in-ite |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 10.0 | last meaningful line 6.0 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 9.9 | last meaningful line 0.1 h ago (66783/66783 lines) | PROGRESS: log still growing |  |
