# REVIEW-R23-1208 (periodic review, READ-ONLY; evidence read 03:54-04:04 PST 12-08; window 01:05 -> 04:00 12-08)
Nothing launched, stopped, paused, deleted or pushed; no message to any agent; no sudo. Hub write: this file only. Host probes were scripts piped over ssh (docker ps / inspect, config.mk and log greps, JSON reads); no file left on any host.
Labels: EXTRACTED = I read the file / log / container / code line myself. SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.
Not a top-N list: section 9 has every problem with one existing lane as owner.

## 0. Headline
- Signed off 516 at 03:05 (509 at 00:05). Active four dies 422 of 878 (EXTRACTED SIGN-RATE: S81 121, HEAD 31, QC 176, KV 94; HBM 94 parked). Need to Dec 31: 456 in 23 days = 19.8 per day (ESTIMATE). Achieved in the last 20 h: +7, of which 5 are re-signs of the pin-short units that fell out at 00:05. Real new sign-offs: about 2-4 per day.
- Stage 1: 573 of 878 at 03:05 (545 at 00:05). The 573 contains 13 old-stack records (M12 signal), not 11: the summary line says "11 (KV 11)" while OLD-STACK.tsv lists 13 (adds HEAD hd_lep0N and KV kv3_hg_v1p2). HEAD "32 of 32, remaining 0" is therefore wrong by one (section 3).
- The layer limit is still a config value, not a measurement. Three places where "M9" can be claimed without anyone looking at metal (section 1.1): the stock resume hook resets only the signal range ("The clock range ... is not touched", EXTRACTED grt_layers.tcl); the stage-1 record field max_routing_layer is copied from the config; OLD-STACK.tsv is a hand list. KV-DISPATCH fixed the hook in its own kit copies only.
- Tonight's sign-offs passed on the old checks. All 9 QC merged-DRC PASS rows published 00:38-03:00 carry deck sha d8b963c6, the same as a 12-07 17:05 verdict: the R22 deck fix (M8/M9/V7-V9 rules, net-aware macro landing) is in none of them. The 5 pin-trim re-signs carry "router DRC 0" from the route before the trim, with no fresh DRC run (section 1.2).
- The pin re-scan that the summary reports (492 of 573 scanned) is a pins-only scan. The macro-aware sweep has read 75 databases; 5 have shorts (one KV pc 25, four columns 8 each) and they are still counted.
- Owner rule "fix bad physical design now" has no accounting yet: PD-LINT has 103 counted units with a failing channel (S81 72, QC 20, KV 11) plus long legs in most blocks, and the KV re-layout changes 49 type outlines. None of this is visible in any count line; the counted totals will be replaced piece by piece with no running figure of how much (section 3).
- KV has no bound die plan: gate A and C1 NOT-READY, C2 running with two known defects, C3 static FAIL (14 abutment errors). 43 hg/pv types wait on it.
- No die is close to a detail route: HEAD (chosen first) is blocked by a failing power proof, a stopped route, a bay kit not yet built and its last block on the old stack; its lane has not posted since 00:20.

## 1. Claims and checks that can pass without looking
### 1.1 Layer limit (highest risk this window)
| # | check / claim | why it can pass without looking | evidence | test | owner |
|---|---|---|---|---|---|
| L1 | "MAX_ROUTING_LAYER = M9" on a resumed database | stock grt_layers.tcl re-applies only `set_routing_layers -signal`; its own comment: "The clock range ... is not touched". A database floorplanned at M12 keeps clock range M2-M12 | EXTRACTED epyc14 COL-CREDIT/grtA_h10r0 kit (file dated 12-07, log line "odb signal range levels 2-12 != config M2-M9: set_routing_layers -signal M2-M9", no clock line); KV-DISPATCH kits carry a private OT_CLK_RANGE_FIX at line 68-71 | fix in rt (signal AND clock), then one resumed M12 database must print both ranges and the routed DEF must have 0 NETS segments on M10+ | STACK-TOOLS (tool), COL-CREDIT + S81-DSDV + S81-LEAF-ERR (own kits) |
| L2 | stage-1 record field max_routing_layer | copied from config (EXTRACTED: 6 records read "M12", 3 read "M9", most have no field); nothing reads the routed metal | 133 exported records of 12-06..12-08 probed | record writer counts NETS wire per layer from the routed database and fails the record if top layer > limit | STACK-TOOLS |
| L3 | OLD-STACK.tsv | hand list (13 rows); a unit not listed is treated as clean. The tally only matches hashes against it | EXTRACTED stage1_tally.py old_stack_line | generate it from L2 for every counted database | STACK-TOOLS, FLEET (tally) |
| L4 | "No job above M9 is live" (FLEET-OLDSTACK-JOBS 01:50) | true for config.mk (EXTRACTED 03:58: 265 build containers, config max M8 126, M9 137, none higher) but the effective limit comes from the environment: 4 LAYERS2/ladder p124 kitM11 leaf builds (t29 paused, t43, t46, t54__cl706) run global route at M2-M11; t54__cl706 shows M10 54,734 / M11 48,666 demand | EXTRACTED probe | read the limit from the GRT log line, not config.mk | FLEET |
| L5 | M10-M11-EXCEPTIONS.tsv | header only (EXTRACTED 03:54), while L4's four M11 ladders run and KV hg HGRR2 was restarted "at MAX M11" (SAYS KV-DISPATCH 01:44; I found no such container at 03:58) | | each M11 run either has a row (unit, M9 fix tried, overflow at M9) or is stopped by its owner | STACK-TOOLS, KV |
| L6 | 31 live builds still on stack14.lef (80 nm M10-M11, M13/M14 present) with max M9: COL-CREDIT/m9 17, KV-DISPATCH m9/hgifix/s14r/reseat 12, S81-SVC t2att_slot_m12 1, grtA 1 | valid only if metal really stops at M9 (L1, L2). Their abstracts and PG are generated on a tech that no longer exists; die-level use on stack13 is untested | EXTRACTED probe | one of them through record + die view on stack13 before the other 30 finish | COL-CREDIT, KV |
| L7 | Verified, no finding: of 88 recent records whose kit config I could read, 79 are native ASAP7 (M10+ does not exist), 3 PRL tech M8, 6 stack14 M12; all 6 are in OLD-STACK.tsv. 30 more records have no kit left to check, 15 have no config beside them | EXTRACTED | | |

### 1.2 Sign-off checks
| # | check / claim | why it can pass without looking | test | owner |
|---|---|---|---|---|
| S1 | QC merged DRC PASS x9 tonight (cbf_q00 x2, cbf_q11, cbn_q00, cbn_q01 x3, cbn_q11, + cl622 FAIL) | deck sha d8b963c6 in all, identical to the 12-07 17:05 verdict (EXTRACTED 4 verdict files): R22 item 8 not in the deck that produced them. Each waives about 76,900 M6 shorts as same-pin landings by location | rerun one PASS unit (cbn_q01__cld9ff4c40) with deck b31ecb2 + landing check; if it differs, rerun all | MDRC-CORES (deck), SIGN-QC-HEAD (rows) |
| S2 | merged-DRC core selection by view coverage | never ran since it was written (import failed silently under python3 -I; SAYS MDRC-CORES 03:30, fixed c08a13284a5). Earlier PASS rows may have used a different core build than the one bound (pvfef7c177: 21dc0752 before, 9449f1c8 after) | list every PASS row whose unit has more than one core build and compare the core sha used with the selection now | MDRC-CORES |
| S3 | view_sources.py "exact" flag in records | same import failure: writes exact=unknown, never fails | make unknown a failure for units with hard cores | MDRC-CORES |
| S4 | pin-trim re-signs (coll_ftc, glue, sle_fw_v2 x2, slw_fw_v1) | "router DRC 0 carried from the pre-trim route; no fresh check_drc" (SAYS SIGN-QC-HEAD 02:08); timed with the exported SDC + a sibling's library config, sdc_lint FAIL, binding UNBOUND; two are signed at TT -3.35 and -37.62 ps | fresh check_drc on the five trimmed databases; state the timing gate used in the row | SIGN-QC-HEAD |
| S5 | merged DRC "not required" for the six (mgd_needed False) | depends on the record's macro list; fine if the list is read from the database | spot-check one against the database instance list | SIGN-QC-HEAD |
| S6 | runtime promotion: "replay of b89d54c7d777 timed out after 480 s; flipping anyway (fail-open)" (FLEET-OPS-R 01:45) | a tool release went live without its replay | fail closed, or re-run the replay now and post the result | FLEET |
| S7 | first push of the merged deck (405611d) did not parse and its landing check crashed; "rt/current must pass 405611d before queue runs give verdicts again" | any queue verdict between that push and the fix is void; nobody listed them | list queue verdicts by tool sha | MDRC-CORES |

### 1.3 Short scans
| # | check / claim | why | test | owner |
|---|---|---|---|---|
| P1 | STAGE1-SUMMARY "PIN-SCAN 492 scanned" | all 1,654 result files are mode "pins-only", macros 0, per_layer empty (EXTRACTED). It answers pin-vs-pin only; wire vs macro pin / obstruction / cell pin is the macro sweep | say "pins-only" in the line; add a second line for the macro sweep | FLEET (tally) |
| P2 | macro sweep | 75 results (mode macro-only); 5 with shorts: kv3_pc_v1__cl23f6a148 25, col_h10_r2 clac068e56 8, col_h9_r0_p5 pv35382794 8, col_h9_r1 pv3a0a8b60 8, col_h10_r1 pv6a7ae122 8; 3 with macro overlaps. Four different columns with exactly 8 = one shared cause (shared core or strap pattern, or a scanner artefact). Unconfirmed for > 3 h while counted | open one of the 8 sites in the database; if real, the class covers every column with that core | STACK-TOOLS, then S81-COLUMNS / KV-PC |
| P3 | hd_lep0N record: "shorts 0, macro_overlaps 2262 (wires vs macro OBS, reported separately)" | 2,262 overlaps are in a counted record with no verdict whether an OBS overlap is a defect | rule: which macro overlaps fail a record | STACK-TOOLS, HEAD-BLOCK |
| P4 | 60 counted units have no database to scan (signed flag only); 21 pending | unchanged class since R16 | fetch from the archive (hub_Ei was found there after "no database" was posted) | FLEET, SIGN lanes |
| P5 | pin sweep acceptance: `"pin_shapes" in j` | key presence only; a result with 0 pin shapes would count as scanned. None of the 1,654 has 0 today (EXTRACTED), so no present effect | require pin_shapes > 0 or block has no pins | FLEET |
| P6 | KV hub pin generator "still produces" M7 pin overlaps (KV-DISPATCH 01:19); fixed per kit by a hook | next hub kit without the hook has the short again | fix the generator; preflight fails on pin overlap | KV |

### 1.4 Die level
| # | check / claim | why | owner |
|---|---|---|---|
| D1 | die global route "overflow 0" on 13 layers (QC, KV, S81) | block views are stand-ins / abstracts; die clock tree is known BAD (S81 231,064 of 234,508 clock cells inside blocks, KV 57,758 of 57,758). Says nothing about a detail route. S81 report total "-10.87 %" is a 32-bit wrap | DIE-S81-KV, DIE-QC |
| D2 | die power proof | now can fail (R22 fixed): QC FAIL, 45 of 377 instances (13 masters) without a metal list; S81 VDDPHY not connected (>= 1000 M7 shapes), not started; HEAD FAIL (psm_VDD_unconnected) | DIE-QC, DIE-S81-KV, DIE-ASSEMBLY |
| D3 | die_real_block_check | KV old tree FAIL (7,523 die cells over unreserved instances, 4,695 over block signals); remaining batches cancelled as superseded; negative test still running. Not yet run on any bay-site kit: no die has a PASS | DIE-S81-KV, DIE-QC |
| D4 | die_bays (clock/relay spots inside blocks) | fails in every real build at POST_PDN (`can't read "B"`): found by S81-DSDV, again by S81-SERDES at 04:00; each lane patched its own chain file; patch() on main still writes the broken form; COL-CREDIT's taller h10_r0 uses it too. "Record fails if a spot has anything drawn" is unproven through one build | DIE-QC (tool owner) |
| D5 | bay legalisation: QC kit3 FAILED (188 cells with no bay at 150 / 405 um); "ALL legal" needs move <= 600 um + reach 600 um, which is above the 405 um reach the trees are calibrated for; KV bay kit FAILED at 400 um spacing | DIE-QC, DIE-S81-KV |
| D6 | LIVE-LANES "last_post" | taken from file mtime: HEAD-BLOCK.md, HEAD-LEP0N14.md, LAYERS2.md, DIE-ASSEMBLY-wt.md, S81-SERDES-1207.md, kw43-wave-1109n.md, token-ds-v6-retime-1126.md are 0 bytes with fresh mtimes and read "live, post 03:06" (EXTRACTED stat). STACK-TOOLS, which owns most R22 tool items, has no readable post since 01:11 | FLEET |

### 1.5 Planning rules
- PD-LINT / PD-AUDIT first figures (60 / 100 / 150 um channels) were broadcast, acted on by three lanes within minutes (S81-WIDEN-BIND grow60 for 58 types, S81-LEAF-ERR grow2 probes, DIE-S81-KV sizes to 34.1 x 27.3 mm, DIE-QC kit4, KV channel row) and retracted inside the hour as 2-4x too large. The demand rule is "an upper bound" by its own text (routed units sit up to 3x over it), so a PD-LINT FAIL is not evidence of a bad layout on its own. Calibrate a rule on known-good and known-bad blocks before it is sent to owners. Owner: PD-LINT, COORD.
- PD-LINT did not check 314 of 877 units (no placed database: S81 125, HEAD 12, QC 62, KV 115). "Lint done" covers 64 %.
- pd_gate exit code ignores long legs (printed only).

## 2. R22 items: done / not done
| R22 # | item | state at 04:00 |
|---|---|---|
| 1 | pin-aware re-scan of counted databases | DONE for pins (492 of 513 with a database); see P1 |
| 2 | record scan --no-macro, cell pins, fill | PARTLY: macro sweep 75 of ~513; record writer itself not shown changed |
| 3 | die power proof cannot fail | DONE (fails now, and does) |
| 4 | die_real_block_check on S81 / KV, exit code | exit code DONE; KV run FAIL on old tree; S81 sample not reported; no bay-kit run |
| 5 | die kits cut abstracts by default | QC / S81-KV scripts changed (SAYS); HEAD not reported |
| 6 | clock bays proven to M8 only | DONE to M14 in the tool; maps redone; QC maps valid only because 0 of 119 views have metal above M8, which every M9 rebuild breaks |
| 7 | stand-in abstracts open above M7 | NOT DONE |
| 8 | merged DRC layers / wrong-net landing / LVS | deck on main; NOT in tonight's verdicts (S1); no LVS |
| 9 | PG: one box per pin, NOT RUN signs | NOT DONE (dp_hd_serdes "NOT SIGNED: drc NOT RUN" seen again 01:31 UTC) |
| 10 | stage 2/3 CPU weight | DONE by owner decision 02:55; effect not yet measured in any post |
| 11 | columns cannot sign off; PRL unproven | one end-to-end column running (pvfef7c177): iteration 0 at 50 % has 17,251 violations vs 14,564 stock (+18 %). No verdict. 50 column routes still run without the rule |
| 12 | glue / coll_ftc counted on shorted databases | DONE (fell, then re-signed on trimmed databases; see S4) |
| 13 | 59 counted on the signed flag | NOT DONE (60 now) |
| 14 | timing frames, PENDING / port-hold lists | NOT DONE; more EQUIVALENCE PENDING added tonight (KV hub_Wi stages, KV-PC 3,246 flops, serdes t14, t31 749 flops) with no list |
| 15 | hold file read errors fail open | not reported |
| 16 | pin_wire_scan, view binding, abutment advisory | not reported |
| 17 | negative test per check on a real database | PARTLY (die PG injection tests, die check live negative running); no corpus |
| 18 | unowned blocker classes | NOT DONE: BLOCKERS 02:20 lists TABLE-OWNER-NOT-LIVE for 130 open units (owners named CODEX-Q 20, CODEX-R 9, ... not live); gap-audit.service is failed on the hub, so the table is 1.5 h+ stale |
| 19 | dead open units, template members, routed without record | PARTLY: KV-PC / KV-PV / S81 answered their lists; 13 template members again no post |
| 20 | near misses | cbn_q00 cld7bf7197 DONE; phy__t1 went -4.61 -> -5.81 ps after its pass; h10_r2 pv9ae398c2 routing |
| 21 | stage-2 tool failures | NOT DONE: "clock step failed: insert failed" on eng__t1, lepe_mu_LP, t65 (rc 137), t60; three s2close "ended-no-json" at 03:04-03:35 |
| 22 | 13 stage-1 units with router violations | method agreed (SIGN-KV / SIGN-S81); new records keep arriving with violations (hub_Eo 11, lepw_mus_LP 8, t70 3) |
| 23 | capacity list | answered by owners; most kept with a reason |
| 24 | PV family silent | DONE (KV-PV active) |
| 25 | Codex watcher posts | NOT DONE (section 5) |
| 26 | provisional 2 vs 12 | NOT DONE: summary says "S81 1", SIGN-RATE says "provisional=s81:12" |

## 3. Count integrity
- Signed 516 = S81 72+49, HEAD 5+26, QC 69+107, KV 84+10, HBM 90+4 (EXTRACTED). Any-plan 638.
- Stage 1 573 = S81 239, HEAD 32, QC 191, KV 111 (EXTRACTED). Proven with evidence 513; signed-flag only 60.
- OLD-STACK: file 13 rows, summary 11. The summary was generated 03:16, the file changed 03:25; the next tally should say 13 (HEAD 1, KV 12). If it still says 11, the two added hashes do not match the tally's database hashes.
- HEAD stage 1 is 31 clean + 1 old-stack (hd_lep0N, M12, router DRC 2). Its 13-layer rebuild is a larger block (1071.36 x 1667.52), so the HEAD die plan changes too. "HEAD remaining 0" should read 1.
- KV: 11 hgi + hg_v1p2 old-stack; SIGN-KV states no hgi closure result stands. KV stage 1 without them: 99. hub_Wo / hub_Eo / io_cor counted records are on outlines the new plan changes.
- 5 counted databases with macro-sweep shorts (P2) and 17 PIN-SHORT holds: the first 5 are not held.
- "Layout to be replaced" (COORD interpretation of the 01:55 order: a counted record stays until its replacement records) has no column anywhere. EXTRACTED PD-LINT: counted units with a gap FAIL S81 72, QC 20, KV 11 = 103; 53 of the S81 ones are one 8.86 um channel shared by a column family. Add one line to STAGE1-SUMMARY: counted records marked for replacement, by reason (old stack, outline change, gap FAIL, pin short). Without it the headline cannot fall when replacements fail, and nobody can say how much of 573 is final.
- 13 stage-1 units with router violations (R22) plus tonight's additions; allowed at stage 1, but they are inside "evidence 513".
- Hourly write-up: "Record of delta not identified (counter keeps no per-record diff)" on every changed hour. A count nobody can diff is a count nobody can audit. Owner: FLEET.
- Tile-composed: not counted (correct per owner); summary 1 vs SIGN-RATE 12 (R22 #26).

## 4. Wrong tracks and conflicts
1. KV die plan: four gates built in parallel on one changing base. Gate A NOT-READY (landing re-map failed on 34+ types, 46 blocking). C1 NOT-READY (8 split copies). C2 still running although KV-AREA itself lists two defects in it (settle row order; 14 abutment errors from the 648 cut). C3 static FAIL. Meanwhile HGTILE, PVTILE, HUB, RST sub-lanes build rows on "C2 static = BASE". The tool defect behind several of these (die_frame_stretch does not move clock.die_islands_um, reserved sites, status pins, collector root, reset entry sites, keepouts) is fixed only in a private row copy. JUDGEMENT: finish ONE static-clean base (C3 with cuts 654 / 968) before any more rows; C2 should be ended by its owner; fix die_frame_stretch on main. Owner: KV-AREA.
2. KV x-only stretch is the chosen plan while the lane's own GRT arms say "plain x stretch does not help; y does, to about 1,000, not 0" (hg 1,200, PV 801-1,494 at M9). The plan now rests entirely on the 8x2 / side-by-side core re-arrangement, which has no placed database yet (PV probe in floorplan PDN, hg probe paused at floorplan, EXTRACTED 03:58). Until one of them places and global-routes, the KV die size (19,077 x 27,043) is an ESTIMATE. Owner: KV-AREA.
3. KV host-reset staging row (4,080 flops, release +80 / +76 cycles): correctly held by COORD; but 158 die reset wires > 2 mm (77 > 10 mm) have no other fix in progress, and the x stretch lengthens them. Owner: KV-AREA (RST), DIE-S81-KV.
4. S81 leaves: placement recipe conflict found and not resolved. S81-LEAF-ERR 03:03: the leaves given the sparse rule (routability-driven placement off) fail M9 global route (t5 36,267, t72 43,201, t52 7,220). Hand macro moves collide with landing bands (t7, t46 dropped). S81-WIDEN-BIND: 25 in-outline rows accepted, 12 refused by the re-site tool, 21 need growth; its tools are dev copies not on main. Two lanes (LEAF-ERR hand moves, WIDEN-BIND bound rows) still work the same types (t5, t7, t21, t26). Owner: S81-WIDEN-BIND owns moves; S81-LEAF-ERR builds only from its bound rows.
5. S81 columns: 17 COL-CREDIT M9 builds are on stack14 tech (L6); h9_r0_p3 reserve dropped then restored in 4 min on one variant's number; PD-AUDIT column items 3-5 not started ("small growth has just failed bind on reset depth"). The family still has 128 open units and no signed column. Owner: S81-COLUMNS / COL-CREDIT.
6. S81 svc: 0 of 24 at stage 1; widened t2_att bind failed twice (no asbuilt.json; tap spacing); three more svc types now grow (rs__t2, t4_att, t6). Owner: S81-SVC.
7. DSDV: three kits named "m12fp" resumed at M9 from M12 databases (L1 applies); the x1.3 outline estimate was withdrawn on a result that used M2-M12 on stack14; new stack13 kits are in synthesis. S81 die width is open by about 3 mm until one C slice routes at M9. Owner: S81-DSDV.
8. HEAD first full die detail route (COORD 03:06): nothing can start. DIE-ASSEMBLY last post 00:20 (route stopped at 13 of 846 tiles, 55 shorts; bay maps building); power proof FAIL; hd_lep0N being rebuilt larger. JUDGEMENT: the order "HEAD first" is right, but it needs a dated list of the four blockers with owners, or QC will be ready first anyway. Owner: DIE-ASSEMBLY.
9. QC: cbn_q00 / cbx_q10_h row growth (+25.92 um, 5 types incl. signed ones) is a candidate plan, not bound; QC-PLACE and QC-STAGE rebuild counted blocks (su_c, coll_s, tt_ctlm, hc3, st_a, hc1) while the 4 open units (sle_ctl at about 170k violations in iteration 0, two su_c, cl19) are what the stage-1 count needs. Owner: DIE-QC (plan), ATTEND (4 open).
10. Tile work off the counted path: CODEX3-SPINE spine recuts (h9r0a/b1/b2/c) still run on epyc9 after the owner's "flat only; tile-composed not counted". Owner: S81-COLUMNS decides keep or end.
11. Private fixes not on main (each will be lost or re-found): KV-DISPATCH OT_CLK_RANGE_FIX; die_bays uplevel fix (two lanes); leaf_resite --add-stage, sram_rows.py; rows_kv_hgxy_c3.py; S81-WIDEN-BIND one-line fix_hops copy. Owner: each lane named, STACK-TOOLS for the first.

## 5. Stuck, duplicate, ownerless; wasted capacity and agent usage
- Fleet 03:52 (EXTRACTED FAIRSHARE-STATUS): 250 jobs running, 138 paused (375 GB) by the 2x thread cap; three hosts hold new jobs on memory (hub 59 GB, epyc13 49 GB, epyc10 131 GB available; hold releases at 150). Loads 173-260 on 96-thread hosts. epyc7 has 343 GB and epyc14 251 GB available with 0 and 35 paused: the pause is the thread cap, not memory.
- Jobs paused by the cap that gate other work (SAYS): QC-STAGE bind gates, QC-PLACE four builds, KV-PV ex13 + ex13b, KV-AREA hg probe, KV-AREA-GRT arms, HEAD lep0N export earlier. COORD moved one (PV probe) to a priority list by hand. JUDGEMENT: the priority list is being used as the real scheduler; give it an owner and a rule (bind gates and die-plan probes first), or small jobs that unblock 40 types wait behind 9-hour routes. Owner: FLEET.
- Repeating failures with unchanged input (PROGRESS-WATCH 02:54): 8 S81 items (col_h9_r0_p5 pvb22875c0 x3 @kit_rtl, col_h9_r1 pvc382fb14, col_h10_r1 cld01bb4ae @kit_topology, ...). Owner: S81-COLUMNS.
- Watchdogs acting through missing tools: PLATEAU-ECO "launch failed: no such file ~/.local/bin/eco_handoff_waiter.sh" (epyc8, kv3_pc at 6 violations: a near-finished route with no hand-off); FLEET-WATCH "kit_wave.py: no such file" on epyc7, while HOST-REPORT prints "TOOL-COPY ok". Owner: FLEET.
- Failed services (UNIT-FAIL 03:25): hub gap-audit, queue-view; epyc8 explorer-count-watch, explorer2-health, explorer2-refresh, s81-por-render, token-compose; epyc9 svc-t7-band-dump. The explorer is part of the counting rule ("viewable"). Owner: FLEET.
- Agent usage (the 02:15-03:00 stop was a usage limit): 
  - Codex: no Codex agent process on the hub (EXTRACTED pgrep about 04:02), yet five Codex lanes post on timers: CODEX-W the same "NOT COMPLETED ... interrupted" line 126 times, CODEX-X "probe unavailable" every 30 min, CODEX2-SERDES "waiting" every 30 min, CODEX2-LEAF74 and CODEX3-LEAFREP identical state every 20-30 min. Units pvc25aad1b, pv110cabb8, pvcd8810ba in those posts have no owner who reads them. Owner: COORD to reassign units (S81-COLUMNS), FLEET to stop the timers.
  - S81-WIDEN-BIND "in-outline watch" posts every 5 min the same 13 IO_FAIL rows for kits the lane itself declared superseded at 01:53. Owner: S81-WIDEN-BIND.
  - KV-AREA runs six sub-lanes and four gates; three results were void within the hour (section 4.1). S81 die size was recomputed 11 times in 2 h 30 on inputs that were each withdrawn (trunks, 50 um leaves, 60/100/150 um leaves, DSDV x1.3, two column reserves). JUDGEMENT: recompute the die size on bound inputs only, twice a day.
  - Automatic posts dominate the hub: SMELL-WATCH 2.5 MB, ORPHAN-WATCH 1.4 MB, FLEET-OPS-R 1.2 MB, COORD-REVIEW-QUEUE 48 MB. Any agent told to "read the posts" pays for this. Owner: FLEET (rotate).
- Disk-write alerts with no answer: DIE-S1-OTHERS 508 GB, DIE-QC 575 GB, kw43-wave 166 GB in one window (alert only).

## 6. Rates and 24 h projection
- Stage 1 (EXTRACTED): 448 (09:05 12-07) -> 545 (00:05) -> 573 (03:05). The last +28 includes 6 pin-trim re-records and backfills. Need: 305 open / 23 days = 13.3 per day; raw rate is above need.
- Stage 1 at 03:00 12-09 (ESTIMATE): 600-640, central 622. Basis for: 17 KV-PC units in detail route at M9 (EXTRACTED probe: 17 containers in 5_2_route), 8 COL-CREDIT M9 columns in detail route, wave columns "route submitted 83", serdes t2 / t12 at DRC 0 awaiting records, leaves t1 / t12 / t44 / t35 in finish. Against: 13 old-stack to re-route, leaf and KV hg/pv builds diverted into re-layout, 138 jobs paused, die_bays breaks every new block build that uses it. Clean stage 1 (minus old stack and held shorts) central 605.
- Signed off at 03:00 12-09 (ESTIMATE): 519-530, central 523. Basis: QC decks in progress (cbf_q01, 3 on epyc10) 2-4; sle_fw_v3, cbx89, coll_core, sle_fe_v2 1-3; S81 phy / eng / h10_r2 0-2; KV hub_Ei / hub_Eo 0-2; register-first leaves (t31, t10) 0-1; columns 0; hgi 0. If S1 / S4 re-checks fail, tonight's +6 can fall again.
- Against the need (ESTIMATE): 19.8 per day needed, 3-7 per day in reach. At 7 per day the four dies reach about 580 of 878 on Dec 31. Signed-off for all four dies by Dec 31 is not reachable on the present path; stage 1 for all four is reachable only if the re-layout work does not reset the routed families.
- What would move signed off (JUDGEMENT, in order): (1) prove the register-first stage-2 path on t31 and make it the default only after one unit signs: most S81 units fail setup by 90-530 ps and pads cannot fix that; (2) the column end-to-end example (PRL + pads + deck): 75+ routed columns wait on it and it is the largest single block of sign-offs; (3) keep stage-2 near-misses off the pause list (owner rule 02:55 is about shares; the thread cap still freezes them); (4) QC: finish the 4 decks and re-run S1 once; (5) stop producing stage-1 records with router violations for families that then need a repair route.

## 7. Die size and replication outlook
- S81 (EXTRACTED DIE-S81-KV 03:47, all static ESTIMATES by that lane): abutted + t2_att + 21 leaves + 3 svc = 33.05-33.09 x 26.46-26.59 mm; with column reserves 33.08-33.16 x 26.46-27.53 mm. Over the 33 x 26 reticle in both directions already. Open risks: DSDV (+3 mm width if x1.3 returns), 16 leaf types missing from PD-LINT, 12 leaves the re-site tool refused, column h10_r0_p4 reserve unproven. Range to plan for: 33.1-37.0 x 26.5-28.6 mm. Nothing is bound; G0 not run on any grown plan. Replication: columns 128 open of 216, 0 signed: this family decides S81.
- KV: 19.08 x 27.04 mm (inside 26 x 33 turned), ESTIMATE until a re-arranged hg and PV place and route. y has 427 um left if rows must grow after all. 49 types change outline; hg 12 + pv 31 + hub rebuilds; 12 old-stack. Replication is the worst of the four: the family examples (hg, PV) have no M9 route, and the plan they need is not bound.
- QC: 31.22 x 25.70 mm with the cbn row growth (inside). 4 open units; 20 counted with gap FAIL; die tree needs fewer, banked cells (174k clock cells against about 24.5k for a bay-bank tree, SAYS DIE-QC study). Closest die to complete at block level.
- HEAD: 17.7 x 17.7 mm; changes with the larger hd_lep0N. Block level 31 of 32 clean. Die level blocked (section 4.8).

## 8. Disk, memory, safety
- Disk (EXTRACTED about 04:02): scratch free hub 1.0 T (71 % used), epyc7 2.7 T, epyc8 2.4 T, epyc9 3.5 T, epyc10 2.8 T, epyc13 4.0 T, epyc14 5.7 T. Hub root 83 G free (82 %). No disk risk in 24 h at current write rates except the hub if the die lanes repeat 500 GB windows there.
- Memory: hub 52 GB available of 1,007, swap 0; epyc13 98 GB, swap free 0; no kernel OOM line in 6 h on any build host (EXTRACTED journal grep; may be blind without privileges). serdes t15 route died by SIGKILL at 61 of 64 GB after 9 h 49 "with other jobs on epyc10 the same minute" (SAYS): an earlyoom sweep is the likely cause; 10 h of route lost. Paused jobs hold 375 GB that cannot be reclaimed (pause never kill): admission by memory must count paused memory. Owner: FLEET.
- Safety: one stop by pattern-like path this window is worth a look: CODEX-W's admitted unit was stopped by "signal 15 from pid ... python3 -I -u - --apply" (a piped script with --apply over ssh). After the 12-07 17:01 incident the rule is exact unit names only. Owner: FLEET to identify the script. SIGN-QC-HEAD ran another lane's script by accident from the shared scratchpad (read-only that time): lanes need private helper folders (already ordered 12-07 17:35).
- Not checked: any firewall / key state; AGIdock archive state.

## 9. Problems (all) and owners
| # | problem | severity | owner (existing lane) |
|---|---|---|---|
| 1 | Resume hook leaves the clock range at M12; fix exists only in KV-DISPATCH kit copies (L1) | HIGH | STACK-TOOLS; COL-CREDIT, S81-DSDV, S81-LEAF-ERR for their resumed kits |
| 2 | Record layer field copied from config; OLD-STACK.tsv by hand (L2, L3) | HIGH (count) | STACK-TOOLS, FLEET |
| 3 | Four M11 ladder builds live, exception list empty (L4, L5) | MEDIUM | STACK-TOOLS |
| 4 | 31 builds on stack14 tech at M9 (L6) | MEDIUM | COL-CREDIT, KV |
| 5 | Tonight's QC merged PASS rows on the pre-R22 deck (S1) | HIGH (count) | MDRC-CORES, SIGN-QC-HEAD |
| 6 | Core selection never ran; earlier PASS rows not re-examined (S2, S3, S7) | HIGH (count) | MDRC-CORES |
| 7 | Pin-trim re-signs without fresh DRC, sibling library config, negative TT (S4) | MEDIUM-HIGH | SIGN-QC-HEAD |
| 8 | Fail-open tool promotion (S6) | MEDIUM | FLEET |
| 9 | Pin scan is pins-only; macro sweep 75 done, 5 with shorts still counted, unconfirmed (P1, P2) | HIGH | STACK-TOOLS, FLEET |
| 10 | hd_lep0N 2,262 macro overlaps without a rule (P3) | MEDIUM | STACK-TOOLS, HEAD-BLOCK |
| 11 | 60 counted without a database (P4) | MEDIUM | FLEET, SIGN lanes |
| 12 | KV hub pin generator still makes M7 pin shorts (P6) | MEDIUM | KV |
| 13 | die_bays broken in real builds, fix not on main; unproven end to end (D4) | HIGH (blocks owner fix 2 and 3) | DIE-QC |
| 14 | No die has a passing power proof or real-block check; S81 VDDPHY open (D2, D3) | HIGH | DIE-QC, DIE-S81-KV, DIE-ASSEMBLY |
| 15 | Bay legalisation fails at the calibrated reach on QC and KV (D5) | HIGH | DIE-QC, DIE-S81-KV |
| 16 | Lane liveness from file mtime; 7 zero-byte post files; STACK-TOOLS has no post file (D6) | MEDIUM | FLEET, STACK-TOOLS |
| 17 | Rules broadcast before calibration; lint covers 64 % of units (1.5) | MEDIUM | PD-LINT |
| 18 | Summary says old stack 11, file 13; HEAD shown complete (3) | MEDIUM (count) | FLEET |
| 19 | No count line for records marked for replacement (3) | HIGH (count meaning) | FLEET, COORD |
| 20 | No per-record diff of the signed count (3) | MEDIUM | FLEET |
| 21 | KV plan: four gates on a moving base, C2 running with known defects, die_frame_stretch defect private (4.1) | HIGH | KV-AREA |
| 22 | KV x-only plan rests on unplaced re-arrangements (4.2) | HIGH | KV-AREA |
| 23 | KV long die reset wires have no adopted fix (4.3) | MEDIUM-HIGH | KV-AREA, DIE-S81-KV |
| 24 | Leaf placement recipe conflict; two lanes on the same leaf types; dev tools not on main (4.4) | HIGH | S81-WIDEN-BIND, S81-LEAF-ERR, S81-BLOCKS |
| 25 | Columns: no signed column, PRL example +18 % violations, PD-AUDIT items 3-5 not started (4.5, R22 #11) | HIGH (schedule) | S81-COLUMNS / COL-CREDIT, MDRC-CORES, SIGN-S81 |
| 26 | svc 0 of 24; widened bind fails (4.6) | HIGH | S81-SVC |
| 27 | DSDV outlines unproven; S81 width open by about 3 mm (4.7) | HIGH (die size) | S81-DSDV, DIE-S81-KV |
| 28 | HEAD die: four blockers, lane silent since 00:20 (4.8) | HIGH | DIE-ASSEMBLY, HEAD-BLOCK |
| 29 | QC row growth not bound; rebuilds of counted blocks compete with the 4 open units (4.9) | MEDIUM | DIE-QC, ATTEND, QC-PLACE, QC-STAGE |
| 30 | Spine tile recuts still running (4.10) | LOW-MEDIUM | S81-COLUMNS |
| 31 | Private fixes not on main (4.11) | MEDIUM | lanes named there |
| 32 | Priority list is the real scheduler; unblocking jobs frozen behind long routes (5) | HIGH (throughput) | FLEET |
| 33 | 8 items repeating the same failure with unchanged input (5) | MEDIUM | S81-COLUMNS |
| 34 | Watchdog hand-offs fail on missing tool files; TOOL-COPY check says ok (5) | MEDIUM | FLEET |
| 35 | Failed services incl. gap-audit and explorer (5) | MEDIUM | FLEET |
| 36 | Codex timers post for lanes with no agent; their units have no reader (5, R22 #25) | MEDIUM | COORD, FLEET |
| 37 | Watch loops posting superseded state; die size recomputed on unbound inputs (5) | LOW-MEDIUM (usage) | S81-WIDEN-BIND, DIE-S81-KV |
| 38 | Stage-2 clock step "insert failed" on four units; s2close ends with no JSON (R22 #21) | MEDIUM-HIGH | AUTO-CLOSE2 |
| 39 | EQUIVALENCE PENDING additions have no list (R22 #14) | MEDIUM | AUTO-CLOSE2, COORD |
| 40 | Unowned classes: 130 open units whose table owner is not a live lane (R22 #18) | HIGH (process) | COORD |
| 41 | Route killed at 61 / 64 GB after 10 h; paused memory not counted by admission (8) | MEDIUM | FLEET |
| 42 | Stop issued by a piped --apply script (8) | MEDIUM (safety) | FLEET |
| 43 | PRL example and register-first example are single points for about 150 sign-offs, each with one run (6) | HIGH (schedule) | SIGN-S81, COL-CREDIT |

## 10. Decisions only the owner can make
1. Count meaning: keep the 13 old-stack records and the records marked "layout to be replaced" inside the stage-1 headline (COORD's interpretation), or report the headline net of them. Today that is 573 gross, 560 without old stack, and an unmeasured lower figure without gap-FAIL / outline-change records.
2. Dec 31 target: at the measured rate signed-off for four dies is not reachable. Either the target becomes stage 1 for four dies plus signed-off for HEAD and QC, or the re-layout of already routed blocks waits until their families are counted. The 01:55 order ("fix now, routed or not") and the count push pull on the same build slots.
3. S81 size ceiling: the die is over the reticle in both directions and the open items could take it to about 37 x 28.6 mm. "Grow if needed" has no upper bound; say whether one exists.
4. More servers: the thread cap now pauses 138 jobs while two hosts have 250-340 GB free; R22's case for two more hosts stands and is stronger for CPU than for memory.

## 11. Not checked
Contents of the d8b963c6 deck (only that it is unchanged); whether KV-DISPATCH's clock fix printed in its running logs; the 30 records whose kits are gone; HBM; token / latency lanes; equivalence state; AGIdock; anything inside COORD-REVIEW-QUEUE and GEOM-REVIEW.
