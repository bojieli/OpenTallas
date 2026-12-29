# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 83, 'NO-DATA': 7, 'PROGRESS': 11}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 66.9 | last meaningful line 26.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 14.6 | drt_violations best 1198 last 1198 rows 16 | before-window best 1719, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 29.9 | drt_violations best 2349 last 4038 rows 20 | before-window best 3386, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 45.2 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.7 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 2.3 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 2.8 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | ot-rb-1515976-0-check | ot-rb-1515976-0-check | check | 0.0 | last meaningful line 0.0 h ago (5556/5556 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-619825-0-check | ot-rb-619825-0-check | check | 0.8 | last meaningful line 0.1 h ago (240426/240426 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 4.1 | overflow best 0.1777 last 0.4601 rows 1087 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (60837/60837 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | intelligent_borg | intelligent_borg | sta_new | 0.1 | last meaningful line 0.0 h ago (899/899 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 174.4 |  | NO-DATA: no log found |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-1649694-21017 | 1649694 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1707138-2898 | 1707138 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 15.2 | last meaningful line 5.5 h ago (958/958 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 1.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (11/11 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (11/11 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | tender_gates | tender_gates | chk_plant | 0.1 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | vigorous_herschel | vigorous_herschel | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.9 | overflow best 0.1959 last 0.7872 rows 270 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8677 last 0.8677 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3834492 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 3.3 | last meaningful line 0.5 h ago (897/897 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | m8w | 5.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | chk_plant | 3.5 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 3.5 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-3611896-6359 | 3611896 | s01 | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3632518-3024 | 3632518 | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3715643-7087 | 3715643 | rr | 0.3 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3748935-286 | 3748935 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3967504-1023 | 3967504 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | pg_new | 1.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | clever_kepler | clever_kepler | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | abstract_exact | 5.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | hat_gate_before_FF | 9.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-1835000-0-check | ot-rb-1835000-0-check | check | 0.2 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1699570-4478 | 1699570 | rr | 0.3 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1746202-1568 | 1746202 | chk_new | 0.3 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1771011-32068 | 1771011 | gds | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1777769-10276 | 1777769 | deck | 0.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1793005-14457 | 1793005 | rr | 0.2 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1813860-12675 | 1813860 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1825424-21034 | 1825424 | rr | 0.2 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1970658-28632 | 1970658 | gds | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1978210-1825 | 1978210 | decl | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.4 | overflow best 0.5902 last 0.9621 rows 144 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (2298/2298 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 76.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3072480-0-check | ot-rb-3072480-0-check | check | 1.7 | last meaningful line 0.2 h ago (338/338 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | p_in | 0.3 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-202155-27196 | 202155 | obs | 0.2 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 2.3 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 1.9 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-3219972-22887 | 3219972 | short | 1.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3680063-13713 | 3680063 | short | 1.0 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | p_in | 0.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 16.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 16.7 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | merged_gds_drc | 20.9 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 1.4 | last meaningful line 0.5 h ago (2545/2546 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 174.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 25.4 | drt_violations best 457 last 1122 rows 35 | before-window best 496, window best 457 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 3.9 | repair_TNS best 8.48961e+06 last 8.48961e+06 rows 1617 | before-window best 9.82558e+06, window best 8.48961e+06 | PROGRESS: repair_TNS improved 13.6 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 9.9 | last meaningful line 1.9 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 8.5 | last meaningful line 0.5 h ago (101/102 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 12.3 | drt_violations best 40 last 40 rows 9 | before-window best 95926, window best 40 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 13.9 | repair_TNS best 0 last 0 rows 258 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 13.7 | repair_TNS best 0 last 0 rows 229 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 17.3 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 6.3 | last meaningful line 6.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 10.0 | last meaningful line 10.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.01 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 10.0 | last meaningful line 10.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.01 h < 12 h: silence is not a stall while the CPU  |  |
