# REVIEW-R33 (independent, read-only; bundle read 12:55 PST 12-09)

Bundle: `/tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/codex_race/rev33`. Evidence paths are relative to `hub/lanes/` unless they start with `hub/` or `hosts.txt`. Nothing was written, launched or contacted.

Labels: **EXTRACTED** = read in a bundle table or post. **SAYS** = lane post only, artifact not in the bundle. **ESTIMATE** = my arithmetic. **JUDGEMENT** = my reading.

## 0. Headline
- **Count (EXTRACTED, `PUBLISHED-COUNT.txt` 12:05):** signed off 384 (S81 116, HEAD 27, QC 152, KV 89); stage 1 is 535 (S81 208, HEAD 31, QC 188, KV 108), net 522.
- **Since R32 (09:05):** stage 1 +9 (5 unchecked S81 columns, 4 QC blocks); signed off 0, flat since 01:44.
- **Main risk, worse:** counted columns grew 16 to 21, still with zero deck or landing PASS. The brief's "all 16 PRL=yes" is stale: 14 are yes and 7 are not audited.
- **HEAD sign-off has no fast path:** the spot-ECO method is dead, and 22 of 27 signed HEAD units carry a mark, so about 20 types need a rebuild.
- **Capacity is not the limit:** 859 of 1,600 cap threads run; epyc13 is idle and intel3 is at 22 % of cap, while s81 has 152 eligible rows and no launch for 207 min.
- **Dec 31 (JUDGEMENT):** under 10 % for all four dies routed plus HEAD and QC signed off. 0 of 4 die routes and 0 of 2 die sign-offs exist.

## 1. Count integrity
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| 1 | 21 columns counted, all "merged deck not run", `deck=none`. R32 asked to hold intake; 5 more entered. | `COLUMN-ROSTER.tsv`, `STAGE1-TALLY.tsv`, `COUNT-CHANGES.tsv` | EXTRACTED | COL-CREDIT, MDRC-CORES | Run landing on all 21; hold intake by unit until one PASS per family. |
| 2 | The one landing PASS (b1a3cb41) is on pvee46d7b8, which is not counted, is PRL=no in the audit and was hand-patched (M4 pin ECO). ROM masters excluded, rstg/cfifo not checked, one core build unverified, deck not run. The unpatched database is OPEN. | `COLUMN-DECK.tsv`, `COLUMN-PRL-AUDIT.tsv` | EXTRACTED | MDRC-CORES, COL-CREDIT | Call it "pin-ECO landing proof, one family"; apply the pin fix to the masters, then land a counted column. |
| 3 | 7 counted columns are `prl=not-audited` (pvcc166a6d, pv799da6f8, pvce76611c, pvf1512c16, clac068e56, pvc6e5797f, pv0012ba28). The audit header still says "PRL=no on 37 of 41; yes: 4" above 18 yes rows. | `COLUMN-ROSTER.tsv`, `COLUMN-PRL-AUDIT.tsv` | EXTRACTED | COL-CREDIT | Audit the 7; generate the header. |
| 4 | clac068e56 entered from a `stage1-recollect-1209` path; the last COL-FP post had it at 18,622 violations. No post explains the DRC 0 record. | `COLUMN-ROSTER.tsv`, `posts/COL-FP.md` | EXTRACTED paths; JUDGEMENT on the gap | COL-FP | Post the route log and fresh DRC for that record. |
| 5 | Route-step DRC is not reliable: hd_host_n route-step 0 against fresh check 56; eshim_tx restore 0 against 832. Stage-1 credit rests on router DRC. | `posts/HEAD-FIX.md` 11:59, 12:39 | SAYS | STACK-TOOLS, RECORDS-HYGIENE | Require a fresh `check_drc` for every ECO or incremental-route record. |
| 6 | The five S81 pad-repair records re-bound on 12-09 used the pad-repair ECO method that HEAD-FIX extended and found re-routing un-ripped clock nets. Not re-checked. | `posts/RECORDS-HYGIENE.md` 07:39, `posts/HEAD-FIX.md` | JUDGEMENT | STACK-TOOLS, S81-WIDEN-BIND | Fresh DRC and full changed-net compare on kv_leaf t3, t5, t25, t51, t70. |
| 7 | Pin scans pending: 36, 43, now 53 of 535. | `PUBLISHED-COUNT.txt` | EXTRACTED | STACK-TOOLS | Drain; show scan age per unit. |
| 8 | HOURLY, OPS and `SIGN-RATE.tsv` still print "635 any / 478 current, +0/+0" (seventh review), which hides the day's net loss of 29 signed. | `posts/HOURLY-WRITEUP.md` 12:09, `posts/OPS-WRITEUP.md` 12:14 | EXTRACTED | HOURLY-WRITEUP, OPS-WRITEUP | Print the published headline; merge the two. |
| 9 | TABLE-AUTO reports 586 unsigned rows; the tally gives 494 active (878 - 384). | `posts/TABLE-AUTO.md` 12:12 | EXTRACTED | TABLE-AUTO | Reconcile. |
| 10 | Only 273 of 384 signed are unmarked; HEAD has 5 unmarked of 27, QC 95 of 152. Equivalence pending on 352 of 535. | `STAGE1-TALLY.tsv` (my count), `STAGE1-SUMMARY.txt` | EXTRACTED | SIGN-QC-HEAD, RECORDS-HYGIENE | Headline "HEAD signed, no mark: 5". |
| 11 | slw_sc_v1__cl63e5a7a2 is counted on database 1696dd57; the die cutoff list names 40d7a210 for the same unit. | `STAGE1-TALLY.tsv`, `posts/DIE-QC.md` 09:08, 10:02 | EXTRACTED | DIE-QC, RECORDS-HYGIENE | The die must consume the counted hash; explain the two. |
| 12 | 13 stage-1 units have router DRC above 0 (was 14); 22 under merged-DRC re-check; 12 old-stack; 92 "layout to be replaced"; 48 slot-fit; 76 keepout. | `STAGE1-SUMMARY.txt` | EXTRACTED | named repair lanes | Publish "routed, DRC 0, no mark" as its own number. |
| 13 | `BLOCKERS.tsv` keeps hand rows from 12-06/07 with dead owners (HEAD-DIEPG, S81-COLUMNS "12 counted", KV-DIEPLAN) beside fresh probes. | `BLOCKERS.tsv` | EXTRACTED | GAP-AUDIT | Expire hand rows older than 24 h. |
| 14 | Series timestamps out of order (10:04, 10:06, 10:05). `HOLD-PROBLEMS.tsv` is still header-only. | `STAGE1-SERIES.tsv`, `HOLD-PROBLEMS.tsv` | EXTRACTED | TABLE-AUTO, RECORDS-HYGIENE | Sort on write; audit matched holds by expiry and owner. |

## 2. Checks that can pass without looking
| id | check | evidence | label | lane | fix |
|---|---|---|---|---|---|
| C1 | The ECO changed-net compare read 0 on a database with 832 fresh violations: it is blind to patch rects and rule markers. | `posts/HEAD-FIX.md` 11:59 | SAYS | HEAD-FIX, STACK-TOOLS | Compare all shape classes; add a fail control. |
| C2 | The sign-off line prints "SIGNED" for su_lane_w_l7 at an achieved period of 851.44 ps, TT setup -18.44 ("legacy NOT SIGNED"). ctl_repair4_leaf has the same form. | `posts/QC-STAGE.md` 12:45, 08:12 | EXTRACTED | QC-STAGE, RECORDS-HYGIENE | The minimal profile must print NOT SIGNED when the period exceeds 833 ps; check the counter does not key on the word. |
| C3 | cl6740750e "SIGNED again" with TT -37.62, no stated reason for the negative setup. | `posts/SIGN-QC-HEAD.md` 10:01 | SAYS | SIGN-QC-HEAD | State port-only or internal. |
| C4 | The su parent re-time follower needs 8 valid receipts (SIGNED plus LEC EQUIVALENT). l7 fails 833 ps; l0, l1, l4 are flat in GRT repair for 6 h. The batch may never release. | `posts/QC-STAGE.md` 00:57, `posts/NOPROG-WATCHDOG.md` 10:45-11:15 | EXTRACTED; JUDGEMENT on deadlock | QC-STAGE | Release parents per lane pair; answer the three notices. |
| C5 | HEAD channel evidence is die-wide GRT overflow 0. It shows the channel routes, not that it is needed; the channel-local map is "implied, not extracted". | `posts/DIE-ASSEMBLY.md` 10:01 | SAYS | DIE-ASSEMBLY | Post the per-layer rectangle extraction after GRT2. |
| C6 | `die_bays.py` is still hand-copied into kits (t26 record re-run; bk_sel "scripts added to the kit"). | `posts/S81-WIDEN-BIND.md` 10:19, 12:22 | SAYS | STACK-TOOLS | Bundle it in the generator; a missing tool is an error. |
| C7 | KV examples run with `OT_BIND_PLAN_CHECK=0`, label "EXAMPLES-ONLY, EQUIVALENCE PENDING"; the hub_Wi plan audit lists 18 defects. | `posts/PLACE-KV.md` 10:00-10:01 | EXTRACTED | PLACE-KV, KV-AREA | A routed example from these kits cannot count; rebuild on a strict bind. |
| C8 | Four dead-lane names (COL-DIEFRAME, LEAF-REG, S10-SVC, S81-INT-R3) each "wrote 76 GB" on epyc9 in the same minute. | `posts/FLEET-OPS-R.md` 11:38-11:39 | EXTRACTED; JUDGEMENT that it is one writer counted four times | FLEET-OPS-R | Fix the attribution; name the real writer. |
| C9 | Tool runtime sync was down 508 min (recovered 10:16). Kits launched in that window are not listed. | `posts/FLEET-OPS-R.md` 10:16 | EXTRACTED | FLEET-OPS-R, MERGE-QUEUE | List records built on the stale runtime. |
| C10 | NARROW frame lockstep ran on older main with one file swapped, because the current-main `xs_place` generator breaks on RING_LAND. One phase of one op; price is model grade. | `posts/S81-XG-NARROW.md` 11:00 | SAYS | S81-XG-NARROW, S81-DSDV | Fix the generator on main; rerun multi-phase. |
| C11 | Alerts with no reader: KV no-launch x126 (1,281 min), QC 10 rows with no successor, s81 152 eligible rows and no launch for 207 min. Smell and no-progress notices still go to dead lanes (S81-INT-R3, QC-INT-R3, KV-INT-R3, S81-ALLFIX-INT). | `posts/PROGRESS-WATCH.md`, `posts/SMELL-WATCH.md`, `posts/NOPROG-WATCHDOG.md` | EXTRACTED | COORD | Route by live lane; give each alert an owner and expiry. |
| C12 | COL-CREDIT watch: 31 near-identical lines, then nothing after 09:41. The 107 "routed, record pending" are still unresolved (`BLOCKERS.tsv`: 174 S81 routed databases with no record). | `posts/COL-CREDIT.md`, `BLOCKERS.tsv` | EXTRACTED | COL-CREDIT | Post only changes; run scan, PG and export on the routed databases. |

## 3. R31/R32 items
- **Done since R32 (SAYS unless noted):**
  - Disk and tools: hub scratch free 908 GB and epyc10 root 208 GB (EXTRACTED `hosts.txt`); runtime sync recovered.
  - Cancelled or stopped: three stalled svc CTS jobs; the su_c control arm and clock-offset work; plan-RTL mus arms; serdes t3 taken out of stage 2.
  - Moved or held: DSDV arms moved off the hub; HEAD wave 3 held.
  - Analysed: QC M8 short class, with the opener built.
  - Answered: t2_T2C WNS; hub_Wi cause.
  - Records and tables: cl6740750e re-signed; DIE-ASSEMBLY uses one name; all 12 old-stack units listed; "signed, no mark" published; roster generated per run; `COLREPAIR-PROVEN.tsv` now an input with a hash.
- **Partly done:**
  - NARROW proofs: lockstep and price done, LEC infeasible.
  - HEAD channel: evidence is not channel-local, and there is no owner record.
  - Four clean HEAD rebuilds: in stage 2 since about 10:00, no result.
  - Merged-DRC re-checks: 35 down to 22.
  - Column disposition table exists; the watch is still noise.
- **Not done:**
  - Column landing on counted units; column hold keyed by unit.
  - 635/478 headline.
  - epyc13 decision.
  - Cleaner rule protecting unexported sign-off records.
  - Durable export of the COUNT-DIRECT records (queued).
  - serdes 7853 STA and the lep0N_w signed record. The lep0N_w timing close passed at 11:23 (`posts/AUTO-CLOSE.md`), but 232 clock spots are still unreserved.
  - coll_ft signed record.
  - Native reset requal (queued behind TOKEN).
  - START provider insertion: no post after 10:01, though prep was due about 11:30.
  - W5 recut.
  - t2_att strict bind.
  - KV plan push to main; KV boot-field decision; KV and QC die sizes; S81 frame publication.
  - 42 missing child views.
  - Paused-by-others owners.
  - Orphans: 486 on the hub, report only.
  - `explorer2-refresh` on epyc8, plus a new failed unit on epyc9 (`s81-t75-rxsf-east-place-1209`).
  - Flow canary owner; sudo docker default; Codex PID 4053287.
  - Six explicit die milestones (Codex R32): `hub/MILESTONES.md` still ends 12-06.
  - False-pass negative controls (Codex R32).
- **Owner record:** `hub/OWNER-RULES-1206.md` ends at 12-08 17:40. The Dec 31 scope, the 34 x 28 mm cap, example-first, the HEAD growth and channel, and the ECO arm choice are not in it. Lane: COORD.
- **No post in the bundle since 09:30 (JUDGEMENT: silent):** PLACE-HEAD, KV-AREA, KV-PV, KV-PC, KV-DISPATCH, SIGN-KV, TOKEN, MDRC-CORES, QC-PLACE, QC-PUB, MERGE-QUEUE, FLEET-TRIAGE, AUTO-CLOSE2, PLACE-S81-SVC, CODEX.

## 4. Wrong tracks, conflicts, overclaims
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| W1 | Counted column volume before any counted example passes; h9_r0_p6 alone has 10 counted siblings. COL-FP launched another h9_r1 unit at 10:36. | `COLUMN-ROSTER.tsv`, `posts/PROGRESS-WATCH.md` 12:36 | EXTRACTED | COL-CREDIT, COL-FP | Example-first: one landed, deck-clean column per family before siblings. |
| W2 | HEAD spot-ECO: 8 remaining jobs still run although the lane "expects the same defect". | `posts/HEAD-FIX.md` 10:15 | SAYS | HEAD-FIX | Cancel them. |
| W3 | Arm (a) changes the block clock tree, and so the die clock budget per block. It is posted as an "owner call" with no decision recorded. | `posts/HEAD-FIX.md` 11:59 | SAYS | HEAD-FIX, COORD | Default to arm (b); record the ruling. |
| W4 | Arm (b) is blocked on a 55 GB plan-tree copy to epyc9, with "no kit on epyc13" while epyc13 is empty. | `posts/HEAD-FIX.md` 12:39, `hosts.txt` | SAYS; EXTRACTED load | HEAD-FIX, FLEET-OPS-R | Stage the tree on epyc13 or intel3 as well; launch all 8-plus rebuilds in parallel. |
| W5 | HEAD die: 764 real tiles, 68 empty with START nets unrouted, 19 not done. The replan re-runs the chain and may shift guides anywhere. | `posts/DIE-ASSEMBLY.md` 10:00 | SAYS | DIE-ASSEMBLY | Post chain259 state and the guide diff; insert START before more old-cut work. |
| W6 | hd_lep0N (the only unrouted HEAD block, old-stack, router DRC 2) has no PLACE-HEAD post since before 09:30. | `STAGE1-SUMMARY.txt` | EXTRACTED; JUDGEMENT on silence | PLACE-HEAD | Post GRT overflow of the grown block. |
| W7 | QC die: 272 of 2,193 tiles done (12 %), about 8 % clean. Claims frozen since 10:02 with 1,592 held. The opener is proven on one tile (324 to 8). All 272 need a re-route; the residue needs a clock-leg move. | `posts/DIE-QC.md` 10:02-11:28 | SAYS | DIE-QC, STACK-TOOLS | Test the opener on 5 tiles of different types before reopening all; fix the bay map against real M8 signal wire. |
| W8 | The opener treats two other large classes as unchanged: Rect Only (954) and M7 EOL (635). W5 recut still not done. | `posts/DIE-QC.md` 10:02, `posts/STACK-TOOLS.md` 10:52 | SAYS | DIE-QC, STACK-TOOLS | Budget the second pass now. |
| W9 | su_c: every number is a placement-RC estimate. Hold needs about 20,600 delay cells; 127-134 long nets sit on weak drivers. No routed arm. | `posts/PLACE-QC.md` 10:06 | SAYS (lane labels ESTIMATE) | ATTEND, PLACE-QC | Fix the long nets in placement; route one arm; repair hold on the routed database. |
| W10 | Stage 2 on layouts far from closure: tt_ctlm at -287 ps with 7,374 hold ends, registers inserted and route resumed. | `posts/AUTO-CLOSE.md` 11:16 | EXTRACTED | AUTO-CLOSE2 | Send back to placement. |
| W11 | NARROW arms mus.spn and mus.spnh read WNS -12,399 ps on 25,016 endpoints at placement; nobody answered. NARROW improved overflow 7.3x (362,335 to 49,891) but has no routed result. | `posts/SMELL-WATCH.md` 12:17, 12:47; `posts/PLACE-S81-DSDV.md` 10:10 | EXTRACTED | PLACE-S81-DSDV, S81-DSDV | Check whether it is a pre-CTS artefact before route. |
| W12 | Leaf "court" moves fail: t14 at 2,767 (worse than the old 2,155), t43 at 1,257, t41 about 3,566-4,960. t37, t56, t57 are at 40-50k in detail-route iteration 0. | `posts/S81-WIDEN-BIND.md` 12:22, 12:42; `posts/PLACE-S81-LEAF.md` 12:55 | SAYS | PLACE-S81-LEAF, S81-WIDEN-BIND | Stop applying the court form to siblings; one hot-box read per type. |
| W13 | svc is 1 of 24. The 25 % widening waits on a die frame that is not bound; t2_att C is refused as bind-stale and the strict bind is still not run. | `posts/S81-SVC.md`, `posts/DIE-S81-KV.md` 09:43 | SAYS | DIE-S81-KV | Run the strict bind today; publish the frame. |
| W14 | KV PC: arm C is NOT-ROUTED (24 shorts, false clock pin). Arm A is on old views, cannot count, and still routes at 23,299 markers. Only arm D can count; it is in placement. | `posts/PLACE-KV.md` 12:35 | SAYS | PLACE-KV, KV-PC | Cancel arm A. |
| W15 | KV PV: pv_v12e has no post since 10:12 (global placement); the hub_Wi relaunch has no result. KV has 0 kit-wave launches in 21 h and 83 holds, 76 overdue. | `posts/PLACE-KV.md`, `posts/PROGRESS-WATCH.md` 12:35 | EXTRACTED | PLACE-KV, KV-PV, KV-AREA | Post placement state; lift or re-date the holds. |
| W16 | Open units are mostly dead, not building: about 76 S81 and 51 KV units are in DEAD classes with "fix no"; about 22 units are in RUNNING classes. | `BLOCKERS.tsv` (my sums) | EXTRACTED; ESTIMATE sums | S81-SVC, S81-WIDEN-BIND, S81-DSDV, COL-CREDIT, KV-PV, KV-PC, KV-DISPATCH | Each owner relaunches or dispositions its dead rows today. |

## 5. Rule compliance
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| R1 | `OT_STAGE2_MAX_PER_HOST=6` and "4 x 48 GB slots" gate stage 2; sign-off lanes wait for slots. Against "admission = memory only" and equal priority for stage 2/3. | `posts/HEAD-FIX.md` 12:39, `posts/SIGN-QC-HEAD.md` 10:01 | SAYS | FLEET-TRIAGE | Remove the per-host stage-2 limit. |
| R2 | NOPROG-WATCHDOG stopped the live bk_sel__t2 detail route at 09:15; FLEET resumed it from GRT. Against "pause, never kill". | `posts/S81-WIDEN-BIND.md` 10:34 | SAYS | NOPROG-WATCHDOG, FLEET-OPS-R | Confirm the watchdog can no longer stop any job; audit other stops. |
| R3 | S81-SERDES2 used `docker pause` directly on a hub container (self-reported, later registered as a hold). | `posts/S81-SERDES.md` 10:04, 10:07 | SAYS | FLEET-TRIAGE | Reconcile with the controller; it still holds hub memory. |
| R4 | HEAD die channel kept by "COORD keeps the channel" against the 12-08 02:35 hold; no owner record. | `posts/DIE-ASSEMBLY.md`, `hub/OWNER-RULES-1206.md` | EXTRACTED | COORD | Ask or record. |
| R5 | Sign-off is not parked by rule but is in effect: one SIGN-QC-HEAD post since 07:34; 0 signed in 11 h. | `posts/SIGN-QC-HEAD.md`, `STAGE1-SERIES.tsv` | EXTRACTED | SIGN-QC-HEAD | Post per-unit queue and wait time. |
| R6 | Status-only posts continue (COL-CREDIT watch, two hourly writeups, TABLE-AUTO). | posts named | EXTRACTED | COORD | Post on change only. |
| R7 | Stamps: a 10:34 post reports an action "at 10:40". | `posts/S81-WIDEN-BIND.md` | EXTRACTED | FLEET-OPS-R | Stamp from `date`. |

Met: thread cap (859 of 1,600); tile-composed columns counted 0; 13-layer stack on new builds (12 old-stack units marked); M10-M11 exception list unchanged at 10 temporary rows (`M10-M11-EXCEPTIONS.tsv`).

## 6. Disk, memory, safety
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| D1 | The hub missed probes four more times (10:19, 11:04, 11:50, 12:25) at load 79-147; swap free 0. The count writer lives there. | `posts/HOST-WATCH.md`, `BLOCKERS.tsv` header | EXTRACTED | FLEET-OPS-R | Find the stall cause (the 12:25 one was at load about 80). |
| D2 | epyc14: load 165-182 on 96 threads, swap free 0. It carries kit259, the QC opener pipeline, four HEAD stage-2 runs and column routes. | `hosts.txt`, `BLOCKERS.tsv` header | EXTRACTED | FLEET-TRIAGE | Move column and stage-2 work to epyc13 or intel3. |
| D3 | Paused by others: 17 jobs, 216 GB, no owner (hub 94, epyc10 84, epyc14 19, epyc13 15). Up from 122 GB. | `FAIRSHARE-STATUS.txt` | EXTRACTED | FLEET-TRIAGE | Name owners; resume on idle hosts. |
| D4 | Hub root 80 % (89 GB free); scratch on epyc8 79 %, epyc7 78 %, epyc14 74 %. | `hosts.txt` | EXTRACTED | FLEET-OPS-R | Keep cleanup on epyc7/8. |
| D5 | No post shows the cleaner now protects unexported sign-off records; COUNT-DIRECT records are still only "queued for export". | `posts/SIGN-QC-HEAD.md` 10:01 | SAYS | FLEET-OPS-R, AUTO-EXPORT | Export first, then confirm the skip rule. |
| D6 | Lane quota alerts on epyc9 (kw43 33 GB, kw45 35 GB per hour) are alert-only. | `posts/FLEET-OPS-R.md` | EXTRACTED | FLEET-OPS-R | Prune superseded event trees. |

## 7. Capacity and agent usage
- **Threads (EXTRACTED `FAIRSHARE-STATUS.txt` 12:51):** 859 running of 1,600 cap, down from 1,215 at 09:51. The QC tile freeze released about 300.
- **Idle hosts:**
  - epyc13: 0 jobs, load 0.8, 976 GB available, 3.6 TB free. `FLEET-OPS-R` shows 14 units there that use no CPU. No health result is posted for the "disk failing" claim.
  - intel3: 50 of 224 cap threads, load 46 on 112, 787 GB available.
- **Overloaded hosts:** epyc7, 8, 10 and 14 run at load 131-165 on 96 threads (`hosts.txt`).
- **Size of the waste (ESTIMATE):** about 160 hardware threads idle on epyc13 and intel3, while five hosts are 1.4-1.7x oversubscribed.
- **Work exists:** s81 has 152 eligible rows, KV 5, QC 10 candidates, all with zero launches (`posts/PROGRESS-WATCH.md`).
- **Fix:** COORD and FLEET-TRIAGE decide epyc13 today. HEAD-FIX rebuilds, column examples and stage 2 go there and to intel3.
- **Jobs that cannot count (ESTIMATE, about 12):** 8 HEAD ECOs, KV PC arm A, stage-knob-only mus.sph/le.sph, tt_ctlm stage 2.
- **Agent usage (JUDGEMENT):**
  - Fable turns go to serial leaf court iterations, one global route each.
  - Watch lanes post unchanged lines.
  - 15 lanes are silent.
  - Merge HOURLY and OPS.

## 8. Rates and 24 h projection
- **Achieved (EXTRACTED `STAGE1-SERIES.tsv`):**
  - Stage 1: 500 (12-08 12:57) to 535, +35 in 23 h. By die: S81 +31, KV +4, QC +1, HEAD -1.
  - Stage 1 since 01:05: +25 in 11 h, of which 17 are unchecked columns.
  - Signed off: 413 to 384, -29 in 23 h; 0 since 01:44.
  - HEAD + QC signed: 204 to 179.
- **Need (ESTIMATE, 22 days):**
  - Stage 1: 343 open + 12 old-stack + 1 unverified = 356, or 16.2 per day, plus four die routes. Up to about 23 per day if the 21 columns, 92 replacements and 48 slot-fits recur.
  - S81: 12.1 per day. Achieved is high only through columns.
  - KV: 80 records, 3.6 per day, against +4 and no PV or PC example.
  - HEAD + QC: 48 unsigned plus 79 signed-with-mark is about 127 actions, 5.8 per day, against a negative rate, plus two die sign-offs not started.
- **12:55 12-10, stage 1 (ESTIMATE):** 555-575, central 562, if column intake continues. If the 21 columns are held: 520-535.
- **12:55 12-10, signed off (ESTIMATE):** 386-398, central 390; HEAD + QC 181-192. Candidates: su lanes l3 and l6 (their parents need re-time), cl6740750e, ctl_repair4_leaf, eshim_tx. The four HEAD rebuilds replace signed units, so they add nothing.
- **Die routes (ESTIMATE):**
  - QC first pass: about 70 h after claims reopen (2,193 tiles at 31 per hour), so 12-12 to 12-13 before the second pass.
  - HEAD: START insertion plus re-cut, 12-10 to 12-11 at best.
  - S81 and KV: no date possible.

## 9. Die size
- **S81.** The 33.76 x 26.39 mm candidate appears in no lane post or table in this bundle; it comes from the brief and R32, so it is unpublished (SAYS). It leaves 0.24 mm to the 34 mm cap. It predates the leaf court failures (t14, t41, t43), column height growth and NARROW's wider links (about 4,129 wires per node link). Risk of passing 34 mm: high (JUDGEMENT). Lanes: DIE-S81-KV, PLACE-S81-SVC. Fix: bind one frame with measured widths; report the overshoot to the owner as the 12-08 02:00 rule requires.
- **HEAD.** 17.712 x 17.997 mm, no reticle risk; the cost is the channel and the re-cut. Lane: DIE-ASSEMBLY.
- **KV.** No size posted after pad flops, boot-field widening and the hub_Wi adapter shift; "within reticle" is unmeasured. Lane: KV-AREA.
- **QC.** cl622 v4d growth extents not posted. Lanes: DIE-QC, PLACE-QC.

## 10. Replication outlook (EXTRACTED `REPLICATION.tsv`; chances are JUDGEMENT)
| die | state 12:05 | blocker | chance by Dec 31 |
|---|---|---|---|
| HEAD routed | 31 of 32 blocks; die 764 of 851 tiles real | replan re-cut, START insertion, lep0N | about 35 % |
| HEAD signed off | 27, of which 5 unmarked | about 20 rebuilds with reservation, re-time, die timing not started | about 10 % |
| QC routed | 188 of 195; die 12 % of tiles, recipe changing | opener rollout, second pass, cl622, su_c | about 45 % |
| QC signed off | 152 (95 unmarked) | su lanes and 9 parents, su_c hold, die sign-off | about 10 % |
| S81 routed | columns 21 of 216 (0 checked), leaf 47 of 75, svc 1 of 24, dsdv 24 of 41 | column landing, leaf hot boxes, svc widening, frame | about 15 % |
| KV routed | pv 1 of 32, pc 0 of 24, hg/hgi 12 of 23 (11 old-stack) | no countable example, pair image, strict bind | about 10 % |

All four dies routed plus HEAD and QC signed off: under 10 %.

## 11. Codex lanes
- No Codex post in the bundle since 09:30; parked since 07:28.
- **Still open from R32:** PID 4053287 end confirmation; KV ES2 plan acknowledgement; merge item 80f3985178af; the regional cutter branch; no standing cover brief for the next limit. Lanes: COORD, KV-AREA, MERGE-QUEUE.
- **Codex R32 items not done:** six die milestones in `hub/MILESTONES.md`; negative controls on false-pass commits; per-slot proof for the shared database hashes.

## 12. Not checked
- Any database, kit, log or journal on a host; the bundle holds only posts changed since 09:30.
- The MDRC-CORES post behind the `COLUMN-DECK.tsv` rows; the "sealed trees +376 GB" cleanup post; PLACE-HEAD and KV-AREA state.
- Whether the counter credits the l7 "SIGNED" line (C2), and whether the S81 pad-repair records share the HEAD ECO defect (item 1.6).
- epyc13 disk health; AGIdock; HBM.