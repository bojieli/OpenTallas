# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 69, 'NO-DATA': 13, 'PROGRESS': 5}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 61.2 | last meaningful line 26.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 8.9 | drt_violations best 1589 last 1589 rows 13 | before-window best 214173, window best 1589 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 24.2 | drt_violations best 2821 last 2821 rows 16 | before-window best 14897, window best 2821 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 39.4 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | NO-PROGRESS: drt_violations best 8111 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | ot-rb-1525861-0-check | ot-rb-1525861-0-check | check | 0.7 | last meaningful line 0.1 h ago (240424/240424 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1218648-20432 | 1218648 | deck | 0.9 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1302294-22244 | 1302294 | deck | 0.9 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 9.7 | last meaningful line 2.2 h ago (958/958 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-2139922-29159 | 2139922 | route | 0.1 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2220347-58 | 2220347 | plan6 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-3310779-29772 | 3310779 | sta_new | 8.8 | last meaningful line 1.7 h ago (952/952 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | stage1 | 18.5 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_5_place_dp | 5.3 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_5_place_dp | 15.4 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (1602/1602 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | interesting_colden | interesting_colden | chk_in | 0.4 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 168.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2341279-0-check | ot-rb-2341279-0-check | check | 0.6 | last meaningful line 0.1 h ago (176682/176682 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | ot-rb-2753668-1-check_digest | ot-rb-2753668-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2811314-0-check | ot-rb-2811314-0-check | check | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2835644-22910 | 2835644 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2890701-26511 | 2890701 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 9.7 | last meaningful line 1.5 h ago (976/976 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2986426-13418 | 2986426 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2994438-18343 | 2994438 | plan4 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-3000816-26064 | 3000816 | beol_new | 0.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3002590-4002 | 3002590 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_in | 9.4 | last meaningful line 0.0 h ago (912/912 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 4.9 |  | NO-DATA: no log found |  |
| epyc13 | silly_bose | silly_bose | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | tender_proskuriakova | tender_proskuriakova | sta_in | 0.7 | last meaningful line 0.0 h ago (904/904 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | compassionate_khayyam | compassionate_khayyam | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | condescending_banzai | condescending_banzai | pg_in | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | cool_wozniak | cool_wozniak | chk_new | 1.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | distracted_antonelli | distracted_antonelli | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3027483 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_5_place_dp | 4.5 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.8 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2410397 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 3.7 | last meaningful line 0.7 h ago (1798/1799 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 3.5 | last meaningful line 1.8 h ago (1543/1543 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | elastic_tu | elastic_tu | ir_in | 0.3 | last meaningful line 0.0 h ago (896/896 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | friendly_kirch | friendly_kirch | chk_new | 0.7 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | jovial_galileo | jovial_galileo | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | ot-rb-3837604-0-check | ot-rb-3837604-0-check | check | 0.2 | last meaningful line 0.1 h ago (118770/118770 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 4.1 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | otc-2031847-23767 | 2031847 | mdrc | 1.4 | last meaningful line 1.3 h ago (33/33 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3499419-31370 | 3499419 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 2.7 | last meaningful line 0.2 h ago (73/74 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 2.6 | last meaningful line 0.1 h ago (97/98 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 0.1 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 6.6 | drt_violations best 95926 last 95926 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | abstract_exact | 9.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.7 | repair_Violations best 9641 last 9641 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-17246-16861 | 17246 | beol_in | 10.1 | last meaningful line -0.0 h ago (2024/2024 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3015169-16862 | 3015169 | deck | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3469084-25709 | 3469084 | gds | 0.2 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3667267-13183 | 3667267 | route | 0.0 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3441829_short_8b985ed125 | so_3441829_short_8b985ed125 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | unruffled_pasteur | unruffled_pasteur | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 8.0 | repair_TNS best 154.12 last 154.12 rows 1507 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 70.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 2.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2800947-27934 | 2800947 | deck | 1.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3028129-20813 | 3028129 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3533503-17774 | 3533503 | short | 0.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3592491-3122 | 3592491 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 8.1 | last meaningful line 2.0 h ago (950/950 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 11.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 11.0 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 4.3 | last meaningful line 4.3 h ago (4/4 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 4.3 | last meaningful line 4.3 h ago (4/4 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 15.1 | drt_violations best 214165 last 214165 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 168.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 19.6 | drt_violations best 496 last 496 rows 30 | before-window best 577, window best 496 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-2838545 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 8.1 | repair_TNS best 537.96 last 537.96 rows 1526 | before-window best 82642.6, window best 537.96 | PROGRESS: repair_TNS improved 99.3 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 11.6 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 334305 < best completed total 462674 (in-ite |  |
