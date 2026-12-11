# REVIEW-R34 (independent, read-only; bundle read 15:55 PST 12-09)

Evidence paths are relative to `hub/lanes/` unless they start with `hub/` or `hosts.txt`. Nothing was written, launched or contacted.

Labels: **EXTRACTED** = read in a bundle table or post. **SAYS** = lane post or the brief only, artifact not in the bundle. **ESTIMATE** = my arithmetic. **JUDGEMENT** = my reading.

## 0. Headline
- **Count (EXTRACTED, `PUBLISHED-COUNT.txt` 15:05):** signed off 384 (S81 116, HEAD 27, QC 152, KV 89); stage 1 is 536 (S81 209, HEAD 31, QC 188, KV 108), net 523.
- **Since R33:** stage 1 +1 (one more unchecked column, pv5752c4ff); signed off 0, flat since 01:44 (13.3 h).
- **Not new:** the "first landing PASS on pvee46d7b8" is the row R33 already flagged. `COLUMN-DECK.tsv` is unchanged since 11:40, and pvee46d7b8 is still `stage1 no`, PRL=no and hand-ECO'd. Counted columns are 22, all `deck=none`.
- **Largest new risk (JUDGEMENT):** the HEAD die re-route is being built on the old block roster while HEAD-FIX rebuilds 17 of those blocks, so a third re-cut is likely.
- **Capacity:** 689 of 1,600 cap threads run (859 at R33). epyc13 runs 1 job at load 4; epyc14 is at load 176 on 96 threads.
- **Dec 31 (JUDGEMENT):** under 10 % for all four dies routed plus HEAD and QC signed off. 0 of 4 die routes and 0 of 2 die sign-offs exist.

## 1. Count integrity
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| 1 | 22 columns counted with no landing or deck PASS; intake was not held (+1 at 13:05). | `COLUMN-ROSTER.tsv`, `COUNT-CHANGES.tsv` | EXTRACTED | COL-CREDIT, MDRC-CORES | Run landing on the 22; hold intake by unit until one counted column per family passes. |
| 2 | New column pv5752c4ff is `prl=not-audited`. COL-FP found attempt 5 of this unit on M8 with the false CFG7 port, eight M5 overlaps and an open pin; the counted record is attempt 6. | `COLUMN-ROSTER.tsv`, `posts/COL-FP.md` 12-08 17:27 | EXTRACTED; JUDGEMENT that a6 may share the defect | COL-CREDIT | Audit a6 (stack, CFG7 view, pin scan) or remove it. |
| 3 | The PRL audit header still says "no on 37 of 41; yes: 4"; the rows give 25 yes, 37 no. | `COLUMN-PRL-AUDIT.tsv` | EXTRACTED | COL-CREDIT | Generate the header. |
| 4 | Ten counted col_h9_r0_p6 siblings include eight that COL-FP stopped and held on 12-08 "until the example routes". No post records the release. | `COLUMN-ROSTER.tsv`, `posts/COL-FP.md` 12-08 18:01 | EXTRACTED | COL-CREDIT, COL-FP | Post who released them and on which kit. |
| 5 | 195 routed databases have no stage-1 record (S81 176, KV 15, QC 3, HEAD 1). S81-BLOCKS independently finds 68 "routed, scan report missing". | `BLOCKERS.tsv`, `posts/S81-DISPATCH.md` 13:03 | EXTRACTED | COL-CREDIT, KV-PC, S81-DISPATCH | Backfill scan, PG and record; this is the largest stage-1 lever, but only with item 1 fixed. |
| 6 | Pin scans pending disagree: the summary says 60 (was 53), RECORDS-HYGIENE says 28 with one cited. | `STAGE1-SUMMARY.txt`, `posts/RECORDS-HYGIENE.md` 13:10 | EXTRACTED | RECORDS-HYGIENE, STACK-TOOLS | Reconcile; drain. |
| 7 | Fresh `check_drc` on the eight pad-repair databases had no result after more than an hour, and none is posted by 15:55. Their records still carry the unbound route-step count. | `posts/RECORDS-HYGIENE.md` 13:27 | EXTRACTED | RECORDS-HYGIENE | Post the table; mark the units until it lands. |
| 8 | HOURLY, OPS and `SIGN-RATE.tsv` still print "635 any / 478 current, +0/+0" (eighth review). TABLE-AUTO still prints 586 unsigned rows against 494. | `posts/HOURLY-WRITEUP.md` 15:09, `posts/OPS-WRITEUP.md` 15:14, `posts/TABLE-AUTO.md` 15:12 | EXTRACTED | HOURLY-WRITEUP, OPS-WRITEUP, TABLE-AUTO | Print the published headline; merge the two writeups. |
| 9 | "Layout to be replaced" is 92, unchanged; slot-fit 44; keepout 74; merged-DRC re-check 23; equivalence pending 354. | `STAGE1-SUMMARY.txt` | EXTRACTED | named repair lanes | Give each of the 92 an owner and date; publish "routed, DRC 0, no mark". |
| 10 | HEAD signed 27, of which 5 carry no mark (my count of the tally); the other 22 are being rebuilt. The count will fall as rebuilt databases bind unsigned. | `STAGE1-TALLY.tsv` | EXTRACTED; JUDGEMENT on the drop | SIGN-QC-HEAD, RECORDS-HYGIENE | Headline "HEAD signed, no mark: 5"; announce the drop first. |
| 11 | hd_mesh_e reads TT +247.61 in the close result and TT +148.49 in the exported record of the same run directory. | `posts/AUTO-CLOSE.md` 15:37, `posts/AUTO-EXPORT.md` 15:47 | EXTRACTED | AUTO-CLOSE | State which constraint set each number uses. |
| 12 | `DIE-FIT.tsv` dates from 12-08 17:58 (485 rows against 536 counted). | `DIE-FIT.tsv` | EXTRACTED | RECORDS-HYGIENE | Regenerate per tally run. |
| 13 | `BLOCKERS.tsv` still has 21 hand-kept rows from 12-03 to 12-07 (owners HEAD-BLOCK, S81-COLUMNS, "KV"); only 2 were expired. | `BLOCKERS.tsv` | EXTRACTED | GAP-AUDIT | Expire or re-verify all. |
| 14 | `HOLD-PROBLEMS.tsv` is still header-only; `hub/MILESTONES.md` still ends 12-06. | files named | EXTRACTED | RECORDS-HYGIENE, COORD | Audit matched holds; write the six die milestones. |

## 2. Checks that can pass without looking
| id | check | evidence | label | lane | fix |
|---|---|---|---|---|---|
| C1 | The early global route for kv3_pv_v12e printed "overflow H 0 V 0; hot tiles: none" beside "not found in log": it had not run. The hand rerun gave 36. | `posts/PLACE-KV.md` 15:09, 15:16 | EXTRACTED | PLACE-KV | A missing report must print NOT RUN and fail. |
| C2 | The same placement got GO with `sitecheck_rc=1` and `lattice_points_without_room=118`, neither explained. | `posts/PLACE-KV.md` 15:09, 15:14 | EXTRACTED | PLACE-KV | Explain or block. |
| C3 | HEAD channel-local overflow is still "implied by per-layer totals"; no per-gcell map exists. It shows the channel routes, not that it is needed. | `posts/DIE-ASSEMBLY.md` 13:13 | EXTRACTED | DIE-ASSEMBLY | Dump usage and capacity in the rectangle, or record an owner exception. |
| C4 | The stage-2 register step "wrote no certified acl.odb" with rc 0 on kv3_io_cor_v1 and cbn_q00 (rc 1 on kv3_pc_v3). The loop continues as if the step ran. | `posts/AUTO-CLOSE.md` 14:48, 15:17, 15:48 | EXTRACTED | AUTO-CLOSE | Non-zero exit when no database is written. |
| C5 | Stage 2 of slw_st_a_v2__clf4365a62 died on a missing `constraint.sdc` in its job directory; the result line is "first null, final null". | `posts/AUTO-CLOSE.md` 14:58 | EXTRACTED | AUTO-CLOSE, FLEET-OPS-R | Report it as FAILED-INPUT; find what removed the file. |
| C6 | su_lane l0, l2, l4, l5 print "SIGNED [minimal], legacy NOT SIGNED" at 835-848 ps. RECORDS-HYGIENE says this is by design (-42 ps gate) and asks COORD to confirm; no answer. The line does not split FF hold into internal and port. | `posts/QC-STAGE.md` 13:00-13:42, `posts/RECORDS-HYGIENE.md` 13:10 | EXTRACTED | COORD, QC-STAGE | Record the ruling; print internal hold separately. |
| C7 | The leaf pre-check rule failed all seven plans including the two that routed, and was withdrawn. The remaining gate is a measured global route under 1,000. | `posts/PLACE-S81-LEAF.md` 13:40 | EXTRACTED | PLACE-S81-LEAF | Keep it report-only (correct); do not reintroduce without a control. |
| C8 | The leaf watch prints "no NEXT_ITERATION record (no overflow stop)" in place of a verdict, and repeats the dead b57-growN and a37-court arms every post. | `posts/PLACE-S81-LEAF.md` 15:44 | EXTRACTED | PLACE-S81-LEAF | Print the final overflow or NOT RUN; drop dead arms. |
| C9 | Smell and no-progress notices still go to dead lanes (S81-INT-R3, QC-INT-R3, S81-ALLFIX-INT, LEAF-REFUSED). The hourly check copies four dead lanes. | `posts/SMELL-WATCH.md` 13:16-15:31, `posts/NOPROG-WATCHDOG.md` 15:30, `posts/CBC-RULES-1119.md` | EXTRACTED | COORD | Route by live lane. |
| C10 | The failed-unit report lists 7 hosts; intel3 is missing. | `posts/UNIT-FAIL.md` | EXTRACTED | FLEET-OPS-R | Add intel3. |
| C11 | The docker gap is reported fixed by a wrapper (brief), yet at 15:10 an epyc8 systemd user unit still had no docker access. | `posts/PLACE-KV.md` 15:14 | EXTRACTED against SAYS | FLEET-OPS-R | Verify per host and unit type with a test unit. |

## 3. R32/R33 items
- **Done since R33 (SAYS unless noted):**
  - HEAD: three leftover ECO jobs cancelled; arm (b) made the default and 17 rebuilds launched; fresh `check_drc` required on every HEAD record.
  - HEAD die: guide diff extracted (645 of 868 tiles change); START re-solved on the die-bound roster.
  - QC: M8 real-metal files 119 of 119; su_c setup cause found (wr_pull moves flops after repair).
  - S81: t2_att strict bind PASS; NARROW WNS smell answered as a pre-buffering artefact; t37 routed; 142 failed wave rows classified.
  - KV: PV band row and C5 lineage rows on main.
  - Records: six of seven columns audited (EXTRACTED); cl6740750e lifted; the slw_sc hash pair explained; `kit_wave` now prints its failure.
  - Fleet: epyc13 hold lifted.
- **Partly done:**
  - HEAD channel evidence (C3).
  - Pad-repair fresh DRC (started, no result).
  - Hand blocker rows (2 of 23 expired).
  - Opener test before rollout: the 8-tile check is in the brief only; DIE-QC has no post in the bundle.
  - epyc13 use (1 job).
  - KV plan push (three PV rows and one hub row not compared).
  - su_c repair, proven only on placement-RC ESTIMATE numbers.
- **Not done:**
  - Counts: column landing on counted units and the unit-keyed hold; the 635/478 headline; `hub/MILESTONES.md`; negative controls on false-pass guards.
  - Owner record: `hub/OWNER-RULES-1206.md` ends 12-08 17:40, so the Dec 31 scope, the 34 x 28 mm cap, example-first and the HEAD channel are not in it.
  - Fleet rules: stage-2 per-host limit (no post shows it removed); paused-by-others owners; 507 hub orphans; `explorer2-refresh` on epyc8.
  - Cleaner: no rule protecting unexported records; COUNT-DIRECT export.
  - Tools: `die_bays.py` bundling; list of records built on the stale runtime; `xs_place` generator fix.
  - QC die: W5 recut, Rect Only and M7 EOL second pass.
  - Die sizes: KV and QC unposted; S81 frame unpublished.
  - Open records: 42 missing child views; native reset requal and KV pair image (TOKEN lost a day; P1 not merged, P2/P3 not run); hd_serdes owner call; coll_ft.
  - Codex: PID 4053287, ES2 acknowledgement, merge item 80f3985178af, regional cutter branch.
- **Absent from the bundle, so no post since 12:50 (JUDGEMENT: silent):** DIE-QC, SIGN-QC-HEAD, SIGN-KV, SIGN-S81, COL-CREDIT, MDRC-CORES, PLACE-HEAD, KV-PV, KV-PC, KV-DISPATCH, S81-SVC, S81-DSDV, FLEET-TRIAGE, MERGE-QUEUE, GAP-AUDIT, QC-PUB, CODEX. HEAD-FIX has nothing after 13:40; COL-FP nothing after 01:20; QC-PLACE nothing after 09:08. The brief's "DPL-0033 input bug fixed", "8-tile check" and "column replication restarted" have no post behind them.

## 4. Wrong tracks, conflicts, overclaims
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| W1 | The combined HEAD re-route kit binds the die-bound roster of today's block databases. HEAD-FIX is rebuilding 17 of them for unreserved clock spots, and hd_lep0N got a new record at 15:45. Block-metal, seat and bay maps will change, and guide changes are not local (76 % of tiles for 216 cells). | `posts/DIE-ASSEMBLY.md` 13:15-14:01, `posts/HEAD-FIX.md` 13:03, `posts/AUTO-EXPORT.md` 15:45 | EXTRACTED facts; JUDGEMENT on the re-cut | DIE-ASSEMBLY, HEAD-FIX | Say which rebuilds keep pins, outline and bay maps; cut tiles only for blocks whose final hash is bound. |
| W2 | The lane's "routed candidate 08:00-10:00 12-10" assumes epyc13 workers and no retry. | `posts/DIE-ASSEMBLY.md` 14:01 | SAYS (lane labels ESTIMATE) | DIE-ASSEMBLY | Post the kit result (due 14:30-15:00, not posted). |
| W3 | All 17 HEAD rebuilds run on epyc9 (32 jobs, load 126 on 96) because "generation on epyc13 stays off"; the intel3 tree copy has no result. | `posts/HEAD-FIX.md` 13:03, `hosts.txt` | EXTRACTED | HEAD-FIX, FLEET-OPS-R | Stage the tree on epyc13 and intel3; split the batch. |
| W4 | hd_spn_eshim_rx (-2.14 ps) and hd_turn_b (-36.9 ps) each fail on one internal hold endpoint; the loop answers with a full CTS rebuild. | `posts/AUTO-CLOSE.md` 14:02, 14:11 | EXTRACTED | AUTO-CLOSE | Try a single hold pad first. |
| W5 | hd_tile and hd_mesh (DRC 1 each) wait on a "local fix, being prepared" with no post since 13:03. The hd_serdes carry-or-rebuild call is not taken, and the rebuild is 10-20 h per stage. | `posts/HEAD-FIX.md` 13:03 | SAYS | HEAD-FIX, COORD | Start the serdes rebuild now as the fallback. |
| W6 | hd_lep0N plateaued at 49 violations at 15:01 and exported a stage-1 record at 15:45; no PLACE-HEAD post gives the fresh DRC. | `posts/PLATEAU-ACT.md` 15:01, `posts/AUTO-EXPORT.md` 15:45 | EXTRACTED | PLACE-HEAD | Post router and fresh DRC; clear or keep the old-stack mark. |
| W7 | kv3_pv_v12e continues to CTS and route although its record cannot count (default parameters, stale ring seats, plan check off), while the replacement view was due at 15:50. | `posts/PLACE-KV.md` 15:14, `posts/KV-AREA.md` 15:21 | EXTRACTED | PLACE-KV, KV-AREA | Stop at the global-route number; route the pv2 view. |
| W8 | KV PC arm A (old views, cannot count) still routes. A kv3_pc_v3 database ran stage 2 on the hub at -263 ps with 5,848 hold ends. | `posts/PLACE-KV.md` 13:09, `posts/AUTO-CLOSE.md` 15:17 | EXTRACTED | PLACE-KV, KV-PC, AUTO-CLOSE | Cancel arm A; keep stage 2 off the hub. |
| W9 | KV has no wave launch for 1,464 min; 83 holds, 76 overdue. Pair image not started. | `posts/PROGRESS-WATCH.md` 15:39, `posts/TOKEN.md` 13:03 | EXTRACTED | KV-AREA, TOKEN | Re-date or lift holds; run P2/P3 benches in parallel with the P1 merge. |
| W10 | The fourth t4_att floorplan (T4Q) failed at 22,356; T4Q2 was launched on the lane's own reading, at +406 um height. svc stays at 1 of 24. | `posts/PLACE-S81-SVC.md` 14:44, 14:49 | EXTRACTED | PLACE-S81-SVC | Get one independent review of T4Q2 before a fifth arm; the method is unproven for the other ATT types. |
| W11 | svc t6 has sat in CTS for 39.6 h with no log line for 12 h, and svc_rs t3 likewise for 32 h; the notice goes to a dead lane. | `posts/NOPROG-WATCHDOG.md` 15:30, `posts/NOPROG-FIX-1115.md` 15:52 | EXTRACTED | S81-SVC | Disposition both. |
| W12 | Leaf t57 routed clean at a height off the 8.64 um die grid, so it is not a record; redo N3 only measures global route. t43, t41, t14 are on second floors after 1,257 / 1,858 / 2,767. | `posts/PLACE-S81-LEAF.md` 13:40, `posts/S81-WIDEN-BIND.md` 13:02 | EXTRACTED | PLACE-S81-LEAF | Put the grid check in the seat gate; let N3 run through route. |
| W13 | DSDV: le.sph came in 3.4x worse than the no-knob plan (546,826 against 158,729), contradicting the earlier result, cause unknown. le.spnh diverged in placement. No DSDV arm has routed. | `posts/PLACE-S81-DSDV.md` 13:05 | EXTRACTED | PLACE-S81-DSDV | View le.sph before le.rvnh spends a route. |
| W14 | su_c arms route at 68,764 first-pass violations with known hold of about -291 ps (ESTIMATE RC). A `sle_su_c` global route at overflow 2,771 runs on the hub under a dead lane name. | `posts/PLACE-QC.md` 13:11, `posts/SMELL-WATCH.md` 14:16 | EXTRACTED | PLACE-QC, ATTEND | Name the hub job's owner or stop it; apply `wr_pull_repair.tcl` to a new arm. |
| W15 | QC wave `cland23_1209` exports stage-1 records at attempts 7 to 13 with placement WNS of -746 ps; adoption of that plan was open at R33. QC has 8 terminal rows with no successor. | `posts/AUTO-EXPORT.md` 13:40-15:32, `posts/PROGRESS-WATCH.md` 15:29 | EXTRACTED; JUDGEMENT on adoption | QC-PLACE, COORD | State whether cland23 records can count. |
| W16 | Open units are mostly dead: about 74 S81 and 51 KV units sit in DEAD classes with "fix no"; about 19 units are in RUNNING classes. | `BLOCKERS.tsv` (my sums) | ESTIMATE | S81-SVC, S81-WIDEN-BIND, S81-DSDV, COL-CREDIT, KV-PV, KV-PC, KV-DISPATCH | Each owner relaunches or dispositions its rows today. |
| W17 | leaf t32 failure class has had no owner for 3,850 min. | `posts/FAIL-ROUTE-1115.md` 13:28 | EXTRACTED | COORD, PLACE-S81-LEAF | Assign. |

## 5. Rule compliance
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| R1 | The no-progress watchdog still states it stops jobs with `ot-heavy-stop`. Against "pause, never kill". | `posts/NOPROG-FIX-1115.md` 15:52 | EXTRACTED | NOPROG-WATCHDOG, FLEET-OPS-R | Change to pause; audit `actions.jsonl`. |
| R2 | Example-first: 10 counted p6 siblings and column replication restarted (brief) with no counted example landed. | `COLUMN-ROSTER.tsv` | EXTRACTED | COL-CREDIT | As 1.1. |
| R3 | "Fix bad physical design now": 92 marked layouts, none replaced since R33. | `STAGE1-SUMMARY.txt` | EXTRACTED | placement lanes | Per-unit owner and date. |
| R4 | The HEAD die channel is kept by COORD against the 12-08 02:35 hold, with no owner record and no measured need. | `posts/COORD-DECISIONS-1209.md`, `hub/OWNER-RULES-1206.md` | EXTRACTED | COORD | Ask or record. |
| R5 | Sign-off is not parked by rule but is in effect: no sign-off lane post in the bundle, 0 signed in 13 h. | `STAGE1-SERIES.tsv` | EXTRACTED; JUDGEMENT | SIGN-QC-HEAD, SIGN-KV | Post per-unit queue and wait time. |
| R6 | Status-only posts continue (two hourly writeups, TABLE-AUTO, CBC hourly, leaf and serdes watch lines). | posts named | EXTRACTED | COORD | Post on change only. |
| R7 | Mixed time bases: ATTEND writes Z times; DIE-ASSEMBLY 14:01 corrects its own stamp mid-line. | `posts/ATTEND.md` 13:09, `posts/DIE-ASSEMBLY.md` | EXTRACTED | COORD | Stamp from `date`, PST only. |

Met: thread cap (689 of 1,600); tile-composed columns counted 0; M10-M11 exception list unchanged at 10 temporary rows; S81 candidate inside 34 x 28 mm.

## 6. Disk, memory, safety
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| D1 | epyc14 scratch: 1.8 TB free, gross writes about 560 GB per 4 h (DIE-QC 384, wave 102, DIE-S1-OTHERS 68), cleaner freed 0 and its timer has not finished a pass for 103 min. About 13 h to full at gross rate. | `posts/FLEET-OPS-R.md` 14:30, 14:38; `hosts.txt` | EXTRACTED; ESTIMATE on hours | FLEET-OPS-R, DIE-QC | Fix the timer; prune superseded QC tile trees. |
| D2 | epyc14: load 176 on 96, 192 of 192 cap threads, 3 jobs paused (89 GB), 17 GB free memory. It carries the HEAD combined chain and the QC opener. | `hosts.txt`, `FAIRSHARE-STATUS.txt` | EXTRACTED | FLEET-TRIAGE | Move column and stage-2 work to epyc13. |
| D3 | A finished job's directory was swept after exit (t2_att strict bind; one hour lost). | `posts/DIE-S81-KV.md` 15:34 | EXTRACTED | FLEET-OPS-R | Keep result directories until the owner copies or exports. |
| D4 | Child-view provenance inputs existed only on the hub and one LEC receipt is gone everywhere. Signed block databases for the QC opener exist only on epyc7. | `posts/STACK-TOOLS.md` 13:06, 13:22 | EXTRACTED | FLEET-OPS-R, AUTO-EXPORT | Archive both sets; second copy off epyc7. |
| D5 | The hub missed probes at 13:06 and 13:50 with swap free 0; root 81 % (89 GB free). The count writer and stage-2 jobs run there. | `posts/HOST-WATCH.md`, `BLOCKERS.tsv` header, `hosts.txt` | EXTRACTED | FLEET-OPS-R | Find the stall cause; move heavy jobs off. |
| D6 | Paused by others: 13 jobs, 180 GB, no owner (hub 94, epyc10 84). | `FAIRSHARE-STATUS.txt` | EXTRACTED | FLEET-TRIAGE | Name owners; resume on epyc13. |
| D7 | epyc8 scratch 82 % (79 % at R33); the cleaner freed 0 GB on every host but the hub. | `hosts.txt`, `posts/FLEET-OPS-R.md` | EXTRACTED | FLEET-OPS-R | Run cleanup on epyc7/8/14. |
| D8 | epyc13 holds work on a read-only health check, with no SMART test. | `posts/COORD-DECISIONS-1209.md` | EXTRACTED | FLEET-OPS-R | Run the test; keep prompt export. |

## 7. Capacity and agent usage
- **Threads (EXTRACTED `FAIRSHARE-STATUS.txt` 15:51):** 689 running of 1,600 cap, down from 859 at 12:51.
- **Idle:** epyc13 has 1 job, 6 threads, load 4, 972 GB available, 3.6 TB free. intel3 runs 71 of 224 at load 58 on 112; the hub 57 of 224.
- **Overloaded:** epyc14 (176 on 96) and epyc9 (126 on 96).
- **Size of the waste (ESTIMATE):** about 140 hardware threads idle on epyc13 and intel3 for three more hours after the hold was lifted.
- **Work exists:** 195 routed databases need records, 17 HEAD rebuilds sit on one host, KV has 6 eligible rows and S81 2 unlaunched retries.
- **Jobs that cannot count (ESTIMATE, about 8):** pv_v12e route, KV PC arm A and its stage 2, the hub su_c job, svc t6 and t3 stalled CTS, le.sph-class knob arms.
- **Agent usage (JUDGEMENT):** TOKEN lost a day to clone and test-gate failures; SVC is on a fifth serial floorplan; watch lanes repeat unchanged lines; 17 lanes are silent.

## 8. Rates and 24 h projection
- **Achieved (EXTRACTED `STAGE1-SERIES.tsv`):**
  - Stage 1: 483 (12-08 16:29) to 536, +53 in 22.6 h. By die: S81 +48, KV +4, QC +1, HEAD 0. Columns went from 0 to 22 counted in that window (0 was the brief's own "tile-composed not counted" reset), so most of S81's gain is unchecked.
  - Stage 1 recent: +10 in the last 6 h, +1 in the last 3 h.
  - Signed off: 414 to 384, -30; 0 since 01:44. HEAD + QC 205 to 179.
- **Need (ESTIMATE, 22.3 days):**
  - Stage 1: 342 open + 12 old-stack + 1 unverified = 355, or 15.9 per day, plus four die routes. About 21 per day if the 92 replacements and 44 slot-fits recur, and more if the S81 frame forces its 41 counted rebuilds.
  - KV: 80 records, 3.6 per day, against +4 with no countable PV or PC example.
  - HEAD + QC: 48 unsigned plus 79 signed-with-mark is about 127 actions, 5.7 per day, against zero, plus two die sign-offs not started.
- **15:55 12-10, stage 1 (ESTIMATE):** 545-565, central 550. Sources: t37, t56, QC st_a, column intake if not held. If the 22 columns are held: 525-535.
- **15:55 12-10, signed off (ESTIMATE):** 386-398, central 391; HEAD + QC 181-192. Candidates with a passing close today: sle_stm_v2, sle_fe_v2, sle_st_a_v1__cl989804f6, hd_mesh_e, plus su lanes if the minimal-profile ruling and equivalence land. HEAD may fall first as rebuilt blocks bind unsigned.
- **Die routes (ESTIMATE):** HEAD 12-10 evening to 12-11, on a roster that is changing (W1). QC first opened pass 12-12 to 12-13 with yield unknown. S81 and KV: no date possible.

## 9. Die size
- **S81.** Candidate 33.76 x 26.53 mm (was 26.39), examples only, unpublished. Width margin is 0.24 mm; 120 types change outline and 41 counted units rebuild. It includes a t4_att height whose arm failed, and excludes the DSDV NARROW links and any column growth. Risk of passing 34 mm: high (JUDGEMENT). Lanes: DIE-S81-KV, PLACE-S81-SVC. Fix: bind one frame from measured outlines; report the overshoot to the owner. (`posts/DIE-S81-KV.md` 15:35, EXTRACTED)
- **HEAD.** Grown +259.2 um north; no reticle risk; cost is the channel and re-cuts. Lane: DIE-ASSEMBLY.
- **KV.** No size posted after band reshapes, boot-field widening and pad flops; "within reticle" is unmeasured. Lane: KV-AREA.
- **QC.** cl622 growth extents still unposted. Lanes: PLACE-QC, DIE-QC.

## 10. Replication outlook (EXTRACTED `REPLICATION.tsv`; chances are JUDGEMENT)
| die | state 15:05 | blocker | chance by Dec 31 |
|---|---|---|---|
| HEAD routed | 31 of 32 blocks; die re-route kit in assembly | roster churn from 17 rebuilds, hd_tile, hd_mesh, serdes | about 35 % |
| HEAD signed off | 27, of which 5 unmarked; 1 rebuild passes stage 2 | 16 more rebuilds, serdes, die timing not started | about 10 % |
| QC routed | 188 of 195; opener ready, rollout yield unknown | second pass classes, cl622, su_c | about 45 % |
| QC signed off | 152 (95 unmarked) | su lanes and parents, su_c hold, die sign-off | about 10 % |
| S81 routed | columns 22 of 216 (0 checked, 149 routed without record), leaf 47 of 75, svc 1 of 24, dsdv 24 of 41 | landing proof, svc floorplan, DSDV with no routed arm, frame | about 15 % |
| KV routed | pv 1 of 32, pc 0 of 24, hg/hgi 12 of 23 (11 old-stack) | no countable example, pair image not started | about 10 % |

All four dies routed plus HEAD and QC signed off: under 10 %.

## 11. Codex lanes
- No Codex post in the bundle. The combined HEAD kit uses the Codex recipe and START solver, now re-run on the die-bound roster instead of Codex's view roster (10 types differ).
- **Still open:** PID 4053287 (left to the owner in `posts/COORD-DECISIONS-1209.md`); ES2 acknowledgement; merge item 80f3985178af; regional cutter branch; no standing cover brief for the next limit. Lanes: COORD, KV-AREA, MERGE-QUEUE.

## 12. Not checked
- Any database, kit, log or journal on a host.
- Posts of lanes absent from the bundle (DIE-QC, COL-CREDIT, MDRC-CORES, SIGN-*), so the brief's 8-tile check, DPL-0033 fix and column restart are unverified.
- Whether pv5752c4ff attempt 6 carries the attempt-5 defect (1.2), and whether HEAD rebuilds keep pins and bay maps (W1).
- epyc13 disk health; AGIdock; HBM.