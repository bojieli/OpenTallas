# REVIEW R86 - independent Fable review, 2026-12-19 (hub read 09:53 to 10:20 PST; tally run 1219094527, 09:45 PST)

Read-only. Nothing stopped, signalled, launched, merged or edited on any host or on the hub. The only write is this file. Fable half only: Codex is at its usage limit until 12-22 18:53 UTC (section 8).

Sources: `HUB:` = read-only ssh to intel2 `~/coord`; `HOST:` = read-only ssh to a build host; `GH` = read-only `gh`. **EXTRACTED** = I read the file, log line or host state named. **ESTIMATE** = my inference. A lane's claim that I did not re-read is labelled "lane EXTRACTED" or "lane ESTIMATE".

Limits: window since R85 is 2.7 h. Posts over 200 KB were read by tail and grep. I re-measured six things myself (marked **R86 measured**); everything else is a reading of lane files.

---

## 1. Executive summary

1. **Stage 1: 832 of 878, 46 open (S81 40, KV 6). Need 3.66 a day; the last three days gave 7, 4, 3.** All four dies at stage 1 by Dec 31: under 2 % (ESTIMATE). Likely end 842 (range 837 to 850).
2. **Sign-off HEAD+QC by the owner's own definition (timing + DRC 0 + routed export) is 71 of 227, flat for two days. Need 12.4 a day; achieved 0.** The headline "signed 411" counts 207 units with real DRC markers.
3. **Ten repaired databases are at real 0 today and none can be credited**: `signoff.py` reads the router receipt count (26 markers on the first one), not `drc_truth`. One COORD ruling gates the whole DRC rate.
4. **epyc8 ran out of memory at 17:39Z and earlyoom killed 35 processes, including two HEAD sign-off repairs** (R86 measured). The lane blamed the 48 GB container limit and plans a larger limit: wrong cause.
5. **Capacity is inverted.** epyc8 and epyc9 run at load 257 and 277 on 96 threads, mostly S81/KV stage 2 that is not a Dec 31 goal. Dec 31 jobs wait for memory there. epyc13 (768 GB free) and epyc10 (586 GB free) sit at load 37 and 25.
6. **Every svc and most dsdv overflow numbers used since 12-13 are sums of a report capped at 10,000 markers per direction.** svc_lo rs__t7: tool says 63,152, the router says 4,289,077 (R86 measured). Registered predictions in capped units are void.
7. **svc (19 units) has no route to 999 inside the outline**; the growth sizing (+86.4 / +60.48 um) is a lower-bound model from one placement and the lane itself says it is not shown to close. Die would be 33.72 to 33.83 mm against 34.
8. **The M9 same-database rule is not enforced: PR #398 is OPEN with 0 reviews** (GH). Three of four existing pair rows fail it, one of them under a unit counted today (lepw_mus).
9. **Signed count gained +1 today from a NOT-EQUIVALENT, functionally-stale unit on a hashless record** (dsdv_svc_sx_hrow). The count rule says no known defect.
10. **No die integrator exists**; DIE-ASSEMBLY has printed the same STALL line 214 times. The composite S81 plan is still not adopted; its gates fail on a tool error whose cause is now known.

---

## 2. Rates table

Time left from 10:00 PST 12-19 to 24:00 PST 12-31: **12.58 days**. The two goals are (A) stage 1 on all four dies and (B) sign-off for HEAD and QC.

### Goal A: stage 1 (exported detailed route, GRT total <= 999)

| Die | Counted / units | Open | Need per day | Last 7 days (12-13 to 12-19) | Last 3 days | Label, source |
|---|---:|---:|---:|---|---|---|
| S81 | 434 / 474 | 40 | **3.18** | +43, of which +28 on 12-13 | +8 = 2.7 a day | EXTRACTED `STAGE1-SUMMARY.txt`; per-die split from `COUNT-CHANGES.tsv` (R86 measured) |
| - svc | | 19 | 1.51 | 0 | 0 | EXTRACTED `GAP-UNITS.tsv` |
| - dsdv_slice | | 15 | 1.19 | +1 (lepw_mus, 09:16 today) | +1 | same |
| - leaves, columns | | 6 | 0.48 | the rest | +7 | same |
| HEAD | 32 / 32 | 0 (1 old-stack reroute owed) | 0 | 0 | 0 | EXTRACTED |
| QC | 195 / 195 | 0 | 0 | +2 | 0 | EXTRACTED |
| KV | 171 / 177 | 6 (plus 6 old-stack reroutes owed) | **0.48** | +48 including a +29 recount on 12-15 | +6 = 2.0 a day | EXTRACTED |
| Four dies | 832 / 878 | 46 | **3.66** | 780 to 832 = 8.7 a day | 818 to 832 = 4.7 a day | EXTRACTED `PUBLISHED-COUNT.txt` |
| Four dies, net of old stack | 825 / 878 | 53 | **4.21** | | | EXTRACTED |

Daily series (EXTRACTED): +30, +18, +7, +4, +3 (today, by 09:45). The 7-day mean overstates the rate: it holds one recount day. **34 of the 46 open units are svc and dsdv_slice, which produced one export in nine days.**

### Goal B: sign-off, HEAD and QC

| Measure | HEAD | QC | HEAD+QC | Remaining | Need per day | Achieved | Label, source |
|---|---:|---:|---:|---:|---:|---|---|
| Timing-signed (count rule) | 29 / 32 | 176 / 195 | 205 / 227 | 22 | **1.75** | QC +10 in 7 days, all on 12-15 and 12-16; 0 in the last 3 days | EXTRACTED three-number table; `COUNT-CHANGES.tsv` |
| DRC proven (timing + fresh real 0) | 15 | 56 | **71** | 156 | **12.4** | **0** (71, 71 on 12-18, 12-19) | EXTRACTED `DRC-PROVEN-SERIES.tsv` |
| DRC fail (real marker) | 14 | 120 | 134 | | | | EXTRACTED |
| Real 0 after repair, not credited | 5 to 8 | 5 to 8 | 10 verdicts + 6 earlier | | | 0 credited | lane EXTRACTED `CLOSURE-DRC.md` 09:48 |
| Lane ceiling by 12-31 | | | about 106 | | | | lane ESTIMATE `CLOSURE-DRC.md`:67 |

For reference, S81 and KV sign-off (widened scope 12-12, not a Dec 31 goal): S81 118 signed / 16 proven, KV 88 / 44.

---

## 3. Per-die outlook (ESTIMATE on the evidence in section 4)

| Die | Goal | Probability by 12-31 | Expected end | Reason |
|---|---|---|---|---|
| HEAD | stage 1 | done (32 / 32); net 31 until hd_lep0N is rerouted off M12 | 32 | The hd_lep0N reroute has no post this window |
| HEAD | sign-off, all 32 with DRC 0 | under 5 % | 29 to 30 timing-signed, 20 to 25 proven | Seven HEAD units are at real 0 or in the chain today; all wait on the receipt ruling (P3) |
| QC | stage 1 | done (195 / 195) | 195 | |
| QC | sign-off, all 195 with DRC 0 | under 1 % | 177 to 181 timing-signed, 65 to 85 proven | 120 units need a repair; proven repairs this week: 10, credited 0. Timing-signed itself is at risk from P13 |
| KV | stage 1, 177 | about 5 % | 173 to 175 | hub_Wi, hub_C (#370 merged) and pv_v4n have a route. pv_v3, pv_v1n, pv_v4ne have predictions that stop above 999 |
| S81 | stage 1, 474 | under 1 % | 437 to 447 | leaf t7 closes (901 measured). c1x_t1, c1x_t6, iq, lepw_mu are one unproven step away. 19 svc units have no route; 9 dsdv units have none yet |
| Four dies | Goal A | under 2 % | 842 (837 to 850) = 96 % | Same as R85: nothing in this window moved the band |
| HEAD+QC | Goal B, strict | under 1 % | 85 to 110 of 227 | Credit path, not repair, is the limit |

Replication: the 15-iteration GRT lever replicates (hub_C 1,270 to 58, hub_Wi 1,010 to 215, t7 1,081 to 901). The fence-utilization lever may replicate across four or five dsdv units (P10). Nothing replicates for svc.

---

## 4. Full problem list

Owner lane ids: OVF = S81-OVFSTOP-10 a2fa52a98aeb34fd3; PRE = S81-DSDV-PREFLOOR a22811fbdf84e79a4; SVC = S81-SVC-OWNER a8dfa46a1e620632e; PLAN = S81-SVC-PLAN aa0ee45a7e8d5d950; KVR = KV-PV-REBUILD a6657b6506353f109; STACK = STACK-TOOLS-2 a00766b58aa68865f; AUDIT = COUNT-AUDIT a163a5bd1ee64986a; R2 = SIGN-QC-HEAD-R2 a3a1b82ea12ad5044; FLEET-FIX a66c88b0c5bf1702f; CENSUS = SIGNOFF-CENSUS a664e21d42da467c5.

### 4.1 Rate and sign-off

| Id | Problem | Label | Evidence | Owner lane | Next action |
|---|---|---|---|---|---|
| P1 | Stage-1 rate 3 to 4 a day and falling against 3.66 needed; the open set is now the units with no route | EXTRACTED rate, ESTIMATE outlook | `PUBLISHED-COUNT.txt` last line; `GAP-UNITS.tsv` (34 RUNNING, 11 DEAD, 1 NEVER-STARTED) | COORD | Tell the owner 842 likely; order work by section 3 |
| P2 | Headline "signed 411" is not the owner's sign-off number: 207 carry real DRC markers; strict is 204, HEAD+QC 71 | EXTRACTED | `PUBLISHED-COUNT.txt` lines 3, 7, 8 | AUDIT; COORD | Lead the headline with the strict number |
| P3 | **Repaired databases at real 0 cannot be credited.** `signoff.py` blocks on the router receipt count; sta_region carries 26 (M1/M2 spacing, clock-tree wire against a PG rail, the K3 class). No ruling is written | lane EXTRACTED | `CLOSURE-DRC.md` 09:48 item 2, 09:53 items 1 to 3; `signoff.py`:155, 3463-3487 | COORD (ruling); CLOSURE-DRC | Rule the class today from the base check on 59466e53427f (running epyc14). Without it the DRC rate stays 0 |
| P4 | Wave script regression: `rip_unit_w13.sh` drops the net-count gate and runs route_bind at 32 GB (the value that hit OOM) | lane EXTRACTED | `CLOSURE-DRC.md` 09:11 item 3 | R2 | Restore both before any wave from w13 |
| P5 | The restore step changes the sha of every R2 rip; the delivered shas are not the creditable ones (hd_st_turn a627f983 is not creditable) | lane EXTRACTED | `CLOSURE-DRC.md` 09:11 item 2, 09:48 item 3 | R2; AUDIT | Credit only restored shas; list both per unit |
| P6 | Restored units reach the stage-2 gate and still read NOT SIGNED: no route checkpoint, no binding receipt. Each needs a 160 GB route_bind | lane EXTRACTED | `SIGNOFF-CENSUS.md` 08:44 "FIRST RESULT THAT MATTERS" | CENSUS | Budget 160 GB per restaged unit before launching waves |
| P7 | AUTO-CLOSE stage 2 today: 10 results, 0 pass; two are input errors on columns (STA-0374, no FF table) | EXTRACTED | HUB `posts/AUTO-CLOSE.md` 12-19 lines | COLUMNS-STAGE2; CENSUS | Apply the lane's own falsifier (3 class-E errors of 15) and stop that batch if met |

### 4.2 Measured against guessed

| Id | Claim | Label | Evidence | Owner lane | Next action |
|---|---|---|---|---|---|
| P8 | **Overflow totals are capped-report sums.** The tool writes `overflow` 63,152 with `report_capped: true` in the same file; the router's own line says 4,289,077 | EXTRACTED, R86 measured | HOST epyc7 `S81-SVC-OWNER/row_t7/gen/svc_lo_dsdv_svc_rs__t7/.../5_1_grt.log`:2414; `congestion-5.rpt` holds exactly 20,000 markers; `NEXT_ITERATION.json` | STACK | `overflow` = the GRT-9130 or final-table total. When capped, print class shares as "sample of N markers". Image 16470cea prints no 9130 line: do not judge on it |
| P9 | Consequences of P8: (a) `GAP-UNITS` and tally blocker numbers for svc and five dsdv units are lower bounds by 4x to 70x; (b) class labels (OVER-MACRO 85 %) come from a 1.5 % sample of overflowed edges; (c) registered predictions such as "< 40,000", "<= 14,000", "< 5,000" are in capped units and cannot be falsified | EXTRACTED (a), ESTIMATE (b), (c) | `CLOSURE-SVC-LO.md` F1; `CLOSURE-DSDV-B.md` items 1, 2; `SVC-CLOSURE-1219.md` prediction column | SVC; PLAN; OVF | Re-register every open prediction in router units. Is pvso_entry__t2's 21,618 capped? Not verified by anyone |
| P10 | The plan-of-record fence (place_regions util 0.5) sits on the top overflow bins of kv512, c3x, t10, lepe_mu; one row has a pattern that matches 0 cells (lepe_nh_mus) | lane EXTRACTED | `CLOSURE-DSDV-B.md` 08:51, 09:44 census | CLOSURE-DSDV-B (pilot); PLAN (row) | Highest-leverage dsdv finding. Read arms kv512_E and t10_E first; fix the lepe_nh_mus row in the next composite |
| P11 | svc_lo growth sizing +86.4 x / +60.48 to +103.68 y is a bounding-box model of one placement, a stated lower bound. The second unit loads different channels. A real kit grown by +604.8 / +656.6 still stopped at the cap | lane ESTIMATE | `CLOSURE-SVC-LO.md` 09:03, 09:09 | PLAN; COORD | Do not draft growth rows before ARM G reports. See section 6, W2 |
| P12 | rs__t4's 33,032 and the hcore positions in SVC-DIAG-FILL were measured on another floorplan (2116.8 x 3637.44 against plan 1512 x 2980.8) | lane EXTRACTED | `CLOSURE-SVC-LO.md` F2 | SVC | Strike the t4 row and the 6 x 8.64 um cut built on it |
| P13 | Two QC parents passed internal hold on 12-11 against lane-core views that were rebuilt on 12-09: with the counted cores, 492 and 496 ends fail. The plan tree still serves the 11-11 views. How many of the 176 signed QC parents were timed against superseded children is unknown | lane EXTRACTED for 2 units; ESTIMATE for the extent | `CLOSURE-QC-STAGE.md` 09:43, 09:47 | AUDIT; CLOSURE-QC-STAGE a061d215b17bb7d70 | Census: per signed QC parent, child view sha in the sign-off against the counted child database |
| P14 | leaf t7 M11 total 901: real. The M9 comparator (4,863) ran 10 iterations against 15 for M11; its 2D was still falling 618 per iteration at 2,659. "M9 fails" is not shown at equal settings | EXTRACTED 901 (R86 measured, `5_1_grt.log`:1426 on epyc8); ESTIMATE that M9 stays over 999 | HOST epyc8 `CLOSURE-LEAF-COL/t7/it15_arm`; `CLOSURE-LEAF-COL.md` 09:33 | CLOSURE-LEAF-COL | See P15. Do not write the row before the fair comparator ends |
| P15 | The fair M9 comparator never ran: it waited for memory on epyc8 (admission at -118 GB) and was interrupted by signal 15 from the lane's own shell | EXTRACTED, R86 measured | HOST epyc8 `.../t7/m9_it15_arm/m9_it15_grt.log` (1,061 bytes, 17:35Z) | CLOSURE-LEAF-COL | Run it on epyc13 or epyc14. If M9 <= 999, t7 counts at M9 with no row |
| P16 | Timing odds (t66 30 %, t25 / t65 / t44 under 15 %, QC pad rounds 50 to 55 %) are guesses; the lane says so | lane ESTIMATE | `CLOSURE-TIMING.md` 09:41; `CLOSURE-QC-STAGE.md` 09:47 | CLOSURE-TIMING | None; S81 leaves are not a Dec 31 goal |
| P17 | DRC ceiling "about 106" assumes every clean database is re-signed and credited; the credit rate so far is 0 | lane ESTIMATE | `CLOSURE-DRC.md`:67 | CLOSURE-DRC | Restate after P3 is ruled |

### 4.3 Checks that can pass without looking

| Id | Check | Label | Evidence | Owner lane | Next action |
|---|---|---|---|---|---|
| P18 | #389 (merged 17:33Z, in rt): the t44 test feeds invented per-end slacks ("placeholders 10 ps before, 5 ps after"). The new rule keeps a step only if the hold total does not grow; with 405 to 465 ends the real totals decide. The lane then registered "t44 clock step is KEPT" on this test | EXTRACTED diff; ESTIMATE that real totals may differ | GH `gh pr diff 389`, `test_keep_rule_keeps_the_leaf_t44_clock_step`; `CLOSURE-TIMING.md` 09:41 | CLOSURE-TIMING | Read the t44 run's own reason line; replace placeholders with the record's end list. The other eight tests are real (mirror cases, both directions) |
| P19 | #390 (merged 17:18Z): tests run on a three-line list; the one generator test is a source-text order check. The real-generation check was blocked and the PR merged without it. The consumed-check reads the config line only, and fences set their own density (P10), so the knob can be recorded as applied and change nothing | EXTRACTED | GH `gh pr diff 390`; `STACK-TOOLS-2.md` 09:49; `CLOSURE-DSDV-B.md` 08:51 | STACK; CLOSURE-LEAF-COL (assigned the check) | Finish the three-kit compare; add a check of the placer's printed density |
| P20 | **#398 is OPEN, 0 reviews. The strict same-database rule is not enforced at write time.** It also compares only the placed-database sha, not the GRT settings (P14) | EXTRACTED | GH `gh pr view 398`; `STACK-TOOLS-2.md` 09:30 | STACK; COORD (ruling owed) | Rule and merge; add "same congestion iterations" to the pair check |
| P21 | Tally column `grt_layer` is blank on 832 of 832 counted rows | EXTRACTED, R86 measured | HUB `STAGE1-TALLY.tsv` | AUDIT; STACK | Fill it from the record or drop it |
| P22 | The earlier guard findings stand (R85 K5, K6, K9: strict views off by default, PG skip is a log line, no pin-on-edge check): no PR among #376 to #398 by title | EXTRACTED titles only | GH list | STACK | One PR each |

### 4.4 Count integrity

| Id | Problem | Label | Evidence | Owner lane | Next action |
|---|---|---|---|---|---|
| P23 | **dsdv_svc_sx_hrow became SIGNED at 08:11 on a "hashless record". Its row says NOT-EQUIVALENT, and its 12-08 entry says functionally stale, not signed until replaced.** Signed 410 to 411 is this unit | EXTRACTED, R86 measured | HUB `COUNT-CHANGES.tsv`:1668 and :16; tally row (signed yes, equivalence NOT-EQUIVALENT) | AUDIT | Withhold or mark; the count rule requires no known defect |
| P24 | lepw_mus was counted at 09:16 at M11. Its exception row fails the strict rule as unverifiable (run directories deleted); grandfathered to 12-26 23:59Z; decision set for 12-24 | EXTRACTED | `COUNT-CHANGES.tsv` 09:16; `STACK-TOOLS-2.md` 09:30, 09:52 | S81-DSDV-XSTREET (LEPW-MUS); COORD | Decide now: the regenerated build takes 7 to 9 h and needs a host |
| P25 | Two more grandfathered rows fail: kv3_pv_v2e (4982003882b2 against 3a20dbd4ccab) and c1x_C__t1 (12dc58dc9b7b against 4c33b54f5c2b). kv3_pv_v2ne is counted at M11 with no row (marked old-stack) | lane EXTRACTED | `STACK-TOOLS-2.md` 09:30; `STAGE1-SUMMARY.txt` old-stack list | KVR; CLOSURE-DSDV-A; AUDIT | New pair from one build each, or strike |
| P26 | 380 of 832 counted records carry no wire census, so "old-stack 7" is a floor | EXTRACTED | `STAGE1-SUMMARY.txt` WIRE CENSUS line | AUDIT | The 40-unit sample ordered at R85 has no result post |
| P27 | `OLD-STACK.tsv` holds 13 rows; 7 name databases that are no longer the counted ones (kv3_hg_v1p2, kv3_hgi, hgi_v2 x2, v3, v4, v5). Whether the replacement databases have a census is not shown | EXTRACTED, R86 measured (sha compare) | HUB `OLD-STACK.tsv` against `STAGE1-TALLY.tsv` odb_sha256 | AUDIT | Confirm a census exists for those 7 replacements; drop stale rows |
| P28 | sle_su_l0__cl7a55c676: counted database swapped at 09:31 "VIA DIE-BOUND PIN", not through `SWAP-ALLOWED.tsv` (unchanged since 05:27). The new database fails hold on 492 ends | EXTRACTED swap; ESTIMATE that this bypasses guard #310 | `COUNT-CHANGES.tsv` 09:31; `CLOSURE-QC-STAGE.md` 09:47 | AUDIT | State whether the pin path runs the #310 checks |
| P29 | A shared view directory named for database a6f9421e held the bytes of 3e0ef071 on all 8 hosts until 17:31Z. No list of records that consumed it. A sibling directory still carries wrong bytes under the name fb45d83c | lane EXTRACTED | `FLEET-OPS-R.md` 09:31 MIF1-VIEW-FIX | AUDIT; CLOSURE-QC-STAGE | List consumers (merged DRC, timing) and re-judge them |
| P30 | Unscanned counted units keep rising: 116, 118, 122, 123. 7 candidates wait with no SWAP-ALLOWED row | EXTRACTED | `PUBLISHED-COUNT.txt`; `CANDIDATES-WAITING.tsv` | AUDIT; SIGNED-DRC-SWEEP2 | Scan on count; clear the candidate list |
| P31 | CENSUS's fit evidence for slw_stm_v1 was measured on the wrong database and already written into SIGNED-EXCLUDE line 20 | lane EXTRACTED (self-corrected) | `SIGNOFF-CENSUS.md` 07:38 | AUDIT | Correct the line when the check on c0899d3fe2bf reports |

### 4.5 Fleet, disk, memory, safety

| Id | Problem | Label | Evidence | Owner lane | Next action |
|---|---|---|---|---|---|
| P32 | **epyc8 hit 3.00 % memory at 17:39:56Z; earlyoom sent 35 kill signals today; 65 jobs ended exit 137.** hd_st_turn and hd_spn_end (HEAD repairs) died there. The lane's planned fix (limit 96 GB) addresses the wrong cause | EXTRACTED, R86 measured | HOST epyc8 `~/.local/state/ot-deaths.log` (earlyoom lines at 1797701996.5); `CLOSURE-DRC.md` 09:53 item 4 | FLEET-FIX; CLOSURE-DRC | Tell CLOSURE-DRC the cause. Find why admission let the host reach 3 % |
| P33 | Processes outside admission: a `bind.py` with 96 workers (parent 28.5 GB) ran on epyc8 during the exhaustion, started by a plan gate. epyc9 has 26 exit-137 deaths today with no earlyoom line (cause not read) | EXTRACTED | `COORD.md` 09:41, 09:42 FLEET lines; HOST epyc9 deaths log | OVF (its t9 gate); FLEET-FIX | Run gates through ot-run with a declared size |
| P34 | Load 2.7x and 2.9x threads on epyc8 and epyc9 (257 and 277 on 96) against the owner's 2x cap; intel3 168 on 112 | EXTRACTED load, R86 measured 17:54Z; ESTIMATE that load equals job threads | HOST `/proc/loadavg` | FLEET-FIX | Launch order below |
| P35 | Idle hosts: epyc13 load 37, 768 GB free, 3.0 TB disk, held for disk latency while its io pressure reads 0.09 to 1.9; epyc10 load 25, 586 GB free | EXTRACTED | HOST probes; `FLEET-OPS-R.md`:6417; `COORD.md` 09:25 | FLEET-FIX | Re-run the canary; lift or narrow the hold. GRT and route jobs are memory-bound |
| P36 | **Hub scratch falling: intel2 365 GB at 09:32, 324 GB at 17:54Z, about 1 GB a minute**; epyc8 356 GB, intel3 224 GB, epyc10 178 GB. Top writers are CENSUS restage (79 GB in 3 h) and COLUMNS-STAGE2 | EXTRACTED | `FLEET-OPS-R.md` 09:32, 09:38; HOST `df` | FLEET-FIX; CENSUS; COLUMNS-STAGE2 | Move restage off the hub to epyc7 / epyc14. CENSUS set the disk guard to 97 %: undo on intel2 |
| P37 | 14 GB written under `moved/home__ubuntu__OpenTallas/.git` on epyc8 with no holder; 20 GB on intel2 | lane EXTRACTED | `FLEET-OPS-R.md` 09:38 | FLEET-FIX | Name the writer |
| P38 | A CLOSURE lane's scratch directory on the workstation "was removed by something" | lane EXTRACTED | `CLOSURE-DRC.md` 09:48 item 4 | FLEET-FIX | Find the deleter; lanes share `$CLAUDE_JOB_DIR/tmp` |
| P39 | A kit directory with the only copy of a failure log vanished between 16:30Z and 16:50Z on epyc13, deleter unknown | lane EXTRACTED | `CLOSURE-SVC-HI.md` (rs__t6_rs kit) | SVC; FLEET-FIX | Same |
| P40 | The tag `asap7lock-ot6` is five image ids on eight hosts; FLEET-FIX shows identical binaries, but one arm runs on stock `asap7lock` 16470cea, the image that prints no router overflow line | lane EXTRACTED | `FLEET-OPS-R.md`:6416; `CLOSURE-DSDV-A.md` 08:41 | FLEET-FIX | One id fleet-wide |

### 4.6 Stuck, duplicate, ownerless, conflicting

| Id | Problem | Label | Evidence | Owner lane | Next action |
|---|---|---|---|---|---|
| P41 | Eight placers silent 18 to 57 h in the same search (epyc10 x5, epyc14, epyc7, epyc8), sixth review. No copy has written a legal placement | EXTRACTED | HUB `NOPROG-TABLE.md` 09:45 (9 NO-PROGRESS) | SVC | Keep one original per unit; end the rest by exact id on your word |
| P42 | Duplicate kits of one unit: svc_lo rs__t1 x2 and rs__t4 x2 in synthesis on epyc13; 3 duplicate legalizer copies; `GAP-UNITS` shows 7 jobs on kv512, 6 on rs__t3, 5 on rs__t1 and t10 | EXTRACTED | `SVC-CLOSURE-1219.md` table and "Other questions"; `GAP-UNITS.tsv` jobs_running | SVC; CLOSURE-DSDV-B | One arm per registered change |
| P43 | **Composite plan not adopted.** At least eight variants in gate (A, B, A2n, B2n, B3all3, A3v/D18, S3c, D3/D4). A2n and B2n are NOT-READY; B3all3 and two more died on Errno 75. Cause found at 08:57: the gate runs with primary group docker | lane EXTRACTED | `CLOSURE-DSDV-A.md` PLAN EVENTS line; `CLOSURE-SVC-HI.md` 08:52; `FLEET-OPS-R.md`:6422 | PLAN (single composer); FLEET-FIX | Rerun with group ubuntu today; adopt the dsdv-only composite first, as DSDV-A proposes |
| P44 | Each CLOSURE lane works units owned by another lane; `GAP-UNITS` names only the old owners, and three ids are not current lanes (S81-LEAF-OVF on 3 leaves, S81-DSDV-OUTLINE on t4, DPL-HANG-2 on rs__t1) | EXTRACTED, R86 measured | HUB `GAP-UNITS.tsv` owner columns | COORD; GAP-AUDIT | One named mover per unit in the table |
| P45 | **No die integrator.** DIE-ASSEMBLY and DIE-QC are still "live" in `LIVE-LANES.tsv` (09:07). DIE-ASSEMBLY's STALL-T4 line has appeared 214 times since 12-11 and prints an epoch as an age | EXTRACTED | HUB `LIVE-LANES.tsv`; `DIE-ASSEMBLY.md` 09:53 | COORD | Mark both dead; name one integrator. Needed before any S81 width change (P47) |
| P46 | `LIVE-LANES.tsv` lists as live lanes whose last post is 12-05 to 12-16 (S81-INT-R3, QC-PUB, S81-WIDEN-BIND, rt-data, DIE-S1-OTHERS, SIGNOFF-S81-KV); the agent column is empty on 49 of 52 rows | EXTRACTED | same file | COORD | I cannot see the agent list: check each id |
| P47 | Die growth: +86.4 um on eight svc_lo slots gives 33,721.92 um; with the parked +103.68 cut, 33,825.6 um (0.17 mm under 34 mm); height 26,084.16. Allowed for S81, to be reported. The model is a lower bound, so the next step passes 34 mm. Nobody has priced the abutment with the neighbouring dies | lane ESTIMATE | `CLOSURE-SVC-LO.md` 09:03, 09:09; `S81-SVC-PLAN.md` | PLAN; COORD | Report the size to the owner before drafting rows |
| P48 | KV: no growth in flight; the v3 lever is an in-outline core move. Keep it so | lane EXTRACTED | `CLOSURE-KV.md` 08:40 | CLOSURE-KV | None |
| P49 | The svc gutter budget change (12 to 36 types) and the parked cut touch counted units (5 svc types; 7 leaves and bk_sel) | lane EXTRACTED | `S81-SVC-PLAN.md` 09:05 | COORD (ruling); PLAN | Rule before adoption |
| P50 | COORD rulings are cited by lanes ("rulings 3, 4, 6", "COORD 17:30Z") and are not in `COORD.md`: its non-fleet lines for 07:00 to 10:00 are zero | EXTRACTED grep | HUB `posts/COORD.md` | COORD | One line per ruling |
| P51 | The hub sync still discards a tracked file every hour (09:32); fix #380 is open | EXTRACTED | `COORD.md` 09:55; GH | FLEET-FIX | Merge #380 |

---

## 5. R85 items still open

| R85 item | State now | Evidence |
|---|---|---|
| P2 composite plan date | **Open**; fallback deadline 12-20 12:00 PST | P43 |
| P4 bound M11 rows | **Open**: ledger still 150 lines, no new row; first dry diff exists (t7) | HUB `M10-M11-EXCEPTIONS.tsv` |
| P5 wire census, 40-unit sample | **Open**: 380 without census; no sample result | P26 |
| P6 credit of clean repairs | **Open**: 0 credited; now blocked by P3 | P3 |
| P7 host balance | **Worse** | P34, P35 |
| P11 epyc10 disk | Improved (34 to 178 GB), still 98 % | HOST |
| P12 hung placers | **Open** | P41 |
| P13 rulings in COORD.md | **Open** | P50 |
| P14 die level marked dead, one integrator | **Not done** | P45 |
| P15 viewable | **Open**: snapshot of 12-10, 514 of 832 | `STAGE1-SUMMARY.txt` |
| P16 light review for test-only PRs | **Not done**: #392 (tests, +36 lines) has a full review post; 19 PRs merged since 15:10Z for +1 unit | HUB `PR-REVIEW-392-1219.md`; GH |
| P17 Codex restart file | **Done** 07:13 | HUB `CODEX-RESTART-1222.md` |
| S5 stale owner ids, S6 dead lanes shown live | **Open** | P44, P46 |
| svc family decision due 12-19 12:00 | **Due in two hours**, condition met twice over | P11, section 6 W2 |
| K5, K6, K9 guards | **Open** | P22 |
| `hub_git_sync` checkout | **Open**, #380 | P51 |
| Open PRs without review | #325, #291, #297 still open; 23 open in all | GH |
| #353 post-merge review; EXPORT-HOLD 12-12 rows; re-sign of the 12 lifted units | Not verified this round | |
| Done since R85 | #370, #374, #375, #377, #379 merged; columns relaunched detached; lepw_mus counted; t7 measured under the gate | GH; posts |

---

## 6. Wrong tracks

| # | Track | Why it does not move Dec 31 | Label | Owner |
|---|---|---|---|---|
| W1 | **S81/KV stage-2 waves (CENSUS 47 units, COLUMNS-STAGE2 50+ columns) on epyc8, epyc9, intel2, intel3** | Not a Dec 31 goal. Predicted pass 10 to 15 %; a pass still cannot sign (214 columns have no valid deck; restored units need a receipt). They took the memory that HEAD/QC repairs and the t7 comparator needed, and they are filling the hub disk. The owner did order these lanes and equal priority: the fault is placement and size, not existence | EXTRACTED loads, kills, writers; ESTIMATE of the trade | CENSUS; COLUMNS-STAGE2; FLEET-FIX: move to epyc7 / epyc13 / epyc14, cap the wave at what those hosts admit |
| W2 | **svc_lo growth and gutter arms** | The lane's own numbers: true overflow 788,005 to 4,289,077; gap 800x to 4,300x; levers worth 3x to 4x each; "0 of 8 has a path inside the present outline". A 6 % wider type does not close three orders of magnitude. 63 % of wire is unnamed synthesis nets crossing the hcore columns: this is a structure problem (logic not seated with its hcore), the owner's "move banks, add stages, re-arrange" case | lane EXTRACTED numbers; ESTIMATE reading | COORD decides the family today: regions per hcore cluster or a type split, measured on rs_w__t1 first; no growth row before that |
| W3 | Exception paperwork before the cheap lever | t7 needed four arms and two hosts to learn that 82 units of overflow was iteration count. Units near the gate at 10 iterations (pv_v4n 1,382 at M9; lepw_mu 2,128; c1x_t9 4,375) should get a 15 to 20 iteration GRT on the same database first: hours, no new build | ESTIMATE from three EXTRACTED cases | KVR; CLOSURE-DSDV-A; OVF |
| W4 | kv3_pv_v3 band arm: private root, strict bind, M11 + M9 pair, with a registered result of 1.73 M against 999 | Confirms a miss at the cost of two builds. KV closes at 174 either way | lane EXTRACTED | CLOSURE-KV: keep the plan step, skip the pair until a prediction reaches the gate |
| W5 | Tool churn: 19 merges in 2.7 h, one with its real check skipped (#390), one rule not merged but already costing three failing rows (#398) | +1 unit in the window | EXTRACTED | COORD |
| W6 | Leaf timing reruns t25, t65, t44 at under 15 % each | S81 timing; the lane already capped it at one run | lane ESTIMATE | CLOSURE-TIMING |

---

## 7. Wasted capacity

- **Hosts (R86 measured 17:54Z):** epyc9 277 / 96 threads, 148 GB free; epyc8 257 / 96, 188 GB; intel3 168 / 112, 209 GB; intel2 111 / 112, 284 GB; epyc14 109 / 96, 421 GB; epyc7 91 / 96, 242 GB; **epyc13 37 / 96, 768 GB; epyc10 25 / 96, 586 GB.** Of 46 containers on epyc8, 4 are builds; on epyc9, 2 of 44.
- **Lost work:** 35 earlyoom kills and 65 exit-137 on epyc8 today; two HEAD repairs restarted on epyc14; the t7 comparator never started; CLOSURE-SVC-LO's arms M and G waited two hours for memory on hosts that admitted 0 GB.
- **Dead compute:** eight placers at 18 to 57 h (about 240 job-hours since R85's count); three duplicate first-round gutter kits; three duplicate legalizer copies; two failed gate runs repeated before the cause was read.
- **Agent usage:** DIE-ASSEMBLY 30 lines today, all the same stall; DIE-QC 233 lines of disk free; COORD.md 136 lines today, about 110 of them ten-minute disk and load lines; SIGNED-DRC-SWEEP2 155 lines. The fleet lines hide the absence of rulings (P50). Two lanes (DIE-ASSEMBLY, DIE-QC) should end; the ten-minute epyc8 disk line belongs in a file, not the coordination log.
- **Review effort:** about 20 review posts in the window; D4 not applied.
- **Paired lanes:** nine CLOSURE lanes started today beside the nine owning lanes. Yield so far is real (the cap finding, the fence finding, the 901, ten real-0 verdicts), but they also doubled the job count on the units in P42. Keep them as reviewers with one arm each.

Launch order until epyc8 and epyc9 are under 192: epyc13 (after the canary), epyc14, epyc7, epyc10 (memory yes, disk no: GRT-only probes).

---

## 8. What the lost Codex half would have covered

Codex returns 12-22 18:53 UTC; `CODEX-RESTART-1222.md` exists and orders the queue. Lost this round:

1. **A second, different reader of the count path as merged today** (#375, #379, #383 to #388, the #398 design). Every review of those PRs was Fable reading Fable or Sonnet code under one login. P23 and P28 are the kind of row a second reader catches.
2. **An independent reproduction of the two findings everything now rests on:** the capped-report correction (P8) and the 26-marker class (P3). I re-read one unit of the first; nobody outside the lane has re-read the second.
3. **A second opinion on the svc family decision** (W2), which is due today and will be taken on one model's diagnosis.
4. **The Codex half of each paired lane**: the CLOSURE lanes are Fable beside Fable or Sonnet, so the pairs share blind spots.
5. **Follow-up on Codex-built counted databases** (kv3_pv_v5n has no archive copy; question still open to KVR).

Until 12-22: where a ruling rests on one lane's reading (P3, P8, P23, W2), have a second Fable lane with a different brief re-read the raw file before the ruling is written.

---

## 9. Not verified

Whether pvso_entry__t2's 21,618 is capped; the cause of the 26 exit-137 deaths on epyc9; who deleted the two scratch directories (P38, P39); whether the die-bound pin path runs the swap checks (P28); the extent of P13 and P29; the state of #353, the 12-12 EXPORT-HOLD rows and the re-sign of the 12 lifted units; which agent ids are alive; that load equals job threads on epyc8 and epyc9.
