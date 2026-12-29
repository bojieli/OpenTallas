# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 18:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 83, 'NO-DATA': 17, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 59.9 | last meaningful line 25.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 7.6 | drt_violations best 1820 last 1820 rows 11 | before-window best 214173, window best 1820 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 22.9 | drt_violations best 4512 last 4512 rows 14 | before-window best 19711, window best 4512 | R5 iteration 10 report: 5902 o | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 38.2 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.4 | last meaningful line 0.5 h ago (1596/2605 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | ot-rb-337834-0-check | ot-rb-337834-0-check | check | 0.4 | last meaningful line 0.0 h ago (11798/11798 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 2.8 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 8.4 | last meaningful line 1.0 h ago (958/958 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | chk_new | 7.5 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-377263-8758 | 377263 | gds | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3837526-27893 | 3837526 | deck | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-736574-8801 | 736574 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490-ins | s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490-ins | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | brave_haibt | brave_haibt | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | kit_views | 17.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_4_place_resized | 4.0 | last meaningful line 0.0 h ago (719/719 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_5_place_dp | 14.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (1572/1572 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.4 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-319792 | dsdv_eng_rr_e_hw16 | sta_FF | 1.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 167.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1451305-0-check | ot-rb-1451305-0-check | check | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-1536796-0-check | ot-rb-1536796-0-check | check | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-593678-0-check | ot-rb-593678-0-check | check | 0.8 | last meaningful line 0.1 h ago (2647/2647 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1093191-7581 | 1093191 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1498198-17362 | 1498198 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1499096-16793 | 1499096 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1564121-3520 | 1564121 | obs | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 8.5 | last meaningful line 0.3 h ago (976/976 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 2.1 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_new | 8.2 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-341760-15827 | 341760 | deck | 1.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-548106-16090 | 548106 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 3.6 |  | NO-DATA: no log found |  |
| epyc13 | suspicious_swanson | suspicious_swanson | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.3384 last 0.3384 rows 37 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 1.5 | last meaningful line 0.3 h ago (26381/26381 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.2 | overflow best 0.2865 last 0.2865 rows 33 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 166.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2497759-2-check_digest | ot-rb-2497759-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-2836888-0-check | ot-rb-2836888-0-check | check | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 2.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 2.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 2.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 1.7 |  | NO-DATA: empty log |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 1.4 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2269716-4145 | 2269716 | deck | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 5.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-2625077-3102 | 2625077 | det | 0.5 | last meaningful line 0.2 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2813455-30627 | 2813455 | chk | 0.2 | last meaningful line 0.2 h ago (121/121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2865851-2587 | 2865851 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2913771-23594 | 2913771 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 4.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | chk_plant | 8.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | admiring_brown | admiring_brown | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | clever_antonelli | clever_antonelli | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | competent_elgamal | competent_elgamal | chk_in | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1321183 | dsdv_slice_c1x_C__t8 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 3.2 | overflow best 0.0996 last 0.0996 rows 41 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 2.4 | last meaningful line 0.8 h ago (1795/1795 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (1543/1543 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dreamy_morse | dreamy_morse | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | hopeful_moore | hopeful_moore | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | jovial_galileo | jovial_galileo | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | nervous_chebyshev | nervous_chebyshev | chk_in | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 3.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-1769897-30010 | 1769897 | m1v1 | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 2.9 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1893320-28939 | 1893320 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2031847-23767 | 2031847 | mdrc | 0.2 | last meaningful line 0.2 h ago (33/33 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2253105-5795 | 2253105 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2256956-26107 | 2256956 | m1v1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-553485-13358 | 553485 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 1.5 | last meaningful line 0.3 h ago (61/62 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 1.3 | last meaningful line 0.1 h ago (75/76 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | 5_2_route | 1.3 | last meaningful line 0.1 h ago (343/344 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 5.3 | last meaningful line 0.1 h ago (1430/1430 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | generate_abstract | 8.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.4 | overflow best 0.6049 last 0.622 rows 18 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | ot-rb-2060687-0-check | ot-rb-2060687-0-check | check | 0.3 | last meaningful line 0.0 h ago (11303/11303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_in | 8.9 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-846935-14967 | 846935 | route | 1.5 | last meaningful line 0.1 h ago (441/441 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 6.9 | repair_TNS best 537.96 last 537.96 rows 1155 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 6.7 | repair_TNS best 154.12 last 154.12 rows 1127 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 69.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1511205-3-check_gaps | ot-rb-1511205-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 2.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 2.0 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 1.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2800947-27934 | 2800947 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 7.0 | last meaningful line 2.5 h ago (137/137 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 6.9 | last meaningful line 0.7 h ago (950/950 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 9.7 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 3.0 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 3.0 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 13.9 | drt_violations best 214165 last 214165 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 167.4 |  | NO-DATA: no log found |  |
| intel3 | otc-565929-20120 | 565929 | beol | 0.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 18.4 | drt_violations best 496 last 496 rows 30 | before-window best 577, window best 496 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 15.8 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 8.8 | last meaningful line 0.0 h ago (60409/60409 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 9.4 | last meaningful line 1.4 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 10.3 | drt_violations best 462674 last 462674 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 9.7 | last meaningful line 8.5 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU wo |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 9.6 | last meaningful line 0.0 h ago (66772/66772 lines) | PROGRESS: log still growing |  |
