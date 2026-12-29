# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 96, 'NO-DATA': 11, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 62.7 | last meaningful line 26.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 10.4 | drt_violations best 1585 last 1585 rows 14 | before-window best 214173, window best 1585 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 25.7 | drt_violations best 2349 last 10240 rows 18 | before-window best 7813, window best 2349 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 40.9 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | NO-PROGRESS: drt_violations best 8111 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 11.2 | last meaningful line 3.7 h ago (958/958 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | otc-3109326-25413 | 3109326 | deck | 0.8 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 10.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3513080-28163 | 3513080 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | adoring_chaplygin | adoring_chaplygin | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | blissful_gates | blissful_gates | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-224203 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6761 last 0.6892 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (1617/1617 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | focused_sutherland | focused_sutherland | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | goofy_shannon | goofy_shannon | pg_new | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 170.2 |  | NO-DATA: no log found |  |
| epyc13 | laughing_buck | laughing_buck | ir_new | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-454365-0-check | ot-rb-454365-0-check | check | 0.2 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-462827-0-check | ot-rb-462827-0-check | check | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | ot-rb-504117-1-check_digest | ot-rb-504117-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-563031-0-check | ot-rb-563031-0-check | check | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 11.2 | last meaningful line 3.0 h ago (976/976 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 10.9 | last meaningful line 1.2 h ago (958/958 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-3720485-312 | 3720485 | deck | 0.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-4013086-11808 | 4013086 | deck | 0.7 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-617934-1784 | 617934 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 6.4 |  | NO-DATA: no log found |  |
| epyc13 | silly_bose | silly_bose | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.4 | overflow best 0.174 last 0.174 rows 209 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | postplace_setup | 6.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 169.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-242648-0-check | ot-rb-242648-0-check | check | 0.1 | last meaningful line 0.0 h ago (2291/2291 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-340234-0-check | ot-rb-340234-0-check | check | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-344573-0-check | ot-rb-344573-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 5.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 4.7 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-230189-24961 | 230189 | route | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 8.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 7.7 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-3925050-21534 | 3925050 | deck | 1.1 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-4169512-10263 | 4169512 | deck | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 10.8 | last meaningful line 4.0 h ago (960/960 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | blissful_shtern | blissful_shtern | m8w | 0.8 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | distracted_antonelli | distracted_antonelli | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3027483 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.2 | overflow best 0.174 last 0.2964 rows 1176 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-589844 | kv3_pv_v1n | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (26246/26246 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 4.3 | overflow best 0.1918 last 0.1982 rows 6706 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (2691/2691 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | pg_new | 1.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | jovial_galileo | jovial_galileo | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | keen_taussig | keen_taussig | chk_new | 0.9 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | magical_allen | magical_allen | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | nostalgic_torvalds | nostalgic_torvalds | sta_in | 1.3 | last meaningful line 0.0 h ago (911/911 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | optimistic_hofstadter | optimistic_hofstadter | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-1549798-19250 | 1549798 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 5.6 | last meaningful line 1.6 h ago (37/37 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | otc-2031847-23767 | 2031847 | mdrc | 2.9 | last meaningful line 2.8 h ago (33/33 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-949787-3631 | 949787 | run8b | 0.7 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 4.2 | last meaningful line 0.3 h ago (85/86 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 4.1 | last meaningful line 0.1 h ago (123/124 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | wizardly_nash | wizardly_nash | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | distracted_turing | distracted_turing | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 1.6 | last meaningful line 0.2 h ago (368/369 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 8.1 | drt_violations best 95926 last 95926 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | merged_gds_drc | 11.0 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1035383-7428 | 1035383 | rr_2 | 0.2 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1072659-16380 | 1072659 | rr | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1098082-32508 | 1098082 | beol | 0.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | short_in | 11.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2798-7145 | 2798 | rr_1 | 1.1 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3015169-16862 | 3015169 | deck | 2.2 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3469084-25709 | 3469084 | gds | 1.7 | last meaningful line 1.5 h ago (12/12 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3912279-25855 | 3912279 | rr_1 | 1.4 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3914280-4480 | 3914280 | rr_1 | 1.4 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3996619-14184 | 3996619 | rr_1 | 1.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-4099968-7033 | 4099968 | rr_1 | 1.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-4100462-15637 | 4100462 | rr_1 | 1.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-932767-2177 | 932767 | rr | 0.2 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | silly_rosalind | silly_rosalind | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | unruffled_pasteur | unruffled_pasteur | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 72.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-297687-25145 | 297687 | deck | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3028129-20813 | 3028129 | deck | 2.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-3533503-17774 | 3533503 | short | 1.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-3592491-3122 | 3592491 | deck | 1.8 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 9.6 | last meaningful line 3.5 h ago (950/950 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-82009-10069 | 82009 | short | 0.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 12.5 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 12.5 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 5.8 | last meaningful line 5.8 h ago (4/4 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 5.8 | last meaningful line 5.8 h ago (4/4 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 170.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | abstract_exact | 20.0 | last meaningful line 0.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 21.1 | drt_violations best 492 last 492 rows 31 | before-window best 559, window best 492 | PROGRESS: drt_violations improved 12.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 18.6 | drt_violations best 191729 last 191729 rows 2 | before-window best 708968, window best 191729 | PROGRESS: drt_violations improved 73.0 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 11.5 | last meaningful line 0.4 h ago (65844/65844 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 4_2_tapbal_grt | 5.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 9.6 | repair_TNS best 537.96 last 537.96 rows 1987 | before-window best 28965, window best 537.96 | PROGRESS: repair_TNS improved 98.1 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 9.5 | repair_TNS best 154.12 last 154.12 rows 1972 | before-window best 24593.9, window best 154.12 | PROGRESS: repair_TNS improved 99.4 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 13.1 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 250298 < best completed total 462674 (in-ite |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 16.6 | drt_violations best 201 last 201 rows 10 | before-window best 214165, window best 201 | PROGRESS: drt_violations improved 99.9 % in window |  |
