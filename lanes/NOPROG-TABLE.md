# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-25 18:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'NO-DATA': 4, 'YOUNG': 1, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | kvleaf-lt | kvleaf-lt | net | 16.7 | last meaningful line 16.5 h ago (509/509 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (KVLEAF decides; never a |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-3557065 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 7.4 | repair_Viol best 83877 last 83877 rows 89 | before-window best 83877, window best 83877 | NO-PROGRESS: repair_Viol best 83877 vs 83877 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PHY-BRIDGE decides; nev |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 95.9 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 95.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-2122971 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 8.0 | repair_TNS best 281799 last 281799 rows 500 | YOUNG: current repair table younger than 2 h |  |
| epyc9 | qcrb-gl-2025152 | qcrb-gl | - | 5.8 |  | NO-DATA: no log found |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 95.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t6-987487 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.7 | last meaningful line 0.0 h ago (541/541 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_iq_C__t1-221249 | dsdv_slice_iq_C__t1 | 4_1_cts | 6.2 | last meaningful line 0.3 h ago (16048/16048 lines) | PROGRESS: log still growing |  |
