# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 19:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 83, 'NO-DATA': 10, 'PROGRESS': 6}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 61.4 | last meaningful line 26.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 9.1 | drt_violations best 1589 last 1589 rows 13 | before-window best 214173, window best 1589 | R5 iteration 10 report: 1820  | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 24.4 | drt_violations best 2821 last 2821 rows 16 | before-window best 13266, window best 2821 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 39.7 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | NO-PROGRESS: drt_violations best 8111 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | ot-rb-1525861-0-check | ot-rb-1525861-0-check | check | 0.9 | last meaningful line 0.1 h ago (240428/240428 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | ot-rb-2495824-0-check | ot-rb-2495824-0-check | check | 0.1 | last meaningful line 0.0 h ago (5569/5569 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2560404-0-check | ot-rb-2560404-0-check | check | 0.0 | last meaningful line 0.0 h ago (11658/11658 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 9.9 | last meaningful line 2.5 h ago (958/958 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-2413296-26604 | 2413296 | deck | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | chk_plant | 9.0 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | blissful_gates | blissful_gates | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-3279884 | dsdv_slice_c1x_C__t5 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 3_5_place_dp | 5.5 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | postplace_setup | 15.7 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.3 | last meaningful line 0.8 h ago (1602/1602 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | epic_jemison | epic_jemison | pg_in | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | interesting_colden | interesting_colden | chk_new | 0.7 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 168.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2341279-0-check | ot-rb-2341279-0-check | check | 0.9 | last meaningful line 0.0 h ago (176690/176690 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | ot-rb-3277849-0-check | ot-rb-3277849-0-check | check | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 10.0 | last meaningful line 1.8 h ago (976/976 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-3023561-28643 | 3023561 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3026366-25640 | 3026366 | plan2 | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3063084-20236 | 3063084 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3064880-804 | 3064880 | obs | 0.2 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3177619-27907 | 3177619 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 9.7 | last meaningful line 0.1 h ago (958/958 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 5.1 |  | NO-DATA: no log found |  |
| epyc13 | silly_bose | silly_bose | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | compassionate_khayyam | compassionate_khayyam | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | distracted_antonelli | distracted_antonelli | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3027483 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1356792 | kv3_pv_v1n | 3_5_place_dp | 4.7 | last meaningful line 0.2 h ago (168/168 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-3779018 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 3.0 | overflow best 0.6404 last 0.7941 rows 803 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (1582/1592 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | elastic_tu | elastic_tu | m8w | 0.6 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | friendly_kirch | friendly_kirch | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | goofy_greider | goofy_greider | pg_in | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | jovial_galileo | jovial_galileo | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | nostalgic_torvalds | nostalgic_torvalds | ir_in | 0.1 | last meaningful line 0.0 h ago (885/885 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | optimistic_hofstadter | optimistic_hofstadter | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-105799-21653 | 105799 | run8 | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 4.4 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | otc-2031847-23767 | 2031847 | mdrc | 1.7 | last meaningful line 1.5 h ago (33/33 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3499419-31370 | 3499419 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-99606-12051 | 99606 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-2692393-109147 | ppr-dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (1582/1592 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 3.0 | last meaningful line 0.3 h ago (75/76 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 2.8 | last meaningful line 0.1 h ago (101/102 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | wizardly_nash | wizardly_nash | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | distracted_turing | distracted_turing | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 0.4 | last meaningful line 0.1 h ago (354/355 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 6.8 | drt_violations best 95926 last 95926 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 4_2_tapbal_grt | 4.1 | last meaningful line 0.0 h ago (64/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | abstract_exact | 9.7 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | short_new | 10.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3015169-16862 | 3015169 | deck | 0.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3469084-25709 | 3469084 | gds | 0.4 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3667267-13183 | 3667267 | route | 0.3 | last meaningful line 0.0 h ago (484/484 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3911129-16863 | 3911129 | rr_1 | 0.1 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3912279-25855 | 3912279 | rr_1 | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3914280-4480 | 3914280 | rr_1 | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3996619-14184 | 3996619 | rr_1 | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-4018282-15163 | 4018282 | rr_1 | 0.0 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | silly_rosalind | silly_rosalind | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | unruffled_pasteur | unruffled_pasteur | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 70.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3948054-0-check | ot-rb-3948054-0-check | check | 0.1 | last meaningful line 0.0 h ago (11296/11296 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2009470-31925 | 2009470 | short | 2.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3028129-20813 | 3028129 | deck | 1.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3533503-17774 | 3533503 | short | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3592491-3122 | 3592491 | deck | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 8.4 | last meaningful line 2.2 h ago (950/950 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 11.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 11.2 |  | NO-DATA: empty log |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 4.5 | last meaningful line 4.5 h ago (4/4 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 4.5 | last meaningful line 4.5 h ago (4/4 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 15.4 | drt_violations best 45020 last 45020 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 168.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | abstract_exact | 18.8 | last meaningful line 0.3 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 19.9 | drt_violations best 496 last 496 rows 30 | before-window best 577, window best 496 | PROGRESS: drt_violations improved 14.0 % in window |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6-3817696 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.9 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 8.4 | repair_TNS best 537.96 last 537.96 rows 1604 | before-window best 82642.6, window best 537.96 | PROGRESS: repair_TNS improved 99.3 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 8.2 | repair_TNS best 154.12 last 154.12 rows 1582 | before-window best 64307.7, window best 154.12 | PROGRESS: repair_TNS improved 99.8 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 11.8 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 334305 < best completed total 462674 (in-ite |  |
