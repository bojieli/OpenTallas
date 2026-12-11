# REVIEW-R32 (independent, read-only; bundle read 09:55 PST 12-09)

Bundle: `/tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/codex_race/rev32`. Evidence paths below are relative to `hub/lanes/` unless they start with `hub/` or `hosts.txt`. Nothing was written, launched or contacted.

Labels: **EXTRACTED** = read in a bundle table or journal. **SAYS** = lane post only, artifact not in the bundle. **ESTIMATE** = my arithmetic. **JUDGEMENT** = my reading.

## 0. Headline
- **Count (EXTRACTED, `PUBLISHED-COUNT.txt` 09:05):** signed off 384 (S81 116, HEAD 27, QC 152, KV 89); stage 1 is 526 (S81 203, HEAD 31, QC 184, KV 108), net 513. The brief's 524 is two columns stale.
- **Since R31 (07:05):** stage 1 +2, both unchecked columns; signed off 0, and 0 since 01:44.
- **Main risk, unchanged:** 16 flat columns are counted with zero merged-deck or landing PASS, and replication of 23 more has started.
- **New risks:**
  - Hub scratch is falling about 24 GB per hour.
  - epyc14 has 0 swap free and carries the HEAD die chain.
  - A cleanup deleted sign-off records overnight.
  - HEAD-FIX launched 16 ECO jobs on a proof that is not clean.
  - The HEAD replan adds a die channel against the 12-08 02:35 hold.
- **Dec 31 (JUDGEMENT):** under 10 % for all four dies routed plus HEAD and QC signed off.

## 1. Count integrity
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| 1 | 16 columns counted, all marked "merged deck not run", 0 PASS; the only two ever checked failed. | `STAGE1-TALLY.tsv`, `COLUMN-DECK.tsv` | EXTRACTED | COL-CREDIT, MDRC-CORES | Run landing on all 16 against `COLUMN-CORES.tsv`; hold intake until one PASS per family. |
| 2 | Column hold is keyed by database hash. The pvfef7c177 PRL re-route (9aa57e497d, exported 08:55) and pv799da6f8 (09:40) enter as new hashes with no verdict. | `posts/AUTO-EXPORT.md`, `COLUMN-DECK.tsv` | EXTRACTED exports; JUDGEMENT on intake | TABLE-AUTO | Key the hold by unit until a PASS row exists. |
| 3 | `COLUMN-ROSTER.tsv` lists 14 columns, all `prl=not-audited`; the PRL audit says yes for those 14. pvce76611c and pv0012ba28 are counted but in neither file. | `COLUMN-ROSTER.tsv`, `COLUMN-PRL-AUDIT.tsv` | EXTRACTED | RECORDS-HYGIENE | Generate the roster from the tally each run. |
| 4 | Summary shows 35 units under merged-DRC re-check (QC 18, HEAD 1, S81 16). MDRC-CORES says 19/19 re-checks PASS published. The PASS rows are not reaching the tally. | `STAGE1-SUMMARY.txt`, `posts/MDRC-CORES.md` 07:35 | EXTRACTED | TABLE-AUTO, MDRC-CORES | Join PASS rows by selected database hash; clear or explain the 19. |
| 5 | Hourly, OPS and `SIGN-RATE.tsv` still print "635 any / 478 current" beside 384 (sixth review). | `posts/HOURLY-WRITEUP.md` 09:09, `posts/OPS-WRITEUP.md` 09:18 | EXTRACTED | HOURLY-WRITEUP, OPS-WRITEUP | Print the published headline; merge the two writeups. |
| 6 | `COLREPAIR-PROVEN.tsv` still absent (sixth review). Pin scans pending rose 36 to 43. | `PUBLISHED-COUNT.txt` | EXTRACTED | COL-CREDIT, STACK-TOOLS | Write the file or drop the input; drain the scans. |
| 7 | 111 of 384 signed units carry a mark; 81 of the 179 HEAD+QC signed do. 158 signed are EQUIVALENT; the rest pending or unproven. | `STAGE1-TALLY.tsv` (my count) | EXTRACTED | SIGN-QC-HEAD, RECORDS-HYGIENE | Publish "signed, no mark" beside the headline. |
| 8 | Counted records glue, cl69f5e854 and slw_fw_v1 exist only as COUNT-DIRECT paths on scratch, restored from epyc13 (called "disk failing"). The cl6740750e strap record survives only there. | `posts/SIGN-QC-HEAD.md` 07:32 | SAYS | SIGN-QC-HEAD, AUTO-EXPORT | Export them; require an INDEX row for COUNT-DIRECT. |
| 9 | coll_ft closure (03:24) still has no SIGNED record; counter cannot credit `S2CLOSE.json`. | `posts/RECORDS-HYGIENE.md` 07:39 | SAYS | SIGN-QC-HEAD, AUTO-CLOSE2 | Write the sign-off record. |
| 10 | 14 stage-1 units with router DRC above 0, unchanged. kv3_hgi_v8 (21) ended a rebuild at overflow 6,776. | `STAGE1-SUMMARY.txt`, `posts/KV-PV.md` | EXTRACTED | S81-DSDV, S81-WIDEN-BIND, KV-DISPATCH, KV-AREA | Report "routed, DRC 0" as its own number. |
| 11 | Routed-unsigned owners are wrong: HEAD-BLOCK owns 4 HEAD units but has no live job; ATTEND owns 27 QC units and is doing clock tests. | `STAGE1-TALLY.tsv`, `posts/HEAD-BLOCK.md` 07:42 | EXTRACTED | TABLE-AUTO | Reassign HEAD to HEAD-FIX and SIGN-QC-HEAD; split the QC 27. |
| 12 | Old-stack summary lists 11 KV units and names 6. | `STAGE1-SUMMARY.txt` | EXTRACTED | TABLE-AUTO | Print all 11. |
| 13 | Timestamps ahead of the clock: DIE-ASSEMBLY "10:10 PST" filed before 07:55; STACK-TOOLS "12:00-12:20 PST 12-09". | `posts/DIE-ASSEMBLY.md`, `posts/STACK-TOOLS.md` | EXTRACTED | COORD | Stamp from `date`. |

## 2. Checks that can pass without looking
| id | check | evidence | label | lane | fix |
|---|---|---|---|---|---|
| C1 | A missing `die_bays.py` in the kit bundle writes NOT-ROUTED instead of an error. Third lane to hand-copy it (53 kits, t26, three QC rebuilds). | `posts/QC-PLACE.md` 09:08, `posts/S81-WIDEN-BIND.md` | SAYS | STACK-TOOLS | Bundle it in the generator; a missing tool must be an error. |
| C2 | Tool runtime sync failing 450 min while rt/current changed three times. | `posts/FLEET-OPS-R.md` 09:19 | EXTRACTED | MERGE-QUEUE, FLEET-OPS-R | Read the log, fix exit 4, post per-host runtime. |
| C3 | Column landing ran with cores picked by master name: 657-1,061 opens on 6 columns, "basis uncertain". Kits record view bytes, not the core build; 56 views differ from the MDRC set, 34 are absent. | `posts/MDRC-CORES.md`, `COLUMN-CORES.tsv` | EXTRACTED | COL-CREDIT, MDRC-CORES | Record the core database hash per master in every kit; rerun. |
| C4 | HEAD native reset receipt for the grown plan was written by a geometry-only rebase; requal is queued non-gating. | `posts/DIE-ASSEMBLY.md` 07:55 | SAYS | DIE-ASSEMBLY, TOKEN | Run the requal before the die route is called routed. |
| C5 | KV example kv3_pv_v12e runs with `OT_BIND_PLAN_CHECK=0`. The C5 bind also drops every regenerated parameter on an advisory, so the kit is "functionally wrong". | `posts/PLACE-KV.md` 07:44, `posts/KV-HG-STAGES.md` 22:03 | SAYS | KV-AREA, PLACE-KV | Make a stale pair image a bind error; rebuild after the pair image compiles. |
| C6 | Flow canary fails every stage on s81_head at cf1b2f851e (incl. tcl_errors); filed under a stood-down lane. | `posts/FLOW-CANARY-R3.md` 09:00 | EXTRACTED | MERGE-QUEUE | Decide whether flow or canary is broken; give it an owner. |
| C7 | PLACE-QC end-watch for cl622 v4d printed an empty database field and a reach record with no verdict. | `posts/PLACE-QC.md` 09:00 | EXTRACTED | PLACE-QC | Fail the watch when no `3_place.odb` or no hop count. |
| C8 | PLACE-S81-LEAF watch still lists dead b57-growN and reads "no NEXT_ITERATION record" as fine (R31 C6). | `posts/PLACE-S81-LEAF.md` 09:44 | EXTRACTED | PLACE-S81-LEAF | Drop dead arms; print the overflow. |
| C9 | COL-CREDIT watch: 48 failed, 16 held, 107 "routed, record pending", unchanged and unnamed for 30+ lines. No reasoned COL-CREDIT post since 01:22. | `posts/COL-CREDIT.md` | EXTRACTED | COL-CREDIT | Post a per-unit disposition of the 107 and the 48. |
| C10 | Unanswered alert loops: KV no-launch x103, QC stuck-state, 42 missing counted child views (three times), lane quota. | `posts/PROGRESS-WATCH.md`, `posts/QC-PUB.md`, `posts/FLEET-OPS-R.md` | EXTRACTED | COORD | Give each alert an owner and an expiry. |
| C11 | Watchdog and smell notices for kits under `private/S81-SVC` go to dead lanes, then COORD. | `posts/NOPROG-WATCHDOG.md`, `posts/SMELL-WATCH.md` | EXTRACTED | COORD | Route by `private/<LANE>` path. |
| C12 | Kit-wave review waits (WAIT-FORM, WAIT-STRUCTURE) name dead reviewer lanes. | `posts/KIT-WAVE.md` 07:30 | EXTRACTED | QC-PUB, COORD | Make them report-only per the 11-29 rule, or name a live reviewer. |
| C13 | Clock rebalancer mispredicts: 11 of 110 leaves overshoot 10-100x. The repair step left a 600 um net on an INVx1 (slew 795 ps against 320). | `posts/PLACE-QC.md` 08:28 | SAYS | AUTO-CLOSE2, STACK-TOOLS | Fix delay-cell sizing; check whether the repair step runs in other kits. |
| C14 | `HOLD-PROBLEMS.tsv` is header-only: it checks unmatched keys, not expiry or owner. | `HOLD-PROBLEMS.tsv` | EXTRACTED | RECORDS-HYGIENE | Audit matched holds by expiry and live owner. |

## 3. R30/R31 items
- **Done (SAYS unless noted):**
  - The column mark is now a tally rule (EXTRACTED).
  - Routed-unsigned owner column filled, with errors (1.11).
  - Codex parked with handoff posts 07:28-07:29; arms adopted or dispositioned.
  - `UNIT-FAIL.md` is down to one failed unit (EXTRACTED).
  - Grown hd_lep0N has a draft die plan (0faf56090fea).
  - Dead v2-ring3 route stopped.
  - 19 merged-DRC re-checks published.
  - HEAD-FIX rebuilds finished.
  - STACK-TOOLS push and sudo report landed.
- **Partly done:**
  - Column gate: mark only, intake continues.
  - M10-M11 exception list still has 8 KV reset rows, one S81 probe and one HEAD row (EXTRACTED `M10-M11-EXCEPTIONS.tsv`).
  - S81 die size restated as 33.76 x 26.39 mm, not published.
  - HEAD spot ECO proof still shows DRC 4.
- **Not done:**
  - No post says Codex PID 4053287 ended.
  - epyc13 decision.
  - Hub root (79 GB free).
  - `COLREPAIR-PROVEN.tsv`.
  - 478/635 headline.
  - Runtime sync.
  - `explorer2-refresh` on epyc8.
  - 10 QC rows with no successor.
  - KV kit-wave launch (1,097 min).
  - W5 recut before QC tile volume.
  - KV and QC die sizes.
  - DIE-ASSEMBLY and DIE-S1-OTHERS still one job under two names.
  - Three shared database hashes.
  - core_tx signed UNPROVEN.
  - Stalled svc CTS jobs.
  - No owner decision recorded since 12-08 17:40.
- **No post in the bundle (changed since 07:00):** FLEET-TRIAGE, MERGE-QUEUE, ATTEND, DRC-TRUTH, AUTO-CLOSE2. Their items (earlyoom watcher, never-pause expiry, fan-out charging, intel3 cleaner, stale task table, merge item 80f3985178af) count as not done.

## 4. Wrong tracks, conflicts, overclaims
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| W1 | Column volume before any example passes: 107 "record pending", replication of 23 started. Counted columns were routed before the clipped abstracts existed (handed over 07:53); the stub overhang is on masters used in 82 records. | `posts/COL-CREDIT.md`, `posts/MDRC-CORES.md`, `posts/STACK-TOOLS.md` | EXTRACTED; ESTIMATE that most of the 16 fail | COL-CREDIT | Stop replication; one clipped-abstract PRL example per family through landing first. |
| W2 | HEAD-FIX launched ECO waves 1 and 2 (16 jobs) "as-is" while the hd_ctl_e proof has DRC 4 and 28 un-ripped nets changed. | `posts/HEAD-FIX.md` 07:34, 07:48 | SAYS | HEAD-FIX | Hold wave 3; judge two finished ECOs before the rest. |
| W3 | Each ECO needs a re-time, but two clean rebuilds have waited 10 h and 6 h for a stage-2 slot. Against "same CPU priority" and "do not park sign-off". | `posts/SIGN-QC-HEAD.md` 07:34 | SAYS | SIGN-QC-HEAD, FLEET-TRIAGE | Admit the four clean rebuilds now. |
| W4 | HEAD replan declares a die channel (259.2 um, M4-M7, 514 bits). The 12-08 02:35 rule holds die channels without measured evidence; dies are abutted. The growth is "COORD GO", not in OWNER-RULES. | `posts/DIE-ASSEMBLY.md` "10:10", `hub/OWNER-RULES-1206.md` | EXTRACTED | DIE-ASSEMBLY, COORD | Record the decision; show the overflow, or re-floor lk_WN0 to abut. |
| W5 | HEAD die is not routed: 758 real tiles, 68 empty with START nets unrouted, 25 not done. The replan needs a 3 h chain rerun and may shift guides in the 758. START provider (1,461 stages, 6,644 flops) is not inserted; hd_lep0N is a stand-in. | `posts/DIE-ASSEMBLY.md` 09:40 | SAYS | DIE-ASSEMBLY | Stop finishing old-cut tiles the replan will re-cut; insert START on chain259 first. |
| W6 | hd_lep0N: v4-spots still in CTS with no GRT number; v5-eastpins re-ran synthesis; pin-audit files and reset seat lrst_k18 still hold old positions. | `posts/PLACE-HEAD.md` 08:20, 08:25 | SAYS | PLACE-HEAD | Fix the resume record; update pin audit before placement. |
| W7 | QC tile volume on an unclean recipe: 9 of 129 tiles DRC 0, 39 violations per tile, about 85,000 projected. M8 short class unanalysed; W5 recut not done; Rect Only ECO added 25 shorts and stopped. | `posts/DIE-QC.md` 07:29, `posts/STACK-TOOLS.md` 09:18 | SAYS; ESTIMATE projection | DIE-QC, STACK-TOOLS | Analyse the M8 short class on the 129 done before spending about 66 h. |
| W8 | QC 13:00 cutoff: 4 of 10 re-pinned blocks routed; cl622 (227 of 335 held tiles) only just ended placement. A second re-cut is certain. | `posts/DIE-QC.md` 07:55, `posts/PLACE-QC.md` | SAYS; JUDGEMENT | DIE-QC, PLACE-QC | Plan the second re-cut now. |
| W9 | su_c: clock offsets gain about 40 ps; setup needs buffering, hold needs about 10,600 pairs buffered. The control arm stays in detail route though QC-PLACE said it would not route it. | `posts/PLACE-QC.md` 08:42, `posts/QC-PLACE.md` 07:29 | SAYS | PLACE-QC, QC-PLACE | Stop offset work; fix the repair step; cancel the control arm. |
| W10 | lepw_mus: more than ten arms across two lanes; mus.nwk and mus.sp failed at 362,335 and 209,246 overflow; S81-DSDV's b1/b2/b4 still run. Only NARROW RTL moved the number, and it has no LEC, frame lockstep or token-rate price. | `posts/PLACE-S81-DSDV.md`, `posts/S81-DSDV.md`, `posts/S81-XG-NARROW.md` | SAYS | PLACE-S81-DSDV, S81-DSDV, S81-XG-NARROW | Cancel plan-RTL arms; keep spn/spnh; run LEC and lockstep now. |
| W11 | Three svc_lo CTS jobs (rs t1, rs_w t1, rs t5) stalled 23-34 h on types due to be widened 25 %. | `posts/NOPROG-WATCHDOG.md` | EXTRACTED | S81-SVC | Cancel as unable to count. |
| W12 | t2_T2C reads WNS -96,619 ps on 29,367 endpoints at placement; nobody answered. | `posts/SMELL-WATCH.md` 09:33 | EXTRACTED | S81-SVC, PLACE-S81-SVC | Check constraints before it routes. |
| W13 | t2_att C: plan has G0 PASS but no strict bind; the kit is refused as bind-stale. | `posts/S81-SVC.md`, `posts/DIE-S81-KV.md` 09:43 | SAYS | DIE-S81-KV | Run the strict bind today. |
| W14 | KV has no routed PV, PC or hg example on the new plan. kv3_hub_Wi FAIL-PLACE at 09:50, 16 min after "past the point where they stopped". 30 PV units held; pv_v12e placement takes about 7 h. | `posts/PLACE-KV.md` 09:34, 09:50 | EXTRACTED | PLACE-KV, KV-PV | Post the hub_Wi cause; no "past" claims before a placed database. |
| W15 | KV bound plan 777f3fd8d205 cannot be rebuilt from main (about 14 private row files). | `posts/KV-AREA.md` 08:41 | SAYS | KV-AREA | Push before any further bind. |
| W16 | KV boot-field widening has "no work started" (the brief says in progress); pair image compile pending. Every PV type will be re-placed. | `posts/TOKEN.md` 07:37 | SAYS | TOKEN, KV-AREA | Give the go or refuse; it gates KV. |
| W17 | Stage 2 on unready layouts: serdes t3 at -1,264 ps, lepe_mu t2 with 5,028 hold ends, leaf t15 a deterministic router error. | `posts/SIGN-S81.md` 07:55, `posts/AUTO-CLOSE.md` | SAYS | SIGN-S81, AUTO-CLOSE2 | Remove from the stage-2 queue until re-floored. |

## 5. Stuck, duplicate, ownerless
- **Silent sign-off lane.** SIGN-QC-HEAD's last post is 07:34; three lost results (cl6740750e re-sign, serdes 7853 STA, lep0N_w closure) await rerun. Lane: SIGN-QC-HEAD.
- **Orphans.** Waiter shells 224-251 h old from dead lanes (kv-int-r3, MERGED-DRC, TOOL-CLKSKEW, TOOL-REGDUP, S81-COREGDS) on epyc7/8/9 and the hub (`posts/ORPHAN-WATCH.md`, EXTRACTED). Lane: FLEET-OPS-R reaps by pid.
- **Holds.** KV 83 (76 overdue, 5 with no ETA); QC 81 (68 overdue). Dead-owner holds moved to COL-CREDIT and S81-WIDEN-BIND at 01:22 have no confirm or lift (`posts/PROGRESS-WATCH.md`, EXTRACTED).
- **Missing views.** 42 counted child views have no live copy, so kits binding them fail (`posts/QC-PUB.md`). Lanes: QC-PUB, AUTO-EXPORT restore from the archive.
- **Duplicates.** DIE-ASSEMBLY and DIE-S1-OTHERS; S81-DSDV and PLACE-S81-DSDV on mus arms; HOURLY-WRITEUP and OPS-WRITEUP. Lane: COORD.
- **Unattended.** PLACE-KV-HGI units ("all units unattended"); S81 pad repairs wait on STACK-TOOLS pin scans (`posts/S81-DISPATCH.md`).

## 6. Disk, memory, safety
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| D1 | Hub scratch free 611 GB (07:05), 584, 546, 542 (09:55): about 24 GB per hour, three times R31's rate. The 150 GB floor is about 16 h away. Root has 79 GB. | `posts/FLEET-OPS-R.md`, `hosts.txt` | EXTRACTED; ESTIMATE on time | FLEET-OPS-R | Find the writer today; move hub jobs off. |
| D2 | Hub runs 20 jobs on 171 threads at load 148-170 on 112 threads and missed probes for 8-12 min six times since 06:00. Two new DSDV arms went there at "die priority". The count writer lives there. | `FAIRSHARE-STATUS.txt`, `posts/HOST-WATCH.md` | EXTRACTED | FLEET-TRIAGE, PLACE-S81-DSDV | No new lane jobs on the hub; move the two arms. |
| D3 | epyc14: 90 GB available, swap free 0, 15 paused jobs, new jobs blocked. It runs HEAD kit259 and was the 12-08 kill site. | `hosts.txt`, `FAIRSHARE-STATUS.txt`, `BLOCKERS.tsv` header | EXTRACTED | FLEET-TRIAGE, DIE-ASSEMBLY | Move paused jobs off; protect kit259. |
| D4 | epyc13: 0 jobs, 976 GB available, 3.6 TB free, idle since at least 03:05. Lanes call its disk failing; no health result posted. | `hosts.txt`, `posts/HEAD-FIX.md` | EXTRACTED | COORD, FLEET-OPS-R | Decide today: test and use, or release. Copy the sole-copy records off first. |
| D5 | A cleanup deleted SIGN-QC-HEAD and AUTO-CLOSE dirs on epyc9 and epyc14 overnight; three sign-off results lost. Leases were released under "no leases". | `posts/SIGN-QC-HEAD.md` 07:32, `posts/S81-DISPATCH.md` 22:06 | SAYS | FLEET-OPS-R | Cleaner must skip any dir named by a COUNT-DIRECT row or holding an unexported `signoff.json`. |
| D6 | STACK-TOOLS used sudo docker and two direct docker runs outside ot-run (self-reported). A root-owned `__pycache__` remains on epyc8; sign-off tools default to `sudo docker`. | `posts/STACK-TOOLS.md` 07:38, 09:18 | SAYS | STACK-TOOLS, FLEET-OPS-R | Remove the default; clean the directory. |
| D7 | Paused by others: 15 jobs, 122 GB, no owner; 84 GB on epyc10 since R30. Fairshare-paused: 27 jobs, 385 GB. | `FAIRSHARE-STATUS.txt` | EXTRACTED | FLEET-TRIAGE | Name owners or resume on epyc13. |
| D8 | Root disks: epyc10 83 % (77 GB free), epyc8 70 %. Scratch: epyc8 83 %, epyc7 80 %. | `hosts.txt` | EXTRACTED | FLEET-OPS-R | Find what writes to root on epyc10. |
| D9 | Lane quota alerts unanswered: DIE-S81-KV 81 GB on intel3; kit wave 44 GB on epyc14 and 32 GB on intel3; PLACE-S81-LEAF 40 GB on epyc9. | `posts/FLEET-OPS-R.md` | EXTRACTED | named lanes | Prune or confirm. |
| D10 | Kit logs were swept before the pad-hook failure was diagnosed. | `posts/PLACE-KV.md` 08:38 | SAYS | FLEET-OPS-R | Keep failed-kit logs 48 h. |

## 7. Capacity and agent usage
- **Threads (EXTRACTED `FAIRSHARE-STATUS.txt` 09:51):** 1,215 running of a 1,600 cap. Idle under cap is 385, of which 192 on epyc13. Only the hub is above its thread count in load terms that matter.
- **Thread cap rule:** met on every host; pause is used, not kill.
- **Jobs that cannot count (ESTIMATE, about 35):** 16 HEAD ECOs on an unproven method, 3 stalled svc CTS, about 8 plan-RTL mus arms, old-cut HEAD tiles, the su_c control arm.
- **Agent usage (JUDGEMENT):**
  - Fable turns went to PLACE-HEAD, DIE-ASSEMBLY and PLACE-S81-DSDV relaunches from script slips (dropped run dir twice, missed defines).
  - Watch lines are timers, but about ten alert streams have no reader (C9-C11).
  - Sign-off lanes are the quiet ones.
  - Merge the duplicate lanes in section 5; keep execution on Sonnet. Lane: COORD.

## 8. Rates and 24 h projection
- **Achieved (EXTRACTED `STAGE1-SERIES.tsv`):**
  - Stage 1: 487 (12-08 10:08) to 526 (09:05), +39 in 23 h. By die: S81 +42, KV +2, HEAD -1, QC -4.
  - Stage 1 since 01:05: +16 in 8 h, of which 12 are unchecked columns.
  - Signed off: 421 to 384, -37 in 23 h; 0 since 01:44.
  - HEAD + QC signed: 209 to 179.
- **Need (ESTIMATE, 22.6 days):**
  - Stage 1: 352 open + 12 old-stack + 1 unverified = 365, or 16.2 per day.
  - Up to about 25 per day if the 90 replacements, 48 slot-fit, 16 columns and 37 S81 rebuilds all recur (overlap unknown), plus four die routes.
  - KV: 80 records, 3.5 per day, against +2 achieved and no PV or PC example.
  - HEAD + QC: 48 unsigned plus 81 signed-with-mark is about 129 actions, 5.7 per day, plus two die sign-offs not started.
- **09:55 12-10, stage 1 (ESTIMATE):** 545-575, central 556, if column intake continues. If landing fails the columns and holds apply: 510-525.
- **09:55 12-10, signed off (ESTIMATE):** 383-392, central 387; HEAD + QC 179-185. Candidates: coll_ft, ctl_repair4_leaf, cl6740750e, the fR180 join. The four clean HEAD rebuilds replace signed units, so they add nothing.

## 9. Die size (SAYS lanes; nothing composed or bound)
- **S81.**
  - Candidate 33.76 x 26.39 mm leaves 0.24 mm to the 34 mm cap; 103 types change and 37 counted units rebuild.
  - Only t3_rs is measured at +25 % (overflow 429, still refused); the other five are "by class", so the figure is an ESTIMATE.
  - It omits column height growth (h10_r0_p1 failed at 3,706), grown leaf t57 and the t43 pin face.
  - +33 % on any type breaks the cap. Lanes: DIE-S81-KV, PLACE-S81-SVC. Fix: measure two more narrow types, then publish one bound frame and record it.
- **HEAD.** 17,712 x 17,997 um (+259.2 um, 318.8 mm2), far inside the reticle; the cost is the channel (W4) and the re-cut. Lane: DIE-ASSEMBLY.
- **KV.** No size posted since the stretch and pad-flop growth; widening re-places all PV types. Lane: KV-AREA.
- **QC.** v3 and v4d growth-plan extents not posted. Lane: DIE-QC.

## 10. Replication outlook (EXTRACTED `REPLICATION.tsv`; chances are JUDGEMENT)
| die | state 09:05 | blocker | chance by Dec 31 |
|---|---|---|---|
| HEAD routed | 31 of 32 blocks; die 758 of 851 tiles real | replan re-cut, START insertion, lep0N stand-in | about 35 % |
| HEAD signed off | 27, of which 26 carry the keepout mark | ECO method unproven, re-time starved, die timing not started | about 15 % |
| QC routed | 184 of 195; die about 6 % of tiles at 07:29 | two re-cuts; about 66 h first pass | about 45 % |
| QC signed off | 152, down 26 in a day | su lanes, su_c, 7 % clean tiles | about 10 % |
| S81 routed | columns 16 of 216 (0 checked), leaf 47 of 75, svc 1 of 24, dsdv 24 of 41 | column landing, narrow rs widening, lepw_mus RTL, die frame | about 15 % |
| KV routed | pv 1 of 32, pc 0 of 24, hg/hgi 12 of 23 (11 old-stack) | no example, pair image, widening | about 10 % |

All four dies routed plus HEAD and QC signed off: under 10 %.

## 11. Codex lanes
- Parked at 07:28 with jobs left running. Handoff was absorbed by PLACE-HEAD, PLACE-QC, S81-SVC and S81-DSDV (SAYS `posts/CODEX.md`).
- **Open:**
  - PID 4053287 has no end confirmation.
  - The KV ES2 private plan 57f77f35f97f has no KV-AREA acknowledgement.
  - The "Option A" column accounting decision is still outside OWNER-RULES.
  - Merge item 80f3985178af and the regional cutter branch have no disposition.
  - Plan event cland23_1209 is unreviewed and coincides with the 10 QC rows without successors.
  - Lanes: COORD, KV-AREA, MERGE-QUEUE, QC-PUB.
- **Next limit:** no standing cover brief exists. Lane: COORD.

## 12. Not checked
- Any database, kit, log or journal on a host; the bundle holds only posts changed since 07:00.
- `SIGNED-EXCLUDE`, `SLOT-CHECK`, `OLD-STACK`, `LIVE-LANES`, `PARK-STALE` and `CODEX-LOG.md` are not in the bundle.
- Whether the hub scratch loss is one writer or many; epyc13 disk health; AGIdock; HBM.