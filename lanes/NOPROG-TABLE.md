# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 15:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'NO-DATA': 7, 'YOUNG': 15, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 81.7 | last meaningful line 28.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 28.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | - | 11.4 |  | NO-DATA: no log found |  |
| epyc13 | hungry_shannon | hungry_shannon | chk_in | 3.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 189.2 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 188.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3270406-26073 | 3270406 | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | cranky_hertz | cranky_hertz | ir_in | 0.3 | last meaningful line 0.1 h ago (884/884 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | pg_new | 0.8 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | reverent_banach | reverent_banach | - | 8.2 |  | NO-DATA: no log found |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | m8w | 12.5 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | ot-rb-3028050-2-check_digest | ot-rb-3028050-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | abstract_exact | 32.1 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 91.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 2.0 |  | NO-DATA: no log found |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 189.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1147951-6266 | 1147951 | m8w | 5.6 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 5.5 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1411845-29028 | 1411845 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2219086-26445 | 2219086 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | otc-2297257-25321 | 2297257 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | otc-779388-17907 | 779388 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | sta_new | 15.5 | last meaningful line 6.8 h ago (102/102 lines) | PROGRESS: computing (2 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 18.6 | repair_TNS best 988057 last 988057 rows 13618 | before-window best 1.36616e+06, window best 988057 | PROGRESS: repair_TNS improved 27.7 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 13.4 | drt_violations best 492474 last 492474 rows 1 | before-window best 492474, window best 492474 | PROGRESS: drt_violations: active iteration at 198413 < best completed total 492474 (in-ite |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 23.2 | last meaningful line 2.0 h ago (137/138 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 29.4 | drt_violations best 820 last 820 rows 30 | before-window best 867, window best 820 | PROGRESS: drt_violations improved 5.4 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 16.2 | drt_violations best 27210 last 27210 rows 3 | before-window best 260378, window best 27210 | PROGRESS: drt_violations improved 89.5 % in window |  |
| intel3 | otc-2696382-3699 | 2696382 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2704837-15350 | 2704837 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
