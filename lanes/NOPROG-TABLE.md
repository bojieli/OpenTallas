# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 94, 'NO-DATA': 10, 'KEEP': 1, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 62.9 | last meaningful line 26.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 10.6 | drt_violations best 1585 last 1585 rows 14 | before-window best 57818, window best 1585 | R5 iteration 10 report: 1820 o | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 25.9 | drt_violations best 2349 last 10240 rows 18 | before-window best 7813, window best 2349 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 41.2 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | NO-PROGRESS: drt_violations best 8111 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 11.4 | last meaningful line 4.0 h ago (958/958 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | otc-3109326-25413 | 3109326 | deck | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 10.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3513080-28163 | 3513080 | deck | 0.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 0.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | adoring_chaplygin | adoring_chaplygin | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | blissful_gates | blissful_gates | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9531 last 0.9531 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (1641/1659 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | focused_sutherland | focused_sutherland | chk_in | 0.4 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | goofy_shannon | goofy_shannon | chk_in | 0.4 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | great_easley | great_easley | chk_new | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 170.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 11.5 | last meaningful line 3.3 h ago (976/976 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 11.2 | last meaningful line 1.5 h ago (958/958 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-3720485-312 | 3720485 | deck | 1.2 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-4013086-11808 | 4013086 | deck | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-617934-1784 | 617934 | deck | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-731819-27313 | 731819 | obs | 0.2 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-777650-12974 | 777650 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-840552-11161 | 840552 | obs | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 6.6 |  | NO-DATA: no log found |  |
| epyc13 | silly_bose | silly_bose | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.6 | overflow best 0.174 last 0.1967 rows 280 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 169.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-242648-0-check | ot-rb-242648-0-check | check | 0.4 | last meaningful line 0.1 h ago (2303/2303 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | ot-rb-466648-0-check | ot-rb-466648-0-check | check | 0.1 | last meaningful line 0.0 h ago (11666/11666 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 5.6 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 5.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 8.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 7.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-4169512-10263 | 4169512 | deck | 1.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-480516-17312 | 480516 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-532330-6066 | 532330 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-556381-14299 | 556381 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | short_in | 11.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | blissful_shtern | blissful_shtern | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | distracted_antonelli | distracted_antonelli | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-589844 | kv3_pv_v1n | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (26264/26264 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (2715/2774 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | chk_in | 1.6 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | jovial_galileo | jovial_galileo | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | keen_taussig | keen_taussig | chk_new | 1.2 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | magical_allen | magical_allen | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | nostalgic_torvalds | nostalgic_torvalds | m8w | 1.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1549798-19250 | 1549798 | m8w | 0.5 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 5.9 | last meaningful line 1.8 h ago (37/37 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | otc-2186839-23134 | 2186839 | c | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2194468-14843 | 2194468 | fd_9228 | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2217394-6668 | 2217394 | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2277203-21115 | 2277203 | rr | 0.0 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2328116-613 | 2328116 | eco1a | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-949787-3631 | 949787 | run8b | 1.0 | last meaningful line 0.5 h ago (13/13 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 4.5 | last meaningful line 0.3 h ago (87/88 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 4.3 | last meaningful line 0.1 h ago (127/128 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | wizardly_nash | wizardly_nash | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | distracted_turing | distracted_turing | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 1.9 | last meaningful line 0.3 h ago (370/371 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 8.3 | drt_violations best 95926 last 95926 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | tt_setup_repair | 5.6 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | merged_gds_drc | 11.2 | last meaningful line 1.4 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | ot-rb-1383575-0-check | ot-rb-1383575-0-check | check | 0.1 | last meaningful line 0.0 h ago (11172/11172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1035383-7428 | 1035383 | rr_2 | 0.4 | last meaningful line 0.0 h ago (359/359 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1072659-16380 | 1072659 | rr | 0.3 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1098082-32508 | 1098082 | beol | 0.4 | last meaningful line 0.0 h ago (428/428 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1298742-27136 | 1298742 | chk | 0.2 | last meaningful line 0.2 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | sta_new | 11.9 | last meaningful line 4.8 h ago (960/960 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-2798-7145 | 2798 | rr_1 | 1.3 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3912279-25855 | 3912279 | rr_1 | 1.6 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3914280-4480 | 3914280 | rr_1 | 1.6 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3996619-14184 | 3996619 | rr_1 | 1.5 | last meaningful line 0.0 h ago (370/370 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-4099968-7033 | 4099968 | rr_1 | 1.4 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-4100462-15637 | 4100462 | rr_1 | 1.4 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | silly_rosalind | silly_rosalind | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | unruffled_pasteur | unruffled_pasteur | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 72.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-297687-25145 | 297687 | deck | 0.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3028129-20813 | 3028129 | deck | 2.8 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 2.3 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-3533503-17774 | 3533503 | short | 2.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3592491-3122 | 3592491 | deck | 2.1 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 9.9 | last meaningful line 3.7 h ago (950/950 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-82009-10069 | 82009 | short | 1.2 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 12.7 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 170.4 |  | NO-DATA: no log found |  |
| epyc7 | s81col-c3-pv67036687-2279306-cbstart | s81col-c3-pv67036687-2279306-cbstart | coreblkstart | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | abstract_exact | 20.3 | last meaningful line 0.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 21.4 | drt_violations best 492 last 492 rows 31 | before-window best 533, window best 492 | PROGRESS: drt_violations improved 7.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 18.8 | drt_violations best 191729 last 191729 rows 2 | before-window best 708968, window best 191729 | PROGRESS: drt_violations improved 73.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 9.9 | repair_TNS best 537.96 last 537.96 rows 2068 | before-window best 16015.1, window best 537.96 | PROGRESS: repair_TNS improved 96.6 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 9.7 | repair_TNS best 154.12 last 154.12 rows 2052 | before-window best 12648, window best 154.12 | PROGRESS: repair_TNS improved 98.8 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 13.3 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 250298 < best completed total 462674 (in-ite |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 12.7 | last meaningful line 0.8 h ago (694/694 lines) | PROGRESS: log still growing |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 6.0 | last meaningful line 6.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 6.0 | last meaningful line 6.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 16.9 | drt_violations best 90 last 90 rows 11 | before-window best 214165, window best 90 | PROGRESS: drt_violations improved 100.0 % in window |  |
