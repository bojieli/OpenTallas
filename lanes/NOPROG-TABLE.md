# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 17:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 98, 'NO-DATA': 18, 'KEEP': 1, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 59.4 | last meaningful line 25.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 7.1 | drt_violations best 2296 last 2296 rows 10 | before-window best 214173, window best 2296 | R5 iteration 5 report: 3676 o | DRT-BOX-STALL: iteration 5 report: 3676 of 3739 markers inside one 100 um box at x1250 y850 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 22.4 | drt_violations best 4512 last 4512 rows 14 | before-window best 37754, window best 4512 | R5 iteration 10 report: 5902 o | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 37.7 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1579/1595 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | ot-rb-107591-0-check | ot-rb-107591-0-check | check | 0.1 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-1462076-0-digest | ot-rb-1462076-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-83876-0-check | ot-rb-83876-0-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-94726-0-check | ot-rb-94726-0-check | check | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1623555-24546 | 1623555 | deck | 2.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 7.9 | last meaningful line 0.5 h ago (958/958 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | sta_new | 7.0 | last meaningful line 0.3 h ago (952/952 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3356722-10264 | 3356722 | deck | 0.8 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3837526-27893 | 3837526 | deck | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | kit_views | 16.8 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-4164723 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_3_place_gp | 3.5 | overflow best 0.099 last 0.099 rows 46 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_5_place_dp | 13.7 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (1561/1561 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 6.9 | last meaningful line 0.0 h ago (2098/2098 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-319792 | dsdv_eng_rr_e_hw16 | 5_2_route | 0.5 | drt_violations best 14344 last 14344 rows 2 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 166.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-593678-0-check | ot-rb-593678-0-check | check | 0.3 | last meaningful line 0.0 h ago (2639/2639 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ot-rb-927940-0-check | ot-rb-927940-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_in | 8.0 | last meaningful line 0.0 h ago (913/913 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3010775-25982 | 3010775 | deck | 1.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_in | 7.7 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-341760-15827 | 341760 | deck | 0.5 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-548106-16090 | 548106 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-614276-7365 | 614276 | deck | 0.3 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-717249-30543 | 717249 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-847085-18844 | 847085 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-870859-2796 | 870859 | kit_views | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-971392-13163 | 971392 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | pensive_shamir | pensive_shamir | m8w | 0.3 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 3.1 |  | NO-DATA: no log found |  |
| epyc13 | vigorous_haibt | vigorous_haibt | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.973 last 0.973 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1796366 | kv3_pv_v1n | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (26304/26304 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.7 | overflow best 0.5716 last 0.5721 rows 15 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 166.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2497759-0-check | ot-rb-2497759-0-check | check | 0.1 | last meaningful line 0.0 h ago (2291/2291 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 2.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 1.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-1449577-5168 | 1449577 | short | 1.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 1.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-1915774-12375 | 1915774 | deck | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2269716-4145 | 2269716 | deck | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2443967-27708 | 2443967 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 5.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2493231-4003 | 2493231 | obs | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2517776-16088 | 2517776 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2526903-22997 | 2526903 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2539537-21124 | 2539537 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 4.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 7.6 | last meaningful line 0.8 h ago (960/960 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | short | 5.4 | last meaningful line 2.5 h ago (75/75 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | admiring_brown | admiring_brown | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | blissful_hugle | blissful_hugle | m8w | 0.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | clever_antonelli | clever_antonelli | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | clever_ardinghelli | clever_ardinghelli | ir_in | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | competent_bose | competent_bose | m8w | 0.8 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-808948 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1321183 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_3_place_gp | 2.7 | overflow best 0.2124 last 0.2124 rows 35 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.249 last 0.249 rows 40 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 1.9 | last meaningful line 0.3 h ago (1795/1795 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (1543/1543 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | ecstatic_matsumoto | ecstatic_matsumoto | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | flamboyant_sinoussi | flamboyant_sinoussi | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | mystifying_tesla | mystifying_tesla | chk_plant | 0.7 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1368375-1-check | ot-rb-1368375-1-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1373161-1-check | ot-rb-1373161-1-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-863495-3-check_digest | ot-rb-863495-3-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1114898-4656 | 1114898 | r1.cdrc | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1322072-29621 | 1322072 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-1391648-28774 | 1391648 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1393369-5561 | 1393369 | rr | 0.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1393619-3047 | 1393619 | lec | 0.1 | LEC last write 0.1 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc7 | otc-1450849-3471 | 1450849 | rr | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1625824-13205 | 1625824 | deck | 2.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 2.4 | last meaningful line 1.5 h ago (86/86 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-240995-27208 | 240995 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-553485-13358 | 553485 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-6814-21740 | 6814 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-786665-23060 | 786665 | eco | 0.4 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 1.0 | last meaningful line 0.3 h ago (57/58 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 0.8 | last meaningful line 0.2 h ago (63/64 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | vigilant_carson | vigilant_carson | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-1383132 | coll_core | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (326/332 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1006649 | coll_ucie | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | postcts_gate_TT | 4.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 3_3_place_gp | 2.1 | overflow best 0.1987 last 0.2265 rows 114 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 6_report | 7.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.9 | overflow best 0.6685 last 0.6685 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_new | 8.4 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-178328-20655 | 178328 | deck | 1.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-327369-23406 | 327369 | run2 | 1.4 | last meaningful line 1.3 h ago (13/13 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-846935-14967 | 846935 | route | 1.0 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_2754077_short_c1da4ad226 | so_2754077_short_c1da4ad226 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_rubin | vigorous_rubin | plant | 2.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 6.4 | repair_TNS best 568.787 last 568.787 rows 1000 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 6.2 | repair_TNS best 160.999 last 160.999 rows 966 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 68.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1511205-0-check | ot-rb-1511205-0-check | check | 1.1 | last meaningful line 0.1 h ago (118754/118754 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | ot-rb-2153695-0-check | ot-rb-2153695-0-check | check | 0.3 | last meaningful line 0.0 h ago (11304/11304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1074803-11136 | 1074803 | short | 1.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1202840-904 | 1202840 | deck | 1.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-1766576-11321 | 1766576 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | sta_new | 6.6 | last meaningful line 2.0 h ago (137/137 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 6.4 | last meaningful line 0.2 h ago (950/950 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 9.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 9.2 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (1619/1625 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 13.4 | drt_violations best 214165 last 214165 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 166.9 |  | NO-DATA: no log found |  |
| intel3 | otc-266228-31515 | 266228 | rr | 0.2 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-4091057 | s2eco-dp_col_h10_r0_p1__t1 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 17.9 | drt_violations best 496 last 496 rows 30 | before-window best 577, window best 496 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 15.3 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 8.3 | last meaningful line 0.0 h ago (60092/60092 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 8.9 | last meaningful line 0.9 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 9.8 | drt_violations best 462674 last 462674 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 9.1 | last meaningful line 0.0 h ago (66733/66734 lines) | PROGRESS: log still growing |  |
