# REVIEW-R21-1207 (periodic review, READ-ONLY; evidence read 21:53-22:08 PST 12-07; window 19:00 -> 22:05)
Nothing launched, stopped, paused, deleted or pushed; no message sent to any agent; no sudo. Hub write: this file only. Host probes were scripts piped over ssh (docker ps / inspect, cgroup memory files, /proc, user journal); no file left on any host.
Labels: EXTRACTED = I read the file / process / container. SAYS = lane post only. ESTIMATE = my arithmetic. INFERRED = cause not proven. JUDGEMENT = my reading of value.
Memory per container = anon + shmem from its cgroup memory.stat (no file cache), census 21:55-21:58 PST. It changes minute to minute.

## 0. Headline
- Stage 1: 531 of 878 at 21:05 (523 at 18:05, 448 at 09:05) (EXTRACTED). Open 347: S81 271, KV 70, QC 5, HEAD 1. +8 in the last 3 h.
- Signed off: 511 current / 633 any plan, unchanged since 18:05; qkd_ahub signed off at 21:52 and is not yet in a tally (SAYS SIGN-KV). Today +2 (+1 pending) against 19 per day needed.
- Fleet memory at 21:55: 376 containers hold 5,890 GB of 7,049 GB; 198 of them were paused and held 1,537 GB. Available per host 57-150 GB.
- The memory guard is still stalling hosts. epyc13 paused 41 jobs in 3 minutes at 21:31 and ran 8 jobs for 24 minutes with 634 GB frozen; intel2 did the same at 21:36 (11 running, 524 GB frozen). Pausing frees no memory. Both resumed about 40 jobs within 2 minutes near 21:58 (section 3).
- Every one of the 7 hosts carries a FAIRSHARE-MEM launch hold (no new job until 200 GB free, hub 250). 64 S81 units are queued and not admitted (EXTRACTED GAP-UNITS 21:22).
- FLEET stopped 11 column builds on the hub at 21:49-21:55 (in clock tree / tap balance) and requeued them as new attempts, while 524 GB of lower-value paused jobs sat on the same host (section 3, G8).
- Clean-up after R20 worked: duplicates and rebuilds fell from 800-900 GB to about 530 GB that is clearly freeable now, plus about 500 GB that is a judgement call (section 1).
- 94 units are in detail route (2,555 GB): col_h9_r1 31, leaf 25, col_h9_r0 10, serdes 6. Two reached 0 violations during my read: col_h9_r0_p5 pv35382794 and kv_leaf t5 (EXTRACTED route logs).
- Die-assembly tiles run OOM-immune (score -1000) and outside the thread cap on epyc7, while 68 jobs there, many of them first-build leaf routes, were paused for up to 73 minutes.

## 1. Live jobs that hold memory without adding to stage 1 or to signed off soon (EXTRACTED census; ranked by memory inside each table)
"P" = paused at the census, "R" = running. Before any stop: stop by exact unit / container name only (COORD 17:35), queue the replacement or export the small record first (rule 16).

### 1a. Clear cases: duplicates, superseded arms, finished tests, dead-lane leftovers (about 530 GB)
| # | host | unit / job | GB | state | owning lane | why it adds nothing |
|---|---|---|---|---|---|---|
| 1 | epyc13 | cbn_q11__cl49ae4555 wave attempt_3 (detail route, 50,644 violations) | 39.4 | P | wave / QC | unit has its stage-1 record; its merged-DRC deck is running under SIGN-QC-HEAD on epyc8. R20 item C, last one left. |
| 2 | epyc9 | LAYERS2 ladder hgi kitM9 | 29.7 | P | STACK-TOOLS | result posted final at 21:43 (43 left). |
| 3 | intel2 | SIGN-S81/pghB (proof route of the pre-GRT hold hook) | 27.1 | P | SIGN-S81 | test arm; 60 % of pass 0 at +7 % violations vs unpadded; h9_r2 has 57 of 60 routed, so the hook has 3 units left to apply to. |
| 4 | epyc13 | LAYERS2 ladder hg kitM11 | 26.7 | P | STACK-TOOLS | result posted final (overflow 0). |
| 5 | epyc10 | S81-DSDV/mu.m9 (lepw_mu_C, M9 global route) | 26.4 | R | S81-DSDV | lane measured M9 is not enough and moved to M12; kept only "to reach iteration 10 for a number". |
| 6 | epyc13 | S81-SERDES-1207/serdes__t14_chan | 26.3 | P | S81-SERDES | second arm of t14 (spread arm 41.5 GB is at the same stage). Keep one. |
| 7 | intel2 | S81-DSDV/nh.m9 (lepe_nh_mus_C, M9 global route) | 26.2 | P | S81-DSDV | as 5. |
| 8 | epyc9 | S81-LEAF-ERR/t3armB (leaf t3, placement) | 25.6 | P | S81-LEAF-ERR | arm A is in detail route (62.7 GB, 39,284 at 50 % of pass 0). |
| 9 | epyc8 | col_h10_r2 pvf1512c16 (ot-jobs route) | 24.1 | R | S81-COLUMNS | the wave copy on epyc14 is at 6_1_fill (route finished). |
| 10 | epyc7 | COL-CREDIT/spines h9r2c609 gen__s2r2 (spine hold ECO) | 23.8 | R | COL-CREDIT / AUTO-CLOSE2 | spine is not a counted unit. |
| 11 | intel2 | LAYERS2 ladder pv kitM11 | 20.9 | P | STACK-TOOLS | owner already fixed the stack (M10-M12 signal); M11-vs-M12 answer changes no build. |
| 12 | epyc13 | LAYERS2 ladder lep0N kitM11 | 18.3 | P | STACK-TOOLS | as 11; hd_lep0N itself is routing at M12 (HEAD-LEP0N14). |
| 13 | epyc8 | S81-SERDES-1207/serdes__t15__cla3d02796_spread | 16.2 | R | S81-SERDES | arm A passed the signal global route with 0 and is in detail route (55.4 GB). |
| 14 | epyc8 | S81-SERDES-1207/serdes__t4_spread | 15.7 | R | S81-SERDES | arm A signal GRT 0, in detail route (51.8 GB). |
| 15 | epyc9 | S81-SERDES-1207/serdes__t16_spread | 15.7 | P | S81-SERDES | arm A signal GRT 0, in detail route (54.5 GB). |
| 16 | epyc8 | S81-SERDES-1207/serdes__t4_chan | 15.6 | R | S81-SERDES | third arm of t4. |
| 17 | epyc9 | S81-SERDES-1207/serdes__t16_chan | 15.6 | P | S81-SERDES | third arm of t16. |
| 18 | epyc8 | CODEX3-COLHOLD/pv1489a898/seed (hold ECO) | 15.5 | R | none (Codex lane dead) -> SIGN-S81 | no agent reads it. |
| 19 | intel2 | /dev/shm (CODEX-X kit and others, tmpfs) | 15 | - | none -> FLEET | memory-backed files of a dead lane; third review. |
| 20 | epyc9 | CODEX3-COLHOLD/gapped col_h9_r2 pva8c07948 (hold ECO) | 12.2 | R | none -> SIGN-S81 | as 18. |
| 21 | epyc13 | S81-DSDV/t9.sp and t9.fp (M9 arms of c1x_C t9) | 11.5 + 11.5 | P | S81-DSDV | replaced by t9.m12fp. |
| 22 | epyc9 | CODEX3-LEAFREP/clock-seat-native-rcx (hold ECO) | 10.6 | R | none -> S81-BLOCKS | t60 has a record; R20 item E, left alone. |
| 23 | epyc8 + epyc10 | col_h9_r0_p3 pvcd8810ba: COL-CREDIT/m9 (CTS) and ot-jobs (GRT) | 8.9 + 8.6 | R | S81-COLUMNS | a routed database of this unit is kept at epyc10 FLEET-TRIAGE/keep/col_pvcd8810ba_shm and has no record: record it instead of building it twice. |
| 24 | epyc9 | COL-CREDIT/m9 col_h9_r0_p3 cl31d0dc4b | 8.8 | R | S81-COLUMNS | second build; the ot-jobs copy on epyc10 is at GRT. |
| 25 | epyc13 | COL-CREDIT/m9 col_h9_r0_p4 pv70731479 | 8.5 | P | S81-COLUMNS | second build; the ot-jobs copy on epyc10 is in detail route. |
| 26 | epyc7 | COL-CREDIT/spines h9r1c4a4 (2 containers), h9r2c609 gen__bal | 8.1 + 2.0 + 2.0 | R/P | COL-CREDIT / AUTO-CLOSE2 | spines, not counted. |
| 27 | intel2 | KV-DISPATCH/s14r kv3_hub_Ei (rebuild of a recorded unit), kv3_hub_Wo (second build; first is in detail route on epyc7) | 3.7 + 3.7 | P | KV | |
| 28 | intel2 | slw_fe_v1__clfe325744__cl08d14f0d wave rebuild | 3.7 | P | QC | unit is stage 1 + signed (it is a ROUTED-UNVERIFIED row; say so if the rebuild is the fix). |
| 29 | epyc9, epyc9 | COL-CREDIT/m9 col_h10_r0_p4 pv07945c1e (second build; s14_h10r0 is in detail route), ot-jobs col_h9_r0_p3 pv8d734760 | 3.0 + 1.9 | P | S81-COLUMNS | |
Sum 1a: about 530 GB (ESTIMATE: 39 + LAYERS2 96 + serdes 105 + pghB 27 + t3 26 + pvf1512c16 24 + column second builds 40 + DSDV M9 arms 76 + Codex 38 + spines 36 + KV hub 7 + QC 4 + /dev/shm 15).

### 1b. Judgement: real work, but no count soon (about 500 GB)
| # | host | unit / job | GB | owning lane | why |
|---|---|---|---|---|---|
| 30 | epyc8, epyc8, intel2, epyc9, intel2 | AUTO-CLOSE/snap stage-2 closes: col_h10_r1 pvf724da2a 38.0, col_h9_r2 pva119e808 37.4, pvdc7d4221 37.3 (P), pv4754d912 36.1, job 4105728 7.3 (P) | 156 | AUTO-CLOSE2 | timing closure on routed columns whose recipe fails merged DRC (146-210 spacing pairs per column; the ECO "does not close a column", SAYS MDRC-CORES 21:30). The fix under test is a router rule, i.e. a re-route: closure on today's databases is then redone. |
| 31 | intel2 | SIGN-S81/snap stage-2 closes: col_h9_r2 pvb2cd22a7 21.6, pv14626557 21.6, pvea45273b 12.0, pv7c30fd4e 12.0, pvb6ec679e 6.6 (all P) | 74 | SIGN-S81 | as 30. |
| 32 | epyc7, epyc8 | col_h9_r1 pv047ea3b3 hold ECO 22.1; col_h9_r2 pv982ec12c hold ECO 11.9 | 34 | COL-CREDIT, SIGN-S81 | as 30. Keep one h9_r2 and the near-closed h10_r2 pv9ae398c2 as timing-recipe examples; hold the rest until the MDRC-CORES/prl route (epyc7, 26 GB, keep) answers. |
| 33 | epyc7 | DIE-S1-OTHERS: HEAD v3 tiles x6 (9-14 GB each), cktest2 t14_12 16.8, s81_site_14 8.2 (epyc8) | 93 | DIE-ASSEMBLY | die trial with stand-ins; HEAD reset stayed on M9-M12 (recorded deviation); moves no count. Runs at OOM score -1000 and 96 reserved threads (section 3, G5). |
| 34 | epyc9 | AUTO-CLOSE/snap dsdv_slice_lepe_mu_LP__t2 hold ECO 43.3; lepw_mu_LP__t2 drv 8.6 | 52 | AUTO-CLOSE2 | both units carry 16 router violations: they cannot sign off from this database. |
| 35 | epyc13 | HEAD-VIEWFIX hd_spn PG check 45.9; hd_lep0N_w 3.9 (P) | 50 | DIE-ASSEMBLY / HEAD-BLOCK | hd_spn is already stage 1 + signed; a view-fix rebuild for the die. |
| 36 | intel2 | DIE-QC/exact abstracts x7 (slw_st_b_*, slw_stm_v1) | 39 | DIE-QC | die-side strap fix on signed units; all paused. |
| 37 | epyc7 | DIE-S81-KV/s81_v3 die PG (psm) | 31.0 | DIE-S81-KV | die with 133 of 403 real views. |
| 38 | epyc13 | KV-GATES kv3_sys_c_1206215236 drv | 12.2 (P) | SIGN-KV / KV | database that the checker will refuse (record bound to another plan, SAYS KV-DISPATCH 19:13). |
| 39 | epyc7, epyc10, epyc9 | 13 paused "review" render containers (1.4-4.4 GB each) | 45 | wave (visual review) | reviews do not gate stage 1; they sit paused holding memory. |
Sum 1b: about 500 GB if two column examples are kept (ESTIMATE).

### 1c. Total
Clear 530 GB + judgement 500 GB = about 1,030 GB, one server of memory (ESTIMATE). Not on the list because they do lead to a count: the 9 SIGN-QC-HEAD merged-DRC decks (460 GB for up to 9 signed-off units), the QC stage-2 closes (cbf_q01_s2 61, cbx89 57, cl94 42), the hgi v6 / v7 record PG checks (63 + 53), eng__t1 hold ECO (45), the 11 KV hg copies (old leaves: stage 1 only, rebuilt for stage 2, about 60 GB), KV-PC example arms.

## 2. Work that moves no count
| # | what | evidence | owner |
|---|---|---|---|
| N1 | Spine timing closure (h9r2c609, h9r1c4a4; earlier h9r0a/b1/b2/c): spines are not tally units. | census; SPINE-HARDCORE, OVERFLOW-STOP | AUTO-CLOSE2, COL-CREDIT |
| N2 | Column stage 2 while the merged-DRC class is open (rows 30-32): 12 jobs, 264 GB. No routed column can sign off until the class is fixed. | MDRC-CORES 20:30, 21:30 | SIGN-S81, AUTO-CLOSE2 |
| N3 | SIGN-S81 dispatcher launches only at 261 GB free (hub 200). No host reached that since 18:44, so S81 stage 2 has had no new launch for 3.5 h and 4 of its runs died. It will not move at this threshold. | SIGN-S81 18:45, 20:49 | SIGN-S81, FLEET |
| N4 | Die assembly: S81 14-layer global route 0 with 133 of 403 real views; QC kit2 global route 0 then stopped at 11 pin overlaps inside blocks; HEAD tile route with a stated deviation. None is detail-routed with real views; none moves a count. | DIE-S81-KV, DIE-QC, DIE-ASSEMBLY | die lanes |
| N5 | Layer ladder still held in memory after the decision (rows 2, 4, 11, 12). | LAYERS-M10M11 21:43 | STACK-TOOLS |
| N6 | KV hg: 11 copies route with pre-fix leaves (TT -407 ps on the example); they give stage 1 and are rebuilt for stage 2. Allowed by the stage rule; it is double route work. | KV-DISPATCH 19:13, 19:44 | KV |
| N7 | kv3_hgi_v8 detail route: iteration 60, 20-45 violations since about iteration 30, 44.5 GB, started 12-07 10:41. PLATEAU-ACT says hand to an ECO route at the end; the end is not coming. | route log; PLATEAU-ACT 21:17 | KV |
| N8 | S81-WIDEN-BIND: binds held by COORD; its watch posts the same 8-unit FAIL line every 5 minutes. 8 in-outline kits prepared, none at placement. | S81-WIDEN-BIND 21:21-21:54 | S81-WIDEN-BIND |
| N9 | Watcher posts of dead Codex lanes continue (CODEX3-SPINE 21:53, CODEX3-LEAFREP, CODEX2-LEAF74, CODEX2-SERDES, CODEX-X, CODEX-W). | post mtimes | FLEET |
| N10 | PV: 30 copy kits ready and held for the example; the example (kv3_pv_v12e, intel2, 40 GB) is in detail route with no posted number since 18:54 (26,825 at 30 % of pass 0). Fix arm vfix paused in placement (3.5 GB). 31 units wait on one route. | KV-PV 18:54, 19:21; census | KV-PV |
| N11 | svc_lo: 8 units in floorplan / placement, no result yet; svc_hi "overflow 0" claims corrected by the lane at 21:55 (t1_rs 727, t6_rs 30,810). | S81-SVC 21:55 | S81-SVC |

## 3. Memory-guard safety (ot-fairshare memory_guard + FAIRSHARE-MEM hold + earlyoom)
Settings read (EXTRACTED): hosts pause below 48 GB available, resume at 80 GB or more, at most 6 pauses and 8 resumes per 20 s tick, never fewer than 8 running, escape at 40 GB; hub 96 / 160. Launch hold: set below 128 GB, released at 200 GB (hub 180 / 250). earlyoom acts at 3 % (30 GB), prefers openroad. Swap 8 GB per host, none on the hub.
| # | finding | evidence | severity |
|---|---|---|---|
| G1 | The guard answers low memory by pausing, which frees nothing. epyc13: 41 pauses 21:31-21:34, then 8 jobs running (69 of 192 threads) with 634 GB frozen until 21:58. intel2: 28 pauses 21:36-21:38, 11 running, 524 GB frozen until about 21:55. Frozen jobs included first-build detail routes (bk_sel__t2 60 GB, gunit__t1 35 GB, leaf t54, leaf t59). | fairshare logs, census | HIGH |
| G2 | Release is all at once: epyc13 resumed 40 jobs in 2 minutes at 80 GB; available was 73 GB right after with 47 jobs running. The cycle can repeat: resumed routes grow, available falls under 48, mass pause again. | fairshare log 21:58-21:59; status 22:01 | HIGH |
| G3 | The fix of 21:43 (rt/current ot_fairshare.py, mtime 21:43) is not loaded where I checked: the service on intel2 and epyc13 started 20:48, before the file changed. | systemctl show, file mtime | HIGH (check all 7) |
| G4 | Launch hold on all 7 hosts since 19:39-21:56. Release needs 200 GB free, which loaded hosts do not reach (57-150 GB at the census); lanes then move kits by hand to the one unheld host (KV-PC, KV-DISPATCH, S81-LEAF-ERR all did tonight). The hold keeps roughly 130-200 GB per host, about 1 TB fleet-wide, out of use (ESTIMATE). ot-run already admits by declared job memory. | FAIRSHARE-STATUS 22:01; posts | HIGH |
| G5 | Victim order is upside down. DIE-S1-OTHERS HEAD tiles get OOM score -1000 by sudo choom (epyc10 journal 21:53) and run outside the cap (epyc7 reserved_threads 96, running 216 of 192 threads), while 68 jobs on epyc7 were paused, 33 of them for more than an hour. earlyoom picks by size, so the likely victim is a 50-60 GB first-build route or a merged-DRC deck. The hub shield sets one flat score (500) for every tool: no ranking. | conf.json per host, journal, ot-hub-shield | HIGH |
| G6 | never_pause and priority lists are edited per host by hand (merged-DRC decks, die jobs, layer-test kits, a Codex /dev/shm kit). Finished layer-test kits are still exempt. | conf.json on 7 hosts | MEDIUM |
| G7 | FLEET drain 21:49-21:55 (/tmp/ft_hb5.py on the hub): stopped 11 paused column builds (col_h9_r1 x6, col_h9_r0 x5) at 4_1_cts / 4_2_tapbal_grt and wrote them to requeue_once. These are stops, not pauses, and the requeue is a new attempt (three I checked run again on epyc8 / epyc10). About 2.5 h of build each (ESTIMATE). The script chose by stage only; rows 3, 7, 11, 31, 36 of section 1 (about 190 GB) were paused on the same host and untouched. Logged only in /tmp/ft_hubmove.log. | process list 21:54, script text, autopilot state | HIGH (rule 14, "pause don't kill") |
| G8 | Unexplained deaths: SIGN-S81 found 4 stage-2 runs dead, SIGN-KV 2 hgi ECO routes "killed without an error" (20:00-21:24). EARLYOOM-WATCH shows 0 kills on all hosts since 18:00. On epyc10 the user journal has 96 ot-heavy-stop calls in 5 h, 53 of them with no --who. INFERRED: lane stops, not memory kills. | EARLYOOM-WATCH.tsv; journal tag ot-kill | MEDIUM |
| G9 | Host health under the guard: epyc10 unreachable 21:29-21:44 (ssh timeouts; docker inspect of 81 containers took more than 120 s at 21:57; memory pressure 0.5); epyc14 dropped rsync 5 times 20:34-21:11; swap full on epyc14 (8 of 8 GB) and epyc10 (6.8). | HOST-WATCH; my probes | MEDIUM |
| G10 | The 21:22 gap audit ran while epyc10 was failing: it lists as DEAD at least 15 KV units that have live containers on epyc10 (hg x8, pc x7). BLOCKERS inherits that. | GAP-UNITS vs census | MEDIUM |
| G11 | In place and working: deadman timer, off switch, thaw on service stop, no-progress watchdog skips guard-paused jobs, earlyoom watch covers all 7 hosts, pause tiers from R20 are in the code. | units, code | good |
Safer shape (recommendation): (a) no pause for memory at all; when a host is short, stop growth by holding launches and cancel-with-record the lowest tier (section 1 lists them), since only an ended job returns memory; (b) resume one job per tick with a memory check between; (c) launch hold released near 100 GB, not 200; (d) OOM scores by tier set by the controller (rebuild / second arm / stage 2-3 / die trial high, first-build routes and record steps low); remove -1000 from die trials; (e) add 256-512 GB of swap per host on the scratch NVMe (3-6 TB free each; needs sudo, FLEET has it): frozen jobs are cold memory and are exactly what swap is for; test on epyc13 first; (f) restart the controller on every host after each promoted change and post the loaded version.

## 4. Count integrity
- 531 = 472 with evidence + 59 signed-off-only (no hash-bound record; unchanged since R16). Sums per die check (EXTRACTED). Signed off 511: S81 72+49, HEAD 5+26, QC 69+103, KV 83+10, HBM 90+4; active four 417.
- kv3_sys_c is still stage 1 on record 9a23f9a40630, which SIGN-KV calls the superseded database and KV says the checker will refuse: overcount candidate, 1. Third mention.
- "GRT overflow 0" read from the clock-only pass: corrected by S81-SVC (21:55) and KV-PC (20:49); S81-SERDES re-verified its numbers from the signal pass (22:00). Not re-verified in a post: COL-CREDIT h10_r0 M12 "overflow 0" (20:34), S81-LEAF-ERR t54 "overflow 0", SIGN-S81 padded copy "overflow 0", the 12-07 01:00 layer-test line that the stack decision rests on. No count used these numbers; decisions did. Each lane should restate with the signal-pass line. Supporting sign for h10_r0: its detail route is at 4,634 violations at 10 % of pass 0, far below the other columns.
- 11 stage-1 units carry router violations: dsdv lepe_mu_LP__t2 16, lepw_mu_LP__t2 16, lepe_nh_mus_LP__t1 4; leaf t65 9, t16 3; col_h10_r1 pvf724da2a 1; kv3_pc_v1__cl23f6a148 56, kv3_hg_v1p2 19, kv3_hgi_v5 18, kv3_hub_Eo 11, kv3_pc r872e39b5a 6. Stage 1 allows it; none can sign off without a repair route. No lane lists them as a class.
- 9 routed databases have no stage-1 record (GAP-UNITS): col_h10_r1 pve28d14fa, col_h9_r0_p3 pvcd8810ba, col_h9_r2 pvfef7c177, leaf t11, serdes t13, serdes t1__clfe1f0815, slw_su_c__cl19bb38ef, cbx_q10__cl89936551_h, hd_lep0N (old replay). pvcd8810ba and pvfef7c177 are being rebuilt instead (rows 23 and intel2 ot-jobs 22 GB). serdes t1 is correctly held: VSS not proven; the VSS bridge edits the routed database, so the record must be made on the bridged one with a fresh short scan (the lane says it is).
- Routed columns: the 56-57 h9_r2 and 5 h10_r2 records stay stage 1; none is signed; MDRC-CORES showed 46 of 363 markers on e0c088dd were false (wrong core build picked) and 292 are real spacing markers. Correct handling.
- Provisional tile-composed: summary says 7, SIGN-RATE says 12. Both are right (12 composed, 5 of them since routed flat) but no file says so.
- 13 template-member columns still cannot count. Fourth review.
- ROUTED-UNVERIFIED: 6 rows, unchanged.
- 5 groups of stage-1 units share one database hash (hash-variant twins; ot_s81_kp4_dchn counted in S81 and in HEAD). Consistent with "units = plan types + hard-core designs" per die; stated here so nobody is surprised.
- Tally owner column still says S81-COLUMNS 150 / S81-BLOCKS 121 / KV 70 after the 17:05 split; 10 blocker classes have owner NONE (17 at R20), among them KV plan fork, KV period mismatch, die reset / relay stand-ins, private widened kits not assemblable.
- HEAD die export will carry a stated deviation (reset on M9-M12). KV die: 12 of 337 reset nets have an M12 run.

## 5. Rates and 24 h projection
- Stage 1 today (EXTRACTED): 448 (09:05) -> 461 (12:05) -> 469 (15:05) -> 523 (18:05) -> 531 (21:05). +83 in 12 h, of which about 24 were backfilled records. Since 18:05: +8 in 3 h (S81 +1, KV +4, QC +3).
- Need: stage 1 347 / 24 days = 14.5 per day; signed off (878 - 417) / 24 = 19.2 per day.
- Basis for stage 1 (EXTRACTED route logs on epyc7, 9, 13, 14 at about 22:04): most of the 94 detail routes started 17:30-18:30 after the 17:01 incident and are in pass 1 after about 4 h. Two finished examples: col_h9_r0_p5 pv35382794 85,224 -> 10,451 -> 6,092 -> 156 -> 29 -> 0 in 7.0 h; kv_leaf t5 27,661 -> 3,534 -> 1,959 -> 37 -> 0 in 4.6 h. Pass-1 ratios seen: col_h9_r1 about 0.45-0.65 at 50-60 % of the pass, leaves 0.3-0.75.
| family (open) | in detail route now | 24 h estimate |
|---|---|---|
| col_h9_r1 (59) | 31 | 20-30 |
| col_h9_r0 (59, 11 template members) | 10 | 6-10 |
| col_h9_r2 (3), col_h10_r1 (10), col_h10_r2 (7), col_h10_r0 (12) | 2, 1, 3, 1 | 6-10 |
| leaf + kv_leaf (64) | 28 | 12-22 |
| serdes (10) | 6, plus t13 and t1 records | 3-6 |
| svc (24), dsdv (17), other (6) | 4 | 2-6 |
| QC (5), HEAD (1) | 2, 1 | 2-4 |
| KV (70): hgi v6 / v7 records, hub_Wo, pc x2-4, hg copies | 5 | 5-10 |
- Total +55 to +100, central about +80: stage 1 about 610 by 22:00 12-08 (ESTIMATE). Conditions: no mass stop like 17:01 or the 21:49 drain, and the guard does not freeze the routes; each freeze costs every paused route its wall time.
- Signed off, 24 h (ESTIMATE): +3 to +14, central 8. Basis: 9 QC merged-DRC decks (running since 17:20, slow, now exempt from pausing) 4-9; qkd_ahub 1; 3 hgi closes memory-bound 0-3; QC cb stage 2 (3 units) 0-2; S81 columns 0. Signed off stays the schedule risk for the fourth review running.

## 6. R20 items
| R20 # | item | state at 22:05 |
|---|---|---|
| 1 | 17:01 recovery restarted instead of resuming | NOT fixed as a mechanism: the 21:49 hub drain did the same to 11 more units. pvc6e5797f, pv49636389, pv7466df46 have RUNNING rows again. |
| 2 | Memory | Worse in form: guard stalls + launch holds on all hosts (section 3). |
| 3 | Jobs killed for the cap | No new case for threads; G7 is the same act for memory. |
| 4 | 800-900 GB of duplicates | Largely DONE by S81-LEAF-ERR, S81-DSDV, COL-CREDIT, MDRC-CORES, SIGN-KV (posted stops). Left: section 1a, 530 GB. |
| 5 | Columns fail merged DRC, no owner | Owner found (MDRC-CORES + S81-COLUMNS); cause split into false markers / views / real spacing; fix (router rule) under test on one copy. Not closed. |
| 6 | Signed off rate | +0 counted since 18:05, +1 pending. |
| 7 | Column growth over 26 mm | DONE: withdrawn; die stays 32,996 x 25,980 um. |
| 8 | Widened leaf wave | Stopped; in-outline binds held; M2-M12 leaf builds running instead (13 units, 1 past global route). |
| 9 | Stage-2 hook on 166 kits | DONE: narrowed to h9_r2. Proof route still open (row 3). |
| 10 | Six hook loops | DONE: one driver (kit-hooks unit, STACK-TOOLS). |
| 11 | S81-DISPATCH loops | Stopped (SAYS). But S81-DISPATCH.md was written at 21:48 and two containers under S81-DISPATCH/m12 (leaf t38 13 GB, t57 3 GB) were created at 20:47: say who owns them. |
| 12 | Pause order ignores value | Code has tiers now; the memory guard and the reserved / exempt lists override them (G5, G6). |
| 13 | epyc14 in earlyoom watch / bundle push | Watch: DONE. Bundle push: not checked. |
| 14 | 13 template members | NOT done. |
| 15 | svc_lo unsplit | Running, no placement result posted. |
| 16 | hgi v3-v8 | v5 routed (18 violations), v6 / v7 in record checks, v8 stuck (N7), v3 has a structural -835 ps path. |
| 17 | PV kits / KV dead units | 30 kits ready, held (N10). |
| 18 | QC records, strap pins | cbf_q00_s2 and coll_core recorded: DONE. Straps: die-side tie in progress (DIE-QC). |
| 19 | Second route per block for stage 2 | Unchanged; not in any capacity plan I found. |
| 20 | Stale owner columns, unowned classes | NOT done (10 unowned). |
| 21 | Codex leftovers | NOT done: 4 containers 47 GB, watchers posting, /dev/shm 15 GB. |
| 22 | Count items | kv3_sys_c, 59 signed-off-only, 7 vs 12, 6 unverified: all unchanged. |
| 23 | Hub sync | DONE (SYNC-OK 22:02). |
| 24 | FLEET posts under its own name | NOT done: FLEET.md last written 07:25; tonight's drain and guard changes are in no post. |
| 25 | HEAD growth / lep0N | lep0N routing at M12: 146,301 -> 33,239 -> 24,877 at 80 % of pass 2. Fallback arm paused (7 GB). |
| 26 | Stale kit copies | Not checked. |

## 7. Are two more servers justified after the clean-up?
Yes, with conditions (JUDGEMENT on ESTIMATES).
- Supply after clean-up: 1a returns about 530 GB at once, 1b up to 500 GB more: one server.
- Demand already waiting: 64 queued S81 units (25-55 GB each in route, about 2-3 TB), 30 PV copies held for the example (about 40 GB each, 1.2 TB), 49 col_h9_r0 units not yet in route (33-53 GB each), then a second route per block for stage 2 on about 460 units, then merged DRC at 35-64 GB per deck (9 decks hold 460 GB now; about 170 columns to come). Stage 2 and 3 are memory-starved today (N3; SIGN-KV 21:24).
- So the freed server is consumed the same night by the queue; the signed-off rate (2-3 per day against 19) cannot rise without sustained memory for stage 2 / 3.
- Conditions: (1) do section 1a and the guard changes first, they are free; (2) try swap on one host (section 3 e): if frozen jobs swap out cleanly it is worth more than one server; (3) ask for the largest-memory configuration offered, since threads are not the limit (hosts ran at 69 and 80 threads while frozen); (4) say in the request that it is for stage 2 / 3 and the queued columns, so the new hosts are not filled with second arms.

## 8. Problem table (all)
| # | problem | severity | owner |
|---|---|---|---|
| 1 | Memory guard pauses for memory and stalls hosts; mass resume; fix not loaded | HIGH | FLEET |
| 2 | Launch hold on all 7 hosts at a 200 GB release point; 64 units queued | HIGH | FLEET |
| 3 | Hub drain stopped 11 column builds and restarted them; unposted | HIGH | FLEET |
| 4 | Die trials OOM-immune and outside the cap while first-build routes pause | HIGH | FLEET, DIE-ASSEMBLY, COORD |
| 5 | 530 GB of clear duplicates / finished tests / leftovers (1a) | HIGH | lanes named in 1a |
| 6 | 500 GB of work with no count soon (1b), chiefly column stage 2 before the merged-DRC fix | MEDIUM-HIGH | COORD decides; SIGN-S81, AUTO-CLOSE2, die lanes |
| 7 | Signed off: +2 today; S81 stage 2 cannot launch at its own 261 GB threshold | HIGH (schedule) | SIGN-S81, SIGN-KV, SIGN-QC-HEAD, FLEET |
| 8 | Merged-DRC class on routed columns not closed; ECO does not close a column | HIGH (sign-off) | MDRC-CORES, S81-COLUMNS |
| 9 | 9 routed databases without a record; two of them being rebuilt | MEDIUM-HIGH | S81-COLUMNS, S81-SERDES, S81-LEAF-ERR, QC, FLEET |
| 10 | Clock-only "overflow 0" readings not yet restated by 4 lanes | MEDIUM | COL-CREDIT, S81-LEAF-ERR, SIGN-S81, STACK-TOOLS |
| 11 | 11 stage-1 units with router violations, no class owner | MEDIUM | SIGN-KV, SIGN-S81, S81-DSDV |
| 12 | kv3_sys_c counted on a superseded record | MEDIUM | FLEET (counter), KV |
| 13 | 13 template members cannot count (4th review) | MEDIUM | S81-COLUMNS, FLEET |
| 14 | kv3_hgi_v8 route plateau at 20-45 violations, 44.5 GB, 11 h in this container | MEDIUM | KV |
| 15 | PV: 31 units wait on one example with no posted progress for 3 h | MEDIUM | KV-PV |
| 16 | Stops without a caller name (53 of 96 on epyc10 in 5 h); unexplained job deaths | MEDIUM | FLEET (make --who mandatory) |
| 17 | Gap audit wrong when a host times out (15 live KV units listed DEAD) | MEDIUM | FLEET (GAP-AUDIT) |
| 18 | epyc10 unreachable 15 min; epyc14 rsync drops; swap full on two hosts | MEDIUM | FLEET |
| 19 | Tally owners stale; 10 unowned blocker classes | MEDIUM | COORD, FLEET |
| 20 | Codex leftovers and watcher posts | LOW-MEDIUM | FLEET, COORD |
| 21 | FLEET does not post its own actions | MEDIUM | FLEET |
| 22 | Second route per block for stage 2 not in a capacity plan | MEDIUM | COORD |
| 23 | S81-DISPATCH/m12 containers and post activity from a closed lane | LOW | S81-BLOCKS |
| 24 | S81-WIDEN-BIND watch loop posts the same line every 5 min | LOW | S81-WIDEN-BIND |
| 25 | HEAD die reset on M9-M12 (recorded deviation); KV 12 reset nets on M12 | LOW-MEDIUM | DIE-ASSEMBLY, DIE-S81-KV |
| 26 | Provisional 7 vs 12 unexplained in the files; 59 signed-off-only; 6 unverified | LOW-MEDIUM | FLEET |

## 9. Not checked
earlyoom and kernel journals (need sudo: my "0 kills" is from EARLYOOM-WATCH only); whether the 11 drained column builds resumed from a saved database or from scratch (only that new RUNNING rows exist); which change the 21:43 controller file carries; the controller start time on epyc7 / 8 / 9 / 10 / 14; merged-DRC marker files; the content of the 13 paused review containers; AGIdock; HBM; agent transcripts; epyc14 tool-bundle push; localhost (this machine) memory. The census is one sample per host at 21:55-21:58; epyc10 was sampled at 21:57-22:00 after one failed try. Lane attribution is from the work-directory path of each container.
