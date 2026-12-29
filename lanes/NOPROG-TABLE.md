# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 93, 'NO-DATA': 24, 'KEEP': 1, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 59.2 | last meaningful line 25.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 6.9 | drt_violations best 2682 last 2682 rows 9 | R5 iteration 5 report: 3676 of 3739 markers inside one 100 um box at x1250 y | DRT-BOX-STALL: iteration 5 report: 3676 of 3739 markers inside one 100 um box at x1250 y850 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 22.2 | drt_violations best 4512 last 4512 rows 14 | before-window best 37754, window best 4512 | R5 iteration 10 report: 5902 o | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 37.4 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (1492/1492 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | ot-rb-1462076-0-digest | ot-rb-1462076-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 2.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 7.7 | last meaningful line 0.2 h ago (958/958 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | patch | 6.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3313409-1516 | 3313409 | deck | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3356722-10264 | 3356722 | deck | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3837526-27893 | 3837526 | deck | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3918368-27883 | 3918368 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3962994-15126 | 3962994 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | bold_brahmagupta | bold_brahmagupta | chk_in | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-4164723 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_3_place_gp | 3.3 | overflow best 0.1019 last 0.1019 rows 45 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_5_place_dp | 13.4 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (935/935 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 6.6 | repair_Remaining best 419801 last 419801 rows 1587 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-319792 | dsdv_eng_rr_e_hw16 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (264/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 166.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-593678-0-check | ot-rb-593678-0-check | check | 0.1 | last meaningful line 0.0 h ago (2508/2508 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | short_new | 7.7 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 1.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_in | 7.4 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-341760-15827 | 341760 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-548106-16090 | 548106 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-614276-7365 | 614276 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | pensive_shamir | pensive_shamir | chk_in | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 5.1 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | so_3988433_pg_77138 | so_3988433_pg_77138 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2333426 | dsdv_slice_c1x_C__t4 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (26304/26304 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.4 | overflow best 0.5753 last 0.5753 rows 7 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 166.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2190785-1-check_digest | ot-rb-2190785-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1080032-18001 | 1080032 | plant | 2.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 1.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 1.2 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 1.2 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2221753-21954 | 2221753 | flat | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2247042-18344 | 2247042 | obs | 0.2 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2269716-4145 | 2269716 | deck | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2286852-23341 | 2286852 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2350356-17404 | 2350356 | chk | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2351990-2857 | 2351990 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2377647-23792 | 2377647 | dump | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 5.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2920-22095 | 2920 | short | 3.3 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 4.2 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | p_new | 7.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | short | 5.1 | last meaningful line 2.3 h ago (75/75 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | angry_lamport | angry_lamport | m8w | 0.5 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | competent_bose | competent_bose | chk_plant | 0.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-808948 | dsdv_slice_c1x_C__t7 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 2.5 | overflow best 0.501 last 0.501 rows 16 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6199 last 0.6248 rows 29 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 1.7 | last meaningful line 0.2 h ago (1795/1795 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (1524/1524 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | ecstatic_matsumoto | ecstatic_matsumoto | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | mystifying_tesla | mystifying_tesla | chk_new | 0.5 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-863495-2-check | ot-rb-863495-2-check | check | 1.5 | last meaningful line 0.1 h ago (335/335 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-1000385-32057 | 1000385 | r1.cdrc | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1085648-12588 | 1085648 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 2.3 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 2.1 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-240995-27208 | 240995 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3696685-1784 | 3696685 | lec | 0.8 | LEC last write 0.1 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc7 | otc-553485-13358 | 553485 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-600711-30604 | 600711 | eco | 0.3 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-786665-23060 | 786665 | eco | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-951979-12532 | 951979 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-968500-27309 | 968500 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-2692393-694372 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | tcl | 0.2 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 0.7 | last meaningful line 0.2 h ago (55/56 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 0.6 | last meaningful line 0.2 h ago (59/60 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dazzling_pike | dazzling_pike | plant | 2.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-coll_core-1383132 | coll_core | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (11272/11272 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (1430/1436 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (2038/2044 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 3_3_place_gp | 1.9 | overflow best 0.8812 last 0.8812 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.3436 last 0.3436 rows 37 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_plant | 8.1 | last meaningful line 0.2 h ago (249/249 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-178328-20655 | 178328 | deck | 1.3 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-2582722-9557 | 2582722 | plant | 2.5 |  | NO-DATA: empty log |  |
| epyc8 | otc-327369-23406 | 327369 | run2 | 1.1 | last meaningful line 1.0 h ago (13/13 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-846935-14967 | 846935 | route | 0.7 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2754077_pg_37413 | so_2754077_pg_37413 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 2.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 6.1 | repair_TNS best 747.164 last 747.164 rows 918 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 6.0 | repair_TNS best 283.083 last 283.083 rows 887 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 68.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1511205-0-check | ot-rb-1511205-0-check | check | 0.9 | last meaningful line 0.1 h ago (118750/118750 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | ot-rb-2153695-0-check | ot-rb-2153695-0-check | check | 0.1 | last meaningful line 0.0 h ago (11289/11289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 1.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 1.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 6.3 | last meaningful line 1.8 h ago (137/137 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 6.1 | last meaningful line 0.0 h ago (950/950 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 9.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 9.0 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 2.3 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 2.3 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 13.1 | drt_violations best 214165 last 214165 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 166.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-4030101-3-check_gaps | ot-rb-4030101-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-4065246-1-check | ot-rb-4065246-1-check | check | 0.2 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-4118896-1-check | ot-rb-4118896-1-check | check | 0.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 6.9 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | short_in | 6.8 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 6.7 | last meaningful line 3.0 h ago (86/86 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | so_181398_ff_25810 | so_181398_ff_25810 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | so_181398_tt_25810 | so_181398_tt_25810 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-4091057 | s2eco-dp_col_h10_r0_p1__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | generate_abstract | 16.5 | last meaningful line 0.2 h ago (65/65 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 17.6 | drt_violations best 510 last 510 rows 29 | before-window best 577, window best 510 | PROGRESS: drt_violations improved 11.6 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 15.1 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best 708968 | PROGRESS: drt_violations: active iteration at 439075 < best completed total 708968 (in-ite |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 8.0 | last meaningful line 0.0 h ago (58111/58111 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 7.5 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 8.6 | last meaningful line 0.6 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 9.6 | last meaningful line 1.5 h ago (1805/1806 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.6 | grt_overflow best 0 last 461 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 8.9 | last meaningful line 0.1 h ago (66701/66701 lines) | PROGRESS: log still growing |  |
