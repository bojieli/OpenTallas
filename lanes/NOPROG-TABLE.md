# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 90, 'NO-DATA': 18, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 59.7 | last meaningful line 25.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 7.4 | drt_violations best 1820 last 1820 rows 11 | before-window best 214173, window best 1820 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 22.7 | drt_violations best 4512 last 4512 rows 14 | before-window best 25716, window best 4512 | R5 iteration 10 report: 5902 o | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 37.9 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (1596/1600 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | ot-rb-337834-0-check | ot-rb-337834-0-check | check | 0.1 | last meaningful line 0.0 h ago (11667/11667 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-94726-1-check_digest | ot-rb-94726-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 2.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 8.2 | last meaningful line 0.7 h ago (958/958 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-317231-24613 | 317231 | gds | 0.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | p_new | 7.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-377263-8758 | 377263 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3837526-27893 | 3837526 | deck | 0.7 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490-ins | s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490-ins | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | brave_haibt | brave_haibt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | kit_views | 17.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-4164723 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (99/99 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_3_place_gp | 3.8 | overflow best 0.099 last 0.099 rows 46 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_5_place_dp | 13.9 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (1567/1567 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-319792 | dsdv_eng_rr_e_hw16 | 5_2_route | 0.8 | drt_violations best 69 last 69 rows 10 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 167.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1029253-1-check_digest | ot-rb-1029253-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-1297002-0-check | ot-rb-1297002-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-593678-0-check | ot-rb-593678-0-check | check | 0.6 | last meaningful line 0.1 h ago (2643/2643 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1093191-7581 | 1093191 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1112733-6675 | 1112733 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1209312-13852 | 1209312 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 8.2 | last meaningful line 0.1 h ago (976/976 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 1.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_in | 7.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-341760-15827 | 341760 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-548106-16090 | 548106 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-971392-13163 | 971392 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | vigorous_haibt | vigorous_haibt | chk_plant | 0.3 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7518 last 0.773 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (26381/26381 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.9 | overflow best 0.4615 last 0.4615 rows 24 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 166.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2497759-0-check | ot-rb-2497759-0-check | check | 0.4 | last meaningful line 0.1 h ago (2301/2301 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 2.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 1.8 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 1.7 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 1.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 1.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2269716-4145 | 2269716 | deck | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 5.6 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-2539537-21124 | 2539537 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2625077-3102 | 2625077 | det | 0.2 | last meaningful line 0.2 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2653287-12644 | 2653287 | chk | 0.2 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2676934-13873 | 2676934 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2677829-2886 | 2677829 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 4.7 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 7.8 | last meaningful line 1.0 h ago (960/960 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | admiring_brown | admiring_brown | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | clever_antonelli | clever_antonelli | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-808948 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1321183 | dsdv_slice_c1x_C__t8 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 3.0 | overflow best 0.0996 last 0.0996 rows 41 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 2.2 | last meaningful line 0.6 h ago (1795/1795 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (1543/1543 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | ecstatic_matsumoto | ecstatic_matsumoto | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | hopeful_moore | hopeful_moore | pg_in | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | intelligent_bose | intelligent_bose | chk_in | 0.1 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | mystifying_tesla | mystifying_tesla | m8w | 1.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | nifty_chatelet | nifty_chatelet | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-1941352-0-check | ot-rb-1941352-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-863495-4-check_gaps | ot-rb-863495-4-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 2.8 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1664703-16814 | 1664703 | merged | 0.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1769897-30010 | 1769897 | s01 | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 2.6 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-1879662-23162 | 1879662 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc7 | otc-1893320-28939 | 1893320 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1900115-27033 | 1900115 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1935642-11955 | 1935642 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1936211-6293 | 1936211 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-1940348-24423 | 1940348 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-240995-27208 | 240995 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-553485-13358 | 553485 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 1.2 | last meaningful line 0.2 h ago (59/60 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 1.1 | last meaningful line 0.1 h ago (69/70 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | postcts_gate_TT | 1.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 5.1 | last meaningful line 0.0 h ago (1269/1269 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 6_report | 8.0 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.2 | overflow best 0.6351 last 0.6351 rows 6 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | ot-rb-2060687-0-check | ot-rb-2060687-0-check | check | 0.1 | last meaningful line 0.0 h ago (11178/11178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_in | 8.6 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-846935-14967 | 846935 | route | 1.2 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_2754077_short_c1da4ad226 | so_2754077_short_c1da4ad226 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 6.6 | repair_TNS best 537.96 last 537.96 rows 1072 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 6.5 | repair_TNS best 154.12 last 154.12 rows 1043 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 69.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1511205-2-check_digest | ot-rb-1511205-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-2153695-0-check | ot-rb-2153695-0-check | check | 0.6 | last meaningful line 0.1 h ago (11312/11312 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 1.9 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 1.7 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 1.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 0.8 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 6.8 | last meaningful line 2.3 h ago (137/137 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | p_in | 6.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 2.8 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 2.8 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 13.6 | drt_violations best 214165 last 214165 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 167.2 |  | NO-DATA: no log found |  |
| intel3 | otc-565929-20120 | 565929 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 18.1 | drt_violations best 496 last 496 rows 30 | before-window best 577, window best 496 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 15.6 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 8.5 | last meaningful line 0.0 h ago (60326/60326 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 3_5_place_dp | 2.4 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 9.1 | last meaningful line 1.1 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 10.1 | drt_violations best 462674 last 462674 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 9.5 | last meaningful line 5.5 h ago (670/670 lines) | PROGRESS: log still growing |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 9.5 | last meaningful line 8.3 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 8.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 9.4 | last meaningful line 0.1 h ago (66743/66743 lines) | PROGRESS: log still growing |  |
