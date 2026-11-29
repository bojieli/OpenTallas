# FABLE-INFRA-GAPS: flow-infrastructure gaps against commercial practice

Written 2026-11-29 about 01:10 PST. Read-only review: nothing launched, posted or committed.

Scope: flow infrastructure only. Not repeated here: the physical-design tooling roadmap (FABLE-TOOLING: stage balancer, tap assignment, reset tree, OpenROAD patches, wire pipelining, multi-VT) and guidance-driven LEC (TOOL-LECGUIDE).

COORD correction applied: "evidence lost with terminated hosts" is not a gap, because signed-off records are archived on AGIdock. The epyc11/12 loss was unsigned intermediate work. It appears below only as a re-run cost under host and data locality (G10).

## 0. Verdict

1. **Most of the parts already exist; they are not joined up.** We have three content-addressed stores (`ot_store.py`, `kit_store.py`, `signed_store.py`), a content-hash build graph (`build_graph.py`, used by `ot_build.py` for the bind stage only), stage resume (`kit_resume.py`), a post-route ECO loop (`eco_loop.py`), per-layer RC calibration (`rc_calib.py`) and an ILM die STA (`die_sta.py`). The gap to commercial practice is that each covers one stage or one lane, and the default path still copies whole trees, polls, and reads text.
2. **Three infrastructure gaps cost the most tonight:** whole-tree forks with no action cache (G1), a polling scheduler that leaves two thirds of the cores idle (G2), and an unqualified moving runtime (G3). Each produced deaths or idle hours tonight with numbers below.
3. **Two verdict gaps mislabel designs:** place-stage proxies used as verdicts (G4) and an uncalibrated placement wire model (G6). Tonight they turned 83 KV "BAD" into 5 BAD and 78 UNSURE once CTS data was read.
4. Recommended now, in parallel: six build lanes (section 4), each with a pilot and an acceptance test. Three more follow when the first six report.

## 1. Evidence base

Read on intel2 `~/coord` between 00:35 and 01:05 PST: `lanes/FABLE-FLOW-2250.md`, the P-* rows of `lanes/CLASSES.tsv`, posts of COORD (last 45 kB), FLEET-OPS-R5 (last 30 kB), SHARED-CODE (all), the five REVIEW-NOW lanes (tails), PILOT-TOOLPLACE, PROP-LANDREACH, TOOL-STAGEBAL, FLOW-CANARY-R3, and `autopilot/log.txt` (last 60,000 lines; counts "since 19:00" use the last 40,000). Tool headers were read from `rt/current` = `c8eef3809ec7` on the hub.

Not done: no kit log was opened; no host disk was walked; the fork log on the build hosts could not be read (path differs), so fork volume is taken from lane posts. I did not trace how block-level IO delays are written into each kit's SDC.

### 1.1 Numbers measured by me tonight

| What | Value | Source |
|---|---|---|
| Autopilot tick duration, 20:42 to 00:30 | 962, 955, 999, 973, 947, 936, 806, 720, 1404, 1325, 589, 895, 607, 606 s | `TICK-TIMES` lines |
| Tick duration before the outage (05:40 to 11:11) | 619 to 768 s | same |
| Timer | `OnUnitInactiveSec=120`, `Type=oneshot`, `TimeoutStartSec` 900, now 1500 by drop-in | `systemctl cat` on the hub |
| Ticks killed by the timeout | 56 `TICK-KILLED` lines against 1,033 `TICK-TIMES` lines in the window (starts 11-21) | journal |
| Fleet use at 00:26 | 421 of 624 cores idle (33 % used); threads committed 2,028 (325 %); 48 rows not launching (20 WAIT-FORM, 17 WAIT-VISUAL, 6 SKIP-HELD) | `UNDER-USE` line |
| Wave launches since 19:00 | 128: none 19:00 to 22:00, 7 in the 22:00 hour, 114 in the 23:00 hour, 7 after midnight | `KIT-WAVE LAUNCH` |
| Plan-visual waits since 19:00 | 297 lines over 149 distinct types (166 "missing fresh verdict", 131 "BAD fresh verdict") | `WAIT-PLAN-VISUAL` |
| Job deaths since 19:00 (all lanes) | 116 | `DIED` posts |
| Deaths by cause | 24 NOT-RUN missing input or dir; 13 DESIGN-FAIL "no cause line"; 13 DESIGN-FAIL whose cause text is a WARN advisory line; 12 NO-PATTERN; 7 CHECKER-RC with `stage_check PASS`; 7 SETUP; 6 STATE-NOT-DEATH; 5 TOOL-TRACEBACK; 4 TEST-FAIL; 3 INFRA-FAIL (`HH` not defined); 3 RUNTIME-INPUT-MISSING | same posts |
| Front-end stage wall time (successful runs since 19:00) | kit_rtl 49 runs, mean 389 s; gen 35, 712 s; gen_lint 18, 341 s; kit_topology 12, 296 s; preflight 9, 446 s. Sum of means 2,184 s (36 min) before any P&R; 16.0 h in total | `DONE` posts |
| `ot-push-main` since 19:00 | 98 pushes, mean 176 s, max 1,291 s, 15 failed, 4.8 h of lane wall time | same posts |
| Signed count | 608 any, flat from 11-28 17:05 to 11-29 00:05; current 485, then 479, then 483 | `SIGN-RATE.tsv` |
| AUTO-ECO candidates | 139: 85 WAIT (no countable record yet), 38 SKIP because the record is on a retired host, 3 routed to a lane | `AUTO-ECO` line 00:28 |
| Disk at 01:00 | epyc8 89 % (819 GB free), intel1 84 % (562 GB), epyc7 90 % (759 GB) | `df` |

### 1.2 Taken from lane posts (not re-measured)

- Forks: 325k files and 60 to 75 GB each as a plain copy; 10 in flight on epyc8 at 22:39 through 2 copy slots (SHARED-CODE). All six hosts are ext4 with no reflink and no overlayfs rights; only a bwrap overlay works (FLEET-OPS-R5 00:28).
- Fork guard: floor = max(150 GB, 10 % of disk) = 739 GB on the 7.4 TB epyc7 disk, so every fork was refused at 654 GB free (FLEET-OPS-R5 00:28).
- rt/current moved four times in about 70 min (`83706eedbd34`, `994d7ac8d75f`, `122e9a702443`, `f09638b1e12e`), and at least five more times by 00:35 (FABLE-FLOW-2250, SHARED-CODE, journal).
- KV: 63 of 66 types fail the landing gate at place, 7 of 66 at CTS; the C-LAND-REACH count falls from 58 to 1 confirmed plus 2 pending (PROP-LANDREACH 00:16).
- t12: with the signal wire model at the M6/M7 average (12.2 ohm/um) instead of 28.8, the same placement and stock repair go from WNS -634 ps to -5.5 ps (PILOT-TOOLPLACE 23:24; estimate only, nothing rerouted).
- Stale holds: 203 of 312 hold entries flagged by the first `park_stale.py` dry scan; S81 was parked 53 h by a dead lane (FLEET-OPS-R5 22:58, COORD 22:21).

## 2. Ranking

Ranked by closure or speed gained per unit of effort. Effort is lane-days for one Opus or Fable lane with Sonnet sub-lanes.

| Rank | Gap | Commercial equivalent | Effort | Expected effect |
|---|---|---|---|---|
| 1 | G1 Whole-tree forks, no action cache | Bazel-style content-addressed cache and sandbox; remote execution | 4 to 6 days, pilot in 1 | Removes the 50 to 75 GB copies and the 36 min of front-end per probe on a cache hit; removes "missing input" deaths (21 % tonight) |
| 2 | G2 Polling tick | Slurm or LSF: event-driven dispatch, job dependencies, cgroup accounting | 3 to 5 days | Dependency latency from 10 to 23 min per step to seconds; idle cores put to work |
| 3 | G3 Unqualified moving runtime | Qualified tool release with a regression suite; merge queue | 3 days | Stops regressions reaching all four dies; at least 13 deaths tonight |
| 4 | G4 Place-stage proxies as verdicts | Prototype flow with early global route and a tracked correlation | 3 to 4 days | Fewer false BAD holds (KV 83 to 5); verdict in under an hour from a placed DB |
| 5 | G5 Full re-runs for near misses | Multi-corner ECO in the sign-off timer, then ECO route | 3 to 4 days | Converts routed near misses without a new kit; 38 candidates unreachable today |
| 6 | G6 Uncalibrated placement RC | Per-layer RC from extraction, with pre-route to post-route correlation factors | 3 days | Place-stage slack within a known band of sign-off; removes hundreds of ps of pessimism on long nets |
| 7 | G7 Death classification and log triage | Tool message IDs, structured exit status | 2 to 3 days | 38 of 116 deaths tonight had no correct cause |
| 8 | G8 Stale holds, parked dies | Waiver database with owner, scope and expiry | 3 days | Removes the 53 h and 2,135 min silent stalls |
| 9 | G9 Hand-set block budgets | Automatic timing budgeting from top-level STA; block models at every milestone | 5 to 8 days | Seam classes judged in ps, per block, automatically |
| 10 | G10 Host and data locality | Shared file system or cache-backed staging; scheduler locality | Mostly delivered by G1; 1 to 2 days extra | Removes pre-staging by hand; bounds re-run cost when a host is lost |
| 11 | G11 Plan-visual receipts keyed on a form sha | Hermetic input hashing | Delivered by G1; 1 day extra | Receipts survive rt moves and path renames |
| 12 | G12 No QoR metrics database | Flow metrics server and run dashboard | 2 days | Feeds G3, G4 and G6; ends reading the wrong stage report |
| 13 | G13 Sign-off checks found after counting | Sign-off checklist run inside the sign-off step | 1 to 2 days | Stops count reversals (net -4 on 11-28) |

## 3. The gaps

### G1. Private tree forks instead of a content-addressed cache

**Commercial equivalent.** Bazel and its remote cache: each action has a key (hash of its inputs, command and tool version), outputs live in a content-addressed store, a workspace is a cheap sandbox view of that store, and an action whose key is already present is not run.

**What we do.** A lane that wants a private gate or probe copies the whole die tree with `ot-tree-fork` and re-runs kit_rtl, gen, gen_lint, kit_topology and preflight in it.

**What it costs.**
- 60 to 75 GB and 325k files per fork; 10 forks in flight on one host; disks at 84 to 97 % tonight; a guard that then refused every fork on epyc7.
- intel1 reached 97 % and die-level work stalled ("die jobs need about 666 G of spill", COORD 22:20). Cleanup deleted 774 GB nominal of mostly hardlinked subtrees.
- 36 min of front-end per probe before placement starts, 16.0 h tonight over 123 successful stage runs. Most of these ran on four live plans (c085, 77f2, W12f, core8n), so I infer that most were repeats of work already done on the same inputs. This is inferred, not measured: nobody records an input key per stage.
- P-STAGE-REUSE-MISS (4 measured waste cases), P-PRIVATE-BASE-DIVERGENCE (9 rows), P-INPUT-RECEIPT (5 rows) are the same cause.

**What exists.** `ot_store.py` (objects by sha256, tree objects, refs, GC by reference), `kit_store.py` (per-host blob store for kit inputs), `build_graph.py` (content-hash stamps, runs only stale nodes), `ot_build.py` (uses the graph for pre, elab, r8, bind, latcheck), `kit_resume.py` (reuses ORFS steps of a previous attempt), `ot-run-sealed`. FLEET-OPS-R5 is landing a stopgap tonight: guard cap, `ot-tree-fork --only`, and `ot-tree-cow` (bwrap overlay).

**Proposed build: `ot-cas` + `ot-action`.**
1. One store per host, one index on the hub. Make `ot_store` the only store; `kit_store` blobs and sealed manifest trees are imported as tree objects (the manifest already lists every file's sha256, so import is a walk, not a re-hash).
2. A workspace is a view, never a copy. `ot-action` materialises the input tree as a read-only directory of hardlinks to store objects (objects are mode 0444 and never written) and puts a bwrap overlay on top for writes. Docker jobs get the read-only directory as a bind mount plus a private output directory. This keeps the existing rule "no hardlinks into sealed trees" because the store is the only link target and is immutable.
3. Every flow stage becomes an action: `key = sha256(input tree id, command line, env allow-list, tool tree id, container image digest)`. Extend the `build_graph` node list from the bind stage to kit_rtl, gen, gen_lint, kit_topology, preflight, synth, floorplan, place, cts, grt. On a hit the outputs are linked from the store and the stage is skipped. On a miss it runs and its declared outputs are stored.
4. The tool tree id is the hash of the tool files the stage actually reads (SHARED-CODE already keys the skew gate on tool-path content, `d5e2f8fc0f77`), not the rt sha. An rt move that does not touch a stage's tools keeps its cache.
5. Remote fetch: on a miss for an input object, pull it from any host the hub index lists (rsync by object path). A "missing input" becomes a fetch.
6. Non-determinism: an action records its output tree id. A second run of the same key with a different output is logged, never fatal. Route and sign-off are never served from cache; they always run.

**Effort.** 4 to 6 days. Day 1 pilot: one PROP gate on epyc7 through `ot-action` with only gen and kit_rtl as cached actions.

**Expected effect.** Fork cost falls from 60 to 75 GB to the bytes a job writes. A repeat front-end on unchanged inputs falls from 36 min to the link time. The 24 NOT-RUN deaths of tonight cannot occur in this form. G10 and G11 are mostly delivered by the same build.

### G2. The polling tick instead of an event-driven scheduler

**Commercial equivalent.** Slurm or LSF: a daemon dispatches the moment a job ends or a dependency is met, jobs declare dependencies (`afterok`), CPU and memory are enforced by cgroup, and accounting records why each job ended.

**What we do.** `autopilot.py tick` is a oneshot systemd unit that re-reads the whole state, polls every host over ssh, and decides everything in one pass, then sleeps 120 s. `ot-run` admits on declared threads and memory.

**What it costs.**
- A tick took 589 to 1,404 s tonight, against a 900 s limit; 56 ticks were killed mid-pass since 11-21. A killed tick may skip the launch pass.
- Each dependency step waits one tick. S81 was unparked at 22:21; the bind probes ran detached; plan-visual receipts were written at 23:02; the first 16 kits launched 23:16 to 23:21. That is 55 min for three steps that each took seconds to minutes of real work.
- 421 of 624 cores idle at 00:26 with 48 rows waiting on review states.
- Admission does not match use: `plan_gate_pre`, `gen` and `bind` fan out to 32 workers while charged 2 to 8 threads, and die-level jobs skip the load check. intel1 load reached 150 to 1,245 with ten gates at once (FLEET-OPS-R5 23:10).
- The autopilot was dead for 26 h (TICK-DEAD from 11:11 on 11-28) and QC had no launches; nothing restarted it.
- Tick time is spent on re-deriving state: `launch_safe` 166 calls in 843 s before tonight's memo fix, `retry_unversioned_spare` 235 to 247 s re-resolving 224 jobs every tick.

**Proposed build: `ot-sched`.** Two options; I recommend A now and B as a bounded trial.
- **A. Make kit_wave event-driven (our code).** A long-running daemon on the hub holds the row state in sqlite. Each row is a small DAG: bind probe, plan-visual receipt, gen, place, review, route, sign-off. Events arrive on a local socket: `ot-run` posts job start and end (it already writes DONE and DIED posts), `kit_wave_edit` posts hold changes, `plan_visual_review.py` posts a receipt. On an event only the affected row is re-evaluated. The current tick body stays as a 30 min reconciliation pass that should find nothing to do. Unit is `Restart=always` with a watchdog, so a dead scheduler is restarted.
- **B. Slurm under `ot-run`.** `slurmctld` on intel2, `slurmd` on the six build hosts, `ot-run` becomes an `sbatch` wrapper that keeps the host rails (memory admission, disk floors, delete guard). We gain `--dependency`, job arrays for sibling types, cgroup CPU enforcement, and `sacct` exit states (OOM, TIMEOUT, NODE_FAIL, CANCELLED) that feed G7. It needs root on each host and a munge key; I did not check that we have this. Trial it on epyc9 and epyc10 only.
- In both: charge a job its real worker count. `plan_gate_pre`, `gen` and `bind` declare their pool size, and the job runs under `systemd-run -p CPUQuota=` (already how `ot-heavy` units run) so an under-declared job cannot oversubscribe the host.

**Effort.** A: 3 to 5 days. B trial: 2 days.

**Expected effect.** Step latency from one tick (10 to 23 min) to seconds. The tick limit stops mattering. Host load matches admission.

### G3. rt/current churn instead of qualified tool releases

**Commercial equivalent.** A tool or flow version is released after a regression suite passes on reference designs; projects move to it deliberately; changes merge through a queue that tests the merged result.

**What we do.** `rt/current` follows main. Every lane pushes to main through `ot-push-main`, which runs the unit tests of the affected files. All four dies read `rt/current` since the owner's "no pinned versions" ruling (22:09).

**What it costs.**
- `df06818343d` (pushed 19:57) broke every private chain with more than one bundle source host: "ADMISSION_TOOLS FAIL: name 'HH' is not defined". The fix reached rt/current at 23:26. COORD counted 8 deaths by 23:05; my tally has 3 classed INFRA-FAIL and more under "DESIGN-FAIL, no cause line".
- P-KIT-REBASE-POSTBIND: 5 QC kit deaths from a bind path rewrite that arrived through rt/current.
- ADV-SINKBIN-AGE: a report-only check crashed PRE with a TypeError on 11-27.
- `AttributeError: module 'reset_tree' has no attribute 'raw_tap_hold'` at gen on at least 8 KV and S81 types (journal, class `INFRA[tool_mix]`).
- TAPOFF: a path resolved under `rt/<sha>` and turned a WARN into 6 FAILs on S81 (SHARED-CODE 23:35).
- 7 rts used by live rows had been pruned and were rebuilt by hand; 2 more were named only inside armed apply scripts; 29 more are named by private specs (FLEET-OPS-R5 00:13).
- 98 pushes took 4.8 h of lane wall time and 15 failed. Pushers that lose the race rebase and retest (P-PUSH-GATE-RESTART-STARVE).
- The flow canary returned INFRA-NOVERDICT for every die on 11-26 and has not posted since.

**What exists.** SHARED-CODE landed a replay gate for `ot-tools-follow` tonight (`0b904eb0844f`: baseline-tolerant, blocks only new failing ids, fails open on timeout). `ot-merge-queue` exists.

**Proposed build: a release train that keeps one shared code base.**
1. Two pointers, one history. `rt/candidate` follows main as today. `rt/current` advances only when the flow regression passes on the candidate. This is not a per-die pin: all dies still read one pointer.
2. Flow regression = per die: PRE on the live plan against itself (0 new findings), GENDRY, then kit_rtl, gen, gen_lint and preflight_route for two representative types, including one private chain with two bundle source hosts. Plus one small type per die run to sign-off nightly. With G1 the unchanged stages are cache hits, so the suite should take minutes. Without G1 it is about 36 min per type per die on a dedicated slot.
3. Promotion is automatic and at most every 30 min. A candidate that fails is skipped and the failing ids are posted to the author lane. A fix marked urgent runs the suite at once.
4. Merge queue: `ot-push-main` enqueues; the queue tests the batch on top of main once and pushes all or bisects. Lanes stop racing.
5. Pruning keeps every rt named by a live row, an armed unit, or a lease (in progress: `rt_pins_live.json`, `rt_leases.tsv`).
6. Revive the canary as the nightly sign-off run in item 2, with a verdict that distinguishes INFRA from DESIGN (G7).

**Effort.** 3 days on top of `0b904eb0844f`.

**Expected effect.** A regression costs one failed candidate instead of deaths on four dies. Tonight that is at least 13 deaths (8 HH plus 5 rebase) and about 3.5 h in which no multi-source private chain could run.

### G4. Place-stage proxies as verdicts instead of a prototype stage

**Commercial equivalent.** A prototyping pass: early global route with layer assignment, estimated clock latencies, a quick optimisation, and timing and congestion numbers whose correlation to sign-off is tracked per design family.

**What we do.** Reviews judge on static geometry (leg um over 405, r2r um, relay-collapse count, RUDY) and on pre-repair place-stage slack with an ideal clock.

**What it costs.**
- KV: 63 of 66 types fail at place, 7 of 66 at CTS. The static advisory did not predict CTS: failing rows have static dmax 250 to 340 um, while rows over 700 um pass (PROP-LANDREACH).
- REVIEW-NOW-KV revised 83 types from mostly BAD to 5 BAD, 78 UNSURE, 0 GOOD, and released none. REVIEW-NOW-QC re-judged six types from BAD to "UNSURE, pending CTS".
- 80 S81 leaf types and about 102 S81 types in all are held on BAD reviews of this kind; the hold blocks P&R by the owner's rule.
- A report-only zero-wire model (+47.7 ps) was quoted as STA in a COORD ruling and corrected nine minutes later (measured -116 ps).
- COORD's 00:28 ruling now makes proxies UNSURE and asks for CTS or quick-GRT probes, but there is no standard probe: each lane builds its own private chain.

**Proposed build: `ot-proto`.** One command, one record, from a placed DB.
1. Input: `3_place.odb` (or the GP DB) of any kit or probe. No fork: it runs as an `ot-action` (G1) on a read-only view.
2. Steps: `global_route -allow_congestion` with the kit's layer settings; `estimate_parasitics -global_routing` on the calibrated table; clock handled by a quick CTS on a copy of the DB (not ideal clock); `repair_timing -setup` with a fixed small iteration budget; then per-group WNS and TNS at TT, hold at FF, GRT overflow by layer, tap loads against the cap.
3. Output: `proto.json` with verdict GOOD, BAD or UNSURE under the 00:28 evidence rule, and the numbers. `kit_wave` reads this record directly instead of a hand-written hold text.
4. Correlation is tracked: every time a type later reaches sign-off, the pair (proto, sign-off) goes into the metrics table (G12). The verdict thresholds are set from that table per family, not by hand.

**Effort.** 3 to 4 days. `geom_grt.tcl` and the private goal-grt chain are the starting point.

**Expected effect.** One verdict per type in well under an hour from a placed DB, with a known error band. Fewer false holds; the 78 KV UNSURE and the S81 leaf holds get a measured answer without a full kit each.

### G5. Full kit re-runs for near misses instead of incremental timing ECO

**Commercial equivalent.** The sign-off timer loads all corners with extracted parasitics, proposes an ECO list (VT swap, resize, buffer, hold cells) that is aware of free sites, and an incremental route applies it.

**What exists.** `eco_loop.py` does one to three iterations on a routed DB: `repair_design`, `repair_timing -setup`, `repair_timing -hold` on the RCX SPEF, incremental global route, route-keep detailed route, then the kit's own sign-off. `auto_eco` selects candidates each tick.

**Where it falls short.**
- Reach: of 139 candidates, 38 are skipped because the routed DB is on a retired host and 85 wait for a record. Routed checkpoints are not in any store.
- Corners are handled in sequence on single-mode kits (TT setup pass, then FF hold pass from its result). A hold fix can cost setup and the reverse. P-ECO-NO-GAIN records 5 QC kits with no gain.
- Small DRC counts fall back to a full detailed route from the GRT DB. QC `sle_fw_v1` sat 34 h at 33 violations before it was cancelled; `fe_cl95cd1d0c` has 7; `su_l0_cl086d85ba` ended with 1 violation and the ECO was refused on a file race.
- No VT move. The owner allowed LVT and SLVT for unclosed types at 00:24. A post-route VT swap changes no placement and no route, so it is the cheapest ECO there is. TOOL-MULTIVT owns the kit knob during repair; the post-route swap on already-routed near misses is not covered.

**Proposed build: `ot-eco2` (extends `eco_loop.py`).**
1. Checkpoint store: every kit pushes `5_2_route.odb`, `6_final.odb`, SPEF and SDC to the store (G1) when the stage ends, with one replica on a second host. Candidates are then never host-bound.
2. One session, both corners: load TT and FF with `define_corners`, read the RCX SPEF, and run moves in a fixed order of rising disturbance: VT swap on violating setup paths (same footprint, no legalisation, no reroute), then resize in place, then hold buffers checked against TT setup slack in the same session, then setup buffers.
3. Stop after the VT pass if sign-off passes; that case needs RCX and STA only, no route.
4. DRC near miss: read the DRC report, rip up only nets touching the marker boxes plus a halo, and run detailed route on those. Whether this OpenROAD build exposes a region or net-list rip-up entry point is not verified; if not, it is a TOOL-ORPATCH item.
5. Record an ECO change list per kit for LEC guidance (TOOL-LECGUIDE consumes it).

**Effort.** 3 to 4 days.

**Expected effect.** Near misses convert in one to two hours without a new kit. The 38 unreachable candidates become reachable for future kits. I have no measured count of how many current near misses a VT-only pass would close; the pilot measures it.

### G6. Uncalibrated placement RC instead of correlated per-layer RC

**Commercial equivalent.** Per-layer unit RC from the extraction technology file at every stage, plus pre-route to post-route correlation factors, so the placement estimate tracks the routed result.

**What exists.** `rc_calib.py` fits per-layer unit C to routed OpenRCX; `setRC_rcx_asap7.tcl` carries a per-layer table calibrated to clock-sink arrivals at the GRT stage (error at most 4.5 ps mean). `rc_signal_scales.json` holds one hand-fitted signal scale per die (1.0, 1.25, 1.13, 1.1), three of them from one kit each.

**Where it falls short.**
- The placement and CTS estimate uses one value for every signal net: `set_wire_rc -signal` 28.8 ohm/um and 0.140 fF/um, a routed-length-weighted M2 to M5 average. It is layer-unaware and length-unaware.
- On t12, pricing the same placement at the M6/M7 average (12.2 ohm/um) moves WNS from -634 to -5.5 ps. So the model, not the design, decides the verdict on long nets. This is an upper bound: it is only true if the router puts those nets on M6/M7, which is TOOL-ORPATCH's layer promotion work.
- The file's own caveats: long signal nets are estimated 5 to 28 ps optimistic at GRT; GRT signal slew on via-dense nets is 197 to 261 ps estimated against 324 to 369 ps extracted.
- No one tracks estimate against sign-off continuously. Each scale was fitted once.

**Proposed build: `rc-corr`.**
1. Harness: for every routed kit whose DBs are still reachable, dump per net (routed length by layer, fanout, estimated RC at place and at GRT, RCX RC) and per endpoint (slack at place, CTS, GRT, sign-off). `rc_calib_wire_dump.py` and `rc_calib_probe.tcl` already do most of this for one kit.
2. Fit: unit R and C by length bin and fanout bin, using the layer mix the router actually produced for that bin. Output one table per die family, with the residual distribution.
3. Apply at placement: nets priced by length bin. Stock `set_wire_rc` takes one value per class, so this needs either a small estimator patch (length-binned wire RC; a TOOL-ORPATCH item for image `asap7lock-ot1`) or, with no patch, a post-placement pass that re-times only nets above a length threshold with `set_layer_rc`-based estimates from a quick global route (the same step `ot-proto` runs). Start with the no-patch form.
4. Gate the model, not the design: the table is accepted when place-stage WNS is within a stated band of sign-off WNS on held-out kits. The band becomes the UNSURE margin in G4.

**Effort.** 3 days for harness, fit and the no-patch form.

**Expected effect.** Place and CTS verdicts carry a measured error band. Long-net classes (C-LEG405, C-LAND-REACH, C-RST-RELAY-REACH) are counted at their real size once layer promotion is in.

### G7. Death classification and log triage

**Commercial equivalent.** Every tool message has an ID and a severity; flows write a structured exit status; schedulers record the exit reason; a log-scan rule file maps message IDs to actions.

**What we do.** `ot_deathclass.py` classifies from the return code and regular expressions over the log tail, first match wins. `fail_route.py` kept its own substring test until tonight.

**What it costs.**
- Of 116 deaths since 19:00: 13 are "DESIGN-FAIL, no cause line"; 13 are DESIGN-FAIL with a WARN advisory line as the cause (the real cause is elsewhere); 12 are NO-PATTERN. That is 38 (33 %) with no usable cause. 6 more are states, not deaths, and 7 are CHECKER-RC with `stage_check PASS`.
- Four REVIEW-NOW-HEAD preflight_route deaths at 22:55 (rc 3 after 11 to 34 s) are classed DESIGN-FAIL with no cause. They match the HH bootstrap bug in timing and stage; I infer this, I did not open the logs.
- Earlier: 82 of 143 deaths NO-PATTERN (P-DEATH-UNCLASSIFIED); a relay read RESULT and EQUIVALENT posts as failures (P-WAITER-FALSE-FAIL).

**Proposed build: `status.json` for every stage.**
1. The stage wrapper (run_kit.sh steps, private-spec stages, gates) writes `status.json` on exit through a trap: stage, rc, verdict, cause id, cause text, first error line with file and line number, input key, host, wall, peak memory. Classification reads this file. Regular expressions remain only as a fallback for a job that died before the trap.
2. Our Python tools exit through one typed error class with a stable code (for example `OT-BIND-0012`), printed as `[ERROR OT-BIND-0012] text`. OpenROAD already prints `[ERROR RSZ-0085]`. A scanner counts message IDs per stage into the metrics table (G12).
3. WARN lines can never be a cause. A death with no ERROR id is classed INFRA until proven otherwise.
4. Unknown causes are clustered by a normalised first-error signature; a new cluster with three or more members is posted once as a class candidate.
5. Under Slurm (G2-B) the scheduler's exit state supplies OOM, timeout and node failure directly.

**Effort.** 2 to 3 days.

**Expected effect.** No death without a cause line. An infrastructure bug like HH shows up as one cluster within minutes instead of 8 separate lane reports over 3 h.

### G8. Stale holds with dead owners; parked dies

**Commercial equivalent.** A waiver or issue database: every waiver has an owner, a scope tied to a design version, a reason and an expiry, and the flow reads it from one place.

**What we do.** Holds live in at least seven places: `kit_wave.json` `hold_items`, `dies.*.parked`, `only_items` allow-lists, `hold_records`, route holds in stage files, VIS-COVERAGE rows (LBL gate), and free-text lines in `GEOM-REVIEW.md` and `PLAN-VISUAL-REVIEW.tsv`.

**What it costs.**
- S81 parked for 53 h by a flag set by a dead lane; every tick logged "DIE-OFF s81".
- An empty `only_items=[]` gave QC no wave launches for 2,135 min while holds were blamed (P-WAVE-ALLOWLIST-STALE).
- 203 of 312 hold entries stale at first scan; holds 155 h old with ETA 11-25; 16 KV holds owned by a lane that no longer exists.
- 464 of the last 3,000 launch refusals are "LBL-FAIL" rows written against old plans.
- A GOOD verdict posted by REVIEW-NOW-HEAD was not read because `kit_wave` takes verdicts only from an exact line format in `GEOM-REVIEW.md` (HEAD-INT-R3 22:27). Five KV probes waited on a receipt that was written but not committed (P-RECEIPT-NOT-COMMITTED).

**What exists.** `park_stale.py` (landed tonight) reports stale flags hourly. `ot-hold`, `hold_records.py`, `kit_wave_edit`.

**Proposed build: one verdict and waiver store.**
1. One sqlite table on the hub, one CLI (`ot-hold` extended). Record: id, scope (die, type or family), kind (hold, park, allow-list, visual verdict, geom verdict), key = the hermetic input key of what was judged (G11), owner lane, reason, evidence path, created, expires.
2. Expiry is mandatory. Default 24 h for holds, 12 h for a park. An expired hold does not silently release: it becomes UNSURE and queues an `ot-proto` run (G4), which is the owner's evidence rule applied automatically.
3. A record whose key no longer matches the live plan is inactive by construction. No re-keying by hand.
4. A record whose owner is not in LIVE-LANES passes to the die integrator at once and is posted.
5. `kit_wave` reads only this table. Every refusal line names one record id. Reviews write verdicts through the CLI; the markdown ledgers become rendered views.

This adds no new restriction: it only makes existing holds expire and name their evidence.

**Effort.** 3 days including migration of the 312 entries.

**Expected effect.** No silent multi-day stall from a flag. Rows return to the launch pool when the plan moves or the hold lapses.

### G9. Hand-set block budgets instead of automatic timing budgeting

**Commercial equivalent.** Top-level timing with block models at every milestone; slack at each block boundary is allocated automatically and written as block constraints; blocks are re-budgeted as they mature.

**What exists.** `die_sta.py` builds interface logic models from routed netlists and SPEF and times seams in abstract or flat mode. `plan_timing_audit.py` prices plan hops with a constant (0.65 or 0.76 ps/um, 150 ps margin). TOOL-STAGEBAL is adding a ps-based reach estimate to PRE (`leg_ps_model.py`); that part is not repeated here.

**Where it falls short.**
- Models exist only after route. Before that, seams are judged by the 405 um rule and by constants. The measured in-leg figure on t12 is 0.62 ps/um at p50 and 0.79 at p90, which gives a 929 um reach at p90 (TOOL-STAGEBAL), so the hand rule is off by about 2x in one direction for upper-layer wire and may be optimistic elsewhere.
- No automatic step turns die-level seam slack into block constraints. Block results come back as "LOCAL_PASS_NEEDS_PARENT" and the parent check is a separate lane. I found no call to `die_sta.py` from the autopilot tools; I did not trace how each kit's IO delays are written, so the exact current derivation is not verified.
- Die views miss models for some types (P-PARENT-STA-MODEL: hd_lep0N and hd_lep0N_w), so entry phases cannot be measured.
- HEAD lost 28 routed, not yet signed ILMs with epyc12 and must rebuild them: a re-run cost (G10).

**Proposed build: `die-budget`.**
1. A model at every milestone. `die_sta.py ilm` accepts a netlist and SPEF; produce both from the block's place, CTS and GRT DBs with `estimate_parasitics -placement` or `-global_routing` and its SPEF output option, so an ILM exists as soon as a block is placed. Each model is tagged with its stage; the die run always uses the most mature model per type.
2. A type with no DB yet gets a plan-estimate model: boundary registers at their plan seats and wire delay from the calibrated ps/um table (G6).
3. Continuous die STA: rerun abstract-mode die STA when any model changes (an event in G2). Output per seam: slack, and the share of the path inside each block.
4. Budget: allocate each seam's period between the two blocks in proportion to their measured path delay, with a floor, and write per-block `set_input_delay` and `set_output_delay` files. The kit reads the budget file if present.
5. The seam gate becomes "budget met at the block's own STA", in ps, replacing leg-length proxies for seams.

**Effort.** 5 to 8 days. It depends on G6 for the pre-route numbers.

**Expected effect.** Seam and landing classes (C-PARENT-SEAM-HOLD, C-PIN-ENTRY-HOLD, C-LAND-REACH, C-FSTART-HALFCYCLE) are judged per block against a derived budget. Parent sign-off stops being a late surprise.

### G10. Host and data locality

**Commercial equivalent.** A shared file system, or cache-backed staging with a scheduler that knows where data is.

**What it costs.**
- 24 of 116 deaths tonight are "NOT-RUN SETUP missing input" or a missing `--dir` (21 %); 3 more are RUNTIME-INPUT-MISSING.
- epyc9 and epyc10 were added to the host lists of all four dies with no die tree on them, and with stale rt replicas (`59c887c579c7` and `b8d89ecb9bae` against hub `83706eedbd34`).
- KV post-bind staging copied 95 of the 157 files `bind.f` names; 62 were missing on epyc7.
- Lanes pin die jobs to intel1 because the tree is there; intel1 filled to 97 % while epyc9 and epyc10 each had 1.6 TB free.
- Re-run cost of the epyc11/12 loss (unsigned intermediates only): the HEAD die-clock trunk and START ctree inputs, 28 routed but unsigned ILMs, HEAD-EAST `rows_2100` gate prep, and four LEC re-proofs with no verdict. Each must be rebuilt. S81's two sealed binds also died there and the S81 cut rolled.

**Proposed build.** G1 delivers most of it: jobs name inputs by tree id, and a missing object is fetched from a peer. Extra, 1 to 2 days:
1. The hub index records which host holds which tree id; the scheduler prefers the host with the most input bytes present and counts fetch size in admission.
2. A host is added to a die's host list only by a command that first checks rt and the live tree ids are present.
3. Milestone outputs (stage DBs, ILMs, LEC verdict files, die-clock artefacts) are pushed to the store and replicated to one other host when the stage ends. This bounds re-run cost for unsigned work; it is not a sign-off archive, which AGIdock already is.

**Expected effect.** No pre-staging by hand; no host pinning for data reasons; a lost host costs the jobs in flight, not the finished intermediates.

### G11. Plan-visual receipts keyed on a form sha

**Commercial equivalent.** Hermetic input hashing: a review or result is keyed by the content of what was reviewed, not by paths or tool versions.

**What it costs.** Two receipts for the same plan, source manifest and tools differed only because `gen_args` named the sidecar through `<src>_postbind_1127090641/` once and `<src>/` the next time (SHARED-CODE 23:13). Since 19:00, 297 wait lines over 149 types; six KV probes were relaunched after "a late-receipt plan_visual timeout". SHARED-CODE's fix `90f7d7faab12` normalises two path patterns and keeps the old key as a legacy match. That is a patch to a path-based key; the next new path pattern breaks it again.

**Proposed build.** Key the receipt on the content the reviewer saw and the content that produced it: sha256 of (the plan rows for that type after canonical JSON, the physical recipe values, the sidecar file contents, the render image). No paths, no rt sha, no timestamps. With G1 this is the action key of the render step. A receipt then applies to every sibling type with the same key, so one review covers a family by construction. 1 day on top of G1.

### G12. No QoR metrics database

**Commercial equivalent.** A flow metrics server: every run writes stage metrics to a database, with trend and comparison views.

**What it costs.** Reviews read the pre-repair CTS report as the verdict (FABLE-TOOLING 1.1). A model number was cited as STA. Counts and deltas are reassembled from posts each hour. There is no way to ask "which types got worse when rt moved" or "how far is place WNS from sign-off WNS for this family".

**Proposed build.** Each stage writes `metrics.json` (ORFS already emits per-stage metadata; add our fields: input key, tool tree id, corner, WNS and TNS per path group, hold, DRC, overflow by layer, cells, wall, peak memory, and which DB the numbers came from). A hub job ingests into one sqlite or duckdb file. Three standing queries: stage-to-sign-off correlation per family (feeds G4 and G6), per-candidate-rt regression (feeds G3), and death and message-id counts (G7). 2 days.

### G13. Sign-off checks found after counting

**Commercial equivalent.** A sign-off checklist run inside the sign-off step: power connectivity, final merged-layout DRC, and the timing and DRC gates together.

**What it costs.** S81-PGREAD-R1 read 83 counted S81 cores after the fact: 8 have open supply terminals (568 to 1,474 each on five of them). Four counted records were put on hold and the current count fell by 4 on 11-28. P-MERGED-GDS-NOT-RUN: 7 QC kits blocked only by a merged-GDS DRC that had not run.

**Proposed build.** Add the open-supply-terminal read (the S81-PGREAD script) and the merged-GDS DRC to `signoff.py` as report fields written at sign-off time, report-only under the owner's rule on new checks, so the count holder sees them when the record is made instead of days later. 1 to 2 days.

## 4. Recommended builds to start now, in parallel

Six lanes. Each is independent enough to start tonight; the dependencies are noted. Each pilot runs on live plans with no change to a default until its acceptance test passes.

| Lane | Build | Pilot | Acceptance test |
|---|---|---|---|
| TOOL-CAS | G1 `ot-cas` + `ot-action`, with G11 keys | One PROP gate and one REVIEW-NOW probe on epyc7 and epyc9, run through `ot-action` instead of `ot-tree-fork`. Coordinate with FLEET-OPS-R5's `ot-tree-cow`, which becomes the workspace layer. | (1) Workspace disk under 2 GB for a gate that today forks 60 to 75 GB. (2) Second run of the same probe on unchanged inputs skips kit_rtl, gen, gen_lint and preflight, total front-end under 2 min against 36. (3) Outputs byte-identical to a normal fork run for kit_rtl and gen on 3 types per die. (4) Run on a host that lacks the tree: inputs fetched, no NOT-RUN. (5) After an rt move that does not touch gen tools, the cache still hits. |
| TOOL-SCHED | G2-A event-driven kit_wave; G2-B Slurm trial on epyc9 and epyc10 | Shadow mode for 12 h: the daemon computes launches from events and logs them without acting; compare with the tick. Then drive QC only. | (1) Shadow decisions equal tick decisions on at least 99 % of rows, differences explained. (2) Median delay from "last dependency met" to launch under 60 s, against one tick. (3) Daemon killed by hand restarts and loses no row. (4) No host load above its core count from under-declared gates during the pilot. (5) Slurm trial: 20 probes with a three-step dependency chain complete with `sacct` states recorded. |
| TOOL-RELEASE | G3 candidate and current pointers, flow regression, merge queue | Replay the last 48 h of main through the regression offline. | (1) The offline replay rejects `df06818343d` (HH), the P-KIT-REBASE-POSTBIND commit, the ADV-SINKBIN-AGE crash and the TAPOFF path bug, and passes their fixes. (2) Suite wall time under 30 min without G1. (3) 24 h live with no death traced to an rt move. (4) Queue lands 20 pushes with no rebase-retest loop. |
| TOOL-PROTO | G4 `ot-proto` and G12 metrics table | Run on every type that has both a placed DB and a routed sign-off record reachable now (take 30 across the four dies), then on the 78 KV UNSURE reps and 10 held S81 leaf types. | (1) On the 30 known types: proto verdict agrees with the sign-off outcome on at least 90 %, and no type that signed off is called BAD. (2) Proto TT WNS within a stated band of sign-off WNS; the band is reported, not assumed. (3) Wall under 45 min per type from a placed DB. (4) `kit_wave` releases or holds a row from `proto.json` with no hand-written text. |
| TOOL-ECO2 | G5 two-corner ECO with VT-swap-first and checkpoint store | 10 routed near misses that are reachable now (from the AUTO-ECO list: DRC 0 with setup or internal hold misses), plus `fe_cl95cd1d0c` (7 DRC) and `su_l0_cl086d85ba` (1 DRC). Coordinate with TOOL-MULTIVT on libraries. | (1) At least half of the timing near misses pass the kit's own unchanged sign-off after ECO. (2) Clock wires unchanged (`clk_freeze_check`). (3) VT-only cases finish with no detailed route. (4) LEC equivalent on every ECO DB. (5) Wall under 2 h per type. Report the hit rate honestly if it is lower; I have no prior measurement. |
| TOOL-STATUS | G7 `status.json`, typed errors, signature clustering | Wrap the private-spec stages and `run_kit.sh` steps first; replay tonight's 116 deaths through the new classifier where logs remain. | (1) Zero "no cause line" and zero WARN-as-cause on the replay. (2) The HH deaths fall into one cluster. (3) 24 h live: under 5 % of deaths without an error id. (4) No state post classed as a death. |

Second wave, start when the first lanes post their pilots:

| Lane | Build | Depends on | Acceptance test |
|---|---|---|---|
| TOOL-RCCORR | G6 correlation harness and length-binned placement RC | G12 table; TOOL-ORPATCH layer promotion for the routed proof | Place-stage WNS within a reported band of sign-off on held-out kits from each die; the per-die hand scales in `rc_signal_scales.json` reproduced or replaced by the fit |
| TOOL-WAIVER | G8 one verdict and waiver store | G11 keys from TOOL-CAS (a plan-sha key is acceptable until then) | All 312 entries migrated with owner and expiry; every launch refusal names one record id; a test park with a dead owner is reassigned within one hour |
| TOOL-BUDGET | G9 milestone ILMs, continuous die STA, derived block budgets | G6 for pre-route numbers; G2 events | On HEAD: place-stage ILM seam slack within a reported band of routed-ILM seam slack for types that have both; budget files generated for every type; one block closed against a derived budget and confirmed by flat die STA |
| SIGNOFF-CHECKS | G13 PG-open and merged-GDS fields in `signoff.py` | none | The 8 known open-PG cores are flagged at sign-off time on re-run; no change to any passing record |

## 5. What I would not build

- **A second fork tool or another store.** The stopgap (`--only`, `ot-tree-cow`, guard cap) is right for tonight. Anything further should go into the one store and the action layer, or we will have five partial answers.
- **More tick tuning.** Tonight's fixes brought the tick from 1,404 s to about 606 s. The remaining cost is structural: one pass re-derives everything. Further memoisation buys minutes; event dispatch removes the wait.
- **Per-die rt pins as the answer to churn.** The owner ruled them out. A qualified pointer keeps one code base and still stops regressions.
- **Replicated storage for sign-off evidence.** Signed records are already on AGIdock (COORD correction). Only unsigned milestone outputs need a second copy, and only to bound re-run cost.

## 6. Open points and limits of this review

- Fork volume per host tonight is from lane posts; I could not read the fork logs on the build hosts.
- "Most front-end runs repeat identical inputs" is inferred from the small number of live plans. The first output of TOOL-CAS should be the measured hit rate.
- The number of near misses a VT-only ECO would close is unknown.
- Whether this OpenROAD build can rip up and reroute by region or net list is not verified.
- Slurm needs root on the hosts; not checked.
- How each kit's block IO delays are derived today was not traced. G9 item 4 assumes they are not derived from die STA; confirm before starting TOOL-BUDGET.
- The 4 REVIEW-NOW-HEAD deaths attributed to the HH bug are inferred from stage, return code and time.
