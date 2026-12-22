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
## ITER-WATCH cycle 6 (08:40 UTC) DRT refresh
- lepw_mu pair m11 (allowed): still DRT it19 at 60% 5,006; log silent 68 min (< 3 h rule): RUNNING-OK, recheck.
- lepw_mu pinacc: it2 in progress, 10% 201,860 (it1 end 191,188): falling slowly. c1x_t6: it1 80% 90,176 (it0 226,404): falling. iq_C__t1: DRT iteration 0 running, peak 39.8 GB of 96 declared, no violation count yet. c1x_t7 comp m11: route log written just now, no iteration yet.
- Columns (DO_NOT_COUNT): armB11 it57 87,87,87 plateau by design; armV11 it60 81,81,81 plateau by design; armP11 it15 1244 -> 555 -> 210 falling; armW11 it11 3358 -> 3201 -> 2719 falling.
- Top-rules/bbox for t6, pinacc, iq: no iteration report yet (the first 5_route_drc.rpt-5 appears after 5 iterations).
- PLAN-GROWTH-3 (c1x t10, c3x_t1, kv512, lepe_mu): last post 19:05 PST, still idle at 00:40 PST: escalated to COORD (not in my live-lane id list).
## ITER-WATCH cycle 7 plan-lane table (00:41 PST)
| lane | newest 1222 post | gate units running (host, age) |
| PLAN-GROWTH-1 | 00:14 (PLAN-GROWTH-1-1222.md) | epyc13 oth-ubuntu-3349318-1797927270 (27 min, row_gate); t4i/t3i pipelines also on epyc14/epyc10 per post |
| PLAN-GROWTH-2 | none in 1222; PLAN-GROWTH-2-1221 20:31 | epyc13 oth-ubuntu-2115333-1797924371 (75 min, row_gate) |
| PLAN-GROWTH-3 | 00:22 | epyc14 oth-ubuntu-961145-1797921851 (117 min), oth-ubuntu-1074032-1797922471 (107 min), oth-ubuntu-2432735-1797928723 (3 min) |
| PLAN-GROWTH-4 | none in 1222; PLAN-GROWTH-4-1221 20:32 | epyc14 oth-ubuntu-2418118-1797928668 (4 min, row_gate) |
| S81-SVC-PLAN | 23:31 (S81-SVC-PLANROWS 23:45) | epyc9 oth-ubuntu-3314834-1797924692 (70 min), epyc13 oth-ubuntu-2223319-1797924558 (72 min, rs__t7 band row gate) |
Note: epyc8 shows two row_gate processes S81-LEAF-REG-RAD6-RD100/RD200 (oth-ubuntu-3086876-1796581442, oth-ubuntu-3086845-1796581442) at 1.35M s (15.6 days): not stopped; flagged to COORD as likely dead leftovers (exact-id stop needs COORD go).
## ITER-WATCH epyc8 row_gate leftover check (08:45 UTC) -- NOT STOPPED
Units oth-ubuntu-3086876-1796581442 (RD100, ot-heavy-exit pid 3086876, row_gate pid 3087306, python RSS 3.5 GB under bwrap pid 3276442/3508797) and oth-ubuntu-3086845-1796581442 (RD200, pid 3086845, row_gate 3087295, 3.5 GB pid 3312157/3755360). Started Sun Dec 6 18:24:02 (etimes 1,347,473 s), state S, 0.0% cpu, futex wait, utime+stime ticks constant over 10 s. Work dirs LEAF-REG/RAD6/RD100 and RD200: newest file 12-06 18:38 / 18:46 (> 24 h). Launched by LEAF-REG2 (posts/LEAF-REG.md:98, 12-06 11:30 PST); LEAF-REG not in LIVE-LANES, last post 12-07. Memory held ~7.1 GB RSS total (declared mem not read).
BLOCKER: both ids ARE referenced by a ledger row: FLEET-FIX KEEP-SWEEP of 12-22 00:17 PST (posts/FLEET-WATCH-1015.md:1405, "ALL KEEP-LISTED IDS (64)") lists oth-ubuntu-3086845-1796581442 and oth-ubuntu-3086876-1796581442. Per COORD's condition (no ledger row references them) the evidence is not clear: no stop issued.
Pre-note stop command if COORD/FLEET-FIX confirms and removes them from the KEEP list: ssh epyc8 (after ps): ot-run --cancel oth-ubuntu-3086876-1796581442 --reason dead-leftover; same for oth-ubuntu-3086845-1796581442; verify with ps that pids 3086876/3086845 trees are gone; expect ~7 GB released.
## ITER-WATCH epyc8 leftover stop (08:43 UTC, COORD GO)
Commands (on epyc8, exact ids, no pattern): `ot-run --cancel oth-ubuntu-3086876-1796581442` then `ot-run --cancel oth-ubuntu-3086845-1796581442` (signals.log 08:43:10 / 08:43:16 "no client"; ot-heavy-stop ran on the unit scopes).
Verify: `ps` finds no pid 3086876 / 3086845 / row_gate / LEAF-REG/RAD6 process on epyc8. Memory used on epyc8 went 64 GB -> 55 GB (about 9 GB released; 437 -> 447 GB free).
## ITER-WATCH cycle 8 (09:01 UTC) DRT refresh
lepw_mu pair m11 (allowed): it19 60% 5,006, log silent 89 min, container CPU busy (see report): RUNNING-OK. pinacc: it2 20% 190,844 (falling slowly). c1x_t6: it1 90% 77,391 (falling). iq_C__t1: DRT it0 20% 42,121, peak 39.8 GB / 96 declared, RUNNING-OK. c1x_t7: no iteration yet. Columns: armB11 it60 87 plateau by design, armV11 it60 81 plateau by design, armP11 it27 89 (was 1244, 555, 210) falling to plateau, armW11 it12 3201,2719,1314 falling. No new failures; table counts unchanged (38 open, net 836).
## ITER-WATCH changes 09:10 UTC (R100 round)
- STOPPED codex-svchi-dpl1 (oth-ubuntu-1729967-1797788991) and codex-svchi-dpl5 (oth-ubuntu-2174307-1797784217) on epyc10, COORD-authorized. Evidence: containers at 100% of one core (spinning, memory 13.2 / 12.9 GB of 32), newest kit log 12-21 14:15 / 18:37 UTC (19 h / 14.5 h old), DO_NOT_COUNT diagnostics; replacement M11-SVC-HI run-items rs__t1 runitem-svc_hi_dsdv_svc_rs__t1-fed3d0e6 and rs__t6 runitem-...-39ae8889 verified active on epyc14. Commands: `ot-run --cancel <unit>` for each exact unit id (ot-heavy-stop: 1 scope stopped each, pids 1728187 / 2171091 clients). ps afterwards: no pid 1729967 / 2174307 / dpl container; epyc10 used memory 365 -> 339 GB (26 GB released).
- kv3_hub_C (epyc10): re-read: NOT DRT. 5_route.sdc and 6_final.odb exist; stage 2 close (stage2_close.py unit oth-ubuntu-3572259-1797891295, 10.9 h) is running on the kit under run_kit_stage1.sh route; export not done. KV-HUBC told by COORD to export; confirm in 40 min.
- svc_hi rs__t3: no process on any host; M11-SVC-HI assigned. A gbind.sh bind on epyc14 (oth-ubuntu-2870756-1797930633) may be it.
- DUMP-REVERIFY: no process on any host; its newest post DUMP-REVERIFY-1221.md 12-21 18:06 PST.
- One-line state requests sent to CAND-RUNNER, S81-C1X-DEAD, PLAN-GROWTH-2, PLAN-GROWTH-4.
- Cycle rate now ~30 min, post only on change.
## ITER-WATCH 09:21 UTC (change only)
- lepw_mu pair m11: it19 now 80% 4,685 (was 60% 5,006), falling, allowed: RUNNING-OK.
- c1x_t6: it1 ended 57,590 (it0 226,404), it2 20% 54,989: falling. lepw pinacc it2 30% 174,179 (falling). iq_C__t1 DRT it0 40% 75,301 (it0 intermediate; the old run showed 42,121 at 20%, so more at 40% is expected; no regression readable yet).
- kv3_hub_C: DO_NOT_COUNT.released-1222 now in the kit dir (KV-HUBC released the marker); stage2_close unit oth-ubuntu-3572259-1797891295 still running (11.1 h); not exported, net still 836.
- GAP-UNITS 01:20 PST regenerated, header still 38.
## ITER-WATCH 09:50 UTC change
- NEW FAILURES (M11-SVC-HI reports): svc_hi rs__t5 (epyc13) and rs__t6_rs (epyc10) FAILED at kit generation: `KW_FAIL gen: KIT_RTL_CLOSURE ... REGION_GUIDE none: type ... has no placement_guides; no spec written` (plan of record 33aebeb712b4 carries no placement guides for either type; binds rc 0). Next iteration = a plan carrying placement guides. Owner M11-SVC-HI asked S81-SVC-PLAN (cc PLAN-GROWTH-2) for the gated plan path/sha/bind dir; no plan edit by M11-SVC-HI. Next check: S81-SVC-PLAN answer within 40 min, else escalate to COORD.
- Other 7 svc_hi place runs unchanged; rs__t3 bind passed (rc 0), place run on epyc10 not yet started; rs__t5_att outcome unknown.
## ITER-WATCH 10:00 UTC correction
rs__t5 (epyc13) and rs__t6_rs (epyc10) gen failure cause CORRECTED by M11-SVC-HI from result.json: not missing placement_guides (that line is informational, rc 0, region_guide.py:435) but "N explicit FT site(s) overlap final macro placement": rs__t5 364 sites (e.g. ft0,2,0 at (349.92,2180.25) inside u_hrow of g_r[3].g_h[1]); rs__t6_rs 8 sites (e.g. ft7,1,27 at (60.48,1212.84) inside u_hrow of g_r[3].g_h[0]), on plan of record 33aebeb712b4. Fix = plan (feedthrough site or hrow placement), not spec. M11-SVC-HI asked S81-SVC-PLAN for a feedthrough-clean plan; escalate at ~10:30Z if no answer.
## ITER-WATCH 09:55 UTC change
- Owners recorded (PLAN-GROWTH-4, rs__t4 nudged plan 2c088e47cacae254): epyc9 oth-ubuntu-839470-1797930882 (gatez_nudged_t4prv2, probe x 16632.0, 33 min); epyc10 oth-ubuntu-779687-1797930894 (gatez_nudged_t4cxv2, interior twin, 33 min).
- gate_ft_both (rs__t5 + rs__t6_rs feedthrough plan, S81-SVC-PLAN): NOT YET RUNNING on epyc8/9/10/13/14 by ps at 09:55Z (epyc13 shows only 173545 PLAN-GROWTH-2, 3349318 PLAN-GROWTH-1, 2223319 rs__t7 band row; epyc8 none). S81-SVC-PLAN said "launching now" at ~09:50; recheck next cycle.
