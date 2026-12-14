# REVIEW R56 (Fable, independent, read-only) - 2026-12-14 01:00 PST

Written without reading posts/REVIEW-R56-1214.md. Nothing was started, stopped, deleted or edited; this file is the only write.

| Summary | |
|---|---|
| Problems | 57: **H 18**, **M 35**, **L 4** |
| Count integrity | **Not stable.** Arithmetic holds (420+32+194+135 = 781; 117+29+166+89 = 401), but two tally writers with different code publish in turn, so the headline alternates 781 / 775; 7 counted units are off their plan outline (6 marked, 1 not); one counted column shows router DRC 0 against 24 fresh real markers; 168 of 401 signed carry real DRC markers (strict 233, still falling). |
| Stage-1 rate vs need | Need 5.7 units/day (97 open, 17 days). Got +32 new records on 12-13, +17 on 12-12. **On paper ahead**, but 53 of the open units have no job and 37 are S81 service / DSDV types whose families have almost no routed example. Die-level routing: 0 of 4 dies, no date. |
| Signed-off rate vs need | HEAD + QC need 1.9/day on the timing basis, 8.9/day on the strict-DRC basis. Got **0 for 2.5 days** (counter flat at 401 since 12-11 12:05). **Not on track.** |
| Strategy | Unit-level stage 1 by Dec 31 is plausible for about 95 % of units. HEAD + QC sign-off and any die-level result are not, on the present allocation. Changes proposed in section 2. |

Labels: **EXTRACTED** = read from the named file or command output. **RE-MEASURED** = I ran the command myself between 00:54 and 01:00 PST. **ESTIMATE** = my arithmetic or inference. Severity: H = can change a count, lose data or miss Dec 31; M = wastes capacity or hides state; L = hygiene.

Short names: PUB = lanes/PUBLISHED-COUNT.txt (run 1214004108, 00:41), SUM = STAGE1-SUMMARY.txt, TALLY = STAGE1-TALLY.tsv, CC = COUNT-CHANGES.tsv, GAP = GAP-AUDIT/GAP-UNITS.tsv (00:20), BLK = BLOCKERS.tsv (00:20). Paths are under hub ~/coord/lanes unless a host is named.

Lane ids: OPS-LANE a637ffd9d206a73a7, KV-LANE a5cd0a13316dc060d, KV-AREA-R59 ac50931791052b0ab, KV-PV6-FRESH a3d25bd62cae14b00, KV-PV-TRIM aef7d17d3e01ede04, KV-PC a2668f5598fc798c1, S81-LANE a092420680d3e203c, S81-COL-LANE aeec90cb2c240882e, S81-DSDV-EXEC a91c08f914a9c9c37, S81-SVC-DSDV-LANE a4379739a43c9dda5, S81-DEAD-TRIAGE abaadba8bb32bdd21, S81-T9-BIND adca2c82e548eff2d, GRT-OVERMACRO a7a8f1b451651381b, GRT-LOCALDENSITY ae167e0da0297246f, GRT-HSTARVED a8c8b5594e1169f13, GRT-NOTCONGESTED a94b29735b79965c7, GRT-TOOLING a8316002aa3bd1121, HEAD-LANE ab5556e83cda78569, HEAD-DRC-B a21ebda1c396224ed, MERGED-DRC-2 a0fbdaf0d9dec39b5, DIE-LEVEL-ROWS a684a119942a8ff78.

---

## 1. Rates against Dec 31

Time left from 12-14 01:00 PST: 17.0 days to the start of Dec 31, 18.0 to its end. Need = open / 17.0 (ESTIMATE). Achieved = EXTRACTED from CC and SIGN-RATE.tsv.

Stage-1 changes per day (CC, my count of rows; "lift" = hold or exclusion lifted, not a new route):

| Day | Added | of which new record | of which lift | Withdrawn | S81 / KV / QC / HEAD added |
|---|---|---|---|---|---|
| 12-10 | 81 | 81 | 0 | 1 | 76 / 2 / 3 / 0 |
| 12-11 | 33 | 31 | 0 | 1 | 21 / 10 / 2 / 0 |
| 12-12 | 17 | 17 | 0 | 0 | 10 / 7 / 0 / 0 |
| 12-13 | 43 | 32 | 10 | 7 | 31 / 11 / 1 / 0 |
| 12-14 to 00:41 | 7 | 1 | 6 | 6 | the six outline-owed units leaving and re-entering (A1) |

| Measure | Now | Target | Left | Need / day | Achieved | Verdict |
|---|---|---|---|---|---|---|
| Stage 1, four dies | 781 (775 without the outline-owed six) | 878 | 97 (103) | 5.7 (6.1) | 32 new records on 12-13, 17 on 12-12 | Ahead on paper; tail is the hard families |
| Stage 1, S81 | 420 | 474 | 54 | 3.2 | 31 on 12-13, mostly columns and leaves | At risk: svc 21 + dsdv 16 open, 24 of them dead with no job |
| Stage 1, KV | 135 | 177 | 42 | 2.5 | 11 on 12-13 (hg family) | Reachable if the four pv trim exports count and the fresh pv kits route |
| Stage 1, QC / HEAD | 194 / 32 | 195 / 32 | 1 / 0 | - | - | Done at unit level |
| Stage 1 under the current pad gate | 625 | 878 | 253 | 14.9 | not tracked | Not reachable; say which number Dec 31 claims |
| Signed (timing), HEAD + QC | 195 | 227 | 32 | 1.9 | 0 since 12-11 12:05 | Not on track |
| Signed, no real DRC marker, HEAD + QC | 76 | 227 | 151 | 8.9 | 0; the number fell (marks added) | Not on track |
| Signed, four dies (owner widened scope 12-12) | 401 | 878 | 477 | 28 | 0 | Not reachable |
| Strict-DRC signed, four dies | 233 | 878 | 645 | 38 | 286 -> 255 -> 233 in two days | Falling |
| Die-level route + merged scan | 0 of 4 | - | - | - | one 16-tile HEAD window scanned | No date |

**ESTIMATE** The strict number will keep falling: 270 signed databases are judged (102 proven, 168 fail = 62 % fail); 131 are unknown. At the same ratio the sweep ends near 150 strict, of which 30 S81 units have no database and can never be proven without a rebuild.

---

## 2. Strategy: is it sound, and what I would change

**Verdict (ESTIMATE).** The unit-routing track works and is the only part on schedule. Three things are on the wrong track:

1. **Sign-off for HEAD and QC has no throughput at all**, while it is half of the Dec 31 scope. Three owner instructions now pull in different directions: Dec 31 scope (sign-off HEAD + QC), 12-12 (start S81 and KV sign-off lanes), 12-13 (routing first, no new big non-routing launches). COORD should put this conflict to the owner in one line and, until answered, treat HEAD + QC DRC repair as routing work (it is local re-routing of 32-96 GB jobs).
2. **Plans keep moving under counted units.** S81 has q6c (plan of record), q6d (candidate, full bind 7 errors), q9 / q9c proposals and an older 33.03 mm plan still used somewhere; KV has at least five plan shas in live kits (8357b39a, 854ef6d4, 89415e5a, 7edc8240, 51f87052). Each new row costs a bind on one host and creates a slot mismatch on a counted unit. Freeze one plan per die for counting until Dec 31; private rows carry a named merge owner and date.
3. **Capacity is not the limit; inputs and one host are.** 57 % of fleet memory and 46 % of threads are free (RE-MEASURED) while 53 open units have no job, because the source tree and the bind chain live only on epyc10 and intel3 has no disk.

What I would change, in order:

- a. A **QC DRC repair lane with a daily number** (8 units/day), using the HEAD-DRC-B method (rip the nets of the real markers, re-route on a copy, fresh drc_truth, short scan, PG). No existing lane can take it: QC-HEAD-LANE wrote "Too loaded" on 12-14 and QC-LANE-R59's last line is 12-13 16:30. New lane proposed: **QC-DRC-REPAIR** (independent work, no mover). HEAD-DRC-B keeps HEAD.
- b. **One HEAD die-level pass end to end** (T4 re-cut with the hd_ctl rebind, merge, all-layer scan, PG, export). HEAD-LANE owns it with DIE-LEVEL-ROWS' clip recipe; it is the only die that can show a die result by Dec 31.
- c. **Copy the source tree to epyc13 once** (665 GB free there) and run binds and kit generation on two hosts; free intel3 (950 GB of memory idle).
- d. **Example first for dsdv and svc**: 37 open units wait on two or three examples. Give those examples the Fable planning and the quiet host; stop sibling launches until one routes.
- e. **Stop the automatic stage-2 loop from starting new jobs on unsigned non-scope units** while routing is the focus (20 such containers now, six started in the last half hour).
- f. **Say on every report which stage-1 number is the Dec 31 claim** (781 routed, 625 under the pad gate, 263 clean) and whether "stage 1 on all four dies" includes a die-level route.

---

## 3. Problems

### A. Count integrity

A1. **[H] Two tally writers, two code versions; the headline alternates.** EXTRACTED CC: run 1213234700 (23:46) lifts six units, run 1214001230 (00:05) removes the same six with "OUTLINE MISMATCH", run 1214004108 (00:41) lifts them again. EXTRACTED ~/.local/bin/count-tally-after-scan.sh (edited 12-13 23:50) runs the patched copy in ~/coord/tools-patched/089f41bea057-outline1214; ~/.local/bin/count-hourly-tick.sh runs tools/count_hourly.py, which pins rt/current (line 5), unpatched. PUB line 1 still says "One writer". RE-MEASURED 01:07: two `count_hourly.py --force` processes ran at once (started 01:05:00 under `sh -c`, and 01:05:29 under `timeout` from the tick script), so there are three count writers on the hub. At 01:1x OPS-LANE wrote the same diagnosis into CC; at 01:11 PUB read 782 (run 1214010637, one new KV record) and both scripts were unchanged (mtimes 12-08 and 12-13 23:50), so the alternation can recur at any hourly tick (ESTIMATE). Owner: OPS-LANE.

A2. **[H] The outline-owed rule lives in an untracked hand copy with no test.** RE-MEASURED: `git status` in ~/coord shows `?? tools-patched/`; 0 of 647 test files in the copy mention outline_owed; rt/current has 0 hits. The copy is a full tools tree frozen at 089f41bea057, so the next release makes the tally run old code for everything else. AGENTS.md: merge at once. Owner: OPS-LANE (merge through the queue with a test, then delete the copy).

A3. **[H] Three of the six outline-owed units are KV records narrower than a plan that was grown on purpose.** EXTRACTED TALLY slot_fit: kv3_hg_v1p2 1278.72 vs plan 3818.88 wide, kv3_hub_Eo 1278.72 vs 3818.88, kv3_sys_c 2160 vs 4320. The mark says "plan row owed", but here the layout is owed, not the row (owner 12-08: KV area increase immediately). kv3_hg_v1p2 also carries old stack, default parameters ("never signed until rebuilt") and router DRC 19. The identical case kv3_hub_Wo (1278.72 vs 3818.88) is **not** counted: held by COUNT-DO-NOT-COUNT row `db:edf4290de338c77e/` C-RECORD-WIDTH. Same class, two treatments. kv3_sys_c is DEAD with no job and no next action in GAP. Owner: OPS-LANE (mark text "rebuild at plan width owed" for record-smaller-than-plan; treat Wo and Eo alike), KV-LANE (rebuilds; sys_c has no mover), COORD (one line to the owner: does the 12-13 rule cover records smaller than a grown plan).

A4. **[M] A seventh off-outline unit is counted with no mark.** EXTRACTED CC 12-13 19:12: QC cbf_q00_s2 "stage1 yes ... OUTLINE MISMATCH 1952.64x3352.32, plan 1235.52x2531.52", four hours before the patch existed; TALLY row: slot_fit blank, outline blank, obligation "DRC FAIL: 9 real markers". Owner: OPS-LANE.

A5. **[M] The outline column is not a measured read.** RE-MEASURED on TALLY: `outline` is blank on 752 of 781 counted rows (25 PRIVATE-KIT, 4 PRIVATE-OUTLINE). EXTRACTED S81-LANE.md line 345: counted ot_s81sl_leaf__t44__clf4ea6d4b is 1442.88 wide, the q6c row is 1598.4; its TALLY row has no slot mark. The check compares against some plan, not stated which. R64 decision 5 not done. Owner: OPS-LANE (TALLY-HYGIENE work), S81-T9-BIND (name the plan).

A6. **[H] A counted column shows router DRC 0 while a fresh full check finds 24 real markers.** EXTRACTED S81-COL-LANE.md entry 81 (RE-MEASURED by the lane, db 595397bd616d): col_h9_r0_p1__t1__pva2e3974f, 4,175 markers, 24 real; "Codex's route-window 0 on 1568 wires" was the earlier figure. TALLY: stage1 yes, drc_router 0.0, router_drc blank, outline PRIVATE-KIT. Four more lifted columns (pv4cfde03b, pvd7af8531, pv5b02e93b, cld01bb4ae) show 0.0 and are only now being checked. The routed tier stands; the "ROUTER DRC > 0: 39" line and the DRC row are understated. Owner: S81-COL-LANE (post results), OPS-LANE (a window result must not fill a whole-design field).

A7. **[M] "EVIDENCE" is claimed for all 781 while its own definition is not met for 40.** EXTRACTED SUM: "EVIDENCE = hash-bound, short scan 0, powered"; PUB: unscanned 40 (S81 27, KV 12, QC 1). Pending scans were 25, 30, 37 in earlier reviews: growing. RE-MEASURED: drc_router empty on 64 counted rows (KV 26, QC 24, S81 11, HEAD 3); record id blank on 62. Owner: OPS-LANE.

A8. **[H] The headline leads with "signed 401" although 168 of them have real DRC markers.** EXTRACTED PUB: DRC proven 102, unknown 131, fail 168 (HEAD 15, KV 44, QC 104, S81 5); strict 233. Owner rule 12-03: sign-off = timing pass + DRC 0 + routed export. The strict line was 286 at R55, 255 at R64. Owner: COORD (lead with the strict three numbers, as the owner asked on 12-12).

A9. **[M] Open-unit numbers disagree because of A1.** PUB 97, BLK header and GAP 104 (GAP read the unpatched 00:05 tally, then one KV unit routed). Every :20 gap run will show six units open that PUB counts. Owner: OPS-LANE.

A10. **[M] "Current plan" is not one thing.** SUM says "current plan"; S81 counting uses q6c for some checks and another plan for others (A5); KV kits run on five shas; SIGN-RATE.tsv still prints `any=639` beside 495. State per die the plan sha the tally checks against. Owner: OPS-LANE, S81-T9-BIND, KV-AREA-R59.

A12. **[M] COUNT-CHANGES.tsv was corrupted by a hand edit racing the tally.** RE-MEASURED 01:11, last line of CC: the OPS-LANE comment "# 2026-12-14 01:1x OPS-LANE (COORD): rows 663-675 episode ... The reason text \\hold" runs straight into "2026-12-14 01:05 run 1214010502-2eae3c79 KV kv3_hg_v1__r88f4bfb40 stage1 no ... stage1 yes" on the same line. The row for the newest counted unit now sits inside a comment line; any reader that skips `#` lines loses it. Owner: OPS-LANE (repair under the tally lock; append notes only through the lock).

A11. **[L] Explorer snapshot is 3.2 days old** (PUB: "explorer searched 12-10 19:25"); awaiting pack 230 -> 233 -> 271. Open since R54. Owner: OPS-LANE.

### B. Checks that can pass without looking

B1. **[H] The input holder still drops lane-dir lines silently; the sweep that deleted two result trees runs every 20 minutes with --apply.** EXTRACTED OPS-LANE.md line 1886 (S81-T9-BIND/rows deleted 04:05:24 UTC, holder file listed the lane dir) and the 23:44 notice; RE-MEASURED: evidence/OPS-LANE/input-holder-warn-1214.patch exists (23:42), rt/current ot_input_holder has 0 WARN lines, ot-sweep.timer last ran 00:40. A notice to lanes is not a fix. Owner: OPS-LANE (install; better: an unparsable or dropped holder line holds the whole lane).

B2. **[H] run-item deletes stage results on relaunch.** EXTRACTED S81-LANE.md 12-14: "run-item always starts with rm -rf <kit>/gen <kit>/rtl <kit>/geom"; leaf t3 lost about 5 h of placement. The remedy adopted is a lane promise to copy first. Owner: GRT-TOOLING (run-item refuses when a stage database exists unless told to discard), OPS-LANE (release).

B3. **[M] Lane liveness is read from file times that a hub commit rewrote.** RE-MEASURED: every post has mtime 12-13 23:44-23:45 (commit c3ebe306c57 "commit uncommitted append-only log lines", about 120 files). GAP-AUDIT/live_lanes.txt (00:20, "post under 3 h old") lists 55 live lanes including COL-CREDIT (last dated line 12-12 09:24), DIE-QC (12-12 09:22), ATTEND, DIE-ASSEMBLY. Owner: OPS-LANE (read the last stamp inside the post).

B4. **[M] FLEET reports a pause that is not there, or pauses against the owner's order.** EXTRACTED COORD.md 23:56 and 00:27: "Auto-held (pause, not kill) ... prd-s2eco-dp_ot_s81sl_leaf__t32". RE-MEASURED 00:56 epyc8: 21 containers, 0 paused. Owner 12-13: remove the pause mechanism. The same writer repeats "epyc14 ... T3 + the 851-tile cut live there" every 10 minutes; T3 was deleted on 12-12. Owner: OPS-LANE.

B5. **[M] A class name contradicts the log.** BLK: rs__t2_att "S81-DRT-DIVERGING"; S81-SVC-DSDV-LANE.md 00:55 (EXTRACTED log): GRT iteration 3 of 10, overflow falling 1,767,641 -> 508,690, no detail route yet. Owner: OPS-LANE (class from the log, not from an old note).

B6. **[M] Kit submission accepts incomplete inputs; lanes find each gap by failing.** EXTRACTED S81-DEAD-TRIAGE.md: rs__t2 submitted as spec_lo_t2i, t2j, unit "geom10" (tenth try): unknown plan key in an old tools release, then a missing results link. KV-PV6-FRESH.md: gen_lint SEAT-MISS 128 of 424 after the lane's own shortcut, plan sha replaced (89415e5a -> 7edc8240) within hours, kit generation blocked 33 min on a default disk request. R64 item 7 (rs__t2_att, same cause twice). Owner: GRT-TOOLING (one pre-submit check: tree complete, release has the plan keys, seats resolve), the lanes named.

B7. **[M] Stamps.** EXTRACTED OPS-LANE.md tail: lines read "- OPS-LANE $(date +%H:%M) PST:" (unexpanded); KV-AREA-R59 "09:05 UTC" written at 08:54 UTC; S81-SVC-DSDV-LANE "00:55 PST" in a file last written 00:50. R64 decision 20 not done. Owner: OPS-LANE, all lanes.

B8. **[M] Codex lifts were accepted on Codex's own window figures.** Four S81 columns were lifted on 12-13 on a "written lift"; the first one checked in full fails (A6). Owner: S81-COL-LANE; COORD rule: a lift needs a full-design check by a non-Codex lane.

### C. Wrong tracks

C1. **[H] No sign-off throughput for the Dec 31 scope.** EXTRACTED SIGN-RATE.tsv: 495 (401 + 94 HBM) on every hourly row from 12-11 12:05 to 12-14 00:05. QC: 104 signed units with real markers, no lane repairing them (QC-HEAD-LANE.md 12-14: one reroute, one cbf build, "I start nothing on HEAD"). HEAD: HEAD-DRC-B works one unit at a time (hd_lep0N, 37 real, ECO launched). Owner: HEAD-DRC-B (HEAD, parallel units), new lane QC-DRC-REPAIR; COORD for the owner question in section 2.

C2. **[H] Die-level work has no mover for the closest die.** BLK: eight die rows first seen 12-06 / 12-07, six with fix_running "no". QC-HEAD-LANE.md 12-14: "please spawn a HEAD lane" for the lep0N view swap and T4 re-cut. DIE-LEVEL-ROWS.md UPDATE 6: "No further windows run" by COORD decision. Owner: HEAD-LANE with DIE-LEVEL-ROWS.

C3. **[H] S81 growth rows are being bound before the no-growth arms are measured.** S81-T9-BIND.md 00:50: "(4) Growth rows in build: t6c +181.44 W ..., t7c +129.6 H, t72 2099.52 W, t8 growth next, rs family after". The arm-A probes (M9 grant, outline unchanged) for t8 and t6 have not started (GRT-OVERMACRO.md: "No probe started yet"). Owner rule 12-07: layers before growth; R63 and R64 asked to freeze. Owner: S81-T9-BIND.

C4. **[M] t72 growth row has no mechanism.** S81-T9-BIND's own caveat: "widening does not spread band ft11_i; pin windows are die-fixed"; GRT-LOCALDENSITY.md: needs width >= 2100 or bands moved to the E / W edges. Binding 2099.52 before the band decision spends a bind slot for nothing. Owner: GRT-LOCALDENSITY (decision), S81-T9-BIND.

C5. **[M] rs__t2_att is built again at a size already shown to fail while the size that routed is counted.** TALLY: counted record 1512 x 1857.6. Running: dpkit on epyc13 at the plan 1512 x 1736.64, GRT overflow 1.77 M at start, lane's own projection about 100,000 at iteration 10 against a 20,000 limit. Adopt the 1857.6 row (S81 may grow); that also gives the rs family its sizing. Owner: S81-T9-BIND (row), S81-SVC-DSDV-LANE (stop by exact id at iteration 10).

C6. **[M] KV "lineage pending" has become the normal state.** KV-LANE.md 00:07: lineage hold released "with PLAN-LINEAGE.txt as the owed-plan-row mark"; new kits on 854ef6d4, 7edc8240. Nobody is named to fold the rows into 8357b39a. Owner: KV-AREA-R59 (one merged plan row set, date).

C7. **[M] S81-COL-LANE spends its slots re-checking counted columns while nine open column units have no job.** GAP: S81-COL-LANE RECORD-BOUND-NOT-ROUTED 5, ROUTED-DB-NO-EXPORT-RECORD 4, all DEAD; S81-COL-LANE.md: five 64 GB drc_truth runs on counted padloop databases. Owner: S81-COL-LANE (export the four routed databases first).

C8. **[M] The automatic stage-2 loop keeps starting non-routing jobs.** RE-MEASURED docker ps: 20 `prd-s2eco-*` containers; started in the last 30 min: kv3_pv_v12e, kv3_pv_v6ne, leaf t43, kv_leaf t4, kv3_pc r85c02c25c, kv3_hg_v1p6 (on the hub). COORD.md 23:40 and 00:11: the top memory users on epyc10 at MemAvailable 2.4 % were prd-s2eco jobs. Owner 12-13: no new big non-routing launches. Owner: OPS-LANE.

### D. Stuck, duplicate, ownerless, conflicting

D1. **[H] Two lanes hold 78 of 104 open units.** GAP live_owner: KV-LANE 43 (28 pv), S81-SVC-DSDV-LANE 35. 53 units DEAD with no job (S81-SVC-DSDV-LANE 24, KV-LANE 13, S81-COL-LANE 9, S81-LANE 7); 39 of them unchanged since the previous run; 72 of 104 rows "same". Owner 12-11: independent work gets its own lane. The executors already exist (KV-PV6-FRESH, KV-PV-TRIM, KV-PC, S81-DSDV-EXEC, S81-DEAD-TRIAGE): put them in GAP as owners with their unit lists. Owner: OPS-LANE (table), KV-LANE and S81-SVC-DSDV-LANE (hand over lists).

D2. **[M] Duplicate jobs on one unit.** GAP and RE-MEASURED docker ps: svc_hi_dsdv_svc_pvso_entry__t2_rs on epyc9 (8 h) and intel3 (20 h, on the full disk); dsdv_slice_lepw_mu_C__t1 on epyc14 and epyc9; ot_s81sl_leaf__t36 two Codex GRT jobs (27.5 and 25.5 CPU-h, epyc7 / epyc8) with Codex out until Dec 18; kv3_pc r882954158 three jobs. Owner: S81-SVC-DSDV-LANE, S81-DSDV-EXEC, S81-LANE (t36), KV-PC.

D3. **[M] hd_lep0N has three movers again.** HEAD-DRC-B ECO on v9 (epyc8); `prd-s2eco-dp_hd_lep0N` from the automatic loop (epyc9, 3 h; 46 GB on epyc10 at 23:40); BLK row 1 still describes v8h and REAL10 arms. R55 item 4 repeated. Owner: HEAD-LANE (one arm, stop the others by exact id).

D4. **[M] Containers with no owner.** RE-MEASURED: intel3 `jolly_chatterjee` (mount HEAD-DRC-A/hd_host_w, 0 % CPU, 18 h); epyc7 `zen_mendel`; epyc9 `dpkit-kit` (20 h) and an `otc` 4 days old; epyc14 `otc` 36 h and 29 h; epyc7 29 h; epyc8 26 h. Owner: OPS-LANE (attribute), HEAD-DRC-B (hd_host_w).

D5. **[M] PUB still assigns the open units to lanes that no longer exist.** SUM "remaining by owner": S81-SVC 21, S81-DSDV 16, COL-CREDIT 9, S81-WIDEN-BIND 8, KV-PV 28, KV-DISPATCH 3, ATTEND 1. Open since R55. Owner: OPS-LANE.

D6. **[H] The bind chain on epyc10 paces both S81 and KV.** S81-T9-BIND queue (EXTRACTED 00:50): t29c re-post, F2 row, t6 arm A running, t6c, t7c, t72, t8 growth, rs__t5, seven q6d re-binds. KV-AREA-R59 binds and KV-PV6-FRESH "--hosts epyc10" share the host. S81-LANE.md: the source tree and kit-store "exist only on epyc10"; COORD refused the copy to epyc13. COORD.md 00:12: epyc10 load 244 / 96, 27 GB free memory. RE-MEASURED 00:56: epyc13 load 25, 756 GB available, 665 GB disk. Owner: OPS-LANE (copy the tree to epyc13), S81-T9-BIND (second bind stream there).

D7. **[M] Bind results deleted by a placement rule, then asked for again.** GRT-OVERMACRO.md: p_t6 bound dir "was deleted (root-device rule)", bindrows/ empty; the probe waits for a re-bind in the same serial chain. KV-AREA-R59.md: views built on scratch3, then "no work on scratch3", ot-delete skipped, pv_v3b view still there. Owner: OPS-LANE (move, do not delete, a bound dir), KV-AREA-R59.

D8. **[M] Lease renewer and owner work against each other.** DIE-LEVEL-ROWS.md UPDATE 6: 79 GB on epyc13 cannot be freed; markers removed by the owner are re-created (+48 h). Hub crontab line 45: keep_renew_all.sh --apply every 10 min. Yet rows/ (B1) had no marker. Owner: OPS-LANE.

D9. **[M] Posts carry other lanes' text.** The OPS-LANE 23:44 notice is appended inside at least ten lane posts; VIEW-CANARY alerts are appended to KV-LANE and QC-HEAD-LANE; lanes answer "hourly push" and "BLOCKER-PUSH" lines by restating state. Owner: OPS-LANE (notices go to one file).

D10. **[M] Counted KV child views have no live copy.** KV-LANE.md 00:17 VIEW-CANARY: nine counted views (qkd_kvs_pcc, qkd_kvs_pcf_h_head_p, kv3_astk and six more) "have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING)"; QC one (sle_cland_w515_s_201). Any pc / pv kit generation may fail on it. Owner: KV-LANE, OPS-LANE.

D11. **[M] kv3_pc_v3: the only job on the open unit is the Codex DO_NOT_COUNT canary** (BLK RUNNING-IN-PLACE pc_v3 note). No production kit. Owner: KV-PC.

D12. **[L] Review numbering.** This round is R56, but REVIEW-R56-1212 through REVIEW-R64-1213 exist; the brief names R55 / R54 as previous although R64 (12-13 22:10) is the latest. "R56 item n" is now ambiguous. Owner: COORD.

### E. Wasted capacity, agents included

E1. **[H] More than half the fleet is idle while units wait.** RE-MEASURED 00:56 (load / threads, MemAvailable, scratch2 free): epyc10 72 / 96, 514 GB, 545 GB; epyc13 25 / 96, 756 GB, 665 GB; epyc14 29 / 96, 546 GB, 182 GB; epyc7 52 / 96, 669 GB, 235 GB; epyc8 81 / 96, 446 GB, 147 GB; epyc9 109 / 96, 266 GB, 186 GB; intel2 51 / 112, 427 GB, 85 GB; intel3 10 / 112, 950 GB, 0 GB. Sum: load 429 of 800 threads; 4,574 of 8,056 GB memory available. Admission is by memory (owner 12-03, 12-13); the real limits are disk and where the inputs are. Owner: OPS-LANE.

E2. **[M] Repeating writers.** OPS-LANE.md (451 KB) gets a 13-line intel3 block every 5 minutes; COORD.md (1.85 MB) gets FLEET disk lines every 10 minutes; KV-AREA-R59 a disk line every 5 minutes. posts/ is 1.5 GB on a hub with 85 GB free. R64 decision 18 not done. Token use per lane is in no file. Owner: OPS-LANE, COORD.

E3. **[M] Agent count.** LIVE-LANES.tsv has 74 rows; about 55 post files changed since midnight. With 104 open units that is roughly one writing agent per two open units, while 53 units have no job. Owner: COORD (fewer watchers, more executors on dead units).

E4. **[M] Export gates slower than the builds.** KV-PV-TRIM.md: before / after check_drc plus a special-wire DEF diff ("census step ... > 1 h") on v2, v2n, v6n, v7 after the owner released the lineage hold; four near credits waiting since 12-13. Owner: KV-PV-TRIM (export on the short scan and PG, post the DRC delta after).

E5. **[M] Codex leftovers.** RE-MEASURED intel3: CODEX-VISUAL-1212 359 GB; t36 Codex jobs (D2). CODEX-HARVEST's last line is 12-13 22:30. Codex is out until Dec 18 21:59. Owner: S81-LANE for t36; OPS-LANE for the disk after a CODEX-HARVEST keep list.

### F. Disk, memory, safety

F1. **[H] intel3 scratch2 has 0 bytes free and jobs still run there.** RE-MEASURED 00:57: 3.5 T used 100 %; containers prd-s2eco col_h10_r2 pv7a8a5452 (800 % CPU, 34 GB), dpkit pvso_entry__t2_rs (20 h), one idle. Largest dirs (du, GB): kw43-wave-1109n 1,165; CODEX-VISUAL-1212 359; COL-CREDIT 202; PLACE-KV 131; MERGED-DRC 121; S81-INT-R3 90; kw45 87. 194 keep markers. OPS-LANE.md logs "free=0MB" from 07:39 UTC onward and raises an alarm; no delete or move is posted. R64 decision 10 not done. A database written now will be truncated. Owner: OPS-LANE (within the hour: keep lists from S81-COL-LANE and S81-LANE, then ot-delete).

F2. **[H] The hub is at 85 GB on both scratch2 (98 %) and root (81 %) and runs builds.** RE-MEASURED: dpkit svc_hi_dsdv_svc_rs__t5 (6 h) and four prd-s2eco hg jobs on intel2. The hub holds the coordination tree, the queue repository and the tally; about 120 post files were uncommitted until 23:46. Owner: OPS-LANE (no builds on the hub while under 200 GB; S81-SVC-DSDV-LANE moves rs__t5 at its next stage boundary).

F3. **[H] earlyoom is unchanged and killed again today.** RE-MEASURED on all eight hosts: `earlyoom -m 3,2 -s 100,100 -r 300 -n --prefer ...`. EXTRACTED MERGED-DRC-2.md: 08:35:49 UTC epyc10 "mem avail 19933 of 1007000 MiB ... SIGKILL ... openroad (VmRSS 8657 MiB)", a small job killed for others' peaks; OPS-LANE.md tail: one SIGTERM and seven SIGKILL at epoch 1797237309-19. R64 decision 8 not done. Owner: OPS-LANE (admit by measured peak on epyc10 and cap concurrent prd-s2eco there; see C8).

F4. **[H] Four more hosts are at 97-99 %.** RE-MEASURED: epyc8 147 GB, epyc14 182 GB, epyc9 186 GB, epyc7 235 GB. ot-run holds a job when the projected free space falls under 50 GB (OPS-LANE.md line 439), so kit generation stalls silently (KV-PV6-FRESH, 33 min). epyc8 carries six pv / svc routes 12-23 h old. Owner: OPS-LANE.

F5. **[M] scratch3 is the root device on five hosts.** RE-MEASURED df: identical size and free space for / and /srv/opentallas-scratch3 on epyc10 (157 GB), epyc13 (298 GB), epyc7 (205 GB), epyc9 (146 GB), intel2 (85 GB). KV-AREA-R59 views and the rt-data tree (ot-tools-follow Environment OT_RT_HOST_DATA) sit there on epyc10 and epyc13. A full root stops the host. Owner: OPS-LANE.

F6. **[M] Swap is nearly exhausted where memory spikes.** RE-MEASURED: epyc13 7 of 7 GB used, epyc10 5 of 7, hub has none. Open since R55 (F3). Owner: OPS-LANE.

F7. **[L] ot-run default disk request (60 GB) is far above measured kit sizes** (KV-PV6-FRESH: 4.4 GB measured), which turns nearly-full hosts into blocked hosts. Owner: GRT-TOOLING.

### G. Die size and growth

G1. **[H] The S81 plan of record is 34.240 x 25.980 mm and the owner has not been told.** EXTRACTED S81-LANE.md line 328 (plan q6c RE-MEASURED by the lane). The owner accepted 33.90 x 26.53 (12-09) and the standing record says "at most 34 x 28 mm (growth allowed, report size)". HOURLY-WRITEUP lists it as open question O8; OWNER-RULES has no entry. Queued on top: t6c +181.44 um in die x (34.42 mm), t72 widen, t7c +129.6 um height, rs__t2_att +120.96, rs__t1_rs 552.96. "S81-DIE-LANE owns the sum": its last line is 12-12 22:10. Owner: S81-T9-BIND (post die size and overshoot after every bound row, as the 12-08 rule requires), COORD (one line to the owner).

G2. **[M] t6c changes 18 types** (S81-T9-BIND: "18 types change, none counted"). Check that against TALLY before binding; a moved neighbour of a counted unit becomes a new slot mismatch. Owner: S81-T9-BIND.

G3. **[M] rs family has no size.** GAP: svc_hi rs 4 dead / 4 running, svc_lo rs 5 dead / 2 running, rs_w 1 dead; new today svc_lo rs__t3 and t5 "FAIL-PLACE-HPWL", rs_w__t1 "FAIL-PREFLOOR". Sizing waits on rs__t2_att (C5). Owner: S81-SVC-DSDV-LANE, GRT-NOTCONGESTED.

G4. **[L] KV die is inside the reticle with room.** EXTRACTED KV-LANE.md / KV-DIE-LANE: plan 8357b39a 19.077 x 27.043 mm against 26 x 33. The private rows (854ef6d4 one rect; 4320-wide hub_C and sys_c already in the plan) do not change it per the lane. No action; keep the line in each KV-AREA-R59 post.

### H. Codex

H1. **[M] No second reviewer.** REVIEW-R60 to R64 codex files are 650-760 bytes (stubs); Codex is out until Dec 18 21:59, so this round has none either. Lifts and DO_NOT_COUNT rows written by Codex need a Claude owner until then (B8, D11, E5). Owner: COORD.

---

## 4. Previous review items not done

From R64 (12-13 22:10, the latest), decisions 1-20, checked against the files above:

| R64 decision | State now | Evidence |
|---|---|---|
| 1 DRC repairs alongside routing | HEAD partly (one unit); QC not done | C1 |
| 2 QC lane | Created (QC-LANE-R59), silent since 12-13 16:30 | post last stamp |
| 3 DIE-LEVEL-ROWS | Created; 16-tile scan done; then stopped by COORD | C2 |
| 5 Tally hygiene | Lane exists; outline and router-DRC columns still empty | A5, A7 |
| 6 Export pv_v7 and trimmed v2 | Launched 08:20 UTC; none counted | E4 |
| 7 q6d bind, merge the checker patch, freeze growth | Bind ran (7 errors); merge not verified by me; growth not frozen | C3 |
| 8 earlyoom | Not done | F3 |
| 9 Use epyc13 | Partly (8 containers, 756 GB still free) | E1 |
| 10 Disk within the hour | Not done (intel3 0, hub 85 GB) | F1, F2 |
| 11 Attribute the rows loss | Done (ot-sweep, holder bug); fix not installed | B1 |
| 13 Owners for units of silent lanes | GAP yes; PUB no | D5 |
| 15 Checks that pass without looking | No receipt found | B1, B2, B6 |
| 16 Report the stage-1 definitions | Partly (pad-gate and clean lines exist; no statement of the claim) | section 2 f |
| 17 Stop silent jobs by exact unit | Orphans remain | D4 |
| 18 Retire repeating writers | Not done | E2 |
| 19 Merges | Not done: GRT-TOOLING bundle "did not push"; outline patch local; q6d patch not verified | A2 |
| 20 Stamps | Not done | B7 |

Not re-checked by me: decisions 4, 12, 14.

From R55 / R54 still open: pending short scans (25 -> 40, A7); explorer snapshot of 12-10 (A11); one arm on hd_lep0N (D3); owner names in the tables (D5); the S81 outline report to the owner (G1); FLEET's "out-of-scope writers" question still asked every half hour (B4); swap (F6).

---

## 5. Replication outlook per die (ESTIMATE on the EXTRACTED figures)

- **HEAD**: 32 of 32 routed, 29 signed, 14 strict (10 proven, 15 fail). hd_lep0N still old stack. Per-unit DRC repair works (HEAD-DRC-B) at about one unit per day; 15 units need two to three parallel repairs to finish by Dec 31. Die level: only die with tiles and a merge recipe; needs the T4 re-cut lane.
- **QC**: 194 of 195 routed, 166 signed, 62 strict (104 fail). Repairs are the same class repeated across sle / slw variants, so one proven recipe should replicate; nobody is running it. Without a repair lane QC ends Dec 31 near 60 strict.
- **S81**: 420 of 474. Leaves replicate (7 new records on 12-13). Columns count but all 207 lack a valid merged deck and 0 are signed. Service and DSDV (37 open) have one or two routed examples (rs__t3_rs, rs__t2_att at a grown size) and many distinct failure classes: expect 10-20 of them still open on Dec 31 unless the examples get priority. Die: plan not frozen, width over 34 mm.
- **KV**: 135 of 177 (6 old stack, 3 owed a rebuild at plan width). hg family replicated on 12-13 (6 units). pv: four trim exports are near credits; the rest need the new-form kit to route once (pv_v3e in GRT, pv_v6 fresh in generation), then 20 siblings follow one class. pc: 7 on a repaired script not yet proven. KV is the die most likely to finish unit stage 1.

---

## 6. Limits of this review

- Read in full: PUB, SUM, BLK (class / owner / state columns), GAP (all columns, by script), CC, DIE-BOUND, the last third of OWNER-RULES-1206.md, R55 head and sections list, R64 head, sections 3-5. DIE-OBLIGATION only as a per-die count (S81 204, QC 125, HEAD 20, KV 7). Posts: tails of 2-2.6 KB for the 21 lanes in the brief plus COORD, QC-HEAD-LANE, HEAD-RECUT, SIGNED-DRC-SWEEP2, S81-SIGNOFF-OTHER-LANE, TALLY-HYGIENE; other posts of the last 24 h were not read. "No receipt" means none in what I read.
- Post file times are useless as a 24 h filter (B3); I chose posts by name.
- Host probes are one sample at 00:56-00:58 PST (df, free, loadavg, docker ps, docker stats on intel3, du on intel3). Load and memory move by 100 % within minutes on epyc10.
- My `journalctl -u earlyoom` count returned 0 on every host, which contradicts the lanes' quoted kill lines; I take that as my probe not reading the journal, and F3 rests on the lane posts and on the process arguments I read.
- A1: I saw the 23:46 / 00:05 / 00:41 alternation in CC and read both scripts. I watched until 01:11: PUB went to 782 and did not drop in that window; the hourly run was still going when I stopped, so I cannot say whether this hour repeats it. Figures in this file are from the 00:41 run (781) unless marked.
- I did not read inside the q6d patch, the GRT-TOOLING bundle or the input-holder patch, and did not verify any sha.
- R64 items 4, 12, 14 and most of its 112 problem items were not re-tested.
- Agent token use is in no file I read.
