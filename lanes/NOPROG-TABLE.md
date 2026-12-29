# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 19:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 99, 'NO-DATA': 13, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 61.7 | last meaningful line 26.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 9.4 | drt_violations best 1589 last 1589 rows 13 | before-window best 214173, window best 1589 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 24.7 | drt_violations best 2821 last 2821 rows 16 | before-window best 13266, window best 2821 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 39.9 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | NO-PROGRESS: drt_violations best 8111 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.5 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | ot-rb-1525861-0-check | ot-rb-1525861-0-check | check | 1.2 | last meaningful line 0.2 h ago (240432/240432 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | ot-rb-2560404-0-check | ot-rb-2560404-0-check | check | 0.3 | last meaningful line 0.1 h ago (11788/11788 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 10.2 | last meaningful line 2.7 h ago (958/958 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-2413296-26604 | 2413296 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2621742-15359 | 2621742 | route | 0.2 | last meaningful line 0.0 h ago (1519/1519 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | beol_in | 9.3 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | blissful_gates | blissful_gates | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-3279884 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (1602/1602 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | epic_jemison | epic_jemison | chk_in | 0.3 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | interesting_colden | interesting_colden | chk_plant | 0.9 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 169.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3400527-1-check_digest | ot-rb-3400527-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-3473896-0-check | ot-rb-3473896-0-check | check | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-3583008-0-check | ot-rb-3583008-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 10.2 | last meaningful line 2.0 h ago (976/976 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-3026366-25640 | 3026366 | plan2 | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 9.9 | last meaningful line 0.2 h ago (958/958 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3430788-513 | 3430788 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3582929-30468 | 3582929 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3603226-12734 | 3603226 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 5.4 |  | NO-DATA: no log found |  |
| epyc13 | silly_bose | silly_bose | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.7518 last 0.7535 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-2983739 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 1.7 | last meaningful line 0.3 h ago (2509/3520 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.9 | last meaningful line 0.1 h ago (84/84 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 168.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3698210-0-check | ot-rb-3698210-0-check | check | 0.7 | last meaningful line 0.0 h ago (11314/11314 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 4.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 3.7 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-1650685-26631 | 1650685 | plant | 3.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 7.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 6.7 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-3762915-17998 | 3762915 | plant | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-3763818-6208 | 3763818 | plant | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-3848063-7494 | 3848063 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3899045-26807 | 3899045 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3925050-21534 | 3925050 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 9.8 | last meaningful line 3.0 h ago (960/960 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | compassionate_khayyam | compassionate_khayyam | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | distracted_antonelli | distracted_antonelli | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-342541 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8037 last 0.8037 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3027483 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.2 | overflow best 0.5876 last 0.9939 rows 81 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 3.3 | overflow best 0.542 last 0.5953 rows 1825 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (1645/1661 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | elastic_tu | elastic_tu | m8w | 0.8 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | ir_in | 0.3 | last meaningful line 0.0 h ago (884/884 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | jovial_galileo | jovial_galileo | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | magical_allen | magical_allen | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | nostalgic_torvalds | nostalgic_torvalds | chk_in | 0.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | optimistic_hofstadter | optimistic_hofstadter | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-105799-21653 | 105799 | run8 | 0.3 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 4.6 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | otc-2031847-23767 | 2031847 | mdrc | 1.9 | last meaningful line 1.8 h ago (33/33 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3499419-31370 | 3499419 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-399735-4814 | 399735 | eco | 0.1 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 3.2 | last meaningful line 0.3 h ago (77/78 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 3.1 | last meaningful line 0.2 h ago (105/106 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | wizardly_nash | wizardly_nash | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | distracted_turing | distracted_turing | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 0.6 | last meaningful line 0.2 h ago (356/357 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 7.1 | drt_violations best 95926 last 95926 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 4_2_tapbal_grt | 4.4 | last meaningful line 0.0 h ago (81/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | merged_gds_drc | 10.0 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | short_in | 10.6 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2798-7145 | 2798 | rr_1 | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3015169-16862 | 3015169 | deck | 1.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3469084-25709 | 3469084 | gds | 0.7 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3667267-13183 | 3667267 | route | 0.5 | last meaningful line 0.0 h ago (545/545 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-3911129-16863 | 3911129 | rr_1 | 0.4 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3912279-25855 | 3912279 | rr_1 | 0.4 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3914280-4480 | 3914280 | rr_1 | 0.4 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3996619-14184 | 3996619 | rr_1 | 0.3 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-4018282-15163 | 4018282 | rr_1 | 0.3 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-4056457-3790 | 4056457 | rr | 0.2 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4056464-3818 | 4056464 | rr | 0.2 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4061230-4021 | 4061230 | route | 0.2 | last meaningful line 0.0 h ago (459/459 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4099968-7033 | 4099968 | rr_1 | 0.2 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4100462-15637 | 4100462 | rr_1 | 0.2 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | silly_rosalind | silly_rosalind | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | unruffled_pasteur | unruffled_pasteur | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 71.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3948054-0-check | ot-rb-3948054-0-check | check | 0.3 | last meaningful line 0.1 h ago (11304/11304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 2.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3028129-20813 | 3028129 | deck | 1.5 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3533503-17774 | 3533503 | short | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3592491-3122 | 3592491 | deck | 0.8 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 8.6 | last meaningful line 2.5 h ago (950/950 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 11.5 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 4.8 | last meaningful line 4.8 h ago (4/4 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 4.8 | last meaningful line 4.8 h ago (4/4 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 15.6 | drt_violations best 45020 last 45020 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 169.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | abstract_exact | 19.0 | last meaningful line 0.5 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 20.1 | drt_violations best 492 last 492 rows 31 | before-window best 577, window best 492 | PROGRESS: drt_violations improved 14.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 17.6 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 10.5 | last meaningful line 0.0 h ago (62458/62459 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.2 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 8.6 | repair_TNS best 537.96 last 537.96 rows 1684 | before-window best 82642.6, window best 537.96 | PROGRESS: repair_TNS improved 99.3 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 8.4 | repair_TNS best 154.12 last 154.12 rows 1662 | before-window best 64307.7, window best 154.12 | PROGRESS: repair_TNS improved 99.8 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 12.1 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 317337 < best completed total 462674 (in-ite |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 11.5 | last meaningful line 7.5 h ago (670/670 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
