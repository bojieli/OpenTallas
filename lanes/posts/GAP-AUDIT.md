# GAP-AUDIT (read-only; owner: "are all problems identified being resolved in parallel? I feel that some problems are not identified properly")
- 2026-12-07 00:30 PST RESULT [GAP-AUDIT -> COORD]. Answer: NO. Table: lanes/BLOCKERS.tsv (81 rows, unowned first); per unit: lanes/GAP-AUDIT/GAP-UNITS.tsv (430 rows). Regenerate: `bash ~/coord/lanes/GAP-AUDIT/gap_run.sh` (about 4 min, one light probe per host; not on a timer yet). Old 11-29 table kept as lanes/BLOCKERS.tsv.bak-1129.
 Method: one probe per host at 00:24 (docker inspect, process list, newest log + stage files of each kit dir), the hub client list and the scheduler table autopilot/kit_wave_stages.tsv. Lane posts were used only to find paths. Die-level rows come from two sub-audits that read the artifacts (00:14-00:20) and are hand-kept in lanes/GAP-AUDIT/die_rows.tsv: re-verify them, the script cannot.
 LIMITS: a unit is matched to a job by its name in the kit path, design name or the type_status path, so a lane kit with an unnamed directory can be missed. "First blocker" of a deleted kit is the scheduler's recorded reason, because the log is gone. Relay stations and die reset were not inspected beyond the kit.json lines. No job was started, stopped or changed.

## 0. The 430 open units by what is really happening (00:24 probe)
 running 77, paused only 204, hub clients only 64, dead 70, never started 15.
 | state | S81 | KV | QC | HEAD |
 | in detail route (running) | 6 | 1 | 1 | 1 |
 | in GRT | 17 | 6 | 1 | 0 |
 | paused in placement | 131 | 22 | 0 | 0 |
 | paused in synth / floorplan / CTS | 44 | 5 | 2 | 0 |
 | kit generation on the hub (no host job) | 38 | 10 | 0 | 0 |
 | scheduler says RUNNING, no process, no client | 25 | 0 | 0 | 0 |
 | dead (kit failed, nothing queued) | 13 | 22 | 7 | 0 |
 | routed database, no stage-1 record | 3 | 0 | 1 | 0 |
 | never started | 13 + 2 | 0 | 2 | 0 |
 Only 9 of 430 open units are in detail route. The fleet runs 149 detail-route containers; 107 of them are QC die tiles.

## A. UNOWNED (no live lane)
 1. ROUTE-CAPACITY-ON-QC-DIE-TILES-THAT-SHORT. 88 DIE-S1-OTHERS + 19 CODEX3-QCSEAM route containers are QC die tiles. Of the 262 finished tiles 252 have router DRC; 25,221 Short markers in 248 tiles; 22,999 are a die clock net against a block obstruction (M3 19,380, M2 4,270). Posts report "route receipts" only. Fairshare puts die jobs in tier 1 (up to 25 % of cap), ahead of block kits.
 2. KV-PV-PC-NO-LIVE-LANE. All 82 KV open units name KV-DIEPLAN or CODEX-G3 as owner; neither has a live agent. 59 map to no live lane (HGI-WIDEN covers hg). 13 kits dead on KIT_PREFLIGHT FAIL, 4 on a missing input or snapshot, 3 OOM-killed and not relaunched, 4 kv3_pc_v1 kits in placement legalisation with no log line for 2-4 h.
 3. TABLE-OWNER-NOT-LIVE. 130 of 430 open units have a table owner with no live agent (KV-DIEPLAN 58, CODEX-G3 24, CODEX-Q 20, QC-PUB 12, CODEX-R 9, UNOWNED 3, CLK-REBAL 2, CODEX-X 1, CODEX-W 1). CLASS-OWNERS takes "alive" from post mtime; watcher appends keep ended lanes alive.
 4. STAGE1-COUNTED-WITHOUT-ROUTED-EVIDENCE. 59 units (QC 28, KV 26, HEAD 3, S81 2) count as stage 1 on sign-off alone; no record carries a hash-bound route with short scan 0. Proven stage 1 is 377, not 448.
 5. S81-COLUMN-SEAM-MERGE-NEVER-RUN. 12 columns are counted by tile composition with signed_all_tiles 0 and "seam obligations open"; no merged column database exists. 13 more column types will never get a kit and wait on the same proof.
 6. DIE-VIEWS-ARE-ABSTRACTS-NEVER-COMPARED-TO-REAL-DB (all four dies). KV kit.json "hard_cores 2518, hard_cores_with_view 0, block_metal UNVERIFIED, checked 0"; QC "hard_cores 1857, hard_cores_with_view 0"; S81 403 placeholder LEFs; HEAD: 34,454 of 47,390 die clock cells not clean against real block metal.
 7. DIE-SHORT-SCAN-ON-UNROUTED-OR-ABSTRACT-DB. QC die "shorts 0" has "wired: 0" of 1,468,679 nets; HEAD "shorts 0" is on abstracts.
 8. DIE-RESET-AND-RELAY-STATIONS-ARE-STANDINS (KV 1,464,724 stand-in flops, QC 2,562,866; "actual relay cells and timing not qualified"). No owner on any die.
 9. DIE-CLOCK-PLACEHOLDER-NO-LEGAL-SITES (KV, S81): "no legal clock-tree site near ..."; trials run with siting off. No die clock extracted on any die.
 10. KV-PLAN-FORK: two gates PASS on different plan files, the die trial uses a third. KV-PERIOD-MISMATCH: no artifact since 12-05.
 11. HEAD-LEP0N-ARMS (the last HEAD unit): HEAD-EASTR dead 23:31 "[ERROR DRT-0255] Maze Route cannot find path", not posted; r_large_native at 20 % after 14.9 h, log silent 7 h; R arm unowned.
 12. ORPHAN-JOBS-NO-LANE: epyc7 HEAD-DECKFIX2 merge + merge2 (DRC on a superseded 8-tile merge, 40 GB); epyc10 two CODEX3-QCNODE mgd jobs ("Killed klayout" 7.5 h ago); epyc10 otc-2721853 (39 h, col_h9_r0_p3, 40 violations left).
 13. PRIVATE-WIDENED-KITS-NOT-ASSEMBLABLE (INFERRED): no die plan contains the widened outlines; the S81 die trial is on the base plan.
 14. GRT-USAGE-TABLE-INT32-OVERFLOW on dies ("Total -1702099001"). LIVE-LANE-POSTS-MISSING-OR-EMPTY: CONG-CLASS, LAYERS, DIE-S1 have no post; FLEET-TRIAGE post is from 12-06 06:45; HEAD-REALVIEWS, TOOL-DIEPG, TOOL-DIEPG2 are 0 bytes.
 15. END-TO-END-NEVER-EXERCISED: no die has gone export -> real-view assembly -> die route -> merge -> short scan with wires -> PG pass -> die export -> count. Furthest is HEAD (stitch 775/775, PG FAIL).

## B. NEWLY identified here (not in REVIEW-R13 or the posts read)
 A1 (tile shorts), A4, A7, A10 plan fork, A11 EASTR death, plus:
 - SCHEDULER-SAYS-RUNNING-NO-PROCESS: 25 S81 units whose scheduler row is RUNNING with no container and no hub client (may be between stages; real if still listed on the next run).
 - PAUSED-JOBS-VS-WATCHDOGS: 454 then 343 of 630 containers paused; noprog watchdog had no pause handling at 00:23. FLEET-TRIAGE (00:26, SAYS): noprog patched on all hosts; watchdog.py, eco_loop, idle_fill, ot-heavy-stop patches not live until rt/current; no maximum continuous pause.
 - M9: 5 QC tiles fail "[ERROR DRT-0406] No vertical tracks found ... for layer M9"; no M9 detail route has finished anywhere (svc_t4_m9 left GRT at overflow 617, in pin access 00:09).
 - ROUTED-DB-NO-STAGE1-RECORD: 4 units have a routed database and no record (col_h9_r0_p3 pv1489a898, col_h9_r2 pv6a2b031b and pva8c07948, cbf_q01_s2).

## C. Owned, no real progress in 3 h
 - WIDENED-PLAN-BIND-ZERO (WIDEN-BIND, PV-WIDEN, HG-WIDEN-PLAN): 0 widened plans bound since R13.
 - HEAD-DIE-PG-FAIL (HEAD-DIEPG): verdict FAIL since 22:44; v5 scan rc 137, v6 AssertionError.
 - S81-DIE-NEVER-GLOBAL-ROUTED (DIE-S1-OTHERS): kit/grt empty; site arm died on a missing module.
 - QC-WIDEN: 10 arms, no GRT number. CODEX3-PAIRABS: no export.
 - S81 columns (COL-CREDIT): 178 units, 93 paused in placement, 31 in hub kit generation, 18 scheduler-running with no process.

## Not done
 No fix applied. gap_run.sh is not scheduled. vs-previous-run progress flags start with the second run.
