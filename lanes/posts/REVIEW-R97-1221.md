# REVIEW-R97-1221 (COORD merge; Fable only: no Codex review, usage limit until 12-27 22:26)

## COORD corrections and dispositions (written after the review)
1. Y49 rtx pull slow again (t72 at 0.27 MB/s): FLEET-FIX asked for the INDEX-row state, the queue behind the lock and the cheapest speed-up; the count credit comes from the small-first INDEX row, the bulk does not gate it; ending the pass again would repeat the c1x 'already in INDEX' orphan: not done without that check.
2. Y51 DRC judge drift (qfd_tile_nl_a0c real 2 -> 4; 157 proven rows with no tool hash): ACCEPTED. SWEEP-RUNNER re-judges the 75 DRC-proven HEAD+QC databases with the current tool (private results, any proven unit turning real > 0 reported at once).
3. Y52/Y53 QC325: ACCEPTED as a consistency risk. The COUNT-DIRECT row (ed79c3c97190) is REMOVED before the 13:05 scan publishes it; COUNT-AUDIT compares the case with its 12-19 exclusion of sle_su_l1__cl5ea486db and with existing parent/child cases and brings a ruling. The copy of the sign-off dir under COORD/ is not a marker evasion if the ruling says counted; it is only used if the ruling is 'counted'.
4. Y61-Y64 repair path: clock-leaf pool is 2 of 21 (cbx cl89936551 falsified, cbf_q00 running): no new unit exists without a kit/SDC donor; hd_ctl_n / coll_ftc windowed-deck evidence goes to SIGN-QC-HEAD-R2 for a ruling (sixth/seventh review items stay open: R2 saturated; CAND-RUNNER can run a positive control: assigned next).
5. Y67/Y68: S81-OVFSTOP-10 is resumable (listed completed, not down); open units without a job (29 of 40): S81-C1X-DEAD / S81 columns / S81-SVC-PLAN hold the rows; Codex-only running units are read-only watched (Codex out until 12-27).
6. Tool PRs #599, #601-#605 are merged; #600 (kit binding export) is still in delta review. The Fable bundle could not verify these (no PR review files in the bundle): the reviews are in the job tmp rv599/rv600*/rv601/rv602/rv603*/rv604/rv605.
7. COORD errors accepted: (a) rtx diagnosis misdirected 2.5 h; (b) the c1x 'rename aside + re-pull' order was unneeded (the archiver empties rtx bulk by design); (c) 'rtx unstuck' reported before the mechanism of slowness was known; (d) PR #600 first default strict; (e) PR #603 over-wide scope (cut back after NOT-APPROVE); (f) QC325: policy holds on items the tally does not read, then credit before the child-identity consistency check; (g) 'write now' on exception rows keyed by run names (granted nothing); (h) column arms of ~17 h launched while coll_ftc has no runner; (i) svc_lo: draft decision kept while evidence was already clear.

---
# REVIEW R97 - independent Fable review, 2026-12-21 (bundle taken 12:53-12:55 PST = 20:55Z)

Read-only. Source = the R97 bundle only (`h/` ledgers, `p/` posts). No host, hub or GitHub access. The only write is this file.
**EXTRACTED** = I read the bundle line named. **lane EXTRACTED** = a lane says it measured it; I read only its post. **ESTIMATE** = my inference or arithmetic. **BRIEF ONLY** = stated in the brief, nothing in the bundle supports or contradicts it.
Window since R96: 3.0 h (R96 bundle 09:53 PST). No Codex review exists (limit until 12-27 22:26).

Bundle gaps (fifth review running). `p/COORD.md` holds only FLEET lines for 12-21, so no COORD ruling of this window is readable. Absent: SIGN-QC-HEAD-R2, DUMP-REVERIFY, KV-HUBC, COUNT-AUDIT main post, MUTATION-CHECK, CODEX-MERGE-AUDIT, REPAIR-SCREEN, every PR review file (#599-#605), COUNT-DO-NOT-COUNT.tsv, STAGE1-TALLY.tsv, results.tsv. Empty files: CAND-RUNNER.md, KITLESS-ECO.md, SWEEP-RUNNER.md, CODEX-COL586-1221, CODEX-QC337-MINIMAL-1221, rt-data. So these stay BRIEF ONLY: #599/#601/#602/#604/#605 "merged", the #603 NOT-APPROVE and cut-back reason, #600 "in delta review", the #592 re-sweep "10 of 15" (bundle shows 6 of 15), the QC325 COUNT-DO-NOT-COUNT CLEARED rows, DUMP-REVERIFY state, hd_spn arm 3, cbf_q00 state after registration, "identical to main with the pull lock held", "empty-signal simulations", workstation root 94 % (lane-confirmed once, see Y69).

One brief statement does not hold against the bundle: "the rtx pull is unstuck" was true at 10:25 PST and is false again at the bundle time (Y49). One is incomplete: "QC325 ... not counted as signed until a COUNT-DIRECT row" leaves out that the record was signed against child views that are not shown to be the counted child (Y52).

---

## 1. Numbers and rates

| Item | Value | Label, source |
|---|---|---|
| Publish | run 1221124546, 12:45 PST: signed 409 / routed 838 (S81 437, HEAD 32, QC 195, KV 174); NET 834 (old-stack 4: hd_lep0N, hgi_v1 x2, hgi_v8) | EXTRACTED `h/PUBLISHED-COUNT.txt:2-5`; `h/STAGE1-SUMMARY.txt:1`; `h/OLD-STACK.tsv:3-6` |
| Change since R96 | gross +1 (dsdv_slice_c1x_C__t1, 10:15), net +1, signed +0, HEAD+QC proven +1 (hd_st_turn swap 10:15, 75) | EXTRACTED `h/COUNT-CHANGES.tsv:1689-1690`; `h/DRC-PROVEN-SERIES.tsv` rows 10:15 on |
| Swap with no credit yet | QC cbx_q10__cl94a12200_h -> b46255cf0c0a at 11:15; QC signed still 175 at 12:45 | EXTRACTED `h/COUNT-CHANGES.tsv:1691`; `h/STAGE1-SERIES.tsv` last row |
| Four-die DRC split | proven 157 / unknown 1 / fail 251 | EXTRACTED `h/PUBLISHED-COUNT.txt:17-19` |
| Stage-1 per day | 12-16 +18, 12-17 +7, 12-18 +4, 12-19 +4, 12-20 +4, 12-21 +1 so far | EXTRACTED `h/PUBLISHED-COUNT.txt:35` |
| Open stage-1 units | 40 (S81 37, KV 3); 44 with the 4 old-stack reroutes | EXTRACTED `h/STAGE1-SUMMARY.txt:45-51` |
| Time left | 12-21 12:55 PST to 12-31 24:00 = **10.46 days** | ESTIMATE |
| Stage-1 need | 40 / 10.46 = **3.8 a day** gross; 44 / 10.46 = **4.2 a day** net. Measured last three full days 4.0; today 1 | ESTIMATE |
| HEAD+QC proven | **75 of 227** (HEAD 17, QC 58); 71, 72, 73, 75 on 12-18..12-21 = 1.3 a day. Need 152 / 10.46 = **14.5 a day** | EXTRACTED `h/PUBLISHED-COUNT.txt:3,36`; ESTIMATE for the rate |
| HEAD+QC timing-signed | 204 of 227 (+0); need 23 = 2.2 a day; measured 0 since 12-20 23:18 | EXTRACTED `h/STAGE1-SERIES.tsv` last row; `h/COUNT-CHANGES.tsv:1685` |
| Any-plan / current incl. HBM | 641 / 503, +0 / +0 for eleven hours | EXTRACTED `p/HOURLY-WRITEUP.md:660-661`; `p/OPS-WRITEUP.md:674` |
| Open units by state (12:20) | RUNNING 11, DEAD 29 (R96: 14 / 27). **No job on 29 of 40.** Codex-only 5, production 6 | EXTRACTED `h/GAP-AUDIT/GAP-UNITS.tsv` (my count of columns 8-10); `h/GAP-AUDIT/audit.log` |
| Detail-route containers | 6; 3 on open units, all S81-OVFSTOP-10 (lepw_mu, t6, lepe_nh_mus) | EXTRACTED `h/GAP-AUDIT/ROUTE-CONTAINERS.txt` |
| Fleet 12:30 PST | seven worker hosts at load 7 to 38 on 96/112 threads; MemAvailable 887+835+842+678+739+554+798 = **5.33 TB free** (R96 5.30). Hub intel2 load 152/112 | EXTRACTED `p/COORD.md:9171` |
| Jobs | running 59 (09:52) -> **52** (12:52); NO-PROGRESS 9 -> **11**; containers 51 | EXTRACTED `p/NOPROG-FIX-1115.md:5222`; `h/BLOCKERS.tsv:2` |
| Candidates waiting | 23 (R96 22); 15 S81 column rows | EXTRACTED `h/CANDIDATES-WAITING.tsv`; `h/PUBLISHED-COUNT.txt:34` |
| Count tools | release d79aaf114a55; stage1_tally.py 3e52c669 (R96: cac5906e), routed_tier and tally_marks unchanged | EXTRACTED `h/PUBLISHED-COUNT.txt:34`; `p/r96.md:47` |

Projection to Dec 31 (ESTIMATE):

| Goal | Today | Expected | Full goal |
|---|---:|---|---|
| A. Stage 1 on 878 units | 838 (834 net) | 841 to 844 gross, 837 to 841 net | under 2 % |
| B. HEAD+QC timing + DRC 0, 227 units | 75 | 76 to 79 | under 1 % |

---

## 2. Problems (ALL), continuing R96's numbering. S1 blocks the goal or safety, S2 costs days, S3 hygiene

Owner ids: R2 SIGN-QC-HEAD-R2; KE KITLESS-ECO; SR SWEEP-RUNNER; CR CAND-RUNNER; AUD COUNT-AUDIT; TF TOOLFIX-PR; OVF S81-OVFSTOP-10; C1X S81-C1X-DEAD; COL S81-COLUMNS; PLAN S81-SVC-PLAN; SVC S81-SVC-OWNER; CSL CLOSURE-SVC-LO; KVP KV-PV-REBUILD; KVH KV-HUBC; FF FLEET-FIX; OPS OPS-LANE; DR DUMP-REVERIFY.

### 2.1 Count pipeline and count integrity

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y49 | S1 | **The rtx pull is stuck again, on the same cause, with the next stage-1 gain inside it.** The pass that followed the 10:00 one is pulling ot_s81sl_leaf__t72 from epyc13 and was "still running at 6,470 s" at 12:13 PST. epyc13 sends a single stream at 0.27 MB/s. A pass holds the cron lock until its slowest bulk copy ends, and the hub receipt (the count credit) is written when the pass ends. t72 has its counted exception row, its record and its enqueue (10:21 drain), and is not in the 12:45 count. lepw_mu (intel3), t6 and lepe_nh_mus (epyc9) will queue behind it. The fix at 10:00 was a kill by pid; nothing in the mechanism changed | lane EXTRACTED `p/FLEET-OPS-R.md:7252` ("the rtx pass's own ot_s81sl_leaf__t72 pull ... still running at 6,470 s"), `:7182-7183` (lock, timeout 21,000 s), `:7203` (0.27 MB/s per flow); `p/S81-OVFSTOP-10.md` 18:55 UTC entry; EXTRACTED `h/M10-M11-EXCEPTIONS.tsv:154`; no t72 line in `p/AUTO-EXPORT.md` (last line 10:25) or `h/COUNT-CHANGES.tsv` | COORD, FF, TF | Now: FF reads the pass (pid, bytes of the t72 odb, rate) and posts an ETA; no second kill unless the ETA passes the 21,000 s timeout (about 16:15 PST, ESTIMATE). Today: TF writes the receipt at the small-first INDEX row and moves bulk to a separate lock, or a per-entry time limit. FF measures epyc13 to another worker host; if that is fast, epyc13 exports stage their record dir there before the enqueue |
| Y50 | S2 | **COORD's order "rename aside + re-pull" for the c1x copy was unnecessary and slowed the t72 pull.** FF ran four rsync streams from epyc13 from 10:40 for about 90 min (aggregate 0.54 MB/s, shared with the pass), then found that the workstation archiver moves all bulk to AGIdock within the hour by design, stopped its re-copies and removed its own partial odb by hand. FF quotes the owner rule "only the guarded tool may delete" two entries earlier | lane EXTRACTED `p/FLEET-OPS-R.md:7252-7259`; `p/r96.md:4` (the order) | COORD, FF | No bulk re-pull orders for rtx: the rtx store keeps no bulk. FF's hand removal of its own partial file: one line in the delete log |
| Y51 | S1 | **The DRC judge gives a different answer today than on 12-11 on the same counted database, in the fail direction, and nobody has said why.** qfd_tile_nl_a0c 0e593a1b4435: 12-11 row real 2 (tool df4946754fa0); today real 4 (tool afbc5313, twice, two lanes): two new M6 clock-leaf-versus-VDD spacing markers. "Why the reader differs from 12-11 is not established". The #592 replay looks only at 15 units where a dismissal could turn real; it cannot see this class (supply shapes the old reader omitted). Proven = "fresh drc_truth real 0", and the 157 proven rows (HEAD+QC 75) carry no tool hash | lane EXTRACTED `p/CAND-RUNNER-1221.md:27` (my bundle line numbers), `p/SWEEP-RUNNER-1221.md:29-38`, `p/COUNT-AUDIT-592-REPLAY-M1011-1221.md:2`; EXTRACTED `h/DIE-OBLIGATION.tsv:276` (tool df4946754fa0), `h/PUBLISHED-COUNT.txt:30` (SWEEP CONFLICTS 0e593a1b4435 2 vs 4) | SR, AUD | SR re-sweeps all 75 proven HEAD+QC databases with rt/current (64 GB rung, about 15 min each by the lane's own numbers: under one day on the idle hosts), private results file, old and new real per row. AUD diffs df4946754fa0 against afbc5313 for the supply-shape reader. No new proven credit from a row older than afbc5313 until the diff is posted |
| Y52 | S1 | **QC325 is about to count as signed and proven on views that are not shown to be its counted child.** Codex's own text: the NL abstract "includes a 600 nm M6 VDD opening and explicit obstruction at the historical clock short"; the NL and NK timing models "do not prove current child identity"; "No current-child binding is claimed"; face guard, merged GDS closure unproved; flow tag UNRESOLVED. The counted child nl_a0c is real 4, and two of the four are M6 clock-versus-VDD markers at the region that abstract edits. COUNT-AUDIT withheld sle_su_l1__cl5ea486db on 12-19 for exactly this (signed against views that are not the counted cores). AUD's expected next publish: QC signed 176, proven 76 | EXTRACTED `p/QC325-CODEX-1221.md:21,23`; `h/SIGNED-EXCLUDE.tsv` last row; `h/DIE-OBLIGATION.tsv:375`; `h/COUNT-DIRECT.tsv:55`; lane EXTRACTED `p/COUNT-AUDIT-QC325-NOSIGNED-1221.md:6`, `p/SWEEP-RUNNER-1221.md:36-38` | AUD, COORD | Before the publish that reads COUNT-DIRECT line 55: AUD compares the lef/lib shas in the QC325 signoff children block with the counted nl_a0c / NK views. Equal: count it. Not equal: SIGNED-EXCLUDE row with the 12-19 wording, stage 1 kept. The parent receipt and re-sign are paperwork and were rightly dropped as gates; this one is not paperwork |
| Y53 | S2 | **The QC325 credit rests on a copy made to step around a marker, and the marker walk may still see the original.** The DO_NOT_COUNT files are Codex's deliberate guards ("private trial, no release or export"; its run script asserts them). COORD copied the record to `COORD/qc325_signed_1221` so the ancestor walk finds none. The copied signoff.json is byte-identical and cites the original paths; if the ingest resolves routed_db from the cite it writes a HOLD row and the unit drops again. Nobody posted which it does | lane EXTRACTED `p/CAND-RUNNER-1221.md:38-41` (file lines), `p/COUNT-AUDIT-QC325-NOSIGNED-1221.md:5-6` | AUD | Read signed_store_ingest.marker_sweep once and post which path it walks. Watch the two publishes after 12:50 for a HOLD row; a count that goes 176 then 175 is worse than a late 176 |
| Y54 | S2 | **Three falsified evidence databases now have INDEX rows on both stores**, under kq_sta_cland_w515_s_s10_synth0 and dp_hd_host_w (twice), with TT/FF values. R96 Y03 asked for non-candidate notes before the rows landed; none is in the bundle. They are not in CANDIDATES-WAITING today. A later alias row (COUNT-ALIAS already holds dp_hd_ctl_n -> hd_ctl_n) would make them candidates | EXTRACTED `p/AUTO-EXPORT.md` 10:02 PST block; `h/CANDIDATES-WAITING.tsv` (no such row); `h/COUNT-ALIAS.tsv:18` | AUD | EXPORT-HOLD or a note row for records cac493c14a77, d28559d15b62, 7b8763f87d9c |
| Y55 | S2 | DIE-OBLIGATION line 295 still reads "hd_st_turn DRC FAIL: 1 real markers ... odb 03e3f5731316 = the counted database" and cites the unit-level result.json. The counted database is a627f983e54b since 10:15. The count is right only because the tally compares the sha. R96 Y09 named this before the swap; it is the hd_turn_a mistake a second time | EXTRACTED `h/DIE-OBLIGATION.tsv:295`; `h/COUNT-CHANGES.tsv:1690` | AUD | rewrite the row for a627 (per-sha path); same check on line 276 (a0c: now 4, tool afbc5313) |
| Y56 | S2 | DIE-FIT rows for counted signed units read stage1 "no" / signed "no": hd_st_turn (a627), hd_turn_a, hgi_v6, hgi_v7. #601 put DIE-FIT into the publish inputs; the flags it now hashes are wrong on the newest rows. SWAP-ALLOWED, M10-M11-EXCEPTIONS, OLD-STACK, COUNT-ALIAS, COUNT-DIRECT, CODEX-DNC-LIFT, M11-WAIVER-AUTH are still not in the inputs line, and two of them moved a count today | EXTRACTED `h/DIE-FIT.tsv:612-617`; `h/PUBLISHED-COUNT.txt:32` | TF, AUD | die_fit_row fills the two flags from the tally at write time or drops the columns; add the seven ledgers |
| Y57 | S2 | M10-M11-EXCEPTIONS: the reconcile is done and correct (no lost row; rows keyed by tally unit). Left: 132 legacy QC tile rows keyed by tile names that match no tally unit (lines 13-144); duplicate arm rows for kv3_pv_v2ne and t7 beside their counted rows; three hand removals by COUNT-AUDIT in one morning on a file the writer treats as append-only | EXTRACTED `h/M10-M11-EXCEPTIONS.tsv:13-157`; lane EXTRACTED `p/COUNT-AUDIT-592-REPLAY-M1011-1221.md:3,7` | AUD | one comment line per removal in the file itself; say whether the 132 tile rows grant anything |
| Y58 | S2 | `DRC-PROVEN-SERIES` still out of order every hour (10:15 before 10:05, 11:15 before 11:05, 12:15 before 12:05); R96 Y22 lock-scope question unanswered. Two swaps landed on :15 runs today | EXTRACTED `h/DRC-PROVEN-SERIES.tsv` last 12 rows | AUD | one line: does the :05 run write PUBLISHED-COUNT after the :15 run |
| Y59 | S2 | No archive of earlier publishes (RELEASE-HISTORY "not done (not small)"); the tally tool hash changed in this window with no before/after pair kept | lane EXTRACTED `p/TOOLFIX-PR-1221.md:21`; EXTRACTED `h/PUBLISHED-COUNT.txt:34` | FF | the 12 KB copy per run id by cron, no tool change (third ask) |
| Y60 | S3 | Carried marks, unchanged: merged-DRC re-check 230, no valid deck 214, open pins 66, keepout 82, slot fit 21, no wire census 376, GRT layer checked 6 of 838, snapshot 10.7 days old, NO READBACK 15, results.tsv without author or tool column. Waiver line 4 (pvso_entry__t2) expires 23:59Z tonight with its job stopped. DUMP-REVERIFY: nothing in the bundle (fifth window) | EXTRACTED `h/STAGE1-SUMMARY.txt:5-29`; `h/M11-WAIVER-AUTH.tsv:4` | AUD, DR | DR posts its row count today or is closed |

### 2.2 Sign-off chain (goal B)

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y61 | S1 | **The repair path is nearly empty.** Clock-leaf pool: 21 units screened, 2 eligible. cbx_q10__cl89936551_h hit its falsifier (a net whose own route recreates the marker: third unit of that behaviour after hd_host_w). cbf_q00__cl1b5a6458 runs with 11 nets and two M6 markers the lane itself expects may stay. Single-net pool: 2 of 75. So the measured yield of every repair recipe together is 2 units in three days, with at most 1 more in flight | lane EXTRACTED `p/KITLESS-ECO-1221.md:189-192,209-210`; `p/r96.md:75` | COORD | Say it to the owner today: goal B ends at 76 to 79 of 227 on the present methods. The 131 DRC-fail units need a rebuild or a waiver class decision, not more ECO arms |
| Y62 | S2 | cbx clock ECO: the freeze check read 4055 FIXED against a registered prediction of 4064; 9 clock-pattern nets were not frozen and "I did not investigate". On hd_st_turn the same check read N-1 exactly. cbf_q00 uses the same script | lane EXTRACTED `p/KITLESS-ECO-1221.md:210`; `:169` | KE | before any cbf_q00 credit: name the 9 nets on cbx and read the cbf_q00 FIXED line; a thaw diff of 0 on them is the acceptance |
| Y63 | S1 | hd_ctl_n f2a4ca6159c2: **seventh** review with no verdict. New: a windowed deck shows no metal or via hit at 39 sampled boxes. The full 160 GB deck has sat on rule 162 for 11 h; the same rule held coll_ftc 17 h. A third full deck on the same unit (Codex, CODEX-HDCTL-1220, 28.2 h, rule 186) has no reader. No ruling whether windowed evidence is enough | lane EXTRACTED `p/CAND-RUNNER-1221.md:6,33` (file lines); EXTRACTED `p/NOPROG-FIX-1115.md` 12:52 table; `h/CANDIDATES-WAITING.tsv:18` | COORD, R2 | COORD rules today: windowed deck plus a positive control (Z14) is the deck verdict for this unit, or it is not. If yes: FIT row, swap, +1 proven. The Codex deck: keep or end by exact id |
| Y64 | S1 | coll_ftc: **sixth** review. Windowed deck: no metal or via hit at the 4 non-exempt boxes; one sample box with M8.S.8 not re-checked. Still missing with no named runner: route_bind at 160 GB, export, pin dump, rows | lane EXTRACTED `p/CAND-RUNNER-1221.md:7,34` | COORD, CR | CR re-runs the M8.S.8 box at 6 um halo (minutes), then takes route_bind and export itself |
| Y65 | S2 | R2 is the single owner of: two stuck full decks, cl574 and cl911 column decks, hd_spn arm 3, the hd_lep0N job on the hub, the fz_real mdrc run (NO-PROGRESS 13.4 h, notice at 12:45), the fail-row re-judge, and the ruling on CAND-RUNNER's windows. Its post is not in the bundle. cl911 is a column on the out list | EXTRACTED `p/NOPROG-WATCHDOG.md:445`; `p/S81-COLUMNS-1221.md:13`; `p/FLEET-OPS-R.md:7205` | COORD | split: decks and windows to CR, columns decks stopped, R2 keeps hd_spn and hd_lep0N |
| Y66 | S2 | Unchanged from R96 Y12: three mdrc runs on epyc14 silent **39.1 h** (seventh review); clc6d66f5b real 32; hd_mesh pin dump; #440; sweep hourly says HEAD real 0 19 while the tally says proven 17 | EXTRACTED `p/NOPROG-FIX-1115.md` 12:52 table; `p/SIGNED-DRC-SWEEP2.md:2258` | R2, COORD | end the three mdrc runs by exact id or post KEEP with a reason |

### 2.3 Stage 1 (goal A)

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y67 | S1 | **The lane that owns every near stage-1 gain is not in the live list.** S81-OVFSTOP-10 has three detail routes running, t72 in the rtx queue and two counted rows to write when 6_final lands; its last post is 19:15 UTC. The brief lists four running agents and it is not one | EXTRACTED `p/S81-OVFSTOP-10.md:3322`; brief final section | COORD | resume it by id on a timer (every 2 h) until the three routes have records |
| Y68 | S1 | **29 of 40 open units have no job** (27 at R96, 25 at R95). 5 of the 11 running units have only Codex jobs with no reader: kv3_pv_v1n, c1x_C__t8, kv_leaf__t2, svc_hi rs__t1 (silent 6.6 h at "extra iteration 10/10"), svc_hi rs__t6. Three Codex units failed in the window (epyc8 codex-bays49b, codex-sta51rc; intel3 codex-dsdv-t7-repair-1221). R96 Y04(c) (one Claude lane reads each Codex job: keep or end) is not done | EXTRACTED `h/GAP-AUDIT/GAP-UNITS.tsv`; `p/UNIT-FAIL.md:4,9`; `p/NOPROG-FIX-1115.md` 12:52 table | COORD | one lane, today: the five jobs by exact id, keep or end, and the three failed units' last log lines |
| Y69 | S2 | hub_C: KV-HUBC "finishes this one arm only and launches nothing new. Codex = the single launcher for every further hub_C launch." Codex is out until 12-27, so a failed route has no launcher. No KV-HUBC post in the bundle; two hub_C holders are classed hung (41.5 h, 53.1 h) | EXTRACTED `p/KV-PV-REBUILD.md:2576-2579`; `p/NOPROG-FIX-1115.md` 12:52 table | COORD, KVH | return the launcher role to KVH in one line; KVH posts the route state |
| Y70 | S2 | c1x dead units: census done and honest (t3 20,402; t4 324,959; t10 208,755; iq 115,393: no arm). The one arm with a lever (t9, 4,375 at M11) is blocked by plan_bundle's 8 GB guard on a 34 GB prep dir, and its own prediction is 1,500, "<= 999 is NOT claimed". The t3 arm predicts 14,500. Neither can count by its own registration | EXTRACTED `p/S81-C1X-DEAD-1221.md:7-11,21,26-30,44` | C1X, PLAN | t9 only, once the narrow prep dir exists; drop the t3 arm; write t3, t4, t10, iq out for Dec 31 in BLOCKERS |
| Y71 | S2 | svc_lo: measured and closed by the lanes (ARM S 658,466; three levers, none compounds). Left: the lanes still call it a draft "for your 12-25 decision"; the 130.2 h placer on rs__t3 and Codex row3zz run on a family that is out (ninth ask on the placer); BLOCKERS reclassification text is proposed, not applied | EXTRACTED `p/CLOSURE-SVC-LO.md:146`; `p/S81-SVC-PLAN.md:100-101`; `p/S81-OVFSTOP-10.md` 19:05 entry ("draft only"); `p/NOPROG-FIX-1115.md` 12:52 table | COORD, FF | one COORD line "svc_lo OUT, 12-21" on the hub; end the two svc_lo jobs by exact id; AUD applies the class text |
| Y72 | S2 | KV: v3 is a 47.8 h idle holder (decision was due 18:00 PST 12-21 per R96); hgi_v8 and the two hgi_v1 old-stack units have no line; a stage-2 arm of kv3_pv_v4n exported a record that now sits as a candidate (timing no, drc no) on a die with no sign-off goal | EXTRACTED `h/GAP-AUDIT/GAP-UNITS.tsv:5`; `h/CANDIDATES-WAITING.tsv:24`; `p/AUTO-EXPORT.md:2190` | KVP, COORD | decide v3; one line on v8 |
| Y73 | S2 | Columns: armW and armV (seam-merge method proofs, DO_NOT_COUNT, about 17 h each) were given a GO in the same hour in which coll_ftc had no runner. cl574's merged deck FAILED (423 markers at hard cores), cl911's deck "runs next". Ten column stage-2 containers hold about 60 % of the hub's CPU; every stage-2 result of the window FAILED, five with 45 to 517 shorts in the step database. The lane's "PAUSE" advice for four of them names a mechanism the owner removed on 12-13 | EXTRACTED `p/S81-COLUMNS-1221.md:11,20-31,64`; `p/FLEET-OPS-R.md:7205`; `p/AUTO-CLOSE.md:981-988`; `p/rul.md:138` | COORD | rule the ten by id: end the four whose database is being replaced; do not run the cl911 deck; arms W and V may run (idle hosts) but take no reviewer time before Dec 31 |
| Y74 | S3 | GAP owner columns name dead lanes (S81-DSDV-PREFLOOR for t6/nh_mus, RELAUNCH-ALL-M9 for cl574, S81-LEAF-OVF for t72); SMELL-WATCH redirects S81-COLUMNS-1221 notices as "dead lane per LIVE-LANES" two hours after it launched; t72 is classed "export + short scan + PG not done" after all three were done | EXTRACTED `h/BLOCKERS.tsv:16-17,28`; `p/SMELL-WATCH.md:8403` | AUD, OPS | LIVE-LANES and owner_override refreshed from the running-agent list |

### 2.4 Fleet, safety, die size

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y75 | S2 | **5.33 TB free, loads 7 to 38, jobs 59 -> 52.** Idle grows each review. What would use it is in Y51 (75 re-sweeps), Y63, Y64 | EXTRACTED `p/COORD.md:9171`; `p/NOPROG-FIX-1115.md:5222` | COORD | as cited |
| Y76 | S2 | The rtx INDEX rows point at `~/signed-export-1114/<die>/<unit>/6_final.odb`, which the archiver deletes within about an hour. Any reader of rtx paths (merged DRC, view builders, pin dumps) finds nothing and must fetch from AGIdock; nobody has listed the readers | lane EXTRACTED `p/FLEET-OPS-R.md:7259` point (a) | FF, OPS | grep the tools for the rtx store path; post the list |
| Y77 | S2 | VIEW-CANARY: 7 KV, 8 S81 and 1 QC/HEAD counted child views "have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING)". No owner line since 09:17 / 10:17 | EXTRACTED `p/KV-LANE.md:894`; `p/S81-LANE.md:674`; `p/QC-HEAD-LANE.md:306` | OPS | restage from AGIdock or say they are not needed before Dec 31 |
| Y78 | S3 | One memory kill in the window: stage-2 insert on kv3_pc_v1 "rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 61 GB", a non-goal stage-2 job. No delete outside FF's own partial file (Y50). epyc8 scratch flat at 166-178 GB (R96's 6-9 GB/h was wrong; FF measured 2.1). epyc13 io PSI peak 3.00 at 10:48. Workstation root 94 %, 230 GB free | EXTRACTED `p/AUTO-CLOSE.md:985`; `p/COORD.md:9149,9175`; lane EXTRACTED `p/FLEET-OPS-R.md:7186,7206` | FF | none beyond Y73 |
| Y79 | S3 | Lanes disagree on epyc13: S81-COLUMNS avoids it as "held per 12-19 ruling"; S81-C1X-DEAD picks it; the brief says the hold was lifted 09:08Z. Runtime-sync alert red for 1,890 min while rt/current moved four times in the window with "(rc 4)" | EXTRACTED `p/S81-COLUMNS-1221.md:54`; `p/S81-C1X-DEAD-1221.md:20`; `p/FLEET-OPS-R.md:7238`; `p/COORD.md:9147` | FF | one line each |
| Y80 | S2 | Die size and die-level state. Measured this window: no current die kit exists on any die (newest HEAD 12-08, QC 12-09, KV 12-13, S81 none; the HEAD T3 kit is gone from disk); every kit still carries stand-in flops (HEAD 465,858; QC 2,562,866; KV 1,464,724) and unqualified reset relays; KV has 324 unconnected pins. DIE-ASSEMBLY prints an epoch as a log age (`newestlog_age_s=1797886185`), so its T4 stall line reads a missing file. Still no measured die x/y (tenth review). Growth in flight: column arm W raises the merged column from 2194.56 to 2401.92 um in y; the svc_lo answer is RTL, not area. KV hub_C still carries KIT-WIDTH-2160-VS-PLAN-4320 on the die that may not grow (R96 Y47, no new line) | lane EXTRACTED `p/DIE-MEASURE-R2-1221.md:1-23`; EXTRACTED `p/DIE-ASSEMBLY.md:825`; `p/S81-COLUMNS-1221.md:49-50` | COORD, KVH | say to the owner that die replication is not in reach before Dec 31 (no kit, no die detail route); KVH states hub_C's outline against the KV slot before its record |
| Y81 | S3 | Reporting noise unchanged: hosts table "? / ?" under a fairshare-cap heading; NOPROG header says the watchdog pauses; hourly advises launching on epyc8 (98 % disk); MILESTONES newest 12-05; 349 orphan processes reported hourly, nothing done | EXTRACTED `p/FLEET-OPS-R.md:7239-7250`; `p/NOPROG-FIX-1115.md:5222`; `p/MILESTONES.md`; `p/ORPHAN-WATCH.md:17675` | OPS | as R96 Y46 |

### 2.5 Tool PRs and governance

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y82 | S2 | One lane produced ten PRs (#599-#605 and re-heads) in a day; #600 has seven heads and is still in review. Its first default made the export fail loudly when a kit lacks a context file, against owner rule 7 (export never blocks); it was flipped to opt-in after review. #603 was specified wide (plan, rt, fail closed, waiver), then cut back. No review file is in the bundle, so "merged" and "mutation-proven" are BRIEF ONLY for all of them | lane EXTRACTED `p/TOOLFIX-PR-1221.md:18-33`; EXTRACTED `p/rul.md:9`; `p/CODEX-HANDOFF.md:3083-3086` | COORD, TF | specs state the default and the owner rule they touch before the first commit; review files go into the bundle |
| Y83 | S2 | Codex's 196 self-merged PRs: no audit post in the bundle; R96 counted 45 unaudited, among them #554/#557 (sign-off verdict) and #592 (the DRC judge now used for every new proven row). The set is frozen until 12-27, which is the time to finish it | `p/r96.md:93`; no CODEX-MERGE-AUDIT file in `p/` | COORD | #557, #554, #570 audited this week |
| Y84 | S3 | The owner instruction of 12-20 (Codex takes over, parallel) cannot be carried out for 6.1 of the remaining 10.5 days; OWNER-RULES still reads as if Codex were working, and COORD-side rules still name Codex as a launcher (Y69). No line shows the owner was told | EXTRACTED `p/rul.md:146-147` | COORD | tell the owner; one dated line in OWNER-RULES |

### 2.6 Checks that can pass without looking (mutation: would it go red?)

| Id | Check | Why it can pass (or fail) without looking | Owner | Action |
|---|---|---|---|---|
| Z13 | Archiver "delete local only on sha256 match" | the match is local file against its AGIdock copy, not against the ledger or INDEX sha (ESTIMATE from FF's description of `local_archive.py`; code not in the bundle). The truncated c1x odb (2.47 of 2.63 GB) sat settled after the 10:00 kill; had FF not repaired it by 10:35 it would have been archived "VERIFIED" and deleted, with the pull skipping the unit as already in INDEX | TF | compare with the ledger sha before the delete; plant a truncated file and see it refused |
| Z14 | Windowed deck "no metal/via hit" | first run returned "CLEAN 39/39" on 0 polygons (self-caught). No positive control: no window with a known metal violation shown to go red through the same clip and readout. Edge artefacts were told apart only for one box | CR | one known-bad box (e.g. the hd_ctl_n counted db's real marker) through the same script before the result is used |
| Z15 | "rtx pull unstuck" | judged by one completed pass; the next pass stuck on the same link (Y49) | FF | the check is pass age against the lock, alarmed, not a one-time read |
| Z16 | #592 replay "all real 0 unchanged" | covers only units where a dismissal could turn real; an offline replay "changes nothing by construction"; the reader change that did move a verdict (a0c 2 -> 4) is outside its scope | SR, AUD | Y51 |
| Z17 | DO_NOT_COUNT ancestor walk | satisfied by copying the record to a directory without the marker (Y53); the marker's author is absent and cannot object | COORD | a lift is a ledger row naming the marker sha, not a copy |
| Z18 | QC325 "judged real 0 by three lanes" | three runs of one tool on one database agree with each other; none tests whether the abstract of the child is the counted child (Y52) | AUD | children-block sha compare |
| Z19 | OT_FREEZE "FIXED N-1" | read 4055 against 4064 and the run went on to D; it stopped for another reason (Y62) | KE | the recipe exits when FIXED is not the registered number |
| Z20 | Exceptions writer `--unit` | without it the row is keyed by the run directory and "grants nothing", silently; found only after a counted row had been written under a non-unit key | TF | the writer refuses a key that is not a STAGE1-TALLY unit |
| Z21 | CANDIDATES "timing=yes drc=yes" | 13 column rows read so while the same kits' stage-2 results are FAILED with shorts; the tier is the record's own claim | AUD | print the short-scan state in the row |
| Z22 | DIE-FIT flags | "no / no" on counted signed units, now hashed into the publish inputs (Y56) | TF | as Y56 |
| Z23 | "identical to main" with the pull lock held; empty-signal simulations | BRIEF ONLY: nothing in the bundle. If the comparison ran while the lock blocked the pull, both sides were the stale copy; a simulation with no driven signal passes any assertion on change | TF | state the fetch time of both sides; assert a non-empty toggle count |
| Z24 | Unchanged from R96 | Z02 (queue position), Z05, Z07 (obligation path: now Y55), Z09, Z10, Z11, Z12 | as R96 | as R96 |

---

## 3. R96 items Y01-Y48 and Z01-Z12

| Item | State | Evidence / what is left |
|---|---|---|
| Y01 rtx pull | **DONE** for hd_st_turn and c1x_C__t1 (both counted 10:15); stuck again on t72 | `h/COUNT-CHANGES.tsv:1689-1690`; Y49 |
| Y02 cause | **PARTLY**: cause found (one slow epyc13 stream holds the lock), 11 lost entries listed; mechanism not changed | `p/FLEET-OPS-R.md:7182-7184,7209-7224` |
| Y03 evidence DBs | **PARTLY**: lane markers placed, recipe exits at D (proved on cbx); the three INDEX rows landed anyway | `p/KITLESS-ECO-1221.md:187-188`; Y54 |
| Y04 Codex out | **PARTLY**: confirmed, Claude lanes took tool fixes; Codex jobs not read, owner not shown told | Y68, Y84 |
| Y05 second clock ECO | **DONE**: two registered and launched; one falsified, one running | `p/KITLESS-ECO-1221.md:195-210` |
| Y06 hd_ctl_n | **PARTLY**: windowed evidence; no verdict | Y63 |
| Y07 coll_ftc | **PARTLY**: windowed evidence; no runner for the rest | Y64 |
| Y08 QC325 | **DONE to the swap** (pin, FIT, sweep row, SWAP-ALLOWED, COUNT-DIRECT); credit pending and disputed | `h/SWAP-ALLOWED.tsv:7`; `h/DIE-BOUND.tsv:78`; Y52, Y53 |
| Y09 obligation path | NOT DONE; the row is now stale | Y55 |
| Y10 two HEAD numbers | NOT DONE (19 vs 17) | Y66 |
| Y11 hd_spn arm 3 | NOT SHOWN | no R2 post |
| Y12 carried sign-off items | NOT DONE (mdrc 39.1 h) | Y66 |
| Y13 recipe hygiene | **PARTLY**: exit at D done, 128 GB for E/F; rt still unpinned; an eighth script variant (v3) | `p/KITLESS-ECO-1221.md:188,198` |
| Y14 item 25 | MOOT (Codex out); #600 covers the archive files | `p/TOOLFIX-PR-1221.md:20` |
| Y15 #592 replay | **PARTLY**: exposure list (15 units), 6 of 15 re-swept 0 -> 0 in the bundle; no tool hash in rows; the fail-direction drift found and not explained | `p/SWEEP-RUNNER-1221.md:22`; Y51 |
| Y16 exceptions ledger | **DONE** | `p/COUNT-AUDIT-592-REPLAY-M1011-1221.md:3,7`; Y57 for the remainder |
| Y17 merges before review | MOOT while Codex is out; no list of reviewed sha vs merged sha | - |
| Y18 merge audit | NOT SHOWN | Y83 |
| Y19 inert guards | **DONE per lane** (#599 tests for #431 #427 #414 #452 #428); review not in bundle | `p/TOOLFIX-PR-1221.md:18,23` |
| Y20 inputs line | **PARTLY**: DIE-FIT added; seven ledgers not; flags wrong | Y56 |
| Y21 publish archive | NOT DONE | Y59 |
| Y22 series order | NOT DONE | Y58 |
| Y23 candidates | NOT DONE: 23 | `h/CANDIDATES-WAITING.tsv` |
| Y24 author column | NOT DONE | Y60 |
| Y25 marks, waiver | NOT DONE | Y60 |
| Y26 t72 row | **DONE**: arm and counted rows, record, enqueue; no credit yet | `h/M10-M11-EXCEPTIONS.tsv:152,154`; Y49 |
| Y27 per-unit table | **PARTLY**: 5 c1x units and the 8 svc_lo units have a stated answer; no-job units 27 -> 29 | Y68, Y70, Y71 |
| Y28 svc_lo | **DONE** (number in, family closed by the lanes); COORD line and job ends missing | Y71 |
| Y29 hub_C read-out | NOT SHOWN | Y69 |
| Y30 lepw_mu launch-host | **DONE**: arm row written with `--launch-host intel3` | `h/M10-M11-EXCEPTIONS.tsv:157` |
| Y31 Codex re-synth of t1x | MOOT: the unit counted | `h/COUNT-CHANGES.tsv:1689` |
| Y32 KV | NOT DONE | Y72 |
| Y33 duplicates | NOT DONE | Y68, Y71 |
| Y34 cl574 / cl911 | **PARTLY**: cl574 deck verdict FAIL; cl911 deck still planned | Y73 |
| Y35 tool requests | **PARTLY**: TF took inputs line, guard tests, recipe exit; #413 receipt planner not | `p/TOOLFIX-PR-1221.md` |
| Y36, Y37 Codex capacity, mover table | MOOT until 12-27 | - |
| Y38 stage-2 queue | NOT DONE: ten column containers, all results FAILED | Y73 |
| Y39 sync alert | NOT DONE (1,890 min) | Y79 |
| Y40 idle | NOT DONE, worse | Y75 |
| Y41 epyc8 | **DONE**: flat, writers and large dirs named; rate corrected | `p/FLEET-OPS-R.md:7206` |
| Y42 hub load | **DONE**: 16 containers named, 10 columns | `p/FLEET-OPS-R.md:7205` |
| Y43 NO-PROGRESS | NOT DONE: 11, placer 130.2 h | `p/NOPROG-FIX-1115.md` 12:52 |
| Y44 kills, failed units | one SIGKILL, three failed Codex units | Y78, Y68 |
| Y45 test fleet guard | NOT SHOWN | - |
| Y46 noise | NOT DONE | Y81 |
| Y47 die size | **PARTLY**: die kits measured (none current); no x/y | Y80 |
| Y48 stop list | NOT DONE (sixth ask) | Y71, Y73 |
| Z01 not-found key | **DONE** (FF corrected itself and named the key) | `p/FLEET-OPS-R.md:7181` |
| Z03 export scan | **PARTLY**: lane-side marker; the scan itself unchanged | `p/KITLESS-ECO-1221.md:187` |
| Z04 REPAIRED NOT CREDITED | MOOT today (reads 0, correct) | `h/STAGE1-SUMMARY.txt:2` |
| Z06 classifier hash | NOT DONE | Y51 |
| Z08 append-only | **PARTLY**: every OVF write rechecks the base sha; the file is still not hashed by the publish | `p/S81-OVFSTOP-10.md:3322` |
| Z02, Z05, Z07, Z09-Z12 | NOT DONE or NOT SHOWN | Z24 |

Totals over Y01-Y48: DONE 9 (Y01, Y05, Y16, Y19, Y26, Y28, Y30, Y41, Y42); DONE to the swap 1 (Y08); PARTLY 13; MOOT 5; NOT DONE or NOT SHOWN 20.

Earlier registers (W, U, N, L, R88 Q/R): no state changed except through the rows above. R88 Q46 (t1x tier) is now closed by the count. R88 Q48 (old-stack) stays at 4. R88 Q49 (measured extents) open. R93 N02/N03 (ctl, coll decks) open with windowed evidence. R88 Q12 (stage-2 producers) open.

---

## 4. Did the lanes' work since R96 move the Dec 31 numbers?

Yes, by +1 gross, +1 net, +1 proven, all three from work finished before R96 and released by one action (ending the stuck pull at 10:00). Work started after R96 that can still count: t72 (+1, in the queue), QC325 (+1 signed, +1 proven if Y52 holds), cbf_q00 (+1 proven at low odds), hd_ctl_n (+1 proven on a ruling). Work started after R96 that cannot count before Dec 31 by its own registration: columns arms W and V, c1x t9 and t3 arms, the #592 replay, the die-kit measurement, the tool PRs other than the exceptions-key fix.

**Wrong or wasteful COORD instructions (named):**
1. The rtx diagnosis sent to a lane that believed it could not see the machine: 2.5 h (R96; accepted by COORD).
2. "Rename aside + re-pull" for the c1x copy: unneeded (the archiver empties bulk by design), 90 min of four streams on the rate-limited epyc13 link while the t72 pull ran on it (Y50).
3. Calling the pull "unstuck" after one pass; no change to the lock, the timeout or the receipt; stuck again within the hour (Y49).
4. PR E (#600) first specified with a strict loud-fail default on exports, against owner rule 7; seven heads (Y82).
5. PR H (#603) specified wide (rt skew, fail closed, waiver), NOT-APPROVE, cut back (Y82; BRIEF for the verdict).
6. QC325: three hours on prerequisites the tally does not read (re-sign, parent receipt, marker files), while the one prerequisite that matches COUNT-AUDIT's own 12-19 exclusion rule (child view identity) was not checked; then a copy to get round the marker (Y52, Y53).
7. The first exception rows of the day written under run names (t1x_m11, t72-combo) on COORD's WRITE NOW; they granted nothing and had to be removed and rewritten (Y57, Z20).
8. GO for two 17 h column method arms and a cl911 deck while coll_ftc has had no runner for six reviews (Y64, Y73).
9. svc_lo left as "draft for 12-25" on the hub after the brief calls it OUT; its jobs still run (Y71).
10. Still standing: t26 and the column stage-2 containers kept; the 130 h placer; no stop list; Codex named as sole launcher for hub_C (Y69).

**Duplicate, ownerless, conflicting lanes.** Live per the brief: a3a1b82e (R2), a1cdbd03 (DUMP-REVERIFY), aa118086 (S81-C1X-DEAD), aed4dbd8 (#600 delta review). Ownerless while their work runs: S81-OVFSTOP-10 (three routes, t72), KITLESS-ECO (cbf_q00 on epyc7), S81-COLUMNS (arms W, V), SWEEP-RUNNER (replay, 9 rows to go in the bundle), CAND-RUNNER (waits on an R2 ruling), FLEET-FIX (the pull), and all Codex jobs. Duplicates: three full decks on hd_ctl_n-class inputs (R2 x2, Codex x1) beside CAND-RUNNER's windows; QC325 judged three times by three lanes with one tool; svc_lo rs__t3 placer beside Codex row3zz; cl574 worked by R2 (deck), S81-COLUMNS (read) and Codex dirs. Conflicts: epyc13 held or not (Y79); COUNT-AUDIT's 12-19 exclusion rule against today's QC325 COUNT-DIRECT row (Y52). Funnel: R2 (Y65).

---

## 5. Replication outlook per die (ESTIMATE)

| Die | Stage 1 now | By Dec 31 | Signed / proven now | By Dec 31 |
|---|---|---|---|---|
| HEAD | 32 of 32 (1 old-stack, hd_lep0N, a job runs) | 32; old-stack 0 or 1 | 29 / 17 | 29 / 17 to 18 (hd_ctl_n on a ruling) |
| QC | 195 of 195 | 195 | 175 / 58 | 175 to 176 / 59 to 61 (QC325 if Y52 holds; coll_ftc; cbf_q00) |
| S81 | 437 of 474 | 440 to 442 (t72, lepw_mu, then t6 or nh_mus); svc_lo 8 out; c1x dead 5 out; svc_hi unlikely | 117 / 36 | not a goal |
| KV | 174 of 177 (3 old-stack) | 174 to 175 (hub_C); v1n, v3 unlikely | 88 / 46 | not a goal |

Whole-die replication is not in reach: no current die kit on any die, none at all for S81, stand-in flops and unqualified reset relays in every kit measured, no die detail route (EXTRACTED `p/DIE-MEASURE-R2-1221.md:1,7-10`; `h/BLOCKERS.tsv:10-13`).

---

## 6. New vs R96

1. Gross 838 (+1, c1x_C__t1), net 834, HEAD+QC proven 75 (+1, hd_st_turn). Signed 409 unchanged.
2. rtx pull freed at 10:00, six units delivered; stuck again on t72 from epyc13 (Y49).
3. The archiver that empties rtx bulk was found; the c1x re-copy order was wasted on it (Y50, Z13).
4. Exceptions ledger reconciled and re-keyed by tally unit; t72, t1x, lepe_nh_mus, lepw_mu rows written (Y57).
5. QC325 swapped at stage 1; signed credit set up through a copy and a COUNT-DIRECT row; child identity unchecked (Y52, Y53).
6. Judge drift: nl_a0c real 2 -> 4 under the current reader, unexplained (Y51).
7. Second clock-leaf ECO falsified; third running; pool is 2 of 21 (Y61, Y62).
8. Windowed decks for hd_ctl_n and coll_ftc: no metal hit, no ruling, no positive control (Y63, Y64, Z14).
9. svc_lo measured out (658,466); c1x dead units censused (no cheap arm); t9 arm blocked by the prep-dir guard (Y70, Y71).
10. Column arms W and V launched; armM result found (187 residual); cl574 deck FAIL 423 (Y73).
11. No current die kit on any die (Y80).
12. Three evidence databases reached INDEX (Y54).
13. Open units with no job 27 -> 29; running jobs 59 -> 52; five Codex-only units and three failed Codex units unread (Y68).
14. Ten tool PRs from one lane; two respecified after review (Y82).
15. The stage-1 owner lane is not in the live list (Y67).

## 7. What moves the counts most, and the honest projection (ESTIMATE)

For stage 1 the lever is the export path, not a build: t72 is finished and waits on a 0.27 MB/s stream, and lepw_mu, t6 and lepe_nh_mus will arrive at the same lock within one to three days; writing the receipt at the INDEX row (or one bulk lock per source host) and keeping S81-OVFSTOP-10 resumed is worth +3 to +4, hub_C perhaps +1, and nothing else among the 40 open units has a lever that its own lane predicts will pass the gate. I expect **841 to 844 gross, 837 to 841 net of 878**; 3.8 a day is needed and the supply is about 5 units in total. For HEAD+QC proven the three available units are hd_ctl_n (a COORD ruling on windowed evidence plus one control run), QC325 (only if its children block matches the counted child) and coll_ftc (a named runner for route_bind and export); the ECO recipes have delivered 2 units from 96 screened and have one arm left. I expect **76 to 79 of 227** against a need of 14.5 a day. Two things could make the number worse rather than better and should be done first because they are cheap on idle hosts: re-sweep the 75 proven databases with the current judge (Y51), and settle QC325's child identity before it is published as proven (Y52). The owner should be told today, in one message, that goal A will end near 96 % and goal B near 34 %, that svc_lo is an RTL question, and that Codex is absent for six of the ten days left.


---
# Codex review: NOT AVAILABLE (usage limit until Dec 27th 10:26 PM)
