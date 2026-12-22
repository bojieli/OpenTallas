## ITER-WATCH cycle 1 (2026-12-22 ~07:55 UTC; evidence: docker ps on 8 hosts, GAP-UNITS 23:20 PST, M11-CENSUS-1222)
Counts of the 38 open units: RUNNING-OK 14 (kv3_hub_C; c1x t3,t6,t7,t9; lepw_mu; svc_lo rs t2,t3,t4,t5,t6; rs_w__t1), STALLED 3 (svc_hi rs__t1 and rs__t6 = Codex dpl1/dpl5 diagnostics on epyc10, left alone; kv3_pv_v3 held 22h), DEAD 20, NO-RUN 1 (svc_lo rs__t7).
| unit | state | cause | action | owner | next check |
| dsdv_slice_iq_C__t1 | DEAD, no owner run | GRT 770 passed; DRT stalled (50,409 viol at 30%, 6h25m), make Error 241 after 12h24m | assigned relaunch of route from finished GRT with M11 recipe | S81-OVFSTOP-10 a2fa52a98aeb34fd3 | next cycle: container id |
| dsdv_slice_c1x_C__t7 | RUNNING place, M9 only | no M11 arm | asked for M11 arm | S81-OVFSTOP-10 | next cycle |
| svc_hi pvso_t1_rs, pvso_t2, pvso_t2_rs, rs__t3, rs__t4_att, rs__t5, rs__t5_att, rs__t6_rs | DEAD | GRT overflow stop / recovery wns / HPWL fail; fix class growth+M11, not resume | asked owner for unit+container per unit | M11-SVC-HI ac20a2d3c783a7780 (post file still 0 bytes) | next cycle |
| kv3_pv_v1n | DEAD | M11 GRT 1,112 it10 overflow stop | asked for next attempt | KV-PV-REBUILD a6657b6506353f109 | next cycle |
| kv3_pv_v3 | STALLED | hold container kvpvr-hold-v3reband-copy 22h idle | same ask | KV-PV-REBUILD | next cycle |
| c1x t4,t5,t8,t10; c3x_t1; kv512; lepe_mu; svc_hi rs__t5 growth | DEAD | overflow stop, fix = plan growth (widen-channel/spread-rows) | WAITING-ON-LANE: plan gates in progress (rs__t4 gate on epyc9, t5 NOT-READY at G0 needs die-row shift pass) | PLAN-GROWTH-2/3/4, S81-SVC-PLAN | next cycle |
| ot_s81sl_kv_leaf__t2 | DEAD (synth done, 'Nothing to be done') | no live owner (S81-LEAF-OVF last post 12-18) | NO-RUN: needs lane; flagged to COORD | none | next cycle |
| svc_lo rs__t7 | NO-RUN | no kit, 4.99M-instance floorplan repair skipped, no owner | flagged to COORD | none | next cycle |
| svc_lo rs__t1 | DEAD | OT_CLAND no legal site in reserved band | WAITING-ON-LANE | CLOSURE-SVC-LO | next cycle |
| col_h10 cl574, cl911 | DEAD record, merged-DRC fail | not a routing issue | none | columns lane | - |
Launched by ITER-WATCH itself: none (all DEAD units need plan growth or lane-owned kits; no healthy job touched).
### cycle 1 addendum (owner replies)
- c1x_t7: owned by S81-OVFSTOP-10; M11 composite kit rebuilt, arm row dry running on epyc14 (t7comp_m11). No action from ITER-WATCH.
- iq_C__t1: S81-OVFSTOP-10 declines (not assigned; S81-C1X-DEAD lists it, waiting on a PLAN-GROWTH plan). My "non-convergence" reading was wrong (30% is progress inside one DRT iteration); Error 241 after 12h24m needs an OOM/kill check. Escalated to COORD for an owner.
- M11-SVC-HI owns only pvso_t1_rs (probe dpkit 3770383 epyc7, DO_NOT_COUNT; strict bind running), pvso_t2_rs, rs__t1, rs__t6 (binds done, specs being written) and rs__t7. NOT its: pvso_t2 (S81-OVFSTOP-10), rs__t3 (CLOSURE-SVC-LO), rs__t4_att, rs__t5, rs__t5_att, rs__t6_rs: owner = PLAN-GROWTH-2 / S81-SVC-PLAN, unconfirmed.
## ITER-WATCH cycle 2 (2026-12-22 ~08:20 UTC)
- LAUNCHED dsdv_slice_iq_C__t1 route resume from finished GRT (770): epyc14, container dpkit-dsdv_slice_iq_C__t1-1851872, ot-run unit oth-ubuntu-1851706-1797926287, kit ITER-WATCH/iq_route/gen/dsdv_slice_iq_C__t1 (copy of CLOSURE-DSDV-A/iq_ins, 5_1_grt.odb sha 6d3e4d46b342 equal source), M11, declared 96 GB / 12 threads (prior DRT peak 55.9 GB), canary 0.3 s, OT_AUTO_EXPORT=0, DO_NOT_COUNT marker kept (countable row needs COUNT-AUDIT dry diff). Prior failure: make Error 241 after 12h24m on intel2, probable earlyoom kill (intel2 kills 12-19 21:30-22:30 PST), unproven.
- kv3_pv_v3 hold container stopped by KV-PV-REBUILD by exact id 07:50Z (decision made).
- KV-DIE-NOTE-TAP-LEG-REACH: KV-PV-REBUILD declined; KV-DIE-LANE not in LIVE-LANES: needs new lane (COORD).
- PLAN-GROWTH-1 (c1x_t4): no post since 18:38 PST, no t4g/t4i process: escalated to COORD.
- Next check: iq route progress (DRT log) in 20 min.
## ITER-WATCH cycle 3 DRT-RESIDUAL TRIAGE (2026-12-22 ~09:00 UTC; source: run_route.log of each container kit; DRT logs, not reports, for the live runs)
| run | host / unit | stage | GRT total | DRT violations (last 5) | trend | top rules / hotspot | mem peak vs declared | lever |
| lepw_mu_C__t1 pair m11 | intel3 dpkit-...-3598862 (S81-OVFSTOP-10) | DRT it19 (60%: 5,006) | 587 | it14 1711, it15 1691, it16 1652, it17 10,585, it18 5,163 | PLATEAU at ~1.7k for it13-16 then a jump (rising / unstable); not falling | it15 rpt (5_route_drc.rpt-15): Lef58EolKeepOut 486, Short 466, Min* 268, Metal* 260, Lef58SpacingEndOfLine 117; bbox not extracted | 56.2 GB / 88 GB | (b): plateau; stop only with COORD allow; residual-net rip-only reroute with obstructions (p6A) or pin-access variant |
| lepw_mu_C__t1 pinacc | intel3 dpkit-...-2168492 (S81-OVFSTOP-10) | DRT it1 (100%: 191,188) | 587 | it0 238,878, it1 191,188 | falling | not yet | 54.4 GB / 88 GB | (a) let run |
| c1x_t6 | epyc9 dpkit-...-4022931 (S81-OVFSTOP-10) | DRT it1 (70%: 109,550) | 530 | it0 226,404, it1 in progress | falling | not yet | 58.2 GB / 78-88 GB | (a) let run |
| iq_C__t1 | epyc14 dpkit-...-1851872 (ITER-WATCH) | DRT just started (run_route.log empty yet) | 770 | none | n/a | n/a | declared 96 GB | (a); first iterations of the old run: it0 30% 50,409 (not an iteration total) |
| c1x_t7 comp m11 | epyc14? exact-sole dpkit-...-1641412 (S81-OVFSTOP-10) | route started, log empty | not read | none | n/a | n/a | - | wait |
| armB11/V11/P11/W11 (columns) | epyc9/epyc7/epyc9/intel3 s81columns1221_arm*_drt (S81-COLUMNS-1221) | NOT READ: kit layout differs (no run_route.log under the mount) | not read | not read | unknown | unknown | decl 42 GB | read next cycle with the lane's own path |
Escalations: lepw_mu pair m11 = plateau then jump (rising at it17-18).
## ITER-WATCH cycle 3b (columns rows + plateau flag)
- lepw_mu_C__t1 pair m11: FLAGGED by NOPROG.tsv as PLATEAU ("DRT rising at 5163 violations over the last 3 iterations"). Rule noprog_watchdog.py:2469 DRT_RISE = 3.0x best for the last 2 iterations: best 1652 (it16), it17 10,585 = 6.4x, it18 5,163 = 3.1x, both over 3.0x. The table is advisory; the separate noprog watchdog / FLEET-WATCH cancel path (CANCEL-DESIGN-FAIL, as on t6_route) can cancel it. No PLATEAU-ALLOW.json in the kit and no PLATEAU-ACT.tsv row yet. Exact id for an allow line: unit oth-ubuntu-3593837-1797838326, host intel3, container dpkit-dsdv_slice_lepw_mu_C__t1-3598862, kit S81-OVFSTOP-10/lepw_pair/m11/gen/dsdv_slice_lepw_mu_C__t1. it19 is at 60% with 5,006 (3.03x best): falling slowly, still above 3.0x.
- Column arms (DO_NOT_COUNT method proofs, out/route.log, GRT 0/0/0 overflow): armB11 epyc9 oth-ubuntu-513401-1797906627 it25 87,87,100,87,87 plateau by design, peak 15.8 GB; armP11 epyc9 oth-ubuntu-590075-1797906964 it13 1618,1618,100,1244,1244 falling, 15.3 GB; armV11 epyc7 oth-ubuntu-3075562-1797906696 it57 81,81,100,81,81 plateau by design, 26.1 GB; armW11 intel3 oth-ubuntu-2051444-1797906650 it10 3358,3358,100,3201,3201 falling slowly, 15.9 GB.
## ITER-WATCH cycle 5 (2026-12-22 ~00:25 PST / 08:25 UTC)
Recount GAP-UNITS 00:20 PST: 38 open units (RUNNING 19, DEAD 19 in the table; table is stale on M11-SVC-HI place runs and on iq_C__t1 which now runs). Real running = 19 + iq_C__t1 + 9 svc_hi place runs launched by M11-SVC-HI (07:55-08:20Z).
- lepw_mu pair m11 (oth-ubuntu-3593837-1797838326): ALLOWED (PLATEAU-ALLOW-REFS, sha b2415e3cb342, expires 12-23T07:14Z). STALLED only if log silent > 3 h with idle CPU. Log mtime ~55 min.
| unit | state | owner | last action |
| svc_hi pvso_entry__t1_rs | RUNNING probe (epyc7 3770383, DO_NOT_COUNT) + countable arm place run epyc14 runitem-...-ad56bd2f | M11-SVC-HI | 00:04 PST |
| svc_hi pvso_entry__t2, rs__t5, rs__t5_att | place runs launched epyc13 (runitem a2cd5458, 44316d2f, b33928f4) | M11-SVC-HI | 00:20 |
| svc_hi rs__t6_rs, rs__t4_att | place runs launched epyc10 (03e2ee44, ...) | M11-SVC-HI | 00:20 |
| svc_hi pvso_entry__t2_rs, rs__t1, rs__t6 | place runs launched epyc14 (6acd9ada, fed3d0e6, 39ae8889) | M11-SVC-HI | 00:04 |
| iq_C__t1 | RUNNING DRT setup, epyc14 dpkit-...-1851872 | ITER-WATCH (+ growth plan iq1i by PLAN-GROWTH-1) | 00:19 |
| c1x t4 | plan pipeline + gate t4i running epyc14 | PLAN-GROWTH-1 | post 00:14 |
| c1x t5, t8, t9 | edge cuts blocked (exact_bank_blocked), interior cuts not priced | PLAN-GROWTH-1 / S81-SVC-PLAN | 00:14 |
| c1x t10, c3x_t1, kv512, lepe_mu | DEAD, specs only, not priced | PLAN-GROWTH-3 | last post 19:05 PST: IDLE 5 h 20 min -> escalate |
| kv3_pv_v3 | DEAD, a3 arm waits PR #636 + verified plan | KV-PV-REBUILD | 00:12 |
| rs__t3 svc_lo | RUNNING M11-T3 epyc8 closure-svc-lo-m11-M11-T3 | CLOSURE-SVC-LO | post 22:43 (run alive) |
| svc_lo rs__t1 (OT_CLAND) | DEAD no run | CLOSURE-SVC-LO + S81-SVC-PLAN band row | 22:43 / 23:31 |
| svc_lo rs__t7 | NO-RUN, waits band plan | M11-SVC-HI | 00:04 |
| ot_s81sl_kv_leaf__t2 | DEAD, fork + gate | S81-OVFSTOP-10 | 00:14 |
