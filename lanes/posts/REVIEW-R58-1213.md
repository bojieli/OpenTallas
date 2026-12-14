# REVIEW R58 (Fable) - 2026-12-13 ~04:00 PST (12:00 UTC) - independent, read-only

Sources: every file in /tmp/codex_race_r58. Read in full: BRIEF, PUBLISHED-COUNT, STAGE1-SUMMARY, FAIRSHARE-STATUS, codex.err, MILESTONES_and_OWNER_tail, REVIEW-R57-1213, REVIEW-R57-codex-1213, posts/latest-posts-tails.txt (all 545 lines). By script: STAGE1-TALLY.tsv (with a diff against /tmp/codex_race_r57/STAGE1-TALLY.tsv), GAP-UNITS.tsv, BLOCKERS.tsv (rows cut at about 400 characters). Read-only hub checks at 03:55 PST (`df`, `ls -l`, `tail`, `awk`, `grep`, `readlink` on intel2 ~/coord and the merge-queue log). No writes, no stops, no docker.
Not read: REVIEW-R56 files (taken through the R57 "R56 items" tables), AGENTS.md of the packet (the repository copy is binding and unchanged in scope).
Labels: EXTRACTED = read from the file, line or command named. ESTIMATE = my inference.
Severity: CRIT (loses work or makes the count wrong now), HIGH (blocks Dec 31), MED, LOW.
Abbreviations for evidence: PC = PUBLISHED-COUNT.txt, SS = STAGE1-SUMMARY.txt, PT = posts/latest-posts-tails.txt, hub = read on intel2 at 03:55.

## 0. Verdict

1. EXTRACTED: routed 746 -> 750 in 3 h (five S81 gained, one withdrawn), signed 401 -> 401, DRC proven 79 -> 79. Open 128.
2. EXTRACTED: no signed unit since 12-11. Three DRC-clean repaired databases exist (he_epc, kp4_dchn, w515_n_d8) and none is adopted.
3. EXTRACTED: three of eight hosts refuse launches on the disk floor (epyc8, epyc10, intel3), epyc14 is 2 h from its floor, and epyc13, the only host with room (636 GB, admits 70 GB), is under a write hold.
4. EXTRACTED: the runtime sync has failed since 01:17 and the merge queue holds 232 approvals. Tool fixes do not reach the hosts.
5. EXTRACTED: three ORFS image digests are in use and the image gate compares tag names only.
6. EXTRACTED: the Codex R58 review did not start (R58-codex.md is 0 bytes).
7. ESTIMATE: stage 1 by Dec 31 is likely for HEAD and QC, possible for KV, unlikely for S81 service and DSDV. Sign-off on a strict basis has no measured rate on any die.

## 1. Problems (all found; no ranking cut)

### A. Count integrity

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 1 | The published DRC split cannot be derived from the tally in the packet. PC says "DRC FAIL 132 (HEAD 14, KV 12, QC 105, S81 1), EXTRACTED from the die_obligation column". The tally column holds 119 (QC 104, HEAD 14, S81 1, KV 0); the 12 KV signed fails have a blank die_obligation. | PC lines 7-8; tally `die_obligation` (script) | EXTRACTED | HIGH | OPS-LANE |
| 2 | "Signed with no database (db_gone) 62" is in PC but the tally has no db_gone column or mark. S81-SIGNOFF-OTHER-LANE now reports 87 of 117 databases on epyc9 and 30 unreachable (22 with no plain 6_final.odb, 8 under another sha). 62 and 30 are both in circulation. | PC table last row; PT 278; tally header | EXTRACTED | HIGH | OPS-LANE, S81-SIGNOFF-OTHER-LANE |
| 3 | The three-number table still says "S81 and KV never swept" while it lists KV 25 proven / 12 fail. S81 results exist (9 of 55 done: 5 real 0, 4 real > 0) and are not in the table (S81 proven 0, fail 1). | PC line 12-18; PT 274 | EXTRACTED | MED | OPS-LANE |
| 4 | `col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b` was counted at 01:15 on database 050014874197. R57 listed it under DO_NOT_COUNT with a failed short scan. The brief names written lifts for t46, t22, t33, t52 and pv67036687 only. The tally row has no CODEX-LIFTED text (t46 and t22 have it); COUNT-DO-NOT-COUNT.tsv has no row for it now. | tally row (script); hub COUNT-CHANGES.tsv 01:15; BRIEF line 5 | EXTRACTED facts; ESTIMATE that a lift is missing (it may be a new non-Codex database) | HIGH | COORD, OPS-LANE (cite the lift or the database origin in the row) |
| 5 | pv67036687: counted 00:18, withdrawn 01:15, Codex written lift 03:52 for exact sha 6238d9779d74. The 03:42 tally still shows stage1 no with blocker "COLUMN-FAMILY-HOLD". Headline 750 is one short of the lifted state. | PT 34; tally row; hub COUNT-CHANGES.tsv | EXTRACTED | LOW | OPS-LANE |
| 6 | t33 and t52 have Codex lifts but no exported record, no short scan, no PG check. Class ROUTED-DB-NO-EXPORT-RECORD, fix "no", same as previous run. A lift without an export adds nothing. | BLOCKERS row 47; tally rows | EXTRACTED | MED | S81-LANE |
| 7 | OPS-LANE reports tally commit ca3c6f3e540 that adds the line "SIGNED UNDER COORD-PROVISIONAL WAIVER" to PC and SS. Neither file in the packet (03:42 run) has the line. | PT 10; `grep -c` = 0 on both files | EXTRACTED absence; ESTIMATE cause (run predates the commit, or the failed sync in item 30) | MED | OPS-LANE |
| 8 | `ot_s81sl_leaf__t74` now carries a DRC FAIL mark (31 merged markers, 19 M5 shorts, 4 M4 wrong-net contacts) and is still counted at routed. Stage 1 requires "short scan 0"; the pins-only scan passes a database with real shorts. | tally row t74; SS line 2 | EXTRACTED | HIGH | COORD (hold or keep), OPS-LANE |
| 9 | Block-pin scan pending grew 6 -> 10 (S81 9, KV 1). New credits are counted before their scan. | PC line 3; R57 item 4 (codex) | EXTRACTED | MED | OPS-LANE |
| 10 | Routed under the current pad gate is 594 of 750 (S81 242 of 398). 156 S81 units keep credit with die-pad hits in report mode. The line is now published; the rule (one gate for old and new) is still not decided. | PC line 3; tally (156 rows) | EXTRACTED | HIGH | COORD |
| 11 | 195 S81 columns counted at routed: 0 signed, 195 with no valid merged deck, 65 with open pins on cfg7_seq. Unchanged class since R56. | SS lines 10-11 | EXTRACTED | HIGH | S81-COL-LANE, S81-SIGNOFF-COL-LANE |
| 12 | Marks are still assigned by path. t46, t22 (leaves) and pv5b02e93b carry "clock-repair record: controls not passed". | tally `mdrc_recheck` | EXTRACTED | MED | OPS-LANE |
| 13 | Unchanged since R53: 750 of 750 basis "EVIDENCE"; db_verified PASS 63, blank 687; 63 blank record ids (KV 26, QC 25, S81 11, HEAD 1); 15 signed units with a blank signed record; 114 signed records differ from the counted record; 12 counter-source-failed; 2 hold gates unverifiable. | tally (script); PC | EXTRACTED | MED | OPS-LANE |
| 14 | `ot_s81_kp4_dchn` (one database 3afdd80f74ad) is counted twice, on S81 and HEAD, in routed and in signed, and carries DRC FAIL 28 on both rows. | tally (script) | EXTRACTED | LOW | OPS-LANE |
| 15 | Hourly writers still post "signed any plan 639, current 495" (OPS-WRITEUP and HOURLY-WRITEUP, every hour, unchanged for 16+ h) beside the headline 401. | PT 288-304, 373-380 | EXTRACTED | LOW | OPS-LANE (stop both writers) |
| 16 | Explorer snapshot is from 12-10 19:25 (about 80 h). Awaiting pack grew 238 -> 242. Owner rule 11-29: signed off includes viewable. | PC line 3 | EXTRACTED | MED | OPS-LANE |
| 17 | GAP and BLOCKERS say 129 open; the tally says 128. GAP run 03:20, tally 03:42. | BLOCKERS line 1; SS | EXTRACTED | LOW | OPS-LANE |
| 18 | Still counted: `kv3_hub_Wo` router DRC 7 with a layout-to-replace width 1278.72 -> 3818.88 um; 7 old-stack units (KV 6, HEAD 1); 2 default-parameter units; `dsdv_svc_sx_hrow` NOT-EQUIVALENT with no owner action. | tally rows; SS | EXTRACTED | LOW | KV-LANE, HEAD-LANE, S81-SVC-DSDV-LANE |
| 19 | SIGNED-DRC-SWEEP2 posts the same line each hour; newest result row 00:30. "HEAD failed 5", "QC failed 22" (retry artefacts) are still printed and 20 QC units are still not run. | PT 255 | EXTRACTED | MED | OPS-LANE |
| 20 | Three signed S81 units are confirmed to have no database and no archive directory (`dsdv_eng_rr_e`, `ot_s81_mu72_lnland`, `ot_s81_mu72_lnland_nst`): "cannot be regenerated". They stay in the 401 and their child views are missing. | PT 5, 285 | EXTRACTED | HIGH | COORD (withhold or rebuild), S81-LANE |
| 21 | AUTO-EXPORT wrote a record for `ot_s81hd_ctl_nstrip` (db 37d9dd002618) with TT -107.57 ps, below the -42 gate. It passes only under the 2-cycle waiver, which sign-off cannot yet take. The record must not replace the counted one. | PT 222, 245 | EXTRACTED; ESTIMATE risk | LOW | OPS-LANE, HEAD-LANE |

### B. Image digests and tool versions

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 22 | Three ORFS images are in use: ba2281ec (KV, by id, epyc7/8), bb6f6068 (what the tag `asap7lock-ot6` resolves to on epyc8), 0ccf995a (S81 Codex kits on epyc10/13/14). The sign-off command for w515 uses a fourth name, `openroad/orfs:asap7lock`. | PT 207-211, 341; BRIEF line 5 | EXTRACTED | HIGH | OPS-LANE |
| 23 | Check that passes without looking: `ot_image_gate.py` compares repo:tag names only. The same tag with a different image passes; a bare sha256 reference is refused. | PT 211 | EXTRACTED | HIGH | OPS-LANE |
| 24 | KV-LANE worked around the gate with a local tag `openroad/orfs:kvlane-ba2281ec` on epyc8. A per-lane tag on one host is a new source of drift; the record does carry the image id. | PT 211 | EXTRACTED | MED | KV-LANE, OPS-LANE |
| 25 | The tally has no image-id column. Nobody can say which of the 750 counted records were routed on which image. | tally header | EXTRACTED absence; ESTIMATE consequence | MED | OPS-LANE |
| 26 | Capacity lost to the digest: "epyc8 would admit now but carries the wrong image digest" for the S81 leaf and service kits. | PT 283 | EXTRACTED | MED | S81-LANE, OPS-LANE |
| 27 | ot-run drops an environment prefix: the SDC provenance waiver did not reach signoff.py on two runs. The same loss would silently drop `OT_KIT_ORFS_IMAGE` (Codex warned "if wrapper drops env"). | PT 9, 208 | EXTRACTED; ESTIMATE for the image variable | MED | OPS-LANE |
| 28 | Runtime versions differ by lane: rt b6293a1cd67e (S81-LANE), 72d8cd5c99e7 (service kits), f25a1116dc9b (KV sign-off), 0cf84c0d842e and 81c248d38854 (both named "rt/current" in two alerts 95 min apart), b6293a1cd67e (rt/current on the hub at 03:55). | PT 281, 398, 411, 514, 524; hub `readlink` | EXTRACTED | MED | OPS-LANE |
| 29 | S81-LANE treats the runtime difference as "advisory". No check binds a record to the runtime that built it. | PT 281 | EXTRACTED | LOW | OPS-LANE |
| 30 | Runtime sync FAILED exit 4 at 01:17, 02:52, 02:57. Merge queue: "232 approval(s) in queue, none new"; redwatch "local staging unavailable". Fixes merged to main (QC verifier patches, tally changes, witness-LEF) cannot reach the hosts. | PT 398, 411; hub merge-queue log | EXTRACTED | CRIT | OPS-LANE |

### C. Memory, disk, hosts

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 31 | earlyoom kills since 01:00: 87 (22, 34, 31 per hour), 64 of them on intel3. Lower than the 254 of the previous 3 h, not stopped. | hub EARLYOOM-WATCH.tsv (awk) | EXTRACTED | HIGH | OPS-LANE |
| 32 | epyc10 and intel3 admit 0 GB (MemAvailable 40 and 32 GB); epyc9 admits 10. Declared threads 272 to 528 per 192. No owner answer is recorded on whether the 2x thread cap still holds. | hub HOST-CAPACITY 03:37 | EXTRACTED | HIGH | COORD |
| 33 | Disk floors now block launches on epyc8 (121-123 GB, floor 200), epyc10 (118-129, floor 150), intel3 (142-144, floor 150). epyc14 is at 147 GB, falling 45 GB/h, floor ETA 2 h; the HEAD T3 and the 851-tile cut live there. | PT 72-83, 204; hub HOST-CAPACITY | EXTRACTED | CRIT | OPS-LANE |
| 34 | epyc13 has 636 GB free and admits 70 GB but is under a write hold after the docker stall. The one host with room is closed to new work. No cause fix, no write-rate limit in the copy helpers. | BRIEF line 5; PT 213-215; hub HOST-CAPACITY | EXTRACTED | CRIT | OPS-LANE |
| 35 | Hub scratch 96 % used, 153 GB free (222 GB at R57). `/` 81 %. COORD-REVIEW-QUEUE.md is 66 MB and rewritten every minute. | hub `df`, `ls -l` | EXTRACTED | CRIT | OPS-LANE |
| 36 | Jobs were launched against the floors: KV-LANE started G2 and bend2 on epyc8 (76 GB each) while FLEET says "stop new launches on epyc8". S81-LANE queued t15, t13, t29, t7 on epyc10, which admits 0 GB and is below its disk floor. | PT 211, 216, 282-284, 72 | EXTRACTED | HIGH | KV-LANE, S81-LANE |
| 37 | Single-host dependency: only epyc10 holds the q6c tree and bind for the S81 leaf arms, so four run-items and rs__t6_rs wait there (9 GB headroom against a 72 GB peak). | PT 283 | EXTRACTED | HIGH | S81-LANE (stage the tree on epyc13 once the hold lifts, or epyc7) |
| 38 | S81-COL-LANE checks out an "era tree" on epyc10 with a guard at 104 GB free, on a host already below its 150 GB floor. | PT 46 | EXTRACTED | MED | S81-COL-LANE |
| 39 | Host flaps: epyc14 unreachable five times between 00:32 and 02:39; epyc7 for 8 min at 01:32. Jobs driven over ssh die with each. | PT 484-500 | EXTRACTED | MED | OPS-LANE |
| 40 | Pausing still exists after the owner removed it: intel3 has 2 paused containers, NOPROG counts PAUSED 3, BLOCKERS fleet line "paused 2". DIE-QC still runs a "HARD TRIGGER ... docker pause ... auto-resume above 700 GB" watcher; epyc14 is far below its 600 GB trigger. | hub HOST-CAPACITY; PT 57, 182; BLOCKERS line 2 | EXTRACTED | MED | OPS-LANE, DIE-QC owner |
| 41 | HOST-CAPACITY rules line still reads "ot-run enforces the thread cap (running jobs <= 2x threads, pause never kill)". FLEET tables still print "job threads / fairshare cap ? / ?". | hub HOST-CAPACITY; PT 400-422 | EXTRACTED | LOW | OPS-LANE |
| 42 | Conflicting launch advice in the same hour: FLEET "launch on epyc13, epyc8, epyc10 first"; FLEET "stop new launches on epyc8 (queue them on epyc7/epyc14)"; HOST-CAPACITY "NO new launches" on epyc8, epyc10, intel3; epyc13 on hold; epyc14 at floor alarm. | PT 397, 410, 423, 72; hub | EXTRACTED | MED | OPS-LANE (one table) |
| 43 | A duplicate holds memory on the worst host: `dpkit-hd_lep0N-2500284` (48 GB, unit oth-ubuntu-2499544-1796967802) still runs on epyc10 after v9 finished on epyc13. | PT 69, 84, 250 | EXTRACTED job; ESTIMATE that it is superseded | HIGH | HEAD-LANE |
| 44 | Stage-2 ECO jobs of 44 to 50 GB each fill epyc10 (pc r84d0332e1, pc r8c6505067, leaf t62, leaf t28) while new stage-1 arms cannot be admitted there. Owner gave stage 2 equal CPU, not priority on memory. | PT 84 | EXTRACTED; ESTIMATE on priority | MED | COORD |
| 45 | 15 counted child views still have no live copy (KV 9, S81 5, QC 1); down from 42. Kits that bind them fail. | PT 2, 217, 285, 344 | EXTRACTED | MED | OPS-LANE, KV-LANE |

### D. Checks that can pass without looking

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 46 | Image gate by tag name (item 23). | PT 211 | EXTRACTED | HIGH | OPS-LANE |
| 47 | "DRC" third number 269 = 79 proven + 190 unknown. Unknown counts as passing. | PC line 12 | EXTRACTED | HIGH | OPS-LANE |
| 48 | COUNT-ALARM reads "OK 03:54" while items 1, 2, 3 and 7 stand. | hub COUNT-ALARM.txt | EXTRACTED | MED | OPS-LANE |
| 49 | UNIT-FAIL reports every host "ok" during 87 kills and three hosts closed on disk. | PT 257-266 | EXTRACTED | LOW | OPS-LANE |
| 50 | The UNSIGNABLE watchdog posts "CANCELLED" for jobs on epyc8 and epyc14 with the result "intel3: ot-heavy-stop: 0 scope(s) stopped", rc 0. A cancel that stopped nothing is reported as done. | PT 128, 130 | EXTRACTED | MED | OPS-LANE |
| 51 | The same watchdog cancels Codex GRT trials because setup WNS at GRT is below -300 ps. Stage 1 is route only; timing is stage 2 (owner 12-06). It ends stage-1 experiments on a stage-2 estimate. | PT 125-130 | EXTRACTED; ESTIMATE that the rule is misapplied | MED | COORD, OPS-LANE |
| 52 | F5 column builds pv1619ecc6 and pv291547b4 end "exit 6 FAIL_POSTCTS GRT-RC tap pre-pass" with "2D overflow 0". The failure reason is not in the line; the watcher leaves the next step to "F5 lane or COORD". | PT 144, 146 | EXTRACTED | MED | S81-COL-LANE |
| 53 | QC die verify keeps 200 mismatch samples of 53,170 (class G) and none of 24,710 unmatched glue cells (class H). "All one shape" is unproven. | PT 388-389 | EXTRACTED | HIGH | QC-DIE-LANE |
| 54 | HEAD ctl_n hold after ECO is an addition of block delta and die slack ("about +11 / +31 ps"), not a die run. Margin is smaller than the error of the method. | PT 247 | EXTRACTED (labelled ESTIMATE by the lane) | MED | HEAD-LANE |
| 55 | `eng__t1` sdc_lint FAIL (multicycle) is "not a blocker per COORD". A fail-closed check is waived by a word, with no waiver row. | PT 277 | EXTRACTED | MED | COORD (row or fix) |
| 56 | HEAD DRC fixes report timing "orig = fixed" from a diagnostic run without the sign-off overlay; he_epc rerouted a clock leaf. Equal diagnostic numbers do not show the sign-off numbers are equal. | PT 137-138 | EXTRACTED | LOW | HEAD-DRC-B, sign-off lane |
| 57 | DIE-ASSEMBLY counts T4 tiles "DRC-clean 627" on a stand-in roster (hd_lep0N stand-in, 8 swapped types). The count cannot transfer to the real roster. | PT 99 | EXTRACTED | MED | DIE-ASSEMBLY |
| 58 | S81-DIE-BIND-LANE strict binds end "rc 0, 0 errors" with "ROOT_GO_UNPROVEN" on service arrival and "G0 not run clean" (private plan lacks sidecars). | PT 116-117 | EXTRACTED | MED | S81-DIE-BIND-LANE |
| 59 | PRE off: the rs__t2_att scoped bind ran with "PRE off". | PT 117 | EXTRACTED | LOW | S81-DIE-BIND-LANE |

### E. Wrong tracks

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 60 | S81 columns: the clock-pin repair plan sits on `plan_h2_2249`, which does not bind on the current tree at all (dead-input proof not in the manifest; with the era as-built, "stale dead-input dependency dsdv_svc_sx_hrow"). The 195 counted columns are of that era; their fit to the current S81 plan (formG2g / q6c) is not shown. | PT 118, 42, 46 | EXTRACTED facts; ESTIMATE consequence | HIGH | S81-COL-LANE, S81-DIE-BIND-LANE, COORD |
| 61 | Columns are still repaired by patch arms (pad-hit reroute gave the four new credits; each still has no deck, no timing: "TT None FF None"). No current-tool rebuilt example per column family exists. | PT 221-224; SS line 11 | EXTRACTED; ESTIMATE that the rebuild is the right track | HIGH | S81-COL-LANE |
| 62 | Five RECORD-BOUND-NOT-ROUTED columns are not pad or clock cases: hidden macro short (pv1619ecc6, 1,240 merged markers, stale view), open pin against real core metal (pv387d6579), merged DRC 4,213 markers of which only 62 are PRL class (pv11b6518d), COL3 PG omission (pv858fb2ba, pve3ab90e7). The PRL reroute plan does not address 98.5 % of pv11b6518d. | PT 42, 45 | EXTRACTED | HIGH | S81-COL-LANE, MERGED-DRC-LANE |
| 63 | DRT-0255 on 6 nets in 3 units: every route-box x edge satisfies x mod 3990 = 2850, no pad within 1.5 um. A grid cause, not pads. The pad-lift arm (A2) addressed the wrong cause. The access-point option test has no verdict yet. | PT 43-44 | EXTRACTED | MED | S81-COL-LANE |
| 64 | HEAD ctl_n: the accepted 2-cycle contract does not change hold (48 of 48 die ends negative, -191.3 / -142.0 ps). It needs a plan-emitted MCP row that does not exist; HEAD-LANE waits for COORD. The 250 ps skew between ctl and ctl_nstrip is not worked. | PT 246-248, 544 | EXTRACTED | HIGH | COORD (row), HEAD-LANE |
| 65 | `hd_serdes`: the owner-accepted repaired record a41b4bf960 (db 7853e16df296) has fresh REAL 4. Two arms own the fix (HEAD-FIX Track B 808-net arm and AUTO-CLOSE2 reroute); a third lane measured. | PT 236 | EXTRACTED | MED | HEAD-LANE (one arm) |
| 66 | `hd_host_e` arm 1 added die spot keepouts that collide with pins (25 shorts). 117 spot hits already exist on the counted database. The keepout set is wrong for this block. | PT 237 | EXTRACTED | MED | HEAD-DRC-C, HEAD-KEEPOUT |
| 67 | `hd_lep0N` v9: REAL 37 (v8h 76), 2 M5 shorts, setup WNS -329 ps, hold -141 ps. Not countable; the counted record stays old-stack with router DRC 2 and 210 different-net markers. BLOCKERS row 1 still describes v8h. | PT 250-251, 536-539; tally row; BLOCKERS row 4 | EXTRACTED | HIGH | HEAD-LANE |
| 68 | Stage-2 auto closure fails on tool errors, not on design: t11 "insert failed rc 1" three times, t3 rc 137, pc r8e7d31598 "incremental route failed". First readings are -894 to -1,001 ps TT with 4,768 to 12,721 internal hold ends. These units are a full period from stage 2. | PT 531-533 | EXTRACTED | HIGH | AUTO-CLOSE owner, S81-LANE, KV-LANE |
| 69 | KV hg siblings run although their action text says "siblings wait for the example": five at 28 to 38 DRT violations, flat for 4 to 10 h, about 200 CPU-hours each. PLATEAU-ACT sends each notice to the dead lane KV-ALLFIX. | PT 431-438; BLOCKERS rows 28, 36 | EXTRACTED | MED | KV-LANE |
| 70 | Service outlines disagree by lane: rs__t1_rs 492.48 (Codex kit) against 552.96 (owner plans), so the Codex east-channel result "does not transfer"; rs__t2_att 1512 x 1857.6 (Codex) against 1736.64 (q6c). Each needs a plan row before a production kit. | PT 116-117, 524-526 | EXTRACTED | HIGH | S81-DIE-BIND-LANE, S81-SVC-DSDV-LANE |
| 71 | S81 leaf t7: the Codex guide hook arrived 03:10; S81-LANE started an unguided baseline it expects to "repeat the 1806 overflow". | PT 27, 283-284 | EXTRACTED | LOW | S81-LANE |
| 72 | Units with many attempts and no changed setting: leaf t32 24, t8 22, pv5c8f2166 17, pv11b73b67 15, pv291547b4 13, pv4cfde03b 10. Unchanged from R57. | GAP `attempts` | EXTRACTED | MED | S81-LANE, S81-COL-LANE |
| 73 | M10-M11 exception list has 146 rows; 125 are QC die tiles with data nets on M10 ("guide-clip failed", "check fixed predicate: not checked"). An exception used on 125 tiles is the default. | hub M10-M11-EXCEPTIONS.tsv | EXTRACTED count; ESTIMATE judgement | MED | QC-DIE-LANE, COORD |
| 74 | Hold padding remains the method (HEAD 238 HB4 cells with 5-stage chains; QC su parents). No lane measures die clock offsets (owner 12-03, 12-05). | PT 245-247 | ESTIMATE | HIGH | HEAD-DIE-LANE, QC-DIE-LANE |

### F. Lanes, jobs, agents

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 75 | Codex R58 review did not run: codex.err "Not inside a trusted directory and --skip-git-repo-check was not specified"; R58-codex.md is 0 bytes. The R57 launcher fault was replaced by another. | codex.err; file size | EXTRACTED | MED | OPS-LANE |
| 76 | Silent lanes at 03:55 (hub file times): ADOPT-LANE 20:46, QC-SU-PADECO-LANE 21:30, S81-DIE-LANE 21:46, HEAD-KEEPOUT 22:16, MERGED-DRC-LANE 22:17, S81-SIGNOFF-COL-LANE 22:57, KV-DIE-LANE 23:04, F4 23:34, F6 23:48, HEAD-DIE-LANE 23:57, F3 00:48, F2 01:17, F1 01:26. R57 listed the first ten; none has posted since. F5 has watcher lines only. | hub `ls -l posts` | EXTRACTED | HIGH | COORD (alive or closed) |
| 77 | Dead owner names: tally owner COL-CREDIT 195, S81-WIDEN-BIND 64, KV-DISPATCH 19, KV-PC 17, QC-PLACE 16; all 401 signed rows have a blank owner (183 carry marks). GAP tally_owner the same. | tally, GAP (script) | EXTRACTED | MED | OPS-LANE |
| 78 | Notices go to dead lanes and land on COORD unanswered: PLATEAU-ACT -> KV-ALLFIX (5), NOPROG -> KV-AREA, AUTO-CLOSE, SMELL -> KV-INT-R3, CBC-RULES cc S81-INT-R3 / QC-PLAN-R3 / KV-D23-COMPOSE. | PT 104-113, 428-450, 347-370 | EXTRACTED | MED | OPS-LANE |
| 79 | BLOCKERS/GAP text is still old: 39 rows "reassigned OPS-LANE 12-12", 59 rows "[OPS-LANE 12-12 R55 ...]" as the next action, 31 blank `ovr_lane`, 27 blank `ovr_next`. OPS-LANE reworded 68 source rows but says it does not have the per-unit actions from COORD. | GAP (script); PT 11 | EXTRACTED | MED | COORD (paste actions), OPS-LANE |
| 80 | BLOCKERS die rows unchanged: KV-PLAN-FORK "RESOLVED" still listed; S81-DIE-DETAIL-ROUTE row whose own next action is "DELETE this row" (since 12-12 02:48 UTC); "4 simplified-spine merges in GRT"; "die GRT on epyc7: inputs copying"; M9 row "not verified today". Die owners named are dead lanes (HEAD-LEP0N, HEAD-FIX, DIE-S81-KV, SIGN-HQ-PG). | BLOCKERS rows 4-17 | EXTRACTED | MED | OPS-LANE |
| 81 | Die rows with no fix running for a week: DIE-CLOCK-PLACEHOLDER ("no"), DIE-SHORT-SCAN ("taken, not started"), DIE-VIEWS-ARE-ABSTRACTS ("taken, not started"), END-TO-END-NEVER-EXERCISED. | BLOCKERS rows 7, 8, 12, 17 | EXTRACTED | HIGH | die lanes, COORD |
| 82 | 52 open units are DEAD with no job (S81 35, KV 17); 18 have no error line. 104 of 129 GAP rows are "same" as the previous run. | GAP (script) | EXTRACTED | HIGH | S81-SVC-DSDV-LANE 16, KV-LANE 17, S81-COL-LANE 12, S81-LANE 7 |
| 83 | 12 open units run only Codex jobs (no production job, so no path to a record): kv3_hg_v1 r889141819, r88f4bfb40, r8dffc461a, bk_sel__t2, pv697f40c9, pv11b73b67, iq_C__t1, leaf t36, t5, t72, t8, rs__t4_att. | GAP (script) | EXTRACTED | HIGH | KV-LANE, S81-LANE, S81-COL-LANE, S81-SVC-DSDV-LANE |
| 84 | 23 units have 2 or more running jobs. Worst: lepw_mus 5, leaf t75 5 (4 Codex), sle_ctl 4 (3 Codex), iq_C 4 (Codex), leaf t5 4 (Codex), cbf_q00_s2 3. QC-HEAD-LANE offered to stop its gen13 arm on cbf_q00_s2 and has no answer. | GAP; PT 336 | EXTRACTED | MED | COORD |
| 85 | Container lane tags are wrong: S81 service and DSDV builds show lane "COREGDS-PACK". Probes that attribute jobs by tag mislead. | BLOCKERS rows 20, 63, 72, 73 | EXTRACTED | LOW | OPS-LANE |
| 86 | Old waiters and orphans remain: 7 `s2close.queue` hold_eco jobs with no log line for 24 to 76 h; processes of dead lanes alive for 196 to 221 h (PG-AUDIT ot-run clients, NETPIPE, CONG-ARCH, PHYSLOOP, TOOL-SINKLAT). NOPROG says its watchdog "DOES ot-heavy-stop" such jobs, yet these stand. | PT 50-64, 307-326 | EXTRACTED | MED | OPS-LANE |
| 87 | DIE-ASSEMBLY prints "FT4 chain failed Sat Dec 12 08:59 UTC" and a T4 kit log age of 27 h every hour for 19 h. Nobody acts on the failed follower. | PT 88-101 | EXTRACTED | MED | DIE-ASSEMBLY, HEAD-DIE-LANE |
| 88 | Requests to COORD waiting in the packet: plan MCP row for ctl_n; adoption and timing for kp4_dchn fix a62b66e20f2c and he_epc fix 414277bbb5ae; stop of gen13 (cbf_q00_s2); guide method for t7 (answered by Codex, not by COORD); per-unit next actions for OPS-LANE; w515 provisional waiver (owner). | PT 234, 137, 248, 336, 11, 10 | EXTRACTED | MED | COORD |
| 89 | Future stamps continue: KV-LANE "05:10 PST" in a file written 03:38; S81-SVC-DSDV-LANE "04:05 PST" and "04:30 PST" before 03:55 hub time. | PT 211, 521, 526; hub `date` | EXTRACTED | LOW | all lanes; OPS-LANE (stamp in post.sh) |
| 90 | Lane questions are buried: the COORD.md tail is FLEET lines only (15 of 15); the file is 1.7 MB. | PT 68-84 | EXTRACTED | MED | OPS-LANE |
| 91 | Agent and attention cost with no yield (token use is in no file; ESTIMATE): about 30 lanes plus F1-F6 plus Codex round 8 gave +4 routed, 0 signed, 0 adopted DRC repairs in 3 h. Posts that repeat unchanged each hour: OPS-WRITEUP, HOURLY-WRITEUP, CBC-RULES (24 h "unsigned none"), SIGNED-DRC-SWEEP2, DIE-ASSEMBLY WATCH, DIE-QC (30 min). CODEX-VISUAL-REVIEW.md is 1.9 MB; SMELL-WATCH 3.4 MB; ORPHAN-WATCH 2.1 MB. | PT throughout; hub `ls -l` | EXTRACTED sizes; ESTIMATE cost | MED | COORD |
| 92 | S81-DIE-BIND-LANE spent a cycle on two full-die binds of plan_h2_2249 that fail before elaboration for a reason known in 5 min. | PT 118 | EXTRACTED | LOW | COORD |
| 93 | Codex positive results still without a production kit: kv3_pv_v2 C (GRT 0), t67 arm 1, q9comb103, f9 tap reassignment (216 -> 49 nearest misses). G2 and bend2 were taken (done). | PT 15, 18, 21-22, 211 | EXTRACTED | MED | KV-LANE, KV-DIE-LANE, S81-DIE-LANE |

### G. R57 items: state now

Done (EXTRACTED): 283/269 contradiction removed (PC); headline carries proven/unknown/fail; "routed under the current gate 594" published; t74 mark added; pv67036687 withdrawn, then lifted in writing; lifts for t46, t22, t33, t52; sle_ctl epyc7 job ended by id (PT 334); FAIRSHARE-STATUS marked retired; hub ot-run is a symlink again (hub `ls -l`); owner rules file written 01:01 with the 12-12 and 12-13 decisions; S81 sign-off fetch moved off epyc13 and finished; G2 and bend2 PV placements in production on epyc8; missing child views 42 -> 15; kills per hour down from 137 to about 30.

Not done:

| # | R57 item | State now | Label | Sev | Lane |
|---|---|---|---|---|---|
| 94 | A4 / decision 11: rebuild of no-database units | None launched. Three confirmed not regenerable (item 20). No COORD ruling on whether the gone units stay counted. | EXTRACTED | HIGH | S81-LANE, COORD |
| 95 | A6: pins-only short scan as the only stage-1 physical evidence | Unchanged; unscanned grew to 10. | EXTRACTED | HIGH | OPS-LANE |
| 96 | A16 / decision 18: QC cland waiver rows | w515 repaired db times TT +41.38, FF +11.55, DRC 0 and is NOT SIGNED on sdc_provenance; the waiver is "COORD provisional, owner decision pending". Other cland units still in the withheld list. | EXTRACTED | MED | COORD (owner question), OPS-LANE |
| 97 | A20: record pick rule in PUBLISHED-COUNT | Not stated. | EXTRACTED | LOW | OPS-LANE |
| 98 | B4 / decision 2: owner question on the 2x thread cap | No record. | EXTRACTED | MED | COORD |
| 99 | B11 / decision 3: earlyoom victim policy | No receipt; die units run at oom_score_adj -999, others by size. | EXTRACTED | HIGH | OPS-LANE |
| 100 | Decision 4: cap arms per unit; Codex off epyc7/epyc8 | Not done. Codex trials run on epyc7, epyc8, epyc10, epyc14, intel3. | BLOCKERS rows 22, 34, 35, 44; EXTRACTED | HIGH | COORD, Codex |
| 101 | Decision 6: stale "pause" texts | HOST-CAPACITY rules line unchanged (item 41). | EXTRACTED | LOW | OPS-LANE |
| 102 | Decision 7 / C1, C3, C5: hub disk | Worse (item 35). No dry-run-first receipt for autoclean on the hub; an epyc8 dry-run list exists (54 rows, 94 GB, 12 h old, not applied). | PT 8; hub | HIGH | OPS-LANE |
| 103 | Decision 8 / C9: epyc13 write-rate limit | Not built; host on hold (item 34). | EXTRACTED | HIGH | OPS-LANE |
| 104 | Decision 12: one pad-hit rule | Not decided (item 10). | EXTRACTED | HIGH | COORD |
| 105 | Decision 15 / D1: one rebuilt example per column family | Not started (item 61). | EXTRACTED | HIGH | S81-COL-LANE |
| 106 | Decision 17 / D3, D4: clock-offset measurement | Not started (items 64, 74). | EXTRACTED | HIGH | HEAD-LANE |
| 107 | Decision 19 / F1, F2: name the second hd_lep0N launcher and an owner for the kit-wave driver | No receipt in the packet. | EXTRACTED absence | MED | COORD, OPS-LANE |
| 108 | Decision 20 / F3: live names in tally and REPLICATION | Not done (item 77). | EXTRACTED | MED | OPS-LANE |
| 109 | Decision 21 / E3: COORD.md telemetry | Not done (item 90). | EXTRACTED | MED | OPS-LANE |
| 110 | Decision 22 / F4: silent lanes | Not done; list grew to 13 (item 76). | EXTRACTED | HIGH | COORD |
| 111 | Decision 23 / F8: relaunch dead units with no error line | Not done: 18 remain (item 82). | EXTRACTED | HIGH | S81-SVC-DSDV-LANE, KV-LANE |
| 112 | Decision 24 / E13, F10: witness-LEF merge; per-sha decisions; 463 queue refusals | No receipt; MERGED-DRC-LANE silent since 22:17; merge queue stuck (item 30). | EXTRACTED | HIGH | MERGED-DRC-LANE, COORD |
| 113 | Decision 25 / C12: archive the SDC with every record | No receipt; `kv3_sys_c` regeneration DEFERRED. | PT 503, 515 | MED | OPS-LANE |
| 114 | Decision 26 / E20: Codex review launcher | Not fixed (item 75). | EXTRACTED | MED | OPS-LANE |
| 115 | Decision 27 / E1 part: due date for S81 + KV sign-off | Rules tail records the 12-12 start of the lanes, no date. | MILESTONES_and_OWNER_tail last block | MED | COORD |
| 116 | E2 stamps; E14 BLOCKERS die rows; E15 "reassigned" text; E18 +34.55 vs +91.44 ps on one HEAD database; A8 marks by content; A11-A13; A15 router-DRC label; A17; A18; A19 sle_sc_v2 contract rows; A21 hold rows matching nothing; A22 | Not done (items 12-19, 79, 80, 89) or no receipt (E18, A19, A21). | EXTRACTED | MED | OPS-LANE, HEAD-LANE, QC-HEAD-LANE |
| 117 | D10: QC die verify | Patches not merged, not in rt/current; clv_full12 running; classes B, D, E, G, H open; one real emitter defect confirmed (undeclared clock wire, sl_W0_fw). | PT 383-392 | HIGH | QC-DIE-LANE |
| 118 | D11: HEAD die (T3 PG overlap, block metal on clock spots, routed RC in die STA) | No post since 23:57. | hub file time | HIGH | HEAD-DIE-LANE |
| 119 | H8: QC-KV link rate (4,089.4 tok/s compiled; as-bound link fails admission) | No owner lane. | MILESTONES 12-05 11:56 | MED | COORD |

### H. Die size and replication

| # | Item | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 120 | S81 width: the q6c plan in use is 34,240.32 x 25,980.48 um, 0.24 mm over the written 34 mm. S81-DIE-BIND-LANE writes in the same sentence that "the accepted 33.90 x 26.53 mm is unaffected, within 34 x 28". q9 was 34.43 mm (R57). No accepted width is recorded after 12-09. Owner allows growth and asks for the size after each change. | PT 117; MILESTONES_and_OWNER_tail 12-09 22:05 | EXTRACTED | HIGH | S81-DIE-LANE (silent since 21:46), COORD |
| 121 | More S81 growth is queued: rs__t2_att +120.96 um north (fits a 129.6 um gap, die unchanged); rs__t1_rs 552.96 against 492.48; leaf t3 and t57 records at 1918x2039 and 1546x1374 against plan 1512x1279 and 1546x1227; t29 H-STARVED "grow-height"; service east aisle. | PT 116-117; BLOCKERS rows 46, 66, 68 | EXTRACTED sizes; ESTIMATE that width grows again | HIGH | S81-DIE-LANE |
| 122 | KV: no new die size in the packet (19.077 x 27.043 mm at R57, inside 26 x 33). Codex tap work on varF9: 216 nearest-tap misses -> 49, then 33 added sites on seven types; all ESTIMATE, no bind. `kv3_hub_Wo` needs a slot three times wider (item 18). Reticle risk low; bind-by-Dec-31 risk medium. | PT 15, 21-22 | EXTRACTED | MED | KV-DIE-LANE (silent since 23:04) |
| 123 | QC: no die size posted (third review asking). | absence | EXTRACTED absence | LOW | QC-DIE-LANE |
| 124 | HEAD: die plan grown north (replan259); no size posted in this packet. | BLOCKERS row 15 | EXTRACTED | LOW | HEAD-DIE-LANE |

## 2. Rate against Dec 31 (now Dec 13 04:00 PST; 18.83 days left)

Counts EXTRACTED (PC, SS, hub SIGNED-DAILY.tsv, STAGE1-SERIES.tsv). Needs and outlooks ESTIMATE.

| Need | Left | Needed per day | Observed | Comment |
|---|---|---|---|---|
| Stage 1, four dies | 128 | 6.8 | +4 net in 2.9 h; +17 in 21 h (733 -> 750) = 19 per day | all from routed databases getting a record or a pad fix; one new route (t44) |
| S81 stage 1 | 76 | 4.0 | +4 (three pad-fixed columns kept, one leaf) | service 23 and DSDV 16 have no routed example; 35 units dead |
| KV stage 1 | 50 | 2.7 | 0 since 12-11 | kv3_hg record exported 03:37 (not yet counted); G2 and bend2 in GRT; 17 dead |
| QC stage 1 | 2 | 0.1 | 0 | 7 jobs on the two units |
| HEAD stage 1 | 0 | 0 | - | hd_lep0N counted on old stack; v9 not countable |
| Stage 1, current stack only | 135 | 7.2 | - | 7 reroutes owed |
| Stage 1 under the current pad gate | 284 | 15.1 | +4 | if the 156 pad-hit units must be re-recorded |
| HEAD + QC signed, published basis | 32 (HEAD 3, QC 29) | 1.7 | 0 on 12-12 and 12-13 (12-08: 14, 12-09: 6, 12-10: 11, 12-11: 4) | |
| HEAD + QC, strict (no DRC fail) | 151 (17 + 134) | 8.0 | 0 adopted; 2 HEAD fixes and 1 QC fix measured clean, 1 HEAD partial (7 -> 1) | about 3 repairs per 9 h by three lanes |
| HEAD + QC, DRC proven | 173 (19 + 154) | 9.2 | 0 | |
| Four dies signed, published basis | 477 | 25.3 | 0 | only if S81 + KV sign-off is due Dec 31 |
| Four dies, strict | 609 | 32.3 | 0 | |
| Four dies, DRC proven | 799 | 42.4 | 0 | S81 sweep so far: 4 of 9 fail |

Replication outlook per die (ESTIMATE, on the EXTRACTED facts above):

| Die | Stage 1 by Dec 31 | Sign-off | Full-die replication |
|---|---|---|---|
| HEAD | 32 of 32 now; current-stack 31 until lep0N closes (37 real markers, -329 ps) | 29 timing; 13 DRC proven, 14 fail; repairs work at about 1 block per lane per 4 h, so 14 blocks are reachable in days if adopted and re-timed | Nearest. T4 cut 637 of 851 tiles routed on a stand-in roster; no real-roster merge, PG, RC or die timing; ctl_n hold open on 48 ends |
| QC | 195 likely (2 left, arms running) | 166 timing; 41 proven, 105 fail; 134 strict repairs at 8 per day is not on any measured rate | Die verify fails (53,170 reset mismatches unclassified, one real emitter defect); 12-tile merge shorts unexplained; 125 tiles on the M10 exception list |
| KV | 140 to 160 of 177; PV 30 open, first two production routes just started | 89 timing; 25 proven, 12 fail, 52 unknown; PC family at -1,000 ps in stage 2 | Inside the reticle; no clean strict bind of varF9; hg siblings plateau at 28-38 violations |
| S81 | 410 to 440 of 474; service, DSDV and H-starved leaves have no example and wait on one host | 117 timing, 0 proven, at least 30 databases unreachable | Weakest. 195 columns with no deck and an old-era plan; seam merge without a database; die 0.24 mm over the written width |

## 3. Decisions COORD should take now

1. Restore the runtime sync and the merge queue today (232 approvals waiting, exit 4 since 01:17). Name one owner; nothing else merged reaches the hosts until then.
2. Open epyc13 for work under a stated limit (one bulk stream at 100 MB/s or less, canary before each batch), or state when the hold ends. It is the only host with disk and memory.
3. Free disk on epyc8, epyc10, intel3 and epyc14 before the next launch wave: review and apply the epyc8 dry-run list; get the same list for the other three and for the hub. Until then no lane launches on a host marked "NO new launches".
4. End by exact id the superseded `hd_lep0N` job on epyc10 (48 GB) after HEAD-LANE confirms it, and answer QC-HEAD-LANE on gen13.
5. Fix the image state: one digest per die recorded in a table, `ot_image_gate.py` compares image ids, the per-lane tag on epyc8 is replaced by a fleet tag, and the tally gains an image-id column.
6. Rule on pv5b02e93b (cite the lift or the database origin), recount pv67036687 on the lift, and have S81-LANE export t33 and t52 or drop the lifts.
7. Make PUBLISHED-COUNT derivable: KV DRC-fail marks and a `db_gone` mark in the tally; reconcile 62 against 30; add the S81 sweep results; correct "never swept"; show the provisional-waiver line or withdraw the claim.
8. Rule on counted units with real shorts or no database: t74 (19 M5 shorts) and the three S81 signed units that cannot be regenerated. Keep with a mark or withhold; one written line each.
9. Decide the pad-hit rule: one stage-1 gate for old and new databases (750 against 594).
10. Adopt the three clean repairs: order the sign-off re-time for kp4_dchn a62b66e20f2c and he_epc 414277bbb5ae on their own sha, and put the w515 waiver question to the owner in one line.
11. Write the plan MCP row for hd_ctl_n (or say no) so sign-off can take the owner-accepted contract; order the die re-run with the ECO ILM; start the ctl / ctl_nstrip clock-offset measurement.
12. S81 columns: order one current-tool rebuild per column family on the current plan; ask S81-COL-LANE and S81-DIE-BIND-LANE to state in one table which counted columns bind on the current tree. Stop further work on plan_h2_2249 binds.
13. Record the S81 working width (34.24 mm in q6c) with the owner and the outline changes still queued; get a size line from S81-DIE-LANE, QC-DIE-LANE and HEAD-DIE-LANE.
14. Give S81-DIE-BIND-LANE the plan rows to produce (rs__t1_rs 552.96 with its own east shift, rs__t2_att 1857.6) so the service kits can start; stage the q6c tree and bind on a second host.
15. Give each of the 12 Codex-only units a production recipient or mark it "trial only"; cap arms at one production job plus one trial per unit while any host admits 0 GB.
16. Relaunch or close the 52 dead units: one owner line per unit with the next physical action; the 18 with no error line first.
17. Check the 13 silent lanes; close the ones that are done; require one line per hour from the F lanes.
18. Narrow the UNSIGNABLE watchdog to jobs past routing, and make it report a failed cancel as failed.
19. Remove the remaining pause logic (DIE-QC trigger, the paused containers on intel3) and the "pause never kill" line; put the 2x-thread-cap question to the owner.
20. Stop the unchanged hourly writers (639/495, CBC-RULES, SIGNED-DRC-SWEEP2 until it has new rows, DIE-ASSEMBLY WATCH) and move FLEET lines out of COORD.md; redirect watchdog notices from dead lane names to the live owners.
21. Paste the per-unit next actions to OPS-LANE so BLOCKERS and GAP stop carrying 12-12 text; delete or rewrite the stale die rows.
22. Fix the Codex review launcher (`--skip-git-repo-check` or a trusted directory, writable output) and confirm R58-codex.md is non-empty.
23. Get the owner's date for S81 + KV sign-off in writing. On today's evidence it is not reachable by Dec 31 on any strict basis.
24. Measure delivery daily per die and gate: new current-stack routes, new timing passes, new same-sha DRC zeros, repaired failures adopted. SIGNED-DAILY.tsv has no row for 12-12 or 12-13.

## 4. Limits of this review

EXTRACTED only from the files and hub commands named. I opened no database, ran no tool and looked at no docker state. Lane silence is from file times; a lane may work without posting. "No receipt" means none in the packet or the hub files I read. The earlyoom figures are sums of the watcher's kill column. Item 4 may have an explanation outside the packet (a distinct, non-Codex database). Item 7 may be a timing gap between the commit and the 03:42 run. Item 60 is an inference from two bind failures and the era-tree checkout; no lane states which plan each counted column was built on. Agent token use is in no file. REVIEW-R56 files were not re-read; R56 items are covered only as far as R57 carried them.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
