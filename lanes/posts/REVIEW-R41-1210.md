# REVIEW-R41 (Fable, read-only) · 2026-12-10 ~18:55 PST

Basis: bundle `rev41/hub` only; no host read, nothing written. EXTRACTED = read or recomputed from a bundle file; SAYS = lane or COORD claim I could not cross-check; ESTIMATE = my projection. `PLACE-S81-LEAF.md` and `S81-COURT-TABLE-1210.tsv` are not in the bundle, so section H uses S81-WIDEN-BIND, PLACE-S81-SVC, S81-DEADROWS, R39/R40 and MILESTONES.

## 0. Headline, rates, projection
- **Counts (EXTRACTED, run 1210184156):** routed 689 (S81 357, HEAD 32, QC 192, KV 108); signed 386; clean routed 312; open 189 in GAP-UNITS (190 in the brief).
- **Routed rate (EXTRACTED, STAGE1-SERIES):** +2 since R40, 0 in the last 2 h, S81 +20 in the last 12 h. QC +1 in 12 h. KV flat 39.6 h. The +149 in 24 h includes the 12-09 19:56 column-count jump (+46 in one step), which is a counting decision, not builds.
- **Signed:** 386 flat for 20.7 h; HEAD 27 and QC 153 unchanged.
- **Need to Dec 31 (20.2 days):** 9.4 routed units/day against roughly 20/day (S81 only) and falling. KV needs 3.4/day against 0. HEAD + QC have 44 unsigned units against 0/day.
- **24 h projection (ESTIMATE):** routed 695-705, signed 386-389, KV 108-110. Dies routed 0 of 4, dies signed off 0 of 2.
- **S81 denominator:** 16 dsdv_slice units are "retired, no work, no owner" (S81-DEADROWS) but remain in the 474, so "S81 all routed" is unreachable until they are revived or dropped from the plan.

## 1. R40 items (54)
- **DONE (15):** 3, 6, 7, 11, 13, 16, 19, 23, 24, 26, 27, 28, 43, plus 4 and 10 on a lane statement only (SAYS).
- **PARTIAL (21):** 1, 2, 15, 18, 21, 22, 25, 29, 32, 35, 36, 37, 40, 41, 44, 46, 49, 50, 52, 53, and 14 (only four classes moved).
- **NOT DONE (18):** 5, 8, 9, 12, 17, 20, 30, 31, 33, 34, 38, 39, 42, 45, 47, 48, 51, 54.

Format below: problem | evidence | owner lane | next action.

## A. Checks that pass without looking
1. The "proven pin-aware scan 684 of 689" cannot prove opens or cell-pin shorts | all 109 result files in evidence/LAYERS2/pinsweep have mode pins-only, scan_s 0.0, cell_insts 0, instance_pins false, macro_pin_landing checked 0, unrouted null; every file has nets > wired (col_h9_r2 about 2,100 each, svc rs t4 11,170) (EXTRACTED; sample is S81 only) | RECORDS-HYGIENE, STACK-TOOLS | Print what the mode inspects; add wired/nets and expected pins as failing columns; call it "block-pin short scan".
2. cfg7 clock guard "VERIFIED 851" is mostly not a check | guard.log: OPEN 88, NOMACRO 723, OK 40, unverified 172 (EXTRACTED); that NOMACRO means nothing was inspected is my reading (ESTIMATE) | COL-CREDIT, STACK-TOOLS | Report OK 40 / OPEN 88 / not inspected 895.
3. The hd_st_m hold fix moved the rule to fit the block | hold ends 0 with `--accept-sum-better`, DRC shorts from die spot 76 on a flop, then the spot list was changed (11f8060dd709) (SAYS, brief); the evidence tsv is a bare box list with no before/after, cell or reach column (EXTRACTED) | DIE-ASSEMBLY, HEAD-FIX | Post old and new position of spot 76, tree reach, and the strict spot result on the new list; T3 was built on the old list fa61f0c0247a.
4. hd_spn_end "PASS" at 18:33 is not a sign-off | AUTO-CLOSE: internal hold 0, but 4,267 parent port hold ends; kit "DRC no_binding", 20 spot hits on 151 nets (EXTRACTED) | AUTO-CLOSE2, HEAD-FIX | Run fresh check_drc, classifier and spot check on the closed db before T4.
5. hd_serdes "DRC 0" by receipt still stands | HEAD-FIX owner paragraph: the merged-DRC window on the M6 macro-pin marker "has not been done" (EXTRACTED) | SIGN-HQ | Run the window, then ask for the waiver.
6. 153 signed records have no PG field: HEAD 25 of 27, QC 128 of 153 | evidence/SIGN-HQ/pg_field_absent_1210.tsv (EXTRACTED); no such mark class in PUBLISHED-COUNT | SIGN-HQ, RECORDS-HYGIENE | Add a mark class and a PG run for the two sign-off dies.
7. KV hub_Wo went to detail route with no scripted change | PLACE-KV 14:48 "no physical lever", LOOK_GO, route at 17:55; kit_plan.json missing so the macro check printed NOMACROS (EXTRACTED) | PLACE-KV / KV-AREA-HUB | Owner rule 12-09 skipped; record it as a waiver and fix the kit_plan path.
8. M10-M11 exception rows for QC tiles are one sentence copied 124 times and mislabelled | "data nets on M10: N" but the example nets are ck_n* die clock nets; predicate: 99 not checked, 10 FAIL, 10 PASS, 6 unrouted (EXTRACTED) | QC-TILES, STACK-TOOLS | Clock on M10 is neither a block-signal exception nor M12-M13; state which rule covers it.
9. Marks table has no owner on any row | MARKS-TO-CLEAR-PROGRESS: 19 classes all "no owner"; merged-deck 162 -> 165, die-obligation 46 -> 54, layout 147 -> 148 (EXTRACTED) | RECORDS-HYGIENE | MARKS-JOBS.tsv is still open since R40.
10. PC kits remain proven by relay | KV-PVPC: "I have NOT read either file myself"; the kits are on pod plan 04350c8ab401, "the bind ... does not prove the kit" (EXTRACTED) | KV-PVPC | Read bind_report for varM before the 11 routes end.

## B. Count integrity
11. Routed = "served on explorer" does not hold for all 689 | ROUTED-EXPLORER: 681 resolve by name, 8 hash-named aliases not found (S81 4, KV 4); layout pack on 489, none on 200 (EXTRACTED) | RECORDS-HYGIENE, EXPLORER-PACKS | Publish three numbers: 689 counted / 681 resolved / 489 viewable.
12. Six counted units show a contradicting explorer state | failed: KV 1, S81 1; not built: KV 2, QC 3 (EXTRACTED; the brief says 7) | RECORDS-HYGIENE | List them and reconcile.
13. 95 counted units have no source database anywhere probed (KV 18, QC 53, S81 24), yet the tally says "0 with no database to scan" and 684 scanned | EXPLORER-PACKS item 5 vs PUBLISHED-COUNT (EXTRACTED conflict; epyc13 not probed) | EXPLORER-PACKS, RECORDS-HYGIENE | Join the two lists; a counted unit with no ODB cannot be re-checked or drawn.
14. Tally prints "ALIAS credit 0" while 62 counted units are aliases (S81 5, HEAD 1, QC 26, KV 30) | STAGE1-SUMMARY vs RECORDS-HYGIENE 18:01 (EXTRACTED) | RECORDS-HYGIENE | Fix the line.
15. Explorer pack pipeline is broken | S81 jobs retry forever (up to 679 tries per node), store re-created 12-10 10:22, the archive loop re-tars units inside a git tree on every pass (EXTRACTED) | EXPLORER-PACKS, FLEET | Apply the two fixes; the 104-job batch is driven from hub /tmp scripts, move it to the lane folder.
16. Pending tally rule (695 / 714) | the 714 variant would count 12 known-short S81 rows, 5 held kv3_pc and 2 held QC (EXTRACTED) | RECORDS-HYGIENE | Recommend 695 (holds kept); 714 counts known shorts.
17. A second headline is still published hourly | OPS-WRITEUP and HOURLY-WRITEUP: "638 any / 480 current" against 386 (EXTRACTED) | RECORDS-HYGIENE | Retire both writers or relabel.
18. PUBLISHED-COUNT still prints dsdv_eng_rr_h1 as "unread" | RECORDS-HYGIENE 17:53 measured 336 (EXTRACTED) | RECORDS-HYGIENE | Fix the parser.

## C. HEAD (sign-off die)
19. T3 is unauditable | the last T3 line is 15:59 and the kit ETA of 18:30-19:30 has no post; the 851-tile insurance cut is at 499 routed, 12 with violations (EXTRACTED) | DIE-ASSEMBLY | Post the T3 unit state hourly; insurance cut done about 00:30 (ESTIMATE).
20. T4 needs about 21 h per batch and waits for a second type | DIE-ASSEMBLY 16:46 (EXTRACTED) | DIE-ASSEMBLY | The hd_tile swap (609 tiles) has no signed candidate and no hold-plan unit; real-roster die no earlier than Dec 16-20 (ESTIMATE).
21. hd_lep0N has two lanes (PLACE-HEAD, HEAD-LEP0N) and about six arms on epyc10 | v7 at 118 violations and plateau-flagged; v8 routing on a stale-pad kit (197 of 229 pads hidden), expected to fail DRC (ESTIMATE); v8c at floorplan; v8d placed about 04:00; v10 "never started or lost" (EXTRACTED) | HEAD-LEP0N as single owner | Pause v7; route only the pad-fixed arm that passes the 629-box check.
22. HEAD-LEP0N stamp "2026-12-11 02:35 PST" is UTC labelled PST | same error as R40 item 43 (EXTRACTED) | HEAD-LEP0N | Use `date`.
23. hd_ctl arm C changes RTL in a private tree | 16 rst_c copies, patch not on main, "for the owner to decide"; arm A TT -124.78 and hold -142.56 (SAYS, brief) | HEAD-CTL | If C wins, the die source differs from main: get the decision before spending the route.
24. HEAD metric | "22 of 27 roster dbs signed and timed"; never timed: hd_spn roster, hd_mesh_e, hd_lep0N_w, hd_tile; lep0N has no db (EXTRACTED) | SIGN-HQ | Unchanged since R40.

## D. QC (sign-off die)
25. Four lanes work the same tile set | DIE-QC (still a disk line every 30 min; bay-box 54 PASS / 39 FAIL), QC-TILES, QC-GLUE, QC-CL622; QC-TOOLS post is 0 bytes while it reportedly holds the DRT-0255 fix (EXTRACTED) | QC-TILES as single tile owner | Close DIE-QC's loop; QC-TOOLS must post.
26. Sliver fix waits on approval | obs_edge_snap proven on one tile (t7_22 2 -> 0); 66-tile wave "awaiting COORD wave approval"; only 5 of 110 tiles still have region.odb (EXTRACTED) | QC-GLUE, QC-TILES | Launch now; the aggressive rule covers it.
27. Tile state | 1,980 of 2,194 routed; 27 OOM retries; re-check 11 of 13 PASS; 124 M10 tiles; about 195 held; no seam merge ever (EXTRACTED) | QC-TILES, DIE-ASSEMBLY | QC die routed Dec 17-20 (ESTIMATE).
28. cl622: the pad is fixed but 27 pre-existing real DRC candidates block the count; arm B is routing on the same stale pdn.tcl | QC-CL622 (EXTRACTED) | QC-CL622 | Apply the ECO to arm B.
29. 4 NOT-EQUIVALENT units and 39 keepout units: no rebuild, census only | STAGE1-SUMMARY; QC-CL622 stage_loop (EXTRACTED) | QC-TOOLS, QC-CL622 | Third review open.

## E. S81
30. 58 units have a routed db but no stage-1 record (S81 40, KV 16, QC 2) | GAP-UNITS (EXTRACTED) | COL-CREDIT, RECORDS-HYGIENE | This is the cheapest count available.
31. 127 of 189 open units are DEAD and 147 have 0 jobs | GAP-UNITS; listed owners include dead lanes: S81-DSDV 11, KV-DISPATCH 13, KV-PC 12, ATTEND 2, S81-LEAF-ERR 4 (EXTRACTED) | each successor lane | Reassign the 42 ownerless rows.
32. Stage-2 on S81 leaves is out of Dec 31 scope and fails on one tool bug | t39, t10, t1 and col p3: "insert failed (ins/drv.log) rc 1" or SIGSEGV, at -540 ps with 12k hold ends (EXTRACTED) | AUTO-CLOSE2 | Fix insert once; stop queueing leaves at -400 ps.
33. Seam merge | arm 1 is 5 h in global route with no iteration line (the previous one ran 4 h the same way); three more merges launched before arm 2 passes; merged outline 3.19 mm² against a 1.77 mm² slot (EXTRACTED) | S81-COLMERGE | Pause arm 1; state how a 1.8x outline can become a counted column.
34. 165 columns without a valid deck, 65 with open pins: flat | STAGE1-SUMMARY (EXTRACTED) | COL-CREDIT | No job id.

## F. KV
35. No kit-wave launch for over 24 h; 83 holds, 48 without ETA, 35 overdue | PROGRESS-WATCH 18:14 (EXTRACTED) | PLACE-KV, KV-PVPC | Release or date the holds.
36. PV example is dead (54 violations plus shorts); the rebuild waits on the varM view and a probe; the cause of the varF lineage error is still unknown | PLACE-KV 17:15, KV-AREA-HUB (EXTRACTED) | PLACE-KV, KV-AREA | 31 PV units wait behind it.
37. Possible duplicate | KV-HG generates kv3_hg_v1p2 (ruled superseded) while PLACE-KV launches hg_v3 from the same view (EXTRACTED) | KV-HG | Stop one.
38. kv3_pc is stuck at 1 violation for 3 h, ECO handoff armed | PLATEAU-ACT 18:16 (EXTRACTED) | KV-AREA | Near miss.
39. KV die outline unbound; 11 old-stack hgi units still counted | STAGE1-SUMMARY (EXTRACTED) | KV-AREA | KV ends near 110-125 of 177 (ESTIMATE).

## G. Rules, capacity, safety, die size, Codex
40. Pattern stop | COL-CREDIT 18:23: `ot-heavy-stop --match pv11b73b67_...` (0 scopes hit, self-reported), plus a duplicate driver on one kit (EXTRACTED) | COL-CREDIT | Violates the 12-07 rule; remove `--match` from the tool.
41. Fetch into the owner checkout | QC-TILES ran `git fetch` in hub ~/OpenTallas; refs and FETCH_HEAD changed (disclosed 18:50) (EXTRACTED) | QC-TILES, FLEET | Disclosure is good; add a guard.
42. Two cap metrics disagree | QC-TILES: run threads/cores 364/96 and 508/112; fairshare: 130/192 and 173/224 (EXTRACTED) | FLEET | Publish the one cap number per host; lanes self-throttled on the wrong one.
43. Capacity | 1,020 of 1,600 threads (64%); epyc13 45/192, localhost 49/224; epyc7 has 21 paused jobs holding 655 GB with 21 GB available; swap free 0-6 GB on all hosts (EXTRACTED) | FLEET | Move epyc7's paused jobs; the limit is launches, not CPU.
44. Sweep | the keep marker protects only at depth 2, which is how QC dbs and tiles were lost; the sweep is still hourly on epyc14 where T3 lives (EXTRACTED) | FLEET | Lane-level marker for DIE-ASSEMBLY and QC-TILES today.
45. Agent waste | CBC-RULES posts hourly to four dead lanes; DIE-QC disk lines; the two hourly writeups; AUTO-CLOSE watch duplicates (EXTRACTED) | RECORDS-HYGIENE | Retire them.
46. Die-size risk | S81 has 0.10 mm width left. PVG arms grow pvso_entry t1 by +95 / +207 / +415 um, "siblings follow that arm"; t6 arm grown to 1658.88; no DIE-S81-KV size line or post (EXTRACTED). Any adopted arm wider than about 100 um on a width-setting row exceeds 34 mm (ESTIMATE) | DIE-S81-KV | Slot-check each arm before route.
47. Stale-pad bug reach | lep0N, S81 dsdv and column kits, KV hg/spread, QC cbn_q00; counted state "NOT joined" (EXTRACTED) | STACK-TOOLS, RECORDS-HYGIENE | Join to counted records; kits built before 8b8a271f keep the old pads.
48. Lanes with no post | PLACE-S81-LEAF, DIE-S81-KV, KV-HG, QC-TOOLS, FLEET, PLACE-QC (EXTRACTED) | each | Not auditable.
49. Codex | Codex results (t44 GRT 3, t66 14,315 -> 211, PG V7) sit in narrative posts with no tally row; the only Codex evidence file is a tools-watch log (EXTRACTED) | S81-WIDEN-BIND, RECORDS-HYGIENE | Enter them through DIE-BOUND rows.
50. Records | BLOCKERS still says "343-454 of 630 containers paused" under a header saying 36 of 205; MILESTONES ends 12-06 (EXTRACTED) | RECORDS-HYGIENE | Clean up.

## H. Why are there still narrow channels after a week? (owner question)

**History (EXTRACTED unless marked)**
- **12-05, columns.** p3 overflow traced to a station pile-up; moving stations took global route from 20,000 (cap) to about 1,290. The route reached 2 violations, then was lost to a run-dir deletion (MILESTONES 12-06). Nothing was exported.
- **12-07 18:22-18:39, leaf.** 67 stretched-outline builds were launched and the first bind passed. All were stopped on COORD order 17 minutes later as "oversized"; "no widened kit reached placement".
- **12-07 evening, leaf.** Switch to the in-outline "court" plan. "All 58 units fit" came from a planner survey. 10 types bound; the other 48 were held to give memory to M2-M12 builds, which the stack ruling made old-stack the next morning.
- **12-08, leaf.** The owner ordered fixes now and allowed S81 growth. That day:
  - six kits sat in IO_FAIL with no live process from 10:26 to past 16:55;
  - a spread tool applied on COORD order put register seats inside macros in 14 of 16 kits;
  - the M2-M9 step wiped the die-bay blockages;
  - route failures rose to 18;
  - the first cause table for failed leaf types came at 17:39, after the builds.
- **12-09, leaf.** Court siblings measured 1,257, 2,767 and 1,858 against a 1,000 gate. The second t41 floor was worse (52,182). The grown t41 example failed at kit generation because its ports shifted against neighbours although "bind passed". Four types were refused by the planner tool and waited on a tool owner. Eleven siblings launched at 18:01; nine hours later "no overflow measured for any", because seven were stalled on a hold list and reported as "kit prep".
- **12-10, leaf.** The +142.56 um growth was found to be off the die grid. The valid +138.24 leaves 0.04 mm and changes 112 type outlines (60 counted rebuilt), so 15 rows were held, then un-held on a planner rc=0 table. R40 asked for one example bind + global route (t29); none is in this bundle. t60 still squeezes feedthroughs through a 45 um strip, diagnosed 12-09 22:25 with no fix posted.
- **svc.** Kits were stopped 12-09 "for widening". The first measured arms on 12-10 took 58,550 to about 44,300 (-24%), still over twice the abort limit. The PVG arms widen only horizontal gaps; the lane's own review says the 20-30 um vertical channels are not widened "because the core columns are fixed by clock taps" and the hot box is unchanged.
- **columns.** h9_r0_p6: 9 siblings stopped to wait for an example; the family examples sit in detail route at 10k-48k violations.
- **What reached an exported database.** t11 (in outline), t56 (grown court floor), t37, t59 and t71 are recorded routed; t57 B routed on an off-grid outline that cannot enter the tally; t44 and t66 have good numbers but no record. svc: none. Columns: none with a proven wider channel.

**Methodology errors**
1. Plans were reported as results. A planner rc=0, a survey "fit" or a bind PASS stood in for a placed database; bind passed on shifted ports and on a wrong parent plan.
2. The constraint set was never resolved at die level. Abutted dies, 0.10 mm of width, fixed die clock bays and taps, and the 405 um hop limit make in-outline widening a reshuffle. Growth needs one die-row edit touching 112 types, and no lane executed it (DIE-S81-KV has no post). Growth was allowed on 12-08 and stopped or withdrawn on 12-07, 12-09 and 12-10.
3. Arms were serialized: example-first hold lists, memory holds, look gates and a 1,000-overflow gate ran one 8-12 h attempt per family per day. Parallel arms first appear on 12-10.
4. Fix tools were applied without a look (the spread tool, the M9 step), and the stale-pad bug contaminated DRC on every kit since 12-08.
5. Evidence was lost: 39 of 78 kit dirs swept, so dead rows have no logs.
6. The census came late and the owner's 12-08 item 1 (every type checked for gaps where wires needed exceed tracks) has no table in this bundle (it may be in the missing PLACE-S81-LEAF post).
7. Lane successors and relays repeatedly lost state.
8. The headline metric rose on counting decisions, hiding that the congestion classes did not move.

**Verdict.** The week went to planning, gating and restarting rather than to measured channel changes. The physical-design ideas are mostly sound; the loop around them is too slow and too easy to pass on paper.

**Changes**
1. One channel table per family from the placed db (gap um, tracks needed vs available, before/after), owned by PLACE-S81-LEAF and PLACE-S81-SVC. "Fixed" means that table plus a global-route overflow number on a named db.
2. DIE-S81-KV decides the S81 row edit once: publish the +138.24 plan with the rebuild list, or state "no growth" with the in-outline proof per type.
3. For every unrouted family, three arms in the same hour, one of them grown or with taps/bays re-sited; no hold lists on unrouted rows.
4. In svc, treat die tap and bay positions as movable in one arm (DIE-ASSEMBLY re-sites, as for hd_st_m).
5. Gate on the congestion map, not a single threshold; let detail route run below an agreed residual.
6. Lane-level keep markers on all arm dirs; one owner per family for at least 48 h.
7. Report per family "channels measured wider in an exported db: N of M" beside the count.

## Verdict
1. Dec 31 as defined: under 5% (ESTIMATE), unchanged.
2. HEAD: stand-in candidate routed about 12-11; real roster Dec 16-20; sign-off about 20%.
3. QC: 192 of 195 units; die routed Dec 17-20 if the sliver wave launches tonight; sign-off about 20%.
4. S81: 420-445 of 474 by Dec 31; die routed under 10% (16 retired dsdv units, svc, 165 columns without decks, no die global route).
5. KV: 110-125 of 177; die routed under 5%.
6. Worst new finding: "proven 684" is a block-pin short scan that inspects no cell pins and no opens.
7. Second: 200 counted units are not viewable and 95 have no database, against the owner's routed definition of 12-10.
8. Ask the owner: tally rule 695 (not 714); whether routed needs a layout pack; S81 row growth yes/no; hd_ctl arm C RTL; drop or revive the 16 dsdv units.