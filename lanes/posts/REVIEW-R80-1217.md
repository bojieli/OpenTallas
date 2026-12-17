# REVIEW R80 - 2026-12-17 (COORD assembled two independent read-only reviews)

Fable review first, Codex review second, both verbatim so claims keep their EXTRACTED/ESTIMATE labels; COORD assignments last.

---- PART 1: FABLE ----
# REVIEW R80 — independent Fable review, 2026-12-16 21:55 PST (12-17 05:55 UTC)

Read-only. Nothing was stopped, merged, pushed or edited. Files written: this report and one scratch script (`/tmp/r80fable/rates.py`). Bundle files are cited by name; reads from `ssh intel2` between 21:54 and 22:00 PST are marked LIVE. Every number is EXTRACTED (with its file) or ESTIMATE (my inference). Lanes are the names in OWNER-RULES-1206.md, with the live successor in brackets.

R79 was written 2.8 hours before this review. Since then: routed 816 to 818, signed 412 to 413.

## 0. Required rate against achieved rate

Time left: 15.1 days to 12-31 24:00 PST (14.1 if the deadline is the start of Dec 31).

| Deliverable | Remaining | Need per day | Achieved | Source |
|---|---:|---:|---|---|
| Stage 1, four dies | 60 of 878 (S81 48, KV 12) | **4.0** | 7 days: +202 (616 to 818) = 29/day. Last 2.9 days: +38 = 13/day, of which S81 +6 | EXTRACTED `STAGE1-SUMMARY.txt`; LIVE `STAGE1-SERIES.tsv` end-of-day rows |
| Same, plus 6 old-stack reroutes | 66 | 4.4 | 0 reroutes since 12-14; no job | EXTRACTED `PUBLISHED-COUNT.txt`; LIVE `MARKS-TO-CLEAR-PROGRESS.tsv` |
| S81 | 48 | **3.2** | last 2.9 days: 2.1/day | LIVE `STAGE1-SERIES.tsv` |
| S81 dsdv_slice | 16 | 1.06 | **0 gains in 7 days** | EXTRACTED `rates.py` over `COUNT-CHANGES.tsv` |
| S81 svc | 19 | 1.26 | net +4 in 7 days; net 0 in the last 3 (+6/-7, +12/-11, 0) | same |
| S81 columns | 8 | 0.53 | +4/-1 on 12-16; 7 of 8 have no job and a dead owner | same; `GAP-UNITS.tsv`; LIVE `DEAD-LANES.tsv` |
| S81 leaves | 5 | 0.33 | +3 on 12-16 | same |
| KV | 12 | 0.80 | +10 on 12-16 | same |
| HEAD + QC signed, timing credit | 21 (206 of 227) | **1.4** | 7 days: +26, but only **3 by a new run or database (0.43/day)**; the rest are lifts and swaps. From 12-08 10:05 the net is 209 to 206 = -3 | LIVE `SIGNED-DAILY.tsv`, `STAGE1-SERIES.tsv` |
| HEAD + QC with no fresh real DRC marker | 166 (61 of 227) | **11.0** | R77 70, R78 60, R79 60, now 61: -9 in 14.6 h | EXTRACTED `PUBLISHED-COUNT.txt` three-number table; R77 to R79 posts |
| HEAD + QC DRC proven | 174 (53 of 227) | **11.5** | 53, 53, 53: **zero** since R78; newest sweep result is 8.4 h old | same; `SIGNED-DRC-SWEEP2.md` 21:53 |

Reading (ESTIMATE):

- **Stage 1 ends near 843 of 878 unless dsdv_slice and svc unlock by about 12-21.** KV, columns and leaves (25 units) can finish at current rates. The other 35 are in two families with no net gain in 3 to 7 days.
- **HEAD/QC sign-off under the 12-03 definition is not on a track that reaches Dec 31.** The need is 11 clean units a day and the proven count has not moved in three reviews. Even on timing credit alone, real new databases arrive at a third of the needed rate.
- The best lead in the whole bundle is one arm: dsdv `c1x_t6` reached a GRT final total of **17** (was 24,868), then stopped on GRT-0116. It is confounded (item C1 below) and still needs a detail route.

## 1. Count integrity

| # | Problem | Label and source | Lane and next action |
|---|---|---|---|
| I1 | **Both units counted since R79 are NOT-SCANNED**, as are the four from R79 I1 and `kv3_pc_v1__cl7f648944__r8f64f1de3`. Unscanned is now 87 (was 84). `PIN-SCAN-WANTED.tsv` says exports are "not taken in until a pins-only scan ... is in the sweep results", and its 16 rows list none of these seven. The intake gate does not gate. | EXTRACTED LIVE `STAGE1-EVIDENCE-SCANS.tsv`, `PIN-SCAN-WANTED.tsv` 21:40 | STACK-TOOLS: find why these shas bypass the wanted list. KV-PC, KV: scan the seven through the sweep queue. |
| I2 | A pins-only scan of `c7d74a9a3e86` exists (shorts 0), run on an audit copy, and the table still reads NOT-SCANNED. Results produced outside the sweep files do not bind. | EXTRACTED `COUNT-AUDIT-FOLLOWUP-1217.md`; LIVE scan table | KV-PC [KV-PV-REBUILD]: re-run through the sweep channel or ingest the result. |
| I3 | **A merged PR silently removed 4 routed and 5 signed units for an hour** (19:05 to 20:05). #88 made the S81 plan read its inputs from git; four pins files were never committed and one was a stale copy. `COUNT-CHANGES.tsv` has **no row** for the four (0 matches for `attn_tr_x`), and the fifth reads "reason not recorded", then "hold or exclusion lifted", which is not what happened. | EXTRACTED LIVE `COUNT-AUDIT-P0-1217.md`, `COUNT-AUDIT-BKSEL-1217.md`, `STAGE1-SERIES.tsv`; bundle `COUNT-CHANGES.tsv` | COORD [COUNT-AUDIT]: merge #156; add the byte-equality test of committed core_pins against the wave source. Rates computed from `COUNT-CHANGES.tsv` alone are incomplete. |
| I4 | QC signed still differs between the two official files: `TYPE-STATUS.tsv` 113 + 69 = 182, `PUBLISHED-COUNT.txt` 177. Fourth review running. PRs #141 and #155 are open. | EXTRACTED both files; LIVE `gh pr list` | SIGN-QC-HEAD; COORD: review and merge #155. |
| I5 | 19 counted databases have no measured top layer (S81 14, KV 4, QC 1), so "old stack 6" is a count over the measured subset only. | EXTRACTED LIVE join of `STAGE1-TALLY.tsv` with `LAYERS-MEASURED.tsv` | STACK-TOOLS: measure the 19. |
| I6 | 363 counted databases have M8 as top signal layer (S81 232, QC 100, HEAD 21, KV 10). R79 I15 asked whether the 12-17 layer rule owes them a reroute. No answer is recorded, and the rule itself is not in `OWNER-RULES-1206.md`. If owed, the remainder is not 60. | EXTRACTED same join; `OWNER-RULES-1206.md` mtime 12-13 | COORD: put the question to the owner in one line. |
| I7 | The 05:08Z sweep did delete a counted database copy (`kv3_hg_v1p3__r838481cd7`, 6.55 GB) and a same-size replica of counted `cbf_q00_s2`. The bytes survive elsewhere: intel2 sha-verified, intel3 size only. The brief's "none counted" is true of the bytes, not of the copies. | EXTRACTED `COUNT-AUDIT-FOLLOWUP-1217.md` | COORD [COUNT-AUDIT]: hash the intel3 `cbf_q00_s2` copy. |
| I8 | The INDEX paths for counted records (`/home/ubuntu/signed-export-1114`, `/archive/opentallas-signed-1114`) do not exist on intel2. Counted `t74` `bd961f957426` is not at its recorded epyc9 path. 30 signed S81 units have no database. | EXTRACTED same post; `PUBLISHED-COUNT.txt` | SIGN-S81; COORD [COUNT-AUDIT]: finish the t74 search; state per unit where the counted bytes live. |
| I9 | `kv3_pc__cl5a95b461__r882954158` is counted on a fourth-generation stage-2 ECO output. Its clock-pin PASS covers "3/3 pcf instances"; the 12-08 hold also named `qkd_kvs_pcc ft_ck_i_1`. Whether the check covers pcc: NOT VERIFIED. | EXTRACTED LIVE `PCCLK-CHECK.tsv`, `COUNT-DO-NOT-COUNT.tsv` | KV-PC: state the pcc result or run it. |
| I10 | Three counted units carry SHORT markers a post-witness tool did not clear (`qkd_ahub` 38, `cbn_q00__cl622f65d2` 1, `col_h9_r0_p2 ... pva4376595` 1). The 12-01 rule says physical markers block. No ruling. | EXTRACTED `COUNT-AUDIT-FOLLOWUP-1217.md` | COORD: rule. KV, QC, S81-COLUMNS: repair. |
| I11 | `slw_st_a_v2__clf4365a62` carries a stale "1304 markers incl. SHORT" label; the fresh run reads 118 spacing markers (56 physical, 62 same-pin). The same-pin spacing class is not covered by the SHORT waiver. | EXTRACTED `SIGN-QC-HEAD-R2.md` | COORD: relabel; owner question on same-pin spacing. |
| I12 | Viewability is still frozen: explorer "searched 12-10 19:25", awaiting pack 305 to 306. `explorer2-refresh.service` is failed on epyc8. | EXTRACTED `PUBLISHED-COUNT.txt`, `UNIT-FAIL.md`. That the failed unit is the cause is ESTIMATE. | FLEET: restart path for the refresh; merge #157. |
| I13 | Marks keep growing: die-obligation 348 (baseline 46, "NO JOB"), layout-to-replace 206, router DRC 64, merged-deck-fail-spacing 28 "no owner", slot-fit 18 "no job", PRL 37, old-stack 6 "NO RUNNING JOB". | EXTRACTED LIVE `MARKS-TO-CLEAR-PROGRESS.tsv` | DIE-QC; S81-COLUMNS; KV: one owner per class or an owner ruling that they stand on Dec 31. |
| I14 | `kv3_pc_v1 ... r8f64f1de3` has 56 real candidates; 36 are one net against a macro OBS that is a 48 nm halo of the pin's own wire (abstract artifact from `kvpc_exact_m45.py`). Mark and fix are undecided. | EXTRACTED `COUNT-AUDIT-FOLLOWUP-1217.md` | KV-PC: apply the #165 halo rule to the view and re-check. |

## 2. Checks that can pass without looking

| # | Check | Why it cannot fail, or cannot see | Label and source | Lane and next action |
|---|---|---|---|---|
| C1 | dsdv t6 "M9 24,868 to M11 17" | The arms differed in `PLACE_DENSITY` (0.5 against 0.2) as well as layer. The corrective arms A and B still differ in rt pin (31f6dcb69f36, 616c1b24dd8a), host and FF liberty bytes. | EXTRACTED `S81-DSDV-PREFLOOR.md` 05:35 and 05:50 UTC | S81-DSDV [S81-DSDV-PREFLOOR]: score A and B only against a same-tool control; md5 the kit-local scripts first. |
| C2 | Any A/B between kits of different generation dates | Kits carry their own tool copies; 37 files differed between A' and arm (a). Runner and env parity checks do not see them. | EXTRACTED `S81-DSDV-XSTREET.md` 21:24 | STACK-TOOLS: merge #170 after review; make the md5 list part of every pre-registration. |
| C3 | A daemon rewrites kit inputs | `funcdefects-ffexact` on epyc8 swaps FF libs every 30 s in every unsigned kit on the host. It re-swapped after each restore and its swap discarded a `lepe_nh_mus` checkpoint. It belongs to no live lane. | EXTRACTED `S81-DSDV-PREFLOOR.md` 05:50 UTC | FLEET: name an owner; make it per-kit opt-in. |
| C4 | PR #172 M9-FAIL citation | The cite is not bound to the M9 kit's own failed run: path traversal, an old run in the same log, a kit that is really M8, a comment line and a forged TSV are all accepted. Five mutants survive. | EXTRACTED `PR-REVIEW-172-1217.md` | STACK-TOOLS [S81-DSDV-PREFLOOR]: fix R1 before any row is written. |
| C5 | M10-M11 exception list | **Nine M11 arms are running** (t6 m11b and m11d02, t3.m11, t4 m11a/m11b, t1_m11, t9_m11, lepw_mus m11, pvso_entry arm L). The list was last written 12-10 and has 0 arm rows. | EXTRACTED lane posts; LIVE file mtime and `grep -c arm` | COORD: no M11 result is countable until #172 merges; say so to the nine arms. |
| C6 | Sweep recent-write guard | The interim ctime guard protects a copied tree for 15 minutes; the sweep is hourly. PR #175 turns two existing tests red, and `OT_GUARD_RECENT_CTIME=0` disables it with no trace. | EXTRACTED `PR-REVIEW-175-1217.md` | FLEET: a lease written by the copy tooling, or a 60 to 120 minute window. |
| C7 | Keep markers | A marker reading "expires 12-31" is honoured to mtime + 48 h. All markers are void under 20 GB free in the guard, yet the production sweep fork reads them with no floor: two tools, two semantics. | EXTRACTED `DISK-EPYC10.md` | FLEET: one rule; refuse a marker longer than the cap at write time. |
| C8 | Counted-database delete guard | It runs in WARN mode with a nearly empty sha cache, so `ot-delete` never refuses a counted `6_final.odb`. | EXTRACTED `DISK-EPYC10.md` defect 5 | FLEET: warm the cache, switch to REFUSE (new lane 1). |
| C9 | Production sweep is not the repo's | `ot-sweep` runs from `~/tools-patched/fleet-sweepguard-1214` on all eight hosts. A PR against main changes nothing live, and it writes no delete manifest. | EXTRACTED `DISK-EPYC10.md` | FLEET: port, promote, repoint, verify. |
| C10 | Resumed kits carry old verdict files | A copied kit kept the previous M8 run's `congestion-10.rpt`; SMELL scored the new run on it. The quarantine anchors on synth time, which a resume reuses. | EXTRACTED `S81-OVFSTOP-10.md` | STACK-TOOLS: anchor on the run's start epoch. |
| C11 | `OT_GRT_RESID_REFUSE` total | It is the capped marker sum (t10: 68,380 against a true 709,605). The gate is right only while the allowance stays under 10,000. | EXTRACTED `S81-OVFSTOP-10.md` | STACK-TOOLS: read the GRT-0096 table total. |
| C12 | Stale false-zero classes | Eight dead units still read `cong_class:NOT-CONGESTED fix:none` beside capped sums of 22,000 to 140,000. R79 C15, unchanged. | EXTRACTED `GAP-UNITS.tsv` | STACK-TOOLS; COORD [GAP-AUDIT]: re-run the classifier. |
| C13 | Die-bay legalizer | Legalizer and checker disagree by one site at a die-bay east edge. 288 bays in that type; every kit with bays is exposed. The fix in use is a kit-local nudge. | EXTRACTED `S81-DSDV-XSTREET.md` 19:37 | STACK-TOOLS [DPL-HANG]: tool PR. |
| C14 | NOPROG watchdog | The table says the watchdog stops NO-PROGRESS jobs; three have been NO-PROGRESS for 19 to 27 h. R79 C14, unchanged. | EXTRACTED `NOPROG-FIX-1115.md` 21:52 | FLEET-TRIAGE: correct the text or the watchdog. |
| C15 | PLACE-S81-LEAF watch | Still prints "OT layer overflow final: total ]" with no value. R79 C7, unchanged. | EXTRACTED `PLACE-S81-LEAF.md` 21:44 | PLACE-S81-LEAF. |
| C16 | DIE-ASSEMBLY watch | `newestlog_age_s` is an epoch (1797485727). R79 C8, unchanged. | EXTRACTED `DIE-ASSEMBLY.md` | DIE-ASSEMBLY. |
| C17 | SIGNED-DRC-SWEEP2 | "HOURLY"; newest result 13:30; HEAD to-run 27, done 29. R79 C9, worse (8.4 h). | EXTRACTED | SIGN-QC-HEAD: say why no result has landed since 13:30. |
| C18 | 2x thread cap | FLEET table reads "? / ?" on every host. `HOST-CAPACITY.txt` shows epyc7 at 420 declared threads against a cap of 192, load 145/96. epyc9 reads UNKNOWN. | EXTRACTED `FLEET-OPS-R.md`; LIVE `HOST-CAPACITY.txt` 21:37 | FLEET: spread launches off epyc7. |
| C19 | Scheduler against floor | `HOST-CAPACITY.txt` says "NO new launches" on epyc14 and, on its last line, "ot-run: next 16-thread 32 GB job -> epyc14". | EXTRACTED LIVE | FLEET. |
| C20 | "Pause" still advertised | FLEET alerts at 18:59 and 19:29 name a container as "Auto-held (pause, not kill)". Paused reads 0 at 21:20 and 21:37; whether it was frozen at 19:00 is NOT VERIFIED. `HOST-CAPACITY.txt` still prints "pause never kill". | EXTRACTED `COORD.md`, `BLOCKERS.tsv` | FLEET: remove the hold path and the text (owner 12-13). |
| C21 | rt promotion gate | One promotion failed on `test_row_gate_cow.py::test_mount_private_lower` and passed a minute later on the same commit. | EXTRACTED `FLEET-OPS-R.md` 20:45 | STACK-TOOLS: fix the flaky test. |
| C22 | Lane liveness | `S81-SVC-DSDV-LANE` is in both `DEAD-LANES.tsv` and `LIVE-LANES.tsv`. Cron writers count as live lanes. | EXTRACTED LIVE | COORD. |
| C23 | Post timestamps | `S81-SVC-OWNER-1217.md` and `SIGN-QC-HEAD-R2.md` carry entries stamped 06:10 to 06:50 UTC, written before 05:52 UTC. One cites epoch 1797486637 (05:50:37) under "06:35 UTC". Incident ordering from these posts is unreliable. | EXTRACTED post text and mtimes; `date -u` | S81-SVC; SIGN-QC-HEAD: stamp from the clock. |
| C24 | CBC-RULES hourly | Posts "CBC-FALLBACK unsigned none" every hour, copied to four dead lanes. Whether it can report anything else: NOT VERIFIED. | EXTRACTED `CBC-RULES-1119.md` | COORD: prove it red once or retire it. |
| C25 | PRs #104, #100, #106 | Open since 12-16 13:5x. R79 C21 stands. | EXTRACTED LIVE `gh pr list` | STACK-TOOLS. |

## 3. Wrong tracks and wasted capacity

| # | Problem | Label and source | Lane and next action |
|---|---|---|---|
| W1 | The dsdv t4 XOUT relay arm is pre-registered to leave the GRT total within 15% of a control that is predicted to fail the 1,000 gate. It measures an advisory quantity and cannot yield a routed t4. | EXTRACTED `S81-DSDV-OUTLINE.md` | S81-DSDV: keep it as measurement; do not hold the family on it. |
| W2 | svc_hi `pvso_entry__t1` arm G (+423 um) cannot be seated: the slot is flush-top, and seating needs a die-level push of about 16 partitions. The lane calls it "not countable". | EXTRACTED `S81-SVC-OWNER-1217.md` | S81-SVC; DIE-S81-KV: decide now whether a die re-plan is on the table. |
| W3 | Ten of fifteen svc_hi slots are flush-top. The lane's own table says the attn hcore (OBS M1 to M5) separates routed from failed types. If so, growth serves at most the five slots with a gap, and the lever for the rest is the hcore re-harden (arm B), which has no owner and invalidates a counted unit. | EXTRACTED same post. The inference is ESTIMATE. | S81-SVC: start arm B design in parallel with the t4_att growth pair. |
| W4 | Four M8 column re-runs at M9 are registered as "nothing countable". Meanwhile 7 of the 8 open columns have no job, and their owner S81-COL-LANE is dead. | EXTRACTED LIVE `M9-COLUMN-EXPERIMENT-1217.md`, `DEAD-LANES.tsv`; `GAP-UNITS.tsv` | S81-COLUMNS [RELAUNCH-ALL-M9]: take the eight open columns first. |
| W5 | M8 kits still running in place cannot be admitted to route: the layer preflight now refuses an effective M8 ceiling. Affected: svc_lo `rs__t1` (epyc10, 49 h), `rs__t7` (epyc10, 48 h), svc_hi `rs__t1` (DPL-HANG), `kv3_hub_C` on epyc7. | EXTRACTED `S81-SVC-OWNER-1217.md` census; `KV-LEAF-RTL.md` 05:33 UTC. That each will be refused is ESTIMATE. | S81-SVC; KV [KV-HUBC]: convert with `m9apply.py` or record a reason. |
| W6 | Three jobs sit in the DPL diamond-search hang (two on epyc7 for 19 h; `kv3_hub_C` 3.3 h). Both `pvso_entry__t1` arms have just entered the same stage uncapped. | EXTRACTED `NOPROG-FIX-1115.md`, `GAP-UNITS.tsv`, `S81-SVC-OWNER-1217.md` | STACK-TOOLS [DPL-HANG]: post the cap result; apply it to both arms. |
| W7 | AUTO-CLOSE keeps running stage-2 loops whose own verdict is "register stage needed" (`kv3_pc_v1` 8,508 failing ends; S81 leaf `t3` 14,699). They run on epyc9, the host nearest to full, where the QC sign-off inputs live. | EXTRACTED `AUTO-CLOSE.md` 21:52 | AUTO-CLOSE2: route those to RTL; move S81 and KV stage 2 off epyc9. |
| W8 | SIGN-QC-HEAD-R2 has spent about 1.5 days on one HEAD unit (`hd_lep0N_w`); its clock ECO adds DRC 61 and 8 shorts to a clean base. 145 signed HEAD and QC units carry real markers and repeat by family. | EXTRACTED `SIGN-QC-HEAD-R2.md`, `PUBLISHED-COUNT.txt` | SIGN-QC-HEAD: split the per-family QC marker repair from the lep0N work. |
| W9 | 32 of 60 open units have no job and no queue client (S81 30, KV 2). | EXTRACTED `GAP-UNITS.tsv` 21:20 | COORD: hourly push. |
| W10 | Memory, the only admission limit, is about 72% free fleet-wide (5,800 of 8,056 GB). epyc14 is at load 7/96 with 905 GB free, closed by a disk floor. intel2 is at load 9/112 with 940 GB free, labelled "hub: do not launch builds here", which the owner overruled on 12-06. | EXTRACTED LIVE `HOST-CAPACITY.txt`; `OWNER-RULES-1206.md` line 22 | FLEET: clear epyc14 disk; remove the hub line. |
| W11 | Agent and tool churn: 76 PRs merged since 12-16 00:00 PST, 18 since R79 (the brief lists 6 and omits #146 and #152). 40 rt promotions on 12-16, 6 between 21:19 and 21:46. A private spec's driver re-executed from a new rt mid-launch and refused a kit. | EXTRACTED LIVE `gh pr list`, `rt/history.log`; `S81-LEAF-OVF.md` | COORD: batch promotions; `--pin-flow-refresh` by default. |
| W12 | Eleven reviews in 33 hours; this one covers +2 routed and +1 signed. Most R79 items had under three hours to move. | EXTRACTED post mtimes | COORD: review on change, not on the clock. |
| W13 | Watchers 274 to 286 h old from dead lanes still run. | EXTRACTED `ORPHAN-WATCH.md` | FLEET. |
| W14 | The workstation shared tmp holds a 49 GB `wt-bandseat` tree; root filled to zero twice on 12-16. | EXTRACTED `S81-OVFSTOP-10.md`, `DISK-EPYC10.md` | COORD: find its owner. |

## 4. Stuck, duplicate, ownerless, conflicting

| # | Problem | Label and source | Lane and next action |
|---|---|---|---|
| S1 | **The two lanes that carry the 11/day need have never posted.** HEAD-DRC-REPAIR and QC-DRC-REPAIR2 have no post and no evidence directory; `QC-DRC-REPAIR.md` was last written 12-14. FLEET-FIX and LAYER-DEFAULT have none either. R79 S2, unchanged. | EXTRACTED LIVE hub `posts/` and `evidence/` listings | SIGN-QC-HEAD; COORD: first post within the hour, with units, marker classes and jobs. |
| S2 | QC fresh DRC: 130 units, 1,405 real markers. Same-net EOL fill is closed as a lever; about 920 two-net EOL markers wait on PR #169; the remaining roughly 485 have no named mover. The `slw_st_a_v2` class has a candidate fix "not tried". | EXTRACTED `BRIEF.md` (not re-measured), `SIGN-QC-HEAD-R2.md` | QC [QC-DRC-REPAIR2]: class table with one owner per class. |
| S3 | BLOCKERS rows with fix_running "no" and a dead or absent owner: KV clock tap reach (NEEDS-LIVE-OWNER); die short scan on a merged database (taken 12-11, not started); abstract-against-real compare (same); leaf t15 pad hits (not queued since 12-11); `col_h9_r1 ... pv88891f20` (S81-COL-LANE, dead); `dsdv_slice_c1x_C__t9` (S81-DSDV-REBUILD, dead); the 10-unit bucket of S81-SVC-DSDV-LANE (dead agent a4379739a43c9dda5). | EXTRACTED `BLOCKERS.tsv`; LIVE `DEAD-LANES.tsv` | COORD: re-point to S81-SVC [S81-SVC-OWNER], S81-DSDV [S81-OVFSTOP-10], S81-COLUMNS [RELAUNCH-ALL-M9]; DIE-QC and DIE-ASSEMBLY for the two die rows. |
| S4 | Rows whose owner lane is dead while the row says "yes": HEAD-LEP0N-ARMS (HEAD-LEP0N and HEAD-FIX dead; 12-11 job ids); S81 die route and END-TO-END (DIE-S81-KV dead; "inputs copying" since 12-12); seven RECORD-BOUND columns (S81-COL-LANE dead). | same | COORD [GAP-AUDIT]: rewrite `die_rows.tsv`. |
| S5 | Rows contradicted by their own probe: `svc_hi rs__t5` NEVER-STARTED (running on epyc13); `rs__t4_att` and `pvso_entry__t2_rs` QUEUED (running); `kv3_hub_C` "no job running until the bind lands" (two jobs); `rs__t5_att` RUNNING-IN-GRT (a what-if copy marked never-count); KV-PLAN-FORK resolved 12-11 and still listed. | EXTRACTED `BLOCKERS.tsv`, `S81-SVC-OWNER-1217.md` re-point list | COORD [GAP-AUDIT]: exclude what-if kits; apply the re-point list. |
| S6 | Tally blocker text is stale on 38 open units ("S81DISP-B-BUILDING", "S81DISP-DSDV-BUILDING", "CODEX-STOPPED ..."). R79 C17, unchanged. Seven production jobs are labelled "COREGDS-PACK". | EXTRACTED `GAP-UNITS.tsv` | COORD. |
| S7 | Duplicate jobs on one unit: `kv3_hub_C` x2, `kv3_pv_v4n` x2, `dsdv c1x_t1` x2, `c1x_t4` x2 (plus the XOUT pair), `lepw_mus` x2, `svc_lo rs__t3` x2, `rs__t5` x2, `pvso_entry__t1` x2. Most are registered arm and control pairs; `rs__t3` and `hub_C` include a hung job. | EXTRACTED `GAP-UNITS.tsv` | S81-SVC; KV: confirm each pair. |
| S8 | A lane launched `c1x_t5` on a unit assigned elsewhere because no ledger column names S81-OVFSTOP-10 as owner of nine of its ten units. | EXTRACTED `S81-OVFSTOP-10.md` | COORD: write the owner rows. |
| S9 | dsdv kits descend from Nov-12 sources: `c1x_t6` has 44 of 47 macros off the plan of record; t3, t4 and `lepe_nh_mus` are 51.84 um under the counter's outline and would count as OUTLINE MISMATCH if routed. The S81 plan's latency package has 882 stale values, unowned. | EXTRACTED `S81-DSDV-PREFLOOR.md` 16:10 to 17:20 UTC | PLACE-S81-DSDV: regenerate from the plan (plan-regen rule). DIE-S81-KV: the latency package. |
| S10 | `ot_s81sl_kv_leaf__t2`: three run-item units ended between 05:26 and 05:31 UTC on layer and stack13 gates; next step is a rebuild. | EXTRACTED `KV-LEAF-RTL.md` | S81-BLOCKS [KV-LEAF-RTL]. |
| S11 | KV pair image: 8 of 8 request keys fail (90 relay stages on 8 lanes). Parked by COORD; two counted units stay unsigned behind it; `kv3_hg_v3` builds on a private bind. Main carries HXK 19 while the bound die wants 15, with no live owner. | EXTRACTED `KV-PAIRIMAGE-1217.md` | KV: record the park as an owner-visible decision. |
| S12 | HEAD and QC die level unchanged: DIE-QC "exported 2004 tiles" all day; DIE-ASSEMBLY T4 stalled. R79 S10. | EXTRACTED `DIE-QC.md`, `DIE-ASSEMBLY.md` | DIE-QC; DIE-ASSEMBLY. |
| S13 | `OWNER-RULES-1206.md` ends 12-13 and `MILESTONES.md` 12-06. The 12-14 answers, the 12-16 AUTO-GEOM ruling and the 12-17 layer rule are absent; the roster names lanes that are dead. R79 S9, unchanged. | EXTRACTED LIVE mtimes | COORD. |
| S14 | PR state: #171, #172, #175 changes requested; #169, #170, #176 and #155 to #158 awaiting review. Three of them gate work in progress (#169 QC EOL, #172 the M11 arms, #175 the sweep). | EXTRACTED LIVE `gh pr list`; `BRIEF.md` | STACK-TOOLS; FLEET: these three first. |

## 5. Previous review items

| R79 item | State now | Source |
|---|---|---|
| I1 three KV exports counted unscanned | Not done; two more added (I1 above) | EXTRACTED LIVE |
| I2 DRC fail to unknown by unbinding | Parked by COORD: databases are off-fleet | EXTRACTED `COUNT-AUDIT-FOLLOWUP-1217.md` |
| I3 pc_v1 | Partly done: classified (halo artifact), still NOT-SCANNED in the table | EXTRACTED |
| I4 three columns net1454 | **Done**: all three CLEAN; merged deck still not run | EXTRACTED |
| I7 `macro_ride` ridden-kit list | No list found; NOT VERIFIED | - |
| I8 counted child views with no live copy | NOT VERIFIED this round | - |
| I9 QC 182 against 176 | Not done (now 182 against 177) | EXTRACTED |
| I10 viewability | Not done (I12 above) | EXTRACTED |
| I12 new merged-DRC HOLD rows | Partly done (I10, I11 above) | EXTRACTED |
| I13 840 open pins on the `hd_lep0N_w` base | No ruling found | EXTRACTED (absence) |
| I14 marks growing | Worse | EXTRACTED LIVE |
| I15 M8 counted units | Not answered (I6 above) | EXTRACTED |
| C3 `UNIT-FAIL` reads ok | Changed: now lists intel2 `ot-autoclean` and epyc8 `explorer2-refresh` | EXTRACTED `UNIT-FAIL.md`; LIVE `systemctl` |
| C7, C8, C9, C14, C15, C17, C19 | Unchanged | EXTRACTED |
| C11, S1 PR #146 | Merged; it now refuses M8 kits at preflight. Its effect on HEAD/QC ECO kits: NOT VERIFIED | LIVE `gh`; `KV-LEAF-RTL.md` |
| W1 dsdv waits on a gate | Changed: nine M11 arms and a density arm run | EXTRACTED |
| W2 svc_hi arms | Unchanged, now with a competent owner | EXTRACTED |
| W3 six open columns with no job | Worse: seven | EXTRACTED |
| W4 hub_C at M8 | Unchanged, now silent 3.3 h | EXTRACTED |
| W5 svc_lo diverging arms | Partly: some stopped by exact unit; two hung jobs remain | EXTRACTED |
| W7 fleet a third used | About half by load; epyc8 recovered to 428 GB | EXTRACTED |
| S2 lanes with no post | Unchanged for four of six | EXTRACTED LIVE |
| S8 exception rows | Not done; PR #172 open | EXTRACTED LIVE |
| S9 owner rules file | Unchanged | EXTRACTED |
| F1 intel3 heading to floor | Did not happen: 438 GB, falling about 10 GB/h | EXTRACTED `OPS-LANE.md` |
| F3 87 holder services | NOT VERIFIED this round | - |
| New lanes 1 to 3 | COUNT-AUDIT and the svc owner exist and work; holder reclaim and the epyc9 roster: no post found | EXTRACTED LIVE |
| "Track HEAD/QC DRC proofs per day" (R78) | Still published nowhere | EXTRACTED (absence) |

## 6. Disk, memory, safety

| # | Problem | Label and source | Lane and next action |
|---|---|---|---|
| F1 | **Sweep incident 05:08Z.** The hourly sweep deleted two live handoff directories on epyc7. Class: mtime-only recency; restored files look old. Interim guard is on 7 of 8 hosts (which host lacks it: NOT VERIFIED) and covers 15 minutes (C6). Five routed databases went without export. The sweep writes no manifest, so one lane cannot name what it lost. | EXTRACTED `SIGN-QC-HEAD-R2.md`, `BRIEF.md`, `S81-LEAF-OVF.md` | FLEET: manifest on every sweep delete; lease at copy time. |
| F2 | **epyc9 is the weak host.** Free space ran 45 to 59 GB all evening at 100% used; rt promotion skipped it twice (49 GB under the 50 GB minimum), so it ran a different tool tree. Seven live QC sign-off input directories sit there, and markers are void under 20 GB. | EXTRACTED `COORD.md`; LIVE `rt/history.log`; `SIGN-QC-HEAD-R2.md` | FLEET: move S81 and KV stage 2 off epyc9 (W7); SIGN-QC-HEAD: second copy of the seven inputs on epyc7. |
| F3 | epyc14 has been under its 150 GB floor all day (134 to 140 GB) and is idle. | EXTRACTED `COORD.md`, `HOST-CAPACITY.txt` | FLEET; DIE-QC (its tiles are excluded from reclaim). |
| F4 | epyc13: free space falling 122 GB/h at 21:13 (merged-DRC 24 GB/h is the top named writer); a 256 MB sync canary took 47 s at 20:32. It is the host the new dsdv and svc arms were sent to. | EXTRACTED `FLEET-OPS-R.md`, `OPS-LANE.md` | FLEET: watch; the 4.7 h floor estimate is the tool's. |
| F5 | epyc7 is oversubscribed (load 128 to 192 on 96 threads; 213 to 233 GB memory available). | EXTRACTED `FLEET-OPS-R.md` 21:00 to 21:05 | FLEET. |
| F6 | Hub root: 112 GB against the 100 GB rt floor, unchanged. `ot-autoclean.service` is failed on the hub. | EXTRACTED LIVE `df`, `systemctl --user` | FLEET. |
| F7 | Tools move under running kits: a kit can bind, generate and run on three rt trees; `.rt_pin_run.json` travels with `rsync -a`, so a copied kit reports its source's pin. | EXTRACTED `S81-LEAF-OVF.md`, `S81-OVFSTOP-10.md`, `KV-PV-REBUILD.md` | STACK-TOOLS. |
| F8 | `hub_git_sync.sh` still runs `git checkout -- lanes/NOPROG-TABLE.md` hourly in the tree whose banner forbids checkout. | EXTRACTED `COORD.md` 18:55, 19:55 | FLEET. |
| F9 | Killing a driver before cancelling its stage leaves an orphan scope that `ot-run --cancel` can no longer find. | EXTRACTED `S81-DSDV-PREFLOOR.md` | STACK-TOOLS: cancel by unit id. |
| F10 | `/tmp` on the workstation has no delete guard and no manifest. | EXTRACTED `DISK-EPYC10.md` | COORD. |

Memory is not a constraint anywhere (C18, W10).

## 7. Die-size growth risk

- **S81 (EXTRACTED and ESTIMATE).** Width is 34.24 mm against the recorded 34 mm ceiling (R79; no new entry in the rules file; not re-measured). Height is 25.98 mm against 28. The t4_att growth arm uses an existing 129.6 um gap and costs no die height. Any growth of a flush-top svc slot moves the die top by the same amount and breaks 33 abutting seams carrying 51,158 port bits. So if growth is the svc lever, ten svc_hi types need a die re-plan, and the die-plan lane is dead. Lane: DIE-S81-KV (needs a live agent); S81-SVC.
- **KV (EXTRACTED and ESTIMATE).** Last measured 19.08 x 27.04 mm inside 26 x 33 (12-13). Since then pv units count on 2160-wide outlines and hub_C is 4320 wide. Nobody has re-measured. Margins were about 6 mm, so risk is low but unmeasured, and KV may not exceed. `KV-EDGE-DESIGN-1217.md` was not read. Lane: KV; DIE-S81-KV.

## 8. Replication outlook per die (ESTIMATE)

- **S81 (48 open).** dsdv_slice 16: the t6 result (total 17) is the first sign of a route; arms A (M9 at density 0.5) and B (M11 at 0.2) decide whether the lever is density or layers. If density, it replicates as a plan-level knob with no exception. Either way the kits must be regenerated from the plan first (S9). svc 19: five svc_hi types without the hcore are counted; none with it routes at plan outline; nothing replicates until t4_att or arm B gives a number, 6 to 17 h away. Columns 8: replication works; needs an owner. Leaves 5: t2 in rebuild, t7 and t8 with arms, t29 closed negative, t72 nothing.
- **HEAD (0 open, 3 unsigned).** 15 signed units carry real markers; one lane, one unit at a time.
- **QC (0 open, 18 unsigned).** `sle_fw_v3` exported at 21:50 with TT +51.5 and internal hold clean, a likely +1. 130 units fail fresh DRC in repeating families, so one repair recipe per family would replicate; no lane has shown one.
- **KV (12 open).** The pv family is well run: pre-registered M9 arms, first router line at M9 on v1e. hub_C and hub_Wi in GRT or place; hg_v3 in floorplan on a private bind.

## 9. Codex lanes

- EXTRACTED: `run.sh` starts Codex with `-s read-only` while the brief tells it to write `REVIEW-R80-1217.md`. `codex-R80.out` was 0 bytes at 21:57 with a 399 KB `codex.err`; the review text is going to stderr. Third round with the same defect.
- EXTRACTED LIVE: no Codex lane has posted on the hub since 12-14. A `codex-flow-time-shadow` collector still runs there.
- EXTRACTED: the brief understates merges since R79 (6 listed, 18 actual), says "30 newest posts" (49 files) and omits nine hub posts written in the last two hours.
- Lane: COORD: run Codex with a writable output path or capture stdout by design.

## 10. New lanes (only where no mover exists)

1. **Counted-database protection.** Switch the delete guard to REFUSE with a warm sha cache, add a manifest to the sweep, and port the out-of-repo sweep to main (C8, C9, F1, I8). The disk lanes list these as "defects needing a PR" and none owns them.
2. **QC marker repair by family**, if QC-DRC-REPAIR2 does not post within the hour (S1, S2). It is the only path to the 11/day number.

Everything else fits an existing lane. DIE-S81-KV needs a live agent, not a new lane.

## 11. Not verified

- That each of the 818 counted databases exists and is routed. I read nine scan-table rows and two tally rows.
- Hosts other than intel2: all per-host disk, load and service facts come from hub files and lane posts.
- The 87 holder services, counted child views with no live copy, and the `macro_ride` list (R79 F3, I8, I7).
- Whether the 19:00 "auto-held" container was frozen; whether #146 holds any HEAD or QC ECO kit.
- Whether `pc_clk_check` covers the pcc clock pin (I9); whether seam-merge armL still runs.
- The brief's figures for QC fresh DRC (130 units, 1,405 markers, about 920 two-net EOL), the layer census (220 kits below M9), KV P12 overflow 5,470 and the two GRT-clean M9 columns.
- KV die size after the outline changes; S81 width against 34 mm.
- `KV-EDGE-DESIGN-1217.md`, `HOURLY-WRITEUP.md`, `PARK-STALE.tsv`, `AUTOLOOP-DRY.tsv` and most of the 20 MB of cron-written posts were not read.
- The family rates use `COUNT-CHANGES.tsv`, which I3 shows is incomplete; the headline rates use `STAGE1-SERIES.tsv`.

---- PART 2: CODEX ----
**ESTIMATE — HEAD and QC need 11.53 additional units per day with fresh zero-marker DRC evidence on the selected timing-passing database. They achieved zero net improvement on that measure between R78, R79 and R80.** Four-die stage 1 needs **3.97 net route bookings/day**, against **42 gained in the last 24 hours**. S81 accounts for 48 of the 60 remaining routes. The exact achieved rate of full sign-off is unknown because the publication does not join viewability, timing and all known defects on the same selected database. Sources: `lanes/PUBLISHED-COUNT.txt`, `lanes/STAGE1-SUMMARY.txt`, `lanes/COUNT-CHANGES.tsv`, `REVIEW-R79-1217.md`.

**EXTRACTED — Delivery.** I prepared `REVIEW-R80-1217.md`, but the workspace rejected the approval request to create it. The tool returned `approval request failed` with no further reason. The review is reproduced below. I made no programme or process changes.

# OpenTallas independent review R80 · 17 December 2026

## Deadline and achieved rates

**ESTIMATE — COORD.** I used the end of December 31 Pacific as the deadline, leaving 15.097 days from the December 16 21:40 PST publication. Positions and achieved changes below are **EXTRACTED**. Required rates are **ESTIMATE**. Daily gains use the trailing 24 hours of four-die ledger transitions, subtracting losses. Sources: `PUBLISHED-COUNT.txt`, `STAGE1-SUMMARY.txt`, `COUNT-CHANGES.tsv`, `REVIEW-R79-1217.md`.

| Deliverable | Position | Remaining | Required/day | Achieved |
|---|---:|---:|---:|---|
| Four-die stage 1 | 818/878 | 60 | **3.97** | **+42/day**, +18 since midnight |
| S81 stage 1 | 426/474 | 48 | 3.18 | +20/day, zero since R79 publication |
| KV stage 1 | 165/177 | 12 | 0.79 | +21/day, both latest bookings |
| HEAD stage 1 | 32/32 | 0 | 0 | Zero/day |
| QC stage 1 | 195/195 | 0 | 0 | +1/day |
| HEAD timing credit | 29/32 | 3 | 0.20 | Zero/day |
| QC timing credit | 177/195 | 18 | 1.19 | +3/day |
| HEAD + QC timing credit | 206/227 | 21 | **1.39** | +3/day, +1 since R79 publication |
| HEAD + QC timing credit with no fresh FAIL, unknowns included | 61/227 | 166 | 11.00 | +1 since R79 |
| HEAD fresh zero on selected timing DB | 11/32 | 21 | 1.39 | Unchanged since R79 |
| QC fresh zero on selected timing DB | 42/195 | 153 | 10.13 | Unchanged since R79 |
| HEAD + QC fresh zero | 53/227 | 174 | **11.53** | **Unchanged since R78 and R79** |

**EXTRACTED — COORD.** The assertion “signed flat all day” is wrong. R79’s published comparator was 816 routed and 412 signed at 18:41 PST. At 19:40 QC booked `sle_stm_v2__cl55be2264` on `5b4f03799372`. S81 `dsdv_bksel_q` dropped at 19:10 and returned at 20:10 on the same DB. At 21:10 KV booked the PC units ending `r872e39b5a` and `r882954158` on `80948f3e59bd` and `d49ae1f87352`. The publication-to-publication change is **+2 routed, +1 timing credit**. The brief’s approximate 05:00 UTC cutoff gives **+2 routed, zero timing credits** over that shorter interval. QC gained two net timing credits since midnight. Sources: `COUNT-CHANGES.tsv`, `PUBLISHED-COUNT.txt`, `REVIEW-R79-1217.md`, `BRIEF.md`.

**ESTIMATE — S81-DSDV, S81-SVC, S81-COLUMNS, S81-BLOCKS.** The remaining 16 DSDV and 19 service units require 1.06 and 1.26/day respectively. R79 found no DSDV gain over seven days and zero net service gain over three. If all other families finish while these two remain flat, the result is **843/878**. Eight columns and five leaf/widen-bind gaps require another 0.53 and 0.33/day. Including six already-booked old-stack replacements gives 66 units of route work, or 4.37/day. Sources: `STAGE1-SUMMARY.txt`, `COUNT-CHANGES.tsv`, `REVIEW-R79-1217.md`.

## Count integrity and surviving databases

| Label and accountable lane | Finding |
|---|---|
| **EXTRACTED — COORD, STACK-TOOLS** | Run `1216214058-b3209ee3` used the 21:35 counter scan and release `616c1b24dd8a`. The locked writer joins current types and hard-core designs to selected records or same-DB donors, applies holds, clock/slot/outline inputs and exclusions, then joins timing and marks. The publication prints input digests. A change of selection or exclusion can move the count without a new physical route. `PUBLISHED-COUNT.txt`, `STAGE1-SUMMARY.txt`, `COUNT-DO-NOT-COUNT.tsv`, `COUNT-CHANGES.tsv`. |
| **EXTRACTED — COORD, SIGN-QC-HEAD** | Four-die timing credit is 413. HBM adds 94, giving 507 including HBM. R79 extracted 641 any-plan and 506 then-current including HBM. The bundle has no contemporaneous any-plan counter dump to update 641. `TYPE-STATUS.tsv` lists unsigned current units signed on another plan, S81/HEAD/QC/KV 4/2/3/3. QC’s 21:41 type status implies 113+69=182 signed, five above the 177 publication. The selected-record reconciliation remains open. `PUBLISHED-COUNT.txt`, `TYPE-STATUS.tsv`, `REVIEW-R79-1217.md`. |
| **EXTRACTED — COORD, STACK-TOOLS** | All 818 have export-record basis `EVIDENCE`, zero flag-only. There are 62 same-DB donor bookings, zero separate alias credit and zero tile-composed credit. Only 731 have the separate block-pin scan. Pending scans are S81 38, HEAD zero, QC three, KV 46. The summary’s “short scan 0” definition cannot certify those 87. Pins-only coverage also leaves whole-design routed shapes unchecked. `STAGE1-SUMMARY.txt`, `PUBLISHED-COUNT.txt`. |
| **EXTRACTED — COORD, FLEET** | Six old-stack deductions give 812. Only 664 meet the current no-die-pad-hit gate. Explorer resolves 818 names but reports 512 viewable and 306 awaiting pack against a snapshot labelled December 10. Thirty signed S81 rows explicitly have missing DBs. “Zero with no DB to scan” is scoped to flag-only rows. The supplied bundle contains neither the ODBs nor the full selected-record manifest. **The number of current-plan units for which readable matching bytes and detailed routing can independently be demonstrated today is unverified.** `STAGE1-SUMMARY.txt`, `PUBLISHED-COUNT.txt`, `COUNT-AUDIT-FOLLOWUP-1217.md`. |
| **EXTRACTED — SIGN-QC-HEAD, SIGN-S81, SIGN-KV** | Of 413 timing credits, 104 are fresh DRC proven, 118 unknown and 191 fail. Failures split S81/HEAD/QC/KV 5/15/130/41; 73 occur only in sweep files. The 222 retaining unknowns, 401 surviving removal of failed counter sources, 226 unmarked signed and 271 unmarked routed answer different questions. The bound-sweep row is 293 while proven plus fail is 295. The publication uses more than one evidence path. `PUBLISHED-COUNT.txt`, `STAGE1-SUMMARY.txt`. |
| **EXTRACTED — SIGN-KV, COORD** | Three KV units previously moved from FAIL to unknown when the sweep no longer bound to the selected SHA. The follow-up search found empty directories or record JSON. Remeasurement is parked. A better-looking aggregate resulted without a demonstrated repair. `COUNT-AUDIT-FOLLOWUP-1217.md`, `REVIEW-R79-1217.md`. |
| **EXTRACTED — die owners, COORD** | Overlapping marks include 206 layouts to replace, 217 merged-deck rechecks, 64 router-DRC positives, 91 keepout hits, 23 slot mismatches, four unchecked slots, 15 missing die-bay readbacks, two unreadable hold gates, two KV parameter-default units and one non-equivalent S81 hrow. Equivalence pending on 644 is accepted. All 208 counted columns lack a valid deck result; 65 have open pins. Separate holds cover 20 shorted DBs and 105 clock-open DBs. Only 29/878 rows carry an explicit private outline comparison. QC `cbf_q00_s2` is booked on 1235.52 × 2531.52 µm against 1952.64 × 3352.32 µm planned. `STAGE1-SUMMARY.txt`, `PUBLISHED-COUNT.txt`, `OWNER-RULES-1206.md`. |

**EXTRACTED — FLEET, COORD.** The brief’s “five ... without export ... none counted” conflicts with the audit’s three pre-delete records. The audit compared sign-off hashes and recorded DB sizes; the pre-delete log did not record an ODB hash. It does not establish that all five files belonged to the same epyc7 handoff incident. Source: `COUNT-AUDIT-FOLLOWUP-1217.md`, compared with `BRIEF.md`.

| Deleted files | Evidence and disposition |
|---|---|
| **EXTRACTED — KV** · epyc7 `hg3_r838` final and route checkpoint | The final matched the counted record and exact indexed size. An intel2 survivor was rehashed to the counted `3b56dff4343b`. The earlier route checkpoint was uncounted. A counted DB was represented in the deleted directory, and its counted bytes survive. `COUNT-AUDIT-FOLLOWUP-1217.md`. |
| **EXTRACTED — S81-BLOCKS** · epyc13 `arm2_t74` final and route checkpoint | The deleted final `7c81bb5b4618` was indexed but unselected. The selected t74 DB is `bd961f957426`, absent at its recorded epyc9 path. Its 944,928,410-byte index entry and retained JSON do not establish a readable survivor. The two t74 records have different lineages. `COUNT-AUDIT-FOLLOWUP-1217.md`. |
| **EXTRACTED — QC** · epyc14 `cbf_q00_s2` final | The deleted final matched the counted length of 1,977,567,210 bytes. The surviving intel3 path was checked by size only. Byte equality and physical readback remain unverified. `COUNT-AUDIT-FOLLOWUP-1217.md`. |

## Checks that can pass without looking

| Label and accountable lane | Failure and consequence |
|---|---|
| **EXTRACTED — STACK-TOOLS, S81-DSDV** | The congestion classifier treated an unread signal total or a clock-only zero as `NOT-CONGESTED` despite positive directional overflow. R77 recorded 94/364 inconsistent records and attributed 28.8 host-hours to four decisions. A missing refusal line supplies no zero. The decisive observation is the final signal-pass total for the same run. `REVIEW-R77-1216.md`, `REVIEW-R79-1217.md`, `S81-OVFSTOP-10.md`. |
| **EXTRACTED — S81-DSDV** | At t10 the final signal table reads **709,605**. The final capped H/V marker sum and refusal both read **68,380**. At uncapped t9 all three equal **6,410**. Truncating numerator and denominator gives neither an upper nor a lower bound on the share: a published 65% represented 6% of the true total. An earlier 69,715 comparison used a different iteration. `S81-OVFSTOP-10.md`, `S81-DSDV-PREFLOOR.md`. |
| **EXTRACTED — STACK-TOOLS** | A resumed kit can retain old failure markers and congestion reports because quarantine compares their dates with reused synthesis. Mtime ordering can then assign an old iteration to the new run. A fresh log line or old `NEXT_ITERATION` cannot identify the current attempt. `S81-OVFSTOP-10.md`. |
| **EXTRACTED — STACK-TOOLS, S81-COLUMNS, PLACE-S81-LEAF** | The landing scanner emits masters only while they have suspect rectangles. Repair removes its own coverage witness. A pad scan can likewise report zero having examined zero shapes. The needed evidence is an independently enumerated roster, expected/seen counts, and a retained result for the repaired master. `REVIEW-R78-1217.md`, `REVIEW-R79-1217.md`, `BLOCKERS.tsv`. |
| **EXTRACTED — KV, STACK-TOOLS** | `drop_unswept` preferred `checks.short_scan` over the richer top-level copy. A selected KV ECO had 18,817 pin shapes while the older base had genuine shorts. Checking the preferred copy alone can misclassify either. Compare both copies, their coverage and selected SHA. `REVIEW-R78-1217.md`, `REVIEW-R79-1217.md`. |
| **EXTRACTED — AUTO-CLOSE2, HEAD-BLOCK** | FAIL-to-FAIL once accepted an ECO with 46 additional router markers. A pair count can stay constant while overlap on that pair grows. Newer checks catch missing open-pin counts, while pinned closers retain different KEEP behavior. HEAD’s zero-pair clean base still has 840 open signal pins. `SIGN-QC-HEAD-R2.md`, `AUTO-CLOSE.md`, `REVIEW-R79-1217.md`. |
| **EXTRACTED — STACK-TOOLS, FLEET** | The reported 21 inert guards across 14 PRs lack a complete current-head closure ledger. Known false greens include unapplied mutations, skipped fixtures, source-text assertions, changed thresholds, equal sizes concealing different bytes and selecting one job per key before testing for duplicates. A shared check/expected-value implementation can reproduce its own mistake. `BRIEF.md`, `MUTATION-DISCIPLINE-1216.md`, `REVIEW-R78-1217.md`. |
| **ESTIMATE — STACK-TOOLS** | Two reported mechanisms still lack current installed-caller closure receipts: a safety guard and detector sharing the branch that hides the failure, and a module loaded twice by path creating distinct exception classes so the intended handler misses and a permissive fallback admits the job. The discriminating observation is the external caller’s refusal when the production path encounters the injected fault. `BRIEF.md`, `REVIEW-R78-1217.md`, `MUTATION-DISCIPLINE-1216.md`. |
| **EXTRACTED — COORD, FLEET, die integrators** | Other false greens include exit zero with bind errors, newest-spec-only selection, a total-header match with no value, absent log interpreted as epoch-sized age, hourly sweep repeating old results, all-OK service reports conflicting with a prior live read, host-cap OK with no owned caps, zero-space retirement freeing zero, and a merged scan on abstract or unrouted data. Directory holders evade open-file checks. A cron writer or watcher can keep a dead owner looking live. `OWNER-RULES-1206.md`, `BLOCKERS.tsv`, `UNIT-FAIL.md`, `DIE-ASSEMBLY.md`, `FLEET-OPS-R.md`, `REVIEW-R79-1217.md`. |

## PR review and deployment gaps

**EXTRACTED — COORD, STACK-TOOLS.** `BRIEF.md` lists 154, 165, 167, 168, 173 and 174 as merged. `DISK-EPYC10.md` specifically confirms 154 at `8d61543b`. The bundled final independent reviews approve 165, 167, 168 and 173. An approval, a merge, a hub promotion and adoption by an existing kit are four separate observations. A complete merge journal and fleet installation census are absent.

| Label and owner | Outstanding finding |
|---|---|
| **EXTRACTED — STACK-TOOLS** | PR 164’s second round addressed invalid bytes, sweep locking and stage-command scope. Remote append still bypasses the lock; empty time, control characters and oversized rows remain accepted. Admission of stage-2 repairs to counted low-stack kits needs the actual goal and caller. `PR-REVIEW-164-1217.md`. |
| **EXTRACTED — KV-PC** | On PR 165, removing the generator-error check still passed 26 tests, although the review had challenged that condition manually. No regenerated real-ODB dump or selected route/DRC trial was run in the review. `PR-REVIEW-165-1217.md`. |
| **EXTRACTED — KV** | Round two of 171 requests changes. Three neighboring bind tests regress when physical inputs are missing; whitespace-sensitive instance matching can miss valid instances. Earlier 166 approval concerned a different change. `PR-REVIEW-166-1217.md`. |
| **EXTRACTED — KV-PC** | PR 167 retry can commit unrelated unreviewed PASS rows already in the file. The retry test is outside the lock. Inode/latest/SHA coverage is incomplete, old logs can be hand-produced, backups accumulate and invalid UTF-8 can break the reader. `PR-REVIEW-167-1217.md`. |
| **EXTRACTED — STACK-TOOLS** | PR 168 changes ECO-hook detection on noncanonical make assignments. Several staging paths have only regex or ordering tests. Missing pad Tcl can leave persisted obstructions despite the warning. Real leaf performance and compatibility with previously generated guides remain unmeasured. `PR-REVIEW-168-1217.md`. |
| **EXTRACTED — STACK-TOOLS, S81-DSDV** | PR 172’s writer accepts a different kit’s failure, an old failure before a passing rerun, effective M8 labelled M9, a commented table header, or an unauthenticated cancellation row. A parent-directory token can broaden admission to a lane. Removing lock, race re-read, line/table association or layer filtering can leave tests green. The M9 physical failure must bind to this unit’s effective layer and final run. `PR-REVIEW-172-1217.md`. |
| **EXTRACTED — AUTO-CLOSE2** | PR 173’s final review approves remote ceiling propagation after earlier revisions. Some far-side checks run after copying. Remote review used stubs; some guards are source assertions. The HEAD jobs still owed their actual router-line and outcome receipts. `PR-REVIEW-173-1217.md`, `SIGN-QC-HEAD-R2.md`. |
| **EXTRACTED — FLEET** | PR 175 introduces two test failures because `utime` makes supposedly idle fixtures fresh by ctime. A third failure pre-exists. An environment override silently disables ctime, the summary need not disclose it, short-circuiting can miss later keep markers, and hard-link churn can retain unrelated trees. Network/overlay behavior and six other hosts’ checksums were unverified. `PR-REVIEW-175-1217.md`. |
| **EXTRACTED — COORD, STACK-TOOLS, QC** | PRs 155–158 remain count-tooling reviews, 169 gates the two-net EOL repair, 170 is an embedded-tool advisory, 171/172/175 have change requests and 176 supplies a Yosys reproduction. None of these statuses measures a repaired physical unit. `BRIEF.md`, `S81-DSDV-OUTLINE.md`. |

## Wrong tracks, wasted capacity and replication

**EXTRACTED — S81-DSDV, PLACE-S81-DSDV.** The `lepw_mus` overlay uses the wrong macro/reset placement; zero of 47 old positions match. It needs a scoped plan and bind. A′ versus arm (a) differs in 37 embedded tool files plus three generated Tcl templates. Matching runners and environment misses that difference. Cp is registered on original geometry with A′ tools; the old arm (a) is only a cross-reference. The brief reports Ca/Cp building, while the post supplies no completed controlled score. Earlier `macro_ride` interval corruption passes bounds and missing-backup checks. A macro-placement diff also missed 4,578 moved cells in a cell-reseat experiment. A one-cell nudge cleared a legalizer/checker disagreement after relegalization made no movement; the M11 arm consequently differs by hooks as well as layers. Sources: `S81-DSDV-XSTREET.md`, `REVIEW-R79-1217.md`, `BRIEF.md`.

**EXTRACTED — S81-DSDV, STACK-TOOLS.** PREFLOOR t6’s **24,868→17** changed layer and placement density together. A at M9/0.5 and B at M11/0.2 complete the missing geometry/layer comparisons against their respective counterparts. Different RT pins remain. An epyc8-only watcher also replaced four FF libs and invalidated a `lepe_nh_mus` resume checkpoint. TC routing reads TT libs, so a stage-1 impact is unmeasured, while stage-2 results cannot transfer across different corners. The t3 pair has matched density. Separately, DSDV t4’s RTL/control comparison checked 237 embedded files and found only epoch arguments different in two tool files. PR 176’s RTL proof does not establish ring schedule or physical routing. Sources: `S81-DSDV-PREFLOOR.md`, `S81-DSDV-OUTLINE.md`.

**EXTRACTED — S81-SVC, DIE-S81-KV.** R79’s “no service example” is superseded. Five `svc_hi` examples count: four M9 and one M8 with a plan row owed. The service census found no counted `svc_lo`. For `pvso_entry__t1`, L needs a valid M11 exception; G adds 423.36 µm beneath a stacked column and cannot fill the old slot even if it routes. Seating it requires a die-level move affecting about 16 partitions and adjoining seams. The dated successor explicitly took both arms. `t4_att` has a growth arm and control; both report `ROOT_GO_UNPROVEN` despite zero bind errors. `t5_att` GRT is expressly what-if. Changed-input t5 and t2_rs launches supersede earlier “never started” text. Source: `S81-SVC-OWNER-1217.md`.

**EXTRACTED — S81-COLUMNS, S81-BLOCKS, PLACE-S81-LEAF.** The brief reports `pv88891f20` and `pvb22875c0` GRT-clean at M9. A final selected deck against the 29-marker M8 baseline is pending. Only the former has both config and router-line proof for its historical M8 baseline. Layer relief does not by itself repair V4 cuts or M4/M5 spacing. Three other selected columns now pass net1454 refinement on actual same-net pin geometry; their merged decks remain missing or errored. Fourteen-plus seam attempts lacked a passing assembled exemplar, and a tile-only result cannot add a column booking. Leaf t72 had 49,003 overflow with sparse placement. KV-leaf t2 passed `gen_lint`, then effective M8 despite nominal M9 refused preflight. A resume without a placed checkpoint regenerated away the edit; a subsequent watcher reported a missing stack manifest. Sources: `BRIEF.md`, `COUNT-AUDIT-FOLLOWUP-1217.md`, `KV-LEAF-RTL.md`, `BLOCKERS.tsv`, `REVIEW-R79-1217.md`.

**EXTRACTED — KV, KV-PC, PLACE-KV.** The 12 open KV routes divide into nine PV, two dispatch and one area. P12’s reported 5,470 overflow and P11’s pending result do not identify a winner. P11’s own placed-clearance result and P12’s precheck on an earlier placement are distinct. Refreshed reporting tools and stale band rectangles affect hotspot comparisons. The old 2160-wide `hub_C` repair cannot fill the 4320 × 1036.8 µm slot. `hub_Wi` has staged-child-view risk, `v3e` lost its kit, `v4ne` is dead and `v5n` has a routed DB without qualifying export. `hg_v3` is in floorplan. All eight populated pair-image request groups have mismatched tag/valid arrival, the first at 67/78. The parked image leaves two parameter-default units ineligible for signing until rebuilt. Sources: `STAGE1-SUMMARY.txt`, `BLOCKERS.tsv`, `KV-PAIRIMAGE-1217.md`, `BRIEF.md`, `REVIEW-R79-1217.md`.

**EXTRACTED — KV-PC, QC, S81-COLUMNS.** On PC `c7d74a9a3e86`, the new pins-only sweep examined 163,172,627 shapes and found zero short pairs. Three reported M4 hits overlapped macro OBS by 1 nm. Child-layout readback showed a grown pin halo with no foreign metal at those coordinates. The remaining candidates and PG still require separate evidence. `qkd_ahub`, `cbn_q00__cl622f65d2` and `pva4376595` have witness-era surviving SHORT entries of 38, one and one. Original per-marker net names were not retained, so foreign versus unresolved remains open. Source: `COUNT-AUDIT-FOLLOWUP-1217.md`.

**EXTRACTED — QC, PLACE-QC, SIGN-QC-HEAD, DIE-QC.** The publication confirms 130 QC signed failures. The brief gives 1,405 real markers and about 920 two-net EOL markers; this bundle lacks a complete raw inventory to independently sum those two figures. Same-net fill relabels markers. The two-net repair still needs PR 169 and selected before/after evidence. The PC audit’s separate 1,405 *raw* markers refer to another DB. On `slw_st_a_v2__clf4365a62`, fresh merged DRC replaces the old pre-witness SHORT interpretation: **118 spacing markers, 56 physical crossings on 28 pins and 62 same-pin notches on 31 pins**. The same-pin SHORT waiver does not cover spacing. Parent hold can reverse on child substitution. Per-tile results leave merged-die metal maps, ports and actual assembled timing unresolved. Sources: `PUBLISHED-COUNT.txt`, `BRIEF.md`, `COUNT-AUDIT-FOLLOWUP-1217.md`, `MILESTONES.md`, `BLOCKERS.tsv`.

**EXTRACTED — HEAD-BLOCK, PLACE-HEAD, DIE-ASSEMBLY, SIGN-QC-HEAD.** `hd_lep0N_w`, `hd_tile` and `hd_lep0N` lack timing credit; `hd_lep0N` is old stack. The `hd_lep0N_w` base’s 840 open signal pins need disposition. HEAD T3 had 778/851 routed tiles, 17 violating and 73 incomplete, plus stand-in flops/reset. Apply the accepted `hd_serdes` repair, strap ruling and separate `hd_ctl_n` two-cycle contract. Neither HEAD nor QC demonstrates the full real-child merge, PG/clock/reset, scan, timing and viewable export chain. Empty SRAM/PHY/PMA/ROM views are allowed. The QC/KV as-bound FDI hop failed functional link admission despite passing modeled-latency arithmetic; latency remains advisory. Sources: `TYPE-STATUS.tsv`, `SIGN-QC-HEAD-R2.md`, `DIE-ASSEMBLY.md`, `BLOCKERS.tsv`, `MILESTONES.md`, `OWNER-RULES-1206.md`.

**ESTIMATE — DIE-S81-KV.** S81 may exceed conventional reticle, subject to the accepted **34 × 28 mm** ceiling. The accepted **33.90 × 26.53 mm** candidate and **34.24032 × 25.98048 mm** integration base are different lineages. The latter already exceeds the width limit by **0.24032 mm**. Historical composed widths of 34.57296 and 33.031 mm remain unreconciled. Recompute abutted band maxima, q6/t40 slot/port bind and die route on one lineage. KV must fit **26 × 33 mm**. C5 fit and a 93-type C5F bind do not seat every private or doubled-width PV; `io_cor`, `io_cor_v1` and `hub_Ei` require 1278.72 µm slots. Sources: `OWNER-RULES-1206.md`, `REVIEW-R79-1217.md`, `BLOCKERS.tsv`, `S81-SVC-OWNER-1217.md`.

**ESTIMATE — replication by die.** **KV** has the clearest route replication evidence from matched PC/PV siblings, subject to per-unit overflow, reticle and image constraints. **S81** can transfer selected flat-column and leaf recipes where geometry and ports match; there is no demonstrated throughput for the remaining DSDV/service mix. **HEAD** needs repairs on named selected DBs and a passing assembly. **QC** has the largest repeatable marker class, but no measured yield of clean units per two-net EOL repair. Cloning an ECO without the selected child and parent hashes can reproduce a physical or timing defect. Sources: `COUNT-CHANGES.tsv`, `STAGE1-SUMMARY.txt`, `BRIEF.md`, `MILESTONES.md`.

## Blockers, dead owners and duplicate work

**EXTRACTED — COORD, FLEET.** At 21:20 PST, 31 gap units were DEAD, one NEVER-STARTED, 26 RUNNING and two QUEUED. S81 accounted for 30 idle rows, KV two. The gap roster matched 35 running jobs, zero Codex jobs and 49 hub clients. Nine units had two running matches: KV `hub_C`, `pv_v4n`, `pv_v5n`; S81 c1x t1/t4, lepw_mus t1, pvso_entry t1, svc_lo rs t3/t5. Several have documented distinct arms. The roster also retains 36 S81 BUILDING flags. Sources: `GAP-AUDIT/GAP-UNITS.tsv`, `BLOCKERS.tsv`.

**EXTRACTED — S81-DSDV, S81-BLOCKS.** The two historical anti-duplication holds were `dsdv_slice_c1x_C__t1` and `ot_s81sl_leaf__t7`. Their current states have reversed since R79: **c1x t1 has two epyc13 place matches; leaf t7 is DEAD with none**. Treating both holds as evidence that someone is building would strand t7. Separately, older Codex blocker text remains on active `hub_C` and `pvso_entry`, and dead t8. Sources: `REVIEW-R77-1216.md`, `REVIEW-R79-1217.md`, `GAP-AUDIT/GAP-UNITS.tsv`.

**EXTRACTED — COORD.** Every `fix_running` value equal to or beginning with “no” is covered below. Line numbers refer to the 21:20 `BLOCKERS.tsv`. Liveness observations also use `GAP-AUDIT/GAP-UNITS.tsv`, `S81-SVC-OWNER-1217.md` and `S81-OVFSTOP-10.md`. A dead unit and a dead lane require different dispositions.

| Line | Accountable lane | Owner check |
|---:|---|---|
| 5 | KV | varF3 fork resolved. No fork executor needed. Parent-plan stamping remains separate. |
| 7 | DIE-S81-KV, STACK-TOOLS | DIE-CLKSITE explicitly finished/dead. No accepting executor shown for the current-kit clock-tap reach guard. |
| 8 | DIE-QC, DIE-ASSEMBLY | OPS took the merged-real-die short scan but had not started. Per-tile scan leaves the assignment open. |
| 11 | PLACE-S81-LEAF | Active family lane. No t15 bay-enabled cause-test receipt. |
| 12 | STACK-TOOLS, die integrators | DB-to-abstract comparison taken but unstarted. HEAD partial, QC map missing, S81/KV comparison outstanding. |
| 16 | STACK-TOOLS, DIE-S81-KV | Wrapped-total reader fixed on main with 17 tests. Real die replay and total receipt outstanding. |
| 18 | S81-DSDV, S81-SVC | Ten overflow rows point to generic service/DSDV ownership. Successor covers named units; no executor receipt for every row. |
| 19 | S81-DSDV, S81-SVC | Nine overflow rows assigned to live OVFSTOP. Assignment did not itself supply a changed geometry or successful route. |
| 26 | S81-BLOCKS, PLACE-S81-LEAF | t7/t72 dead. Named family owner active, neither has a matched replacement at probe. |
| 28 | KV | `hg_v3` has an epyc14 floorplan job despite “no.” |
| 29 | KV | `hub_C` has epyc7 placement and intel3 floorplan. Separate the superseded geometry from the current-width arm. |
| 33 | KV, PLACE-KV | `v3e` original kit deleted, copies elsewhere. No matched current-plan structural fix. |
| 34 | KV, PLACE-KV | `v4ne` diverged with 46,968 reported at the watchdog. Named family owner working elsewhere. |
| 36 | S81-COLUMNS | `pv88891f20` looks dead in the probe. The brief reports a successful GRT resume; final deck, export and current executor remain unresolved. |
| 37 | S81-DSDV | c1x t1 has two active place matches under OVFSTOP. The “no” and historical anti-dup hold are stale. |
| 38 | S81-DSDV | Original t9 rebuild lane retired. epyc13 placement is labelled COREGDS-PACK; OVFSTOP reports M11 work. Owner/class attribution remains stale. |
| 40 | S81-BLOCKS | t8 dead. The failed mergeIK diagnostic supplies no production continuation. |
| 41 | S81-SVC | Two current pvso_entry places. The dated service owner explicitly took both L/G arms. |
| 45 | S81-SVC | t5 “never started” conflicts with a prior deleted build and a changed-input launch. Match the new spec to the probe. |

**EXTRACTED — COORD, FLEET.** Row 14 separately says “not verified today.” Row 10’s headline obscures a die trial on a different base. Row 39 says DEAD while matching synthesis. Row 27 labels silence alongside a recently written log. Rows 42/44 have clients without containers. Generic COREGDS-PACK labels, hand-kept rows and the empty `S81-SVC-OWNER.md` post can conceal active successors. Sources: `BLOCKERS.tsv`, `GAP-AUDIT/GAP-UNITS.tsv`, `S81-SVC-OWNER.md`, `S81-SVC-OWNER-1217.md`.

**EXTRACTED — FLEET, S81-SVC, KV.** The probe saw 84 containers, 43 “other,” one detail route, one final and none paused. At 21:39 epyc7 had load 147.03/96 and 213 GB available while epyc14 had 6.07/96 and 899 GB available but insufficient scratch margin. epyc10, epyc13 and intel2 had zero free swap at probe. Load does not measure actual step threads. Wasted or decision-ineligible work includes nonmoving legalizer repeats, superseded narrow `hub_C`, identical-input retries and geometry comparisons confounded by tool copies. R79 attributed 68/69 CPU-hours to earlier service placement arms; no current fleet-wide wasted-hours total is available. Sources: `BLOCKERS.tsv`, `COORD.md`, `REVIEW-R79-1217.md`, `S81-DSDV-XSTREET.md`, `S81-SVC-OWNER-1217.md`.

## Disk, memory and operating safety

**EXTRACTED — FLEET.** The reported 05:08Z handoff loss followed an mtime-only rule on copied/restored files. PR 175’s reviewer checked the interim epyc7 drop-in and hashes. Seven installations are reported in the brief; the other six hashes were not independently checked. A **15-minute** mtime-or-ctime guard covers only part of an **hourly** sweep cycle. Older handoffs remain exposed. The brief gives entry protection as `min(epoch, mtime + 48 h)`, lane marker seven days, `ot_lease` maximum 72 h, and all void below 20 GB. The 150 GB host alarm has a different purpose. PR 154’s kit-scope protection delays the prod2 waiter until the kit is quiet; it does not demonstrate identical behavior across all sweep entry points. Sources: `BRIEF.md`, `PR-REVIEW-175-1217.md`, `DISK-EPYC10.md`.

**EXTRACTED — FLEET, SIGN-QC-HEAD.** epyc9 reached zero free at 18:25 PST with a further lane alert at 18:40. It had 45 GB at 20:25 and 50 GB at 21:25 despite rounded 100% usage. R79 reports 11 ENOSPC runs and 135 zero-length outputs. The bundle lacks the per-file incident inventory and completed per-kit read-open/hash/resume receipts. Directory presence, a sentinel and newly freed space cannot establish recoverability. On intel3, the archived deletion list excludes six named single-copy types but includes 16 paths involving `hd_host_e`/`hd_lep0N`; their identity relative to protected copies remains unresolved. Sources: `COORD.md`, `OPS-LANE.md`, `SIGN-QC-HEAD-R2.md`, `DISK-EPYC10.md`, `REVIEW-R79-1217.md`.

**EXTRACTED — FLEET, STACK-TOOLS.** Hub runtime promotion **succeeded at 21:43 PST**, `616c1b24dd8a → 5d9693c810be`, rc 0. The 21:40 publication correctly names the earlier release. Embedded kit tools and a 25-hour pinned intel2 `keep_renew_all.sh` remained. At 21:25 scratch free was epyc14 137 GB, intel3 438 GB, epyc10 348 GB, epyc8 419 GB and epyc7 1.2 TB. epyc14 fell to 134 GB at 21:50. epyc13’s 21:13 trend projected 4.7 h to floor at 122 GB/h; the projection depends on continued writes. The workstation reported 93% root usage and a 49 GB worktree. Shared object dependencies, dirty-file sync and long-lived directory holders remain recovery risks. Sources: `COORD.md`, `FLEET-OPS-R.md`, `S81-OVFSTOP-10.md`, `MUTATION-DISCIPLINE-1216.md`.

**EXTRACTED — COORD, FLEET.** The December 13 ruling supersedes older pause language. Fairshare is retired, admission is memory-based, actual running step threads remain subject to the 2× cap, and timing/sign-off receive equal CPU priority. The 13-layer stack uses signal to M9 by default, listed M10/M11 exceptions at 124 nm after physical remediation, and M12/M13 for die PG/clock/reset. Reported census is 220 live kits below M9; a configuration census alone cannot establish actual router use because both cons caps and make overrides have changed effective ceilings. Sources: `OWNER-RULES-1206.md`, `FAIRSHARE-STATUS.txt`, `BRIEF.md`, `S81-OVFSTOP-10.md`, `KV-LEAF-RTL.md`.

## Earlier findings still open and Codex lanes

| Label and accountable lane | Carry-forward disposition |
|---|---|
| **EXTRACTED — COORD, STACK-TOOLS** | Missing plan-fit numerator, sparse outline comparisons, owed plan rows and provenance pins, parent stamps, donor selection, failed counter sources, stale reason strings and publication-phase alarms. Later owner answers are cited by lanes but absent from the rule file ending December 13. Four S81 service-core pins lost through a plan-key rename still need restoration. `REVIEW-R75-1216.md`, `REVIEW-R76-1216.md`, `REVIEW-R79-1217.md`, `COUNT-AUDIT-FOLLOWUP-1217.md`. |
| **EXTRACTED — S81-COLUMNS, STACK-TOOLS** | CFG7 landing/PRL wrong-child risk, open-pin credit, empty-master negative, electrical versus spacing controls, parent-route attribution, production OBS and same-parent FAIL-to-PASS demonstration. The new three-SHA net1454 result closes that mechanism only. `REVIEW-R75-1216.md`, `REVIEW-R79-1217.md`, `COUNT-AUDIT-FOLLOWUP-1217.md`. |
| **EXTRACTED — S81-DSDV, S81-SVC, S81-BLOCKS** | Missed IQ reseat, stale family waits and cause caps, incorrect plan coordinates, ordinary dispatch, missing PHY/column receipts, sparse-switch behavior, t15 bay replay and parent timing. Selected leaf wins and service control launches are genuine partial progress. `REVIEW-R75-1216.md`, `REVIEW-R78-1217.md`, `S81-SVC-OWNER-1217.md`, `BLOCKERS.tsv`. |
| **EXTRACTED — KV, KV-PC, PLACE-KV** | Complete expected-instance PC clock and PG evidence, production halo/trim replay, canonical taps, child-view replication, cland reserve formula, slot shrink, PV layout rebinding and split image. varF3 resolved the old plan fork; stamping descendants remains. `REVIEW-R75-1216.md`, `REVIEW-R79-1217.md`, `BLOCKERS.tsv`, `COUNT-AUDIT-FOLLOWUP-1217.md`, `KV-PAIRIMAGE-1217.md`. |
| **EXTRACTED — HEAD-BLOCK, QC, SIGN-QC-HEAD, AUTO-CLOSE2** | Selected DB/view fidelity, reconstructed SDC, deployed KEEP behavior, matched parent/child timing, no-gain PV/QC ECO loops, sign retry after infra loss and HEAD open pins. The newly selected QC timing record closes one specific accounting wait. `REVIEW-R75-1216.md`, `REVIEW-R79-1217.md`, `COUNT-CHANGES.tsv`, `AUTO-CLOSE.md`. |
| **EXTRACTED — DIE-ASSEMBLY, DIE-QC, DIE-S81-KV** | Real-view block-metal checks, clock/reset stand-ins, full merged PG/scan/export chain, q6 integration, stale HEAD follower and repeating QC tile receipts. `BLOCKERS.tsv`, `DIE-ASSEMBLY.md`, `DIE-QC.md`, `REVIEW-R79-1217.md`. |
| **EXTRACTED — FLEET, COORD** | Export timeout versus lost bytes, snapshot refresh and pack queue, mount identity, stale holds, independent writer locks, host drift, holder-based pinning, shared Git objects, liveness inferred from watchers and repeated writeups. R78 reported 249 overdue holds and 84 HELD-REDESIGN types. There is no refreshed age inventory in this packet. `REVIEW-R75-1216.md`, `REVIEW-R78-1217.md`, `REVIEW-R79-1217.md`, `DISK-EPYC10.md`. |

**EXTRACTED — COORD, PLACE-S81-LEAF, S81-DSDV, KV, DIE-ASSEMBLY.** Codex findings are accepted as posted. R79 found the last hub Codex post dated December 14. The current gap probe matches zero Codex containers; it cannot establish fleet-wide inactivity. North-wall t46 reached zero router violations with stage checks pending, t22 had 21 DRC candidates, full7 exposed 564 seam shorts, mergeIK t8 remains diagnostic, and the repaired `hub_C` has the wrong current width. The selected t74 from CODEX3-LEAFREP now has a missing source path. These findings retain their physical value at the measured geometry and SHA. Sources: `OWNER-RULES-1206.md`, `REVIEW-R78-1217.md`, `REVIEW-R79-1217.md`, `GAP-AUDIT/GAP-UNITS.tsv`, `COUNT-AUDIT-FOLLOWUP-1217.md`.

**ESTIMATE — COORD.** Existing accountable lanes cover the findings. The clearest unaccepted assignment is the current KV die clock-reach guard under **DIE-S81-KV with STACK-TOOLS**. The most consequential missing measurement remains the daily count of HEAD/QC units simultaneously viewable, timing-passing and free of known defects on the selected routed DB. The available fresh-DRC proxy still shows **zero net progress against 11.53/day required**. Sources: `BLOCKERS.tsv`, `PUBLISHED-COUNT.txt`, `REVIEW-R79-1217.md`.

---- PART 3: COORD ASSIGNMENTS (12-17 ~06:30 UTC) ----

Both reviews read as posted (Codex accepted as posted). Two corrections to the reviews: (a) the Codex run did write its report to stdout (codex-R80.out, 37 KB) and the Fable note that it was 0 bytes at 21:57 was a mid-run reading; (b) 'signed flat all day' is the PUBLISHED-COUNT reading (413 at the 21:40 tally; 412 at 18:41); Codex found +1 QC timing credit (sle_stm_v2) and S81 bksel_q returned: stated as such.

RATES (EXTRACTED by the reviewers from PUBLISHED-COUNT/STAGE1-SUMMARY/COUNT-CHANGES): stage 1 needs 3.97/day (60 of 878 left, 15.1 days), achieved 29/day over 7 days and 13/day over the last 2.9 days, but 35 of the 60 are in dsdv_slice (16, 0 gains in 7 days) and svc (19, net 0 in 3 days): if those stay flat stage 1 ends near 843/878. HEAD+QC DRC-proven needs 11.5/day (174 left) and has not moved in three reviews (53). New measurement today (QC-DRC-REPAIR2, 2 examples only): two-net EOL rips clear 11 of 12 markers, same-net 4 of 9; modelled ~19 of the 65 EOL-only QC units reach fresh DRC 0 by routing ECO alone, 29 units carry Corner Spacing M2 / Metal Spacing M6 / Rect Only / Short markers that a rip does not clear: the 12-03 sign-off definition (DRC 0) is NOT on a track to reach Dec 31 for QC on routing ECO alone. COORD records this as the largest delivery risk; no owner ruling is needed to keep working it (rips continue; Corner/M6 classes need a design answer).

ASSIGNMENTS (lane = live agent id):
- Fable I1/I2 (7 counted units NOT-SCANNED; pins-only scan results outside the sweep channel): COUNT-AUDIT a163a5bd1ee64986a + KV-PV-REBUILD a6657b6506353f109: scan through the sweep channel; STACK-TOOLS: find why these shas bypass PIN-SCAN-WANTED.
- I3 (#88 removed 4 routed + 5 signed for an hour; no COUNT-CHANGES row): COUNT-AUDIT: merge #156 after review; add byte-equality test of committed core_pins; add the missing rows via the writer.
- I4 (QC 182 vs 177): #155 under independent review (acfe4d6f30b949cd7); SIGN-QC-HEAD.
- I5/I6 (19 counted DBs without a measured top layer; 363 counted DBs with M8 top signal layer): STACK-TOOLS/COUNT-AUDIT measure the 19. DECISION (COORD, stands unless the owner vetoes): counted M8 units stay counted with the old-stack mark; a reroute is owed only where an M9 arm shows it changes the result (pv88891f20 deck reading decides the column family); the owner is told in one line.
- I7/I8 (counted bytes): disk lane + COUNT-AUDIT: second copies + single-copy rev2 (in progress); t74 search (in progress).
- I9 (pcc clock-pin coverage): KV-PV-REBUILD / KV-PC: state the pcc result or run it. I10 (3 counted units with surviving SHORT markers): COORD ruling: physical SHORT markers block (12-01 rule); owners repair: qkd_ahub KV, cbn_q00 QC, col_h9_r0_p2 S81-COLUMNS: COUNT-AUDIT lists them in COUNT-CHANGES as marks. I11: relabel slw_st_a_v2 (118 spacing markers: 56 physical / 62 same-pin) via writer; same-pin spacing is NOT covered by the SHORT waiver as written.
- I12 viewability (explorer2-refresh failed epyc8; ot-autoclean failed on hub): FLEET-FIX a66c88b0c5bf1702f. I13 marks growing: owner per class in QC/KV/S81-COLUMNS posts; die-obligation 348 stands as a die-level obligation.
- I14 pc_v1 halo: KV-PC: apply the merged #165 rule/gate to the view and re-check (one-kit trial after #165).
- C1 (t6 density confound): corrected by PREFLOOR (a22811fbdf84e79a4) at 05:35; arms A/B run. C2/C3 tool+config confound class: broadcast; every A/B post lists tool md5s AND config flow settings AND rt pin. C3 funcdefects-ffexact daemon (epyc8) rewrites FF libs in unsigned kits: FLEET-FIX investigates (read-only first).
- C4/C5 (#172 cite; nine M11 arms, 0 exception rows): PREFLOOR fixes #172; no M11 result is countable until #172 merges and a row is written through its tool: all nine arm owners told.
- C6/C7/C8/C9 (sweep guard window, markers vs guard floor, counted-db delete guard WARN mode, production sweep not the repo's): FLEET-FIX (#175 round-2 fixes, marker writer PR, port sweep to main, manifest) + DISK LANE ac94ec8ed57545fa4 (counted-db guard REFUSE + warm sha cache + manifest).
- C10 (resumed kits keep old verdict files): STACK-TOOLS: anchor quarantine on the run start epoch (S81-OVFSTOP-10 a2fa52a98aeb34fd3 reports exact files). C11 (RESID_REFUSE uses the capped marker sum): STACK-TOOLS: read the GRT-0096 table total. C12 (false-zero NOT-CONGESTED on 8 dead units): GAP-AUDIT: re-run the classifier (RECORDS-HYGIENE-2 ac4534c1d89bbe6eb lists them).
- C13 (die-bay legalizer one-site disagreement): DPL-HANG a6357700d36557b83 tool PR. C14-C16 watch defects: FLEET-TRIAGE / PLACE-S81-LEAF / DIE-ASSEMBLY (stale text/epoch): each owner fixes its watcher; FLEET-FIX lists. C17 (SIGNED-DRC-SWEEP2 stale 8.4 h): SIGN-QC-HEAD a3a1b82ea12ad5044. C18/C19/C20 (thread cap, scheduler vs floor, pause text): FLEET-FIX. C21 (flaky promotion test): FLEET-FIX. C22-C23 (lane liveness, post timestamps): COORD/lanes stamp from date -u. C24 (CBC-RULES hourly): COORD retire or prove red once. C25 (#104/#100/#106 open): STACK-TOOLS: review or close.
- W1 (t4 XOUT arm): kept as a measurement, family not held on it (outline lane aae73ed763309f32d). W2/W3 (svc_hi flush-top slots; hcore arm B ownerless): S81-SVC a8dfa46a1e620632e drafts arm B (no launch before COORD answer); DIE-S81-KV needs a live agent for any die re-plan. W4/ S3-S5 (7 of 8 open columns no job): RELAUNCH-ALL-M9 a479a2b116360fddc owns the eight open columns first after the four M8 relaunches. W5 (M8 kits in place cannot be admitted to route: svc_lo rs__t1/t7, svc_hi rs__t1, kv3_hub_C): S81-SVC / KV-HUBC a14aef3bfa16a8ec0 told. W6 (DPL hangs): DPL-HANG. W7 (stage-2 loops with verdict 'register stage needed' on epyc9): new lane AUTO-CLOSE-TRIAGE a30d42bbee3967e26 (read-only first). W8 (SIGN-QC-HEAD one unit for 1.5 days): split: QC per-family repair stays with QC-DRC-REPAIR2 ae8b5166fe80dc606; SIGN-QC-HEAD keeps hd_lep0N_w only. W9 (32 of 60 open units no job): hourly push (done each hour). W10 (epyc14 disk floor, hub 'do not launch' line): FLEET-FIX. W11 (merge/promotion churn): batch promotions: FLEET-FIX proposal. W12 (reviews on the clock): COORD keeps the owner's standing periodic order; a change-triggered extra review stays available. W13 (orphan watchers 274-286 h): FLEET-FIX/ORPHAN-WATCH. W14 (workstation /tmp wt-bandseat 49 GB): disk lane finds the owner.
- S1 (HEAD-DRC-REPAIR and QC-DRC-REPAIR2 have no post): both told: first post within the hour. S2 (QC classes without a mover): QC-DRC-REPAIR2 class table + forecast. S6/S7 (stale tally text; duplicate jobs): RECORDS-HYGIENE-2. S8 (OVFSTOP owner rows): RECORDS-HYGIENE-2 re-point list. S9 (dsdv kits from Nov-12 sources; latency package 882 stale values): PLACE-S81-DSDV via the outline lane + DIE-S81-KV (needs live agent). S10 (kv_leaf t2): KV-LEAF-RTL a69556472d1399153 (cap fix applied; route running). S11 (pair image parked; HXK 19): recorded as a COORD decision; KV: nothing. S12 (HEAD/QC die level unchanged): DIE-QC / DIE-ASSEMBLY (need live agents: COORD spawns on the next push if still idle). S13 (OWNER-RULES stale): RECORDS-HYGIENE-2 drafts, COORD appends after review. S14 (PR queue): #171/#172/#175 fixes in progress; #155-158, #169, #170, #176 under independent review.
- F1-F10: FLEET-FIX + disk lane as above; F2 epyc9: SIGN-QC-HEAD second copy of the seven QC input dirs on epyc7; AUTO-CLOSE-TRIAGE moves stage-2 loops off epyc9.
- Die-size growth: DIE-S81-KV (needs a live agent): re-measure S81 width (34.24 mm vs the 34 mm ceiling: S81 may exceed the reticle; a ceiling for S81 is an owner number that reads as advisory) and KV fit (KV may not exceed 26 x 33): COORD spawns a Sonnet measuring lane if no mover by the next push.
- Codex lanes: no hub Codex post since 12-14; accepted results stand; COORD runs Codex only for these periodic reviews.
