# REVIEW-R99-1221 (COORD merge; Fable only: no Codex review, usage limit until 12-27 22:26)

## COORD corrections and dispositions (written after the review)
1. Y113 (DRT-PLATEAU cancelled the t6 M11 route at 10.3 h; same rule will meet lepw_mu's original route and the pin-access arms): ACCEPTED. A cancel is a kill. FLEET-FIX posts KEEP lines for the exact unit ids and sets DRT-PLATEAU to notice-only for stage-1 open units; TOOLFIX-PR writes the per-arm PLATEAU-ALLOW PR next after #606 with a replay test of the t6 curve.
2. Y119 (svc_lo declared OUT on an M9-only reading although the 12-18 owner entry already allowed M11) and Y124 (the plain line "OWNER go with M11 for all unrouted types." was written by COORD to satisfy the #607 owner-reference pattern; the verbatim owner line fails it): ACCEPTED as COORD errors. Z40: #608 (merged 02:56Z) tightens the check; PR #610 adds year and word match.
3. Y114/Y115 (four plan lanes cut the same base plan; die size sum): PARTLY. Each unit gets its own kit, so unit lanes keep gating their own plans (owner: all in parallel); but nobody composed them: S81-SVC-PLAN is named COMPOSITE PLAN OWNER (table post S81-COMPOSITE-1221.md; die size if all adopted and abutment consequence). Die size goes to the owner in the report.
4. Y116: ACCEPTED: PLAN-GROWTH prices t9, t8, t5, t3 first (smallest cuts); t4/t10/iq_t1 keep running as the second wave.
5. Y118/Z42: columns lane starts no further seam arms; armP9/armP11 are read; armB11's "GRT total 0 in 3 min" is judged on DRT only (changes three variables at once); one GRT on M9 with the unclamped layer file is the control.
6. Y121 (stamps and "STARTED/running" headlines ahead of facts): lane template: `date -u` stamp and a unit id on the same line as "running".
7. Y122: #606 round-2 review is running; merge before the next 6_final. Y132 hub disk: FLEET-FIX measures now, moves kits off the hub, pauses (never kills) COLUMNS-STAGE2 only if the projected floor is under 3 h. Y133: pause-never-kill ruling for the eight Codex-era containers stands; hd_ctl deck progress is measured.
8. Y136/Z43: ot-run allow-list PR (M) is queued; launch lines use `ot-run ... -- env OT_AUTO_EXPORT=0 ...`.
9. #608 merged 02:56Z; PR #610 (multi-arm rows, review O1) and #609 (--defer-covered) are in independent review.
10. Owner questions for the report: (a) do M11 units count in NET (Y125); (b) M8.S.8 width-qualified rule (Y129; hd_ctl_n +1); (c) the S81 die size line (svc_lo alone ~37.8-40 mm in x, expected +1 unit); (d) waiver for the seven QC parents signed on another database and QC325 (Y123).
11. Dec 31 (reviewer ESTIMATE): stage 1 ends 842-846 gross / 837-841 net of 878; proven HEAD+QC 75-77 of 227; no die's whole-die replication in reach. The M11 + growth order moved no count yet (11 containers launched, 2 can count, 0 growth plans gated, 30 of 39 open units without a job).

---
# REVIEW R99 - independent Fable review, 2026-12-21 (bundle taken 18:53-18:55 PST = 02:55Z 12-22)

Read-only. Source = the R99 bundle only (`h/` ledgers, `p/` posts). No host, hub or GitHub access. The only write is this file.
**EXTRACTED** = I read the bundle line named. **lane EXTRACTED** = a lane says it measured it; I read only its post. **ESTIMATE** = my inference or arithmetic. **BRIEF ONLY** = stated in the brief, nothing in the bundle supports or contradicts it.
Window since R98: 3.0 h (R98 bundle 15:55 PST). No Codex review exists (limit until 12-27 22:26).

Bundle gaps (seventh review running). `p/COORD.md` holds only FLEET lines for 12-21 (EXTRACTED `p/COORD.md:9202-9246`), so no COORD ruling of this window is readable except as quoted by lanes or in `p/r98.md:3-11`. Empty files: PLAN-GROWTH-3.md, CAND-RUNNER.md, KITLESS-ECO.md, SWEEP-RUNNER.md, S81-C1X-DEAD.md, CODEX-QC337-MINIMAL-1221.md. Absent: PLAN-GROWTH-2 / -4 posts, STAGE2-ECO-FIX post, KV-HUBC, every PR review file, seal_rows.py, COUNT-DO-NOT-COUNT.tsv, EXPORT-HOLD.tsv, STAGE1-TALLY.tsv, results.tsv. So these stay BRIEF ONLY: PR #608 and its F1/F2/N1 text (the bundle has only "PR O (#607 follow-up) toolfix-o-1221", `p/TOOLFIX-PR-1221.md:38`); #606 review 1 NOT-APPROVE; "#600 merged earlier" (FLEET-FIX still asks "SAFE TO MERGE #600/#606?" in its 18:17 post, `p/FLEET-OPS-R.md:7364`); M11 numbers for c3x t1 1,628,982 and kv512 639,050 (0 hits in the bundle); "about 43 lane hops over 405 um"; "x-only cheaper"; the seal-ring fix; "31 column DRC re-measures running"; workstation root 94 %.

Brief statements that do not hold against the bundle:
- "t6 and lepw_mu detailed route stalled": t6's route did not stall, it was CANCELLED by the FLEET-WATCH watchdog at 17:31 PST (Y113). lepw_mu's original route is not at 1,652 any more: iteration 17 = 10,585 (EXTRACTED `p/S81-OVFSTOP-10.md:3521`).
- "KV: three v3 arms blocked": correct, but the lane's own headlines 6 minutes earlier say "STARTED" and "KV arms now running" (Y121).
- "die would exceed the 34 mm reticle for svc_lo rs__t4 at 2.5x": the lane's figure is for all eight lo slots, +7.1 mm (40.15 mm); at 1.71x it is about +4.8 mm (Y115).

---

## 1. Numbers and rates

| Item | Value | Label, source |
|---|---|---|
| Publish | run 1221184134, 18:41 PST: signed 409 / routed 839 (S81 438, HEAD 32, QC 195, KV 174); NET 835 (old-stack 4) | EXTRACTED `h/PUBLISHED-COUNT.txt:2-5`; `h/STAGE1-SUMMARY.txt:1` |
| Change since R98 | gross +0, net +0, signed +0, HEAD+QC proven +0 (75 since 10:15). Last count change of any kind: t72 at 13:29 | EXTRACTED `h/STAGE1-SERIES.tsv` last 25 rows; `h/COUNT-CHANGES.tsv:1692`; `h/DRC-PROVEN-SERIES.tsv` last 12 rows |
| Four-die DRC split | proven 157 / unknown 1 / fail 251 (unchanged) | EXTRACTED `h/PUBLISHED-COUNT.txt:17-19` |
| Stage-1 per day | 12-16 +18, 12-17 +7, 12-18 +4, 12-19 +4, 12-20 +4, 12-21 +2 | EXTRACTED `h/PUBLISHED-COUNT.txt:35` |
| Open stage-1 units | 39 (S81 36, KV 3); 43 with the 4 old-stack reroutes | EXTRACTED `h/STAGE1-SUMMARY.txt:47-52` |
| Time left | 12-21 18:55 PST to 12-31 24:00 = **10.21 days** | ESTIMATE |
| Stage-1 need | 39 / 10.21 = **3.8 a day** gross; 43 / 10.21 = **4.2 a day** net. Measured 4, 4, 4, 2 | ESTIMATE |
| HEAD+QC proven | **75 of 227** (HEAD 17, QC 58); need 152 / 10.21 = **14.9 a day**; measured 1, 1, 2 | EXTRACTED `h/PUBLISHED-COUNT.txt:3,36`; ESTIMATE |
| Any-plan / current incl. HBM | 641 / 503, +0 / +0 for seventeen hours | EXTRACTED `p/HOURLY-WRITEUP.md:660-667` |
| Open units by job (18:20) | a job on 9 of 39 (hub_C, v3 hung holder, t6, lepe_nh_mus, lepw_mu, Codex kv_leaf__t2, Codex svc_hi rs__t1 and rs__t6 both hung, svc_lo rs__t3); **no job on 30 of 39**, same as R98 | EXTRACTED `h/GAP-AUDIT/GAP-UNITS.tsv` columns 8-10 |
| Fleet 18:36 PST | workers MemAvailable 907+912+790+655+559+687+844 = **5.35 TB free** (R98 5.60); loads 7 to 36 on 96/112 threads | EXTRACTED `p/COORD.md:9243` |
| Jobs | running 39 (15:52) -> **59** (18:52); NO-PROGRESS 12; containers 42 | EXTRACTED `p/NOPROG-FIX-1115.md:5294`; `h/BLOCKERS.tsv:2` |
| Candidates waiting | 24 | EXTRACTED `h/CANDIDATES-WAITING.tsv` (25 lines); `h/PUBLISHED-COUNT.txt:34` |
| Count tools | publish written by release 32c51537c198; rt/current moved to 395038ab57c8 (#607) at 18:48, after the 18:41 publish | EXTRACTED `h/PUBLISHED-COUNT.txt:34`; `p/FLEET-OPS-R.md:7368` |

### 1.1 Did the owner's M11 + growth order move a count? No. Launched versus planned, counted from the posts

Order timing (ESTIMATE from first lane reactions): M11 order about 16:30-17:30 PST, growth order about 18:20 PST; bundle 18:55. The 18:41 publish is unchanged. No arm born of the order can count before 12-22 midday (pin-access arms) or 12-24/25 (first growth + M11 kit).

| Lane | Launched after the order (container exists) | Planned, not launched | Can count by its own text |
|---|---|---|---|
| S81-OVFSTOP-10 | 2: t6 pin-access (01:35Z), lepw_mu pin-access (02:36Z). Both units already had M11 routes before the order | 2 halo/keepout arms (events handed to PLAN-GROWTH-3, not gated) | yes, both |
| CLOSURE-SVC-LO | 4: M11-RSW (rs_w__t1), M9-RSW control, M11-T3 (rs__t3), ARM H (rs__t4, M9, 9-layer placement of 12-11) | ARM X (rs__t4 2.5x + M11) and 7 units at 1.71x + M11 = 8, all waiting for plans | no: lane predicts 120,000-300,000 and 1.3-3.0 M for the two M11 probes |
| S81-COLUMNS | 5: armB11, armW11, armV11, armP9, armP11 (plus armW, armV from the morning) | - | no: DO_NOT_COUNT, "moves the COUNT by zero" |
| S81-C1X-DEAD | 0 (t9 D3 kit generating since 18:06) | t9, t3 event, t4, t10, iq_t1 = 5 | t9 only, and its prediction is final <= 1,500, not <= 999 |
| KV-PV-REBUILD | 0 | v1n M11 (waits a 47 GB rebind copy), v3 a1/a2/a3 (all three refused by the move tool) = 4 | - |
| PLAN-GROWTH, -2, -3, -4, S81-SVC-PLAN | 0 gated growth plans | every growth arm above | - |
| c1x t5/t7/t8, c3x, kv512, lepe_mu, svc_hi x9, 2 columns | 0; no arm post in the bundle | BRIEF ONLY | - |

Sources: EXTRACTED `p/S81-OVFSTOP-10.md:3404-3414,3473-3484,3491-3501`; `p/CLOSURE-SVC-LO-1221.md` 18:31 entry (arm table); `p/S81-COLUMNS-1221.md:88-91,119`; `p/S81-C1X-DEAD-1221.md:72-83`; `p/KV-PV-REBUILD.md:2703,2705-2716`; `p/PLAN-GROWTH-1221.md:1`.
Totals: **11 containers launched; 2 of them can count; 19 named count-capable arms planned and not launched; 0 gated growth plans; 0 units of 39 have M11 and growth running together.** New unrouted units that got their first M11 run after the order: 2 (rs_w__t1, rs__t3), neither predicted to close.

Projection to Dec 31 (ESTIMATE):

| Goal | Today | Expected | Note |
|---|---:|---|---|
| A. Stage 1, 878 units | 839 (835 net) | **842 to 846 gross, 837 to 841 net** | R98 said 841-844. The order adds about +1 to +2 at the top: lepe_nh_mus 0.9, hub_C 0.6, t6 0.5, lepw_mu 0.5, v1n 0.3, t9 0.25, svc_lo 8 units x 0.1, others 0.3. M11 units without a strict M9 pair enter gross only |
| B. HEAD+QC proven, 227 | 75 | **75 to 77** | hd_ctl_n now waits on an owner ruling (M8.S.8); hd_spn stopped; cbf_q00 no result |

Per die: section 5.

---

## 2. Problems (ALL), numbered from Y112. S1 blocks the goal or safety, S2 costs days, S3 hygiene

Owner ids: R2, KE, SR, CR, AUD, TF, OVF, C1X, COL, PLAN (the plan lanes), SVC, CSL, KVP, FF, FW (FLEET-WATCH-1015), OPS.

### 2.1 The owner order: execution

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y112 | S1 | **The order produced 11 containers and 0 gated plans; 2 of the 11 can count, and both are re-routes of units that were already on M11.** 30 of 39 open units still have no job. The bottleneck is plan gating (about 5 h per gated plan, 0 delivered), not hosts (5.35 TB free) | section 1.1; EXTRACTED `h/GAP-AUDIT/GAP-UNITS.tsv`; `p/PLAN-GROWTH-1221.md:1,17` | COORD | One table on the hub tonight, 39 rows: M11 arm id, growth plan sha, owner, ETA to GRT. Empty cells are the work list |
| Y113 | S1 | **The DRT-PLATEAU watchdog cancelled the t6 M11 route (10.3 h, best 337 violations, 334 of them in one 18 x 6.6 um box) at iteration 18 while the count was falling again (1,801 -> 1,180). No DRT checkpoint exists, so the restart begins at iteration 0 (7-10 h).** The same rule will meet lepw_mu's original route now: iteration 17 = 10,585 = 6.4x its best 1,652. The two pin-access arms are judged by the same rule; the tool has no changed-input flag. The fix (PLATEAU-ALLOW) is a request file "implement after PR K" with no author. A cancel is a kill; the owner rule is pause, never kill | EXTRACTED `p/FLEET-WATCH-1015.md:1386`; `p/S81-OVFSTOP-10.md:3375-3378,3391-3394,3421-3422,3521`; `p/FLEET-OPS-R.md:7347` | COORD, FW, TF | Tonight: FW sets DRT-PLATEAU to notice-only (as GRT-LABEL already is: "the watchdog does not cancel") for stage-1 open units, or COORD posts KEEP lines for oth-ubuntu-3593837-1797838326, -4022420-1797903344, -2168285-1797907009. Then the allowance PR with a named author |
| Y114 | S1 | **Four or five plan lanes each cut the same base plan 33aebeb712b4 die-wide, independently.** One t4 cut moves 241 partitions and re-shapes 25 types (12 counted column types, 5 leaf types, kv leaf, svc_6, svc_7_rs, phy_hbm, gunit, stations). Each gated plan is a different die; only one can be the plan of record, and the cuts are not composed by anyone. PLAN-GROWTH found PLAN-GROWTH-3 and -4 price runs in the same place and asks who owns the plan; CLOSURE-SVC-LO asked two plan lanes for the same 8 plans and one declined; S81-C1X-DEAD asked S81-SVC-PLAN for t4/t10/iq_t1 while PLAN-GROWTH works on them. A keep_internal / ride_internal spec error cost the first lane its window | EXTRACTED `p/PLAN-GROWTH-1221.md:6-10,13-17`; `p/CLOSURE-SVC-LO-1221.md` 18:31 entry ("Requests sent to S81-SVC-PLAN and PLAN-GROWTH ... no answer yet"); `p/S81-C1X-DEAD-1221.md:80-83` | COORD, PLAN | One lane owns ONE composite growth spec (all rect rows, ride_internal for every move+grow part), priced and gated once; the other plan lanes supply rows and stop pricing separately. Unit lanes get prep dirs cut from that one sha |
| Y115 | S1 | **Die size: the svc_lo family alone takes the S81 die from 33.03 mm to about 37.8 mm in x at 1.71x (+4.8 mm, 3.8 mm past the 34 mm reticle) or 40.15 mm at 2.5x (+7.1 mm), for a lane-stated P(<= 999) of 0.1 per unit (0.15-0.2 for ARM X).** c1x t4 at 1.5x adds +328 x +276 um (die 33,359 x 26,257) and its lane expects 14,000-40,000 overflow left. svc_hi, c3x, kv512, lepe_mu, iq and t10 growth are unpriced. Nobody has summed the cuts. Not priced at all: the abutment of a wider S81 with the other dies, and the counted types each cut re-shapes (they become outline mismatches: they keep counting under the 12-13 rule, with an owed mark each) | lane EXTRACTED `p/CLOSURE-SVC-LO.md:130`; `p/CLOSURE-SVC-LO-1221.md:32` and 18:31 predictions (a)(b); `p/PLAN-GROWTH-1221.md:6,10`; `p/S81-C1X-DEAD-1221.md:81-84`; ESTIMATE for the sum | COORD | The owner allowed S81 past the reticle; give him the number with the odds in one line: "about 38-40 mm in x for an expected +1 svc_lo unit". Report the composite die size from Y114's single spec before the first kit, and list the counted types it re-shapes |
| Y116 | S2 | **Plan capacity goes to the units furthest from the gate.** t4 (325x), t10 (209x), iq_t1 (115x) and the eight svc_lo units hold the growth lanes; their own lanes predict none closes at the planned size. The nearest units have no growth arm in any post: t9 4,375 (4.4x; its D3 M11 arm predicts <= 1,500), t8 8,374, t5 13,068, t3 20,402, t7 | lane EXTRACTED `p/S81-C1X-DEAD-1221.md:62-68,84`; `p/S81-SVC-PLAN.md:102-107,132-133` | COORD, PLAN, C1X | Both levers on every unit is the order; the queue order is COORD's. Put t9, t8, t5 first in the composite spec (one row or channel each is a small cut) and launch them growth + M11 |
| Y117 | S2 | KV: 0 arms launched. v3: three sub-lanes (KVPVR-V3A1/A2/A3) were opened on geometry written against P17 while the base is P16; every dry run of the move tool is refused (covered taps, reader stages, station bit sites); the tool-free variant is predicted not to close (2.3-2.6 M against 2,757,715). A fourth sub-lane writes --defer-covered; GRT verdict 12-26/27 at best. v1n: waits for a 47 GB rebind copy, no launch time given. KV may not grow, so v3 has no second lever | EXTRACTED `p/KV-PV-REBUILD.md:2705-2716,2725,2759-2771,2662-2664` | KVP, COORD | v1n first: post the rebind ETA and launch the minute it passes (#607 is live). v3: one lane, the tool PR, no parallel sub-lanes until one dry run is accepted |
| Y118 | S2 | **Columns: seven arms for a count of zero.** armW (channels doubled) hit its falsifier; the lane then recommended "no further outline-growth arms"; armW11 and armV11 (growth + M11) run anyway under "every lever at once". The lane's own note says a passing seam merge counts nothing and that the 214 flat columns are held by deck, timing and DRC. The two open column units (cl574, cl911) are untouched. Useful work of the lane: the pivot table and the p6 list | EXTRACTED `p/S81-COLUMNS-1221.md:94-97,88-91,121-124,137-150` | COORD, COL | Let the five finish (no kill), read only armP9 / armP11 (the view fix); start no further seam arms. Lane time goes to the p6 first-screen deck (R2 has not answered the slot request, `:210`) |
| Y119 | S2 | svc_lo: reopened, and four containers run; two are M9 (a control and ARM H). ARM H's placement is on the 9-layer technology and can never be an M11 arm. The lane's M11 predictions at the plan outline are 120x to 3,000x the gate. Also: the 12-18 owner entry already said "go with M11 immediately for all these types"; svc_lo was declared OUT on 12-21 under an M9-only reading and never got an M11 run until 18:30 that day | EXTRACTED `p/CLOSURE-SVC-LO-1221.md` 18:29-18:32 entries; `p/rul.md` 12-18 and 12-21 entries (lines 143, 148) | CSL, COORD | Read M11-RSW at iteration 3 and 9 (4-9 h); the ratio M9/M11 on the same database decides how much of Y115's growth is needed |
| Y120 | S2 | t6, lepw_mu, lepe_nh_mus (the three production routes): t6 restarted from GRT with one changed input (via-in-pin M2, 6 access points), 70 min in iteration 0 at bundle time; lepw_mu's twin arm launched; both predictions (<= 50) are falsified on the originals. S81-C1X-DEAD's read of the t6 box says the cause is the 614-pin M5 row of cp_3 at 0.24 um pitch, not the gap: the halo event may not address it. lepe_nh_mus: 6_final at about 14:15 PST, record NOT-ROUTED (die-PG obligation, 62 islands), a four-step hand sequence, re-record still running at 18:55: **more than 4.5 h from route end and not yet exported** | EXTRACTED `p/S81-OVFSTOP-10.md:3364-3371,3377,3470,3522-3524`; `p/S81-C1X-DEAD-1221.md:50-58` | OVF, TF | The capc5r die-PG sequence has now been done by hand on t1x and lepe_nh_mus and will recur on every M11 slice: rt ships supply_join and the flow writes the obligation evidence (one PR). OVF reads the first pin-access iteration counts before any halo kit is built |

### 2.2 Count pipeline and count integrity

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y121 | S2 | **Lane headlines run ahead of facts, and time stamps are wrong.** KV-PV-REBUILD: "v3 arm a1 + M11 STARTED" (18:30), "KV arms now running" (18:31), then "Nothing bound, gated or launched" (18:37). S81-COLUMNS labels its posts "~12:20 ... ~16:40 PST" while its unit ids show the M11 arms started 02:30-02:36Z = 18:30 PST: the labels are about 6 h off. PLAN-GROWTH writes "~20:00 PST UPDATE" in a file copied at 18:55; S81-OVFSTOP-10 has a "03:20 UTC" entry in a bundle taken 02:55Z | EXTRACTED `p/KV-PV-REBUILD.md:2682,2694,2705`; `p/S81-COLUMNS-1221.md:66,88,89,119,213`; `p/PLAN-GROWTH-1221.md:12`; `p/S81-OVFSTOP-10.md:3491` (unit-id epochs converted by me) | COORD | Lane template: the stamp is `date -u` output, and "running" needs a unit id on the same line |
| Y122 | S1 | **The export path is the next count's bottleneck again.** The rtx pass that started 15:30 PST is copying kv3_hgi_v7 bulk at 0.26 MB/s and holds the lock until up to 21:20 PST; lepe_nh_mus and hub_C queue behind it. #606 (receipt before bulk) is in review round 2, not merged. New: the archive host ran a **Dec 17 exporter for four days** because the installed cron.sh could not stage two new modules and fell back silently (stderr discarded, no MTA); fixed 12-21 11:20, first pass on new code expected 19:00-19:50 | EXTRACTED `p/FLEET-OPS-R.md:7360-7364`; `p/TOOLFIX-PR-1221.md:35-38` | TF, FF, AUD | Merge #606 before the next 6_final. AUD lists the records exported 12-17..12-21 (about 21 new stage-1 units) and says what the old exporter did not check for them (grt_layer_table, routed_tier_check) |
| Y123 | S2 | **Seven counted SIGNED QC parents are signed on a different database than the one counted.** COUNT-AUDIT corrected R98 Y87: the merged-DRC gate applies to all of them; their counted records have merged_gds_drc NOT RUN and no MERGED-DRC row; the signed flag comes from older records (12-04..12-08) of other databases that carry a PASS row. QC signed 175 has no mark for this | lane EXTRACTED `p/COUNT-AUDIT-R98-REPLY-1221.md:3` | AUD, COORD | A tally mark "SIGNED ON ANOTHER DATABASE" for the seven and a per-die count of the class across all four dies; then the owner question. cbf_q00's repair arm is one of the seven: rule before its result is used |
| Y124 | S2 | **#607 was merged with a known tally fail-open (F1) and a renewal gap (F2), and a row was written within minutes.** The writer's owner-reference check was satisfied by COORD adding a plain line shaped to the regex ("OWNER go with M11 for all unrouted types."), because the verbatim owner line fails the pattern. The bind is 48 h (t6 row expires 12-24 02:49Z): a growth + M11 kit needs 12-22 h to GRT plus DRT plus record, so rows written at kit creation can expire mid-route without F2 | EXTRACTED `h/M10-M11-EXCEPTIONS.tsv:158`; `p/rul.md:148-149`; `p/COUNT-AUDIT-M11-OWNER-1221.md:3`; BRIEF ONLY for F1/F2/N1 | TF, COORD | #608 merged before the second owner-unrouted row; a test that an expired row stops nothing already running |
| Y125 | S2 | **NET under the order is undecided, and "GRT total <= 999" is read by no count gate.** An M11 unit without a strict M9 pair counts gross and is shown apart in NET; COORD's question to the owner (do M11 units count in NET) has no answer in the bundle. COUNT-AUDIT found no tally gate that reads the GRT total | EXTRACTED `p/COUNT-AUDIT-M11-OWNER-1221.md:2,6`; `p/rul.md:148` | COORD, AUD | Ask the owner tonight (one line). AUD: the counted-row writer reads the kit's 5_1_grt total and refuses > 999 (the lane already proposes it) |
| Y126 | S2 | DIE-FIT: the 5 PIN-MOVED units were re-read on fresh sha-checked dumps and are STRAP-OR-TAP-POSITION now (good). Left: four PIN-MOVED rows that are not in COUNT-AUDIT's list of 78 (ot_s81sl_leaf__t26, __t37, __t56 on 12-10 dumps, and KV ot_qwen_tp8_pv_join_t with **4,619 moved pins, signed yes**); the two signed S81 units (dsdv_idx_tx_n32, cfg7_seq_bfp) not re-read; rows 612-617 still read stage1 "no" on counted units; no t72 obligation row; 91 units have rows only on an older database (517 fit-checked on the counted db, not 608) | EXTRACTED `h/DIE-FIT.tsv:108,135,171,178,195,581,612-623`; `p/COUNT-AUDIT-R98-REPLY-1221.md:4-5`; no t72 line in `h/DIE-OBLIGATION.tsv` (grep) | AUD, CR | AUD says for each of the four rows whether it is the counted database; if tp8_pv_join is, it is the largest fit defect on a signed unit |
| Y127 | S2 | R2 appended four rows (2 OK with real 96 and 72, 2 FAILED-rc1) straight to the master results.tsv: the retry driver's default output is the master. R2 reported it itself | EXTRACTED `p/SIGN-QC-HEAD-R2.md:1849-1857` | R2, TF | The driver refuses the master path unless a flag names it |
| Y128 | S3 | Carried, unchanged: DIE-OBLIGATION 276 (nl_a0c "real 2", it is 4) and 295 (hd_st_turn "03e3f5731316 = the counted database"); publish inputs line still lacks SWAP-ALLOWED, M10-M11-EXCEPTIONS, OLD-STACK, COUNT-ALIAS, COUNT-DIRECT, CODEX-DNC-LIFT, M11-WAIVER-AUTH; DRC-PROVEN-SERIES out of order (17:11 before 17:05, 18:11 before 18:05); expired pvso_entry__t2 waiver row still present; marks 230 / 214 / 66 / 82 / 376 / 7 of 839 / snapshot 11.0 days / NO READBACK 15 / unscanned 4; BLOCKERS rows 33-37 keep pre-order classes for svc_lo; t3/t4 rows carry a stale lane label | EXTRACTED `h/DIE-OBLIGATION.tsv:276,295`; `h/PUBLISHED-COUNT.txt:32`; `h/DRC-PROVEN-SERIES.tsv` tail; `h/M11-WAIVER-AUTH.tsv:4`; `h/STAGE1-SUMMARY.txt:5-29`; `h/BLOCKERS.tsv:20-21,33-37` | AUD | as R98 Y90, Y92 |

### 2.3 Sign-off chain (goal B)

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y129 | S1 | **Goal B: +0, and the one unit a ruling could add is now behind an owner question.** The windowed-deck positive control was run and goes red (done). The coll_ftc M8.S.8 hit is real geometry: the deck demands 1 um spacing for any M8 edge >= 1 um with no width term; the tech LEF allows 40 nm for thin wires. It is project-wide (counted S81 units carry 28,000-150,000 such pairs; hd_ctl_n has 3), and no unit-level deck ever looked at M8 outside hard-core windows. R2 recommended a class waiver for thin M8; COORD overrode R2's hd_ctl_n acceptance: no count until the owner rules | EXTRACTED `p/CAND-RUNNER-1221.md:76-83,99,103-115`; `p/SIGN-QC-HEAD-R2.md:1859-1865,1911` | COORD | Put the question to the owner tonight with the exact option: adopt the width-qualified form already implemented in tools/die_region_drt (README lines 80-99 call it undecided). Yes = hd_ctl_n +1 and a rule for every later deck |
| Y130 | S2 | Repair recipes: hd_spn arm 3 hit its falsifier (DRT-1231 again; freeze and guide hypotheses both wrong; unit stopped); the tap screen is not a predictor, so the four "affected" units have no path and sle_sc_v2 carries the same risk; sle_sc_v2 is registered as evidence only with a DO_NOT_COUNT marker, so a clean result still needs a second run to count; cbf_q00_m9 registered 23:51Z, no result line 3 h later; the 22 unfrozen nets still unnamed | EXTRACTED `p/SIGN-QC-HEAD-R2.md:1896-1905,1913-1929`; `p/KITLESS-ECO-1221.md:224-228` | R2, KE, COORD | COORD writes now what turns the sle_sc_v2 arm into a candidate if every prediction holds (a lift row naming the marker), so the run is not repeated |
| Y131 | S2 | QC325 was declared out for proven at the R98 disposition; two lanes kept working on it afterwards (PG-landing probe that returns 0 for every variant; nk-LEF review). New fact: the counted children carry VDD/VSS on M5 vertical, the routed-against LEFs on M6 horizontal: landing unproven | EXTRACTED `p/r98.md:4`; `p/CAND-RUNNER-1221.md:117-119`; `p/SIGN-QC-HEAD-R2.md:1882-1886` | COORD | One line: QC325 work stops until the owner answers the waiver question |

### 2.4 Fleet, safety, disk

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y132 | S1 | **Hub disk: intel2 scratch2 191 GB free, falling 24 GB/h, floor 50 GB in 5.9 h (about 00:30 PST).** Top writers: COLUMNS-STAGE2 10 GB/h (the containers R96-R98 asked COORD to rule, fourth review), PLACE-S81-LEAF 9, SIGNOFF-CENSUS 3. The follow runs already log "hub-git-store-check FAIL free 5% < 10%". The hub holds the ledgers, the publish and rt promotion | EXTRACTED `p/FLEET-OPS-R.md:7366,7368,7370` | COORD, FF | Pause (not kill) the COLUMNS-STAGE2 unit oth-ubuntu-2604566-1797843897 on intel2 now; move its kits off the hub before resume |
| Y133 | S2 | Codex-era jobs: FLEET-FIX delivered the table (8 containers: 6 STOP-CANDIDATES, 1 "ASK OWNER": the hd_ctl klayout deck at 239 of 240 GiB resident, silent 10 h). No decision line follows. Still running: svc_lo rs__t3 placer at **136.2 h** (eleventh ask), three epyc14 mdrc runs silent **45.1 h** (ninth review), codex svc_hi rs__t1 / rs__t6 hung 12.6 / 8.2 h on units the order now wants routed at M11 | EXTRACTED `p/FLEET-OPS-R.md:7317-7329`; `p/NOPROG-FIX-1115.md:5294-5306` | COORD | Rule the eight by id tonight (pause, never kill). The hd_ctl deck is a COORD call, not an owner question: with M8.S.8 unruled its result cannot be read as clean anyway |
| Y134 | S2 | Disk and memory otherwise: no memory kill in the window; epyc8 183-184 GB (98 %), the earlier "2 GB/h" was one 10 GB step, source not found; intel3 286 GB with two more arms added (armW11, lepw_mu pin-access; floor 150); epyc10 92 %; epyc13 load 43 and io PSI 3.97 with plan pricing, the t9 kit generation and a 47 GB rebind copy on the same host | EXTRACTED `p/FLEET-OPS-R.md:7331-7335`; `p/COORD.md:9241,9245-9246`; `p/S81-OVFSTOP-10.md:3481` | FF, COORD | epyc13 is where every plan lane works: stagger the copies; put new kits on epyc7 (3.5 TB) |
| Y135 | S3 | Die-level state unchanged and unmeasured (twelfth review): no current die kit on any die; DIE-ASSEMBLY still prints an epoch as a log age; VIEW-CANARY alerts 7 KV + 8 S81 + 1 QC repeat hourly; hosts table still headed "ot-fairshare enforces"; NOPROG header still says the watchdog pauses; MILESTONES newest 12-05; the KV 1278.72 / 1494.72 row question of R98 Y108 unanswered | EXTRACTED `p/DIE-ASSEMBLY.md:835-843`; `p/KV-LANE.md:895`; `p/S81-LANE.md:675`; `p/QC-HEAD-LANE.md:308`; `p/FLEET-OPS-R.md:7350`; `p/NOPROG-FIX-1115.md:5294` | OPS, AUD | as R98 |

### 2.5 Tool PRs and governance

| Id | Sev | Problem | Evidence | Owner | Next action |
|---|---|---|---|---|---|
| Y136 | S2 | **`OT_AUTO_EXPORT=0` set before ot-run is silently dropped** (ot-run forwards an allow-list of variables). Root cause found by R2. The fleet-wide M11 recipe posted this window uses exactly that form in its launch line, as do KITLESS-ECO's re-signs. No fix PR is assigned (R2 offered) | EXTRACTED `p/SIGN-QC-HEAD-R2.md:1887-1894`; `p/CAND-RUNNER-1221.md:122-123`; `p/S81-OVFSTOP-10.md:3437` | TF, OVF | Assign the allow-list PR; OVF corrects the recipe line today (`ot-run ... -- env OT_AUTO_EXPORT=0 ...`) or drops the variable if export is wanted |
| Y137 | S2 | Tool needs of this window with no PR: plateau allowance (Y113), ot-run allow-list (Y136), die-PG evidence in the flow (Y120), results driver default (Y127), COUNT-DIRECT pre-check (R98 Y85), exceptions-writer key check, a single composite growth spec generator (Y114). Open: #606, #608, --defer-covered. One lane (TOOLFIX-PR) writes; Codex is out until 12-27 | EXTRACTED `p/TOOLFIX-PR-1221.md:35-38`; `p/KV-PV-REBUILD.md:2743-2749` | COORD | Order: #606, plateau allowance, #608, allow-list. A second tool lane for the plan generator |
| Y138 | S3 | Codex's 196 self-merged PRs: still no audit post. No line shows the owner was told that Codex is absent until 12-27; OWNER-RULES 12-20 entries still read as if Codex were working | EXTRACTED `p/rul.md:146-147`; no CODEX-MERGE-AUDIT file in `p/` | COORD | as R98 Y111 |

### 2.6 Checks that can pass without looking (mutation: would it go red?), from Z39

| Id | Check | Why it can pass (or fail) without looking | Owner | Action |
|---|---|---|---|---|
| Z39 | M11 admission hold (ot_m12_hold) | sees only kit-wave run-item kits. Five column M11 arms, two svc_lo M11 probes (02:30Z, before #607 was live at 02:48Z) and the t6 pin-access arm started through plain ot-run with no row; the first t6 M11 route ran 10.3 h with no arm row at all. KV's launchers obeyed and waited | TF | say whether the hold is meant to cover ot-run M11 jobs; if yes, plant one and see it refused |
| Z40 | #607 owner-reference check | passes on a line COORD wrote to fit the pattern; the verbatim owner line fails it. Deleting the verbatim entry would not turn it red | TF | match the dated verbatim entry, or record who wrote the matched line |
| Z41 | "GRT total <= 999" | no count gate reads it (Y125) | AUD | writer check + a kit with 1,000 in the test |
| Z42 | Column "M11 GRT: layer-overflow total 0 in 3 min" | against 101,663-117,111 and 2.3-5 h on M9. The M11 arms change three things at once (tech LEF swapped to stack13, M10/M11 tracks, unclamped grt_layers.tcl), so armB11 is not a layer-only control; M4 use reads 1.8-2.0 %. A fall from 117,111 to 0 from two added layers is not credible without a second cause (ESTIMATE) | COL | one GRT on M9 with the unclamped layer file; compare macro OBS and net counts read in the two runs. Judge the arms on DRT only |
| Z43 | OT_AUTO_EXPORT=0 before ot-run | no effect and no warning (Y136) | TF | ot-run warns when a set OT_ variable is not forwarded |
| Z44 | DRT-PLATEAU "3.5x the best for 2 iterations" | fires on the router's late rip-up rise, cannot tell a changed-input arm, and its action is irreversible because DRT keeps no checkpoint (Y113) | FW, TF | replay test with the t6 curve: must not cancel |
| Z45 | HOST-REPORT "TOOL-COPY ok" | printed every hour while the archive host ran a Dec 17 exporter; the check does not cover that host, and the wrapper's failure went to a discarded stderr | FF | the exporter logs its own sha at pass start; TOOL-COPY reads it |
| Z46 | OT-TOOLS-SYNC ALERT | red for 2,282 min with "exit 4", explained as an old installed-vs-rt difference; a real promotion failure would look the same | FF, OPS | split the two conditions |
| Z47 | Windowed deck "no metal/via hit" | control passes for plain spacing only; EOL classes not exercised; a window that does not sit on an M8 pair passes M8.S.8 by position (hd_ctl_n's 39 boxes missed its 3 pairs) | CR, R2 | windows are evidence for the sampled boxes and classes only; say so in the row |
| Z48 | QC325 pg_connectivity PASS | reads the database masters, not the bound child LEFs; the landing probe returns 0 for every variant, including the one the parent was built on | CR | not evidence either way; drop it from the record text |
| Z49 | Tap screen "guides under obstructions" | did not predict DRT-1231 (arm 3 cleared all guides and failed the same) | R2 | retire the screen column |
| Z50 | QC "signed" on the seven parents | the signed flag and the counted database are joined by unit name, not by database (Y123) | AUD | mark when they differ |
| Z51 | Lane time stamps and "STARTED / running" | written by hand, up to 6 h off, ahead of the unit id (Y121) | COORD | template |
| Z52 | Stage-1 die-PG obligation | the lane that needs the tier to read ROUTED also produces the pg_die_obligation.json that turns it (pic2 recipe, kit-local copy of the receipt). No independent read is shown for lepe_nh_mus (ESTIMATE that none exists) | AUD | AUD re-reads the evidence sha and the receipt sha before the counted row |
| Z53 | Carried, no evidence of change | R98 Z26 (COUNT-DIRECT pre-check), Z28-Z30 (recipe exits, FIXED N-1, ceiling refused by the tool), Z32, Z33, Z36, Z37, Z38 | as R98 | as R98 |

---

## 3. Status of R98 items Y85-Y111 and Z25-Z38

| Item | State | Evidence / what is left |
|---|---|---|
| Y85 QC325 COUNT-DIRECT row | **DONE** (row removed, base-checked; file 54 lines, 0 QC325 hits). Writer pre-check rule: NOT SHOWN | `p/COUNT-AUDIT-R98-REPLY-1221.md:2`; `h/COUNT-DIRECT.tsv` |
| Y86 QC325 probably a merged fail | **DONE as a ruling** (out unless the owner waives); work continued after it | `p/r98.md:4`; Y131 |
| Y87 merged gate only on bound parents | **CORRECTED by COUNT-AUDIT**: the gate applies to all seven; they are signed through older records of other databases. Ruling for cbf_q00: NOT SHOWN | `p/COUNT-AUDIT-R98-REPLY-1221.md:3`; Y123 |
| Y88 DIE-FIT denominator | **DONE** (608 any row, 231 none, 517 on the counted db); stale rows not commented | same file `:4`; Y126 |
| Y89 t72 private plan, PIN-MOVED | **PARTLY**: 5 units re-read (tap class); no t72 obligation row, no plan-event owner, 2 signed units not re-read | `h/DIE-FIT.tsv:618-623`; Y126 |
| Y90 carried ledger items | NOT DONE | Y128 |
| Y91 evidence DBs, auto-export | **PARTLY**: root cause found (ot-run allow-list); hold rows NOT SHOWN; no PR | Y136 |
| Y92 carried marks, waiver row | NOT DONE | Y128 |
| Y93 goal B cannot move | CONFIRMED (+0). Owner told: NOT SHOWN | Y129 |
| Y94 cbf_q00 arm | **PARTLY**: ceiling set to M9, cbx ceiling checked; no result; 22 nets unnamed; exit-on-E NOT SHOWN | `p/KITLESS-ECO-1221.md:224-228` |
| Y95 hd_ctl_n / coll_ftc | **PARTLY**: positive control DONE, M8.S.8 box re-run DONE; verdict now an owner question (ninth review without the +1) | Y129 |
| Y96 R2 and DR silent | **DONE**: R2 posts in the bundle; DUMP-REVERIFY 13 of 13 old == new. mdrc runs: NOT DONE (45.1 h) | `p/SIGN-QC-HEAD-R2.md:1849-1929`; `p/DUMP-REVERIFY-1221.md`; Y133 |
| Y97 Y51 re-judge | **DONE**: 75 / 75 real 0, #592 replay 15 / 15. Reader diff for the nl 2 -> 4 drift and tool hash in master rows: NOT DONE | `p/SWEEP-RUNNER-1221.md:122,201-205` |
| Y98 rtx receipt | **PARTLY**: #606 written, in review; not merged; a pass holds the lock now | Y122 |
| Y99 30 of 39 with no job | **NOT DONE by the number** (still 30); a 23-row proposal was posted, ruled NO-ARM-YET, then overtaken by the order | `p/S81-SVC-PLAN.md:102-125`; Y112 |
| Y100 v1n launcher | **PARTLY**: launcher with KVP, rebind copy running, no launch; hub_C at M9 GRT 135, in DRT (lane EXTRACTED) | `p/KV-PV-REBUILD.md:2657,2662-2664` |
| Y101 svc_lo OUT not applied | OVERTAKEN (reopened by the owner). The rs__t3 placer and row3zz still run | Y119, Y133 |
| Y102 KV v3 / v8 / v4n | **PARTLY**: v3 decided (three arms, all refused); hung holder still there (17.6 h); hgi_v8, hgi_v1, v4n no line | `p/NOPROG-FIX-1115.md:5305`; Y117 |
| Y103 columns | NOT DONE for the containers, now a hub-disk risk; arms multiplied | Y118, Y132 |
| Y104 BLOCKERS texts | **PARTLY**: t6 row correct now; path filter NOT SHOWN; stale labels remain | `h/BLOCKERS.tsv:20-22` |
| Y105 idle fleet | SLIGHTLY BETTER: 59 jobs, 5.35 TB free | section 1 |
| Y106 Codex jobs unread | **DONE as a table**; no decision | Y133 |
| Y107 deletes | no new delete loss; one watchdog cancel of a production route | Y113 |
| Y108 die size | NOT DONE; now the main risk | Y115, Y135 |
| Y109 noise | NOT DONE | Y135 |
| Y110 tool PRs | **PARTLY**: #606 in review, #607 merged and live; five needs without a PR | Y137 |
| Y111 merge audit, owner told about Codex | NOT SHOWN | Y138 |
| Z25 merged gate | CORRECTED (see Y87); replaced by Z50 | - |
| Z26 COUNT-DIRECT pre-check | NOT SHOWN | Z53 |
| Z27 OT_AUTO_EXPORT | **PARTLY** (cause found, not fixed) | Z43 |
| Z28 recipe step E | NOT SHOWN | Z53 |
| Z29 FIXED N-1 | NOT DONE | Y130 |
| Z30 empty ceiling | **PARTLY**: set by hand in the corrected arm; tool does not refuse | `p/KITLESS-ECO-1221.md:226` |
| Z31 non-FITS denominator | **DONE** | Y88 |
| Z32 GAP-AUDIT path | NOT SHOWN | - |
| Z33 candidates tier | NOT DONE (24 rows) | `h/CANDIDATES-WAITING.tsv` |
| Z34 Y51 | **DONE** for verdicts; reader diff not | Y97 |
| Z35 windowed control | **DONE** | Z47 for its limits |
| Z36 "rtx unstuck" | NOT DONE | Y122 |
| Z37 marker lift by location | NOT SHOWN | - |
| Z38 carried | NOT SHOWN | Z53 |

Totals over Y85-Y111: DONE 6 (Y85, Y86, Y88, Y96, Y97, Y106); corrected 1 (Y87); PARTLY 9; overtaken 1 (Y101); NOT DONE / NOT SHOWN / confirmed 10. Z25-Z38: DONE 3, PARTLY 2, corrected 1, NOT DONE or NOT SHOWN 8.

---

## 4. Judgement

**Did lane work since R98 move the Dec 31 numbers?** No count moved. Work that can still count: lepe_nh_mus (+1, record and export pending), hub_C (+1 if its DRT converges), the two pin-access arms (+1 each, readings in hours), v1n M11, t9 D3. Work that cannot count by its own text: seven column arms, the four svc_lo probes, ARM H, the QC325 follow-ups, the hd_spn debug pass.

**Wrong or wasteful COORD instructions since R98 (named):**
1. Plan growth given to four lanes on one base plan with no composite owner: duplicate price runs, duplicate requests, one declined request, 0 gated plans (Y114).
2. First plan capacity to t4 / t10 / iq_t1 and svc_lo (100x-3,000x over); none to t9 / t8 / t5 (4x-13x over) (Y116).
3. "Every lever at once" for columns: five more arms after the lane showed the count effect is zero and after channel growth was falsified (Y118).
4. No KEEP line for the three production routes; the watchdog killed t6 at 10.3 h; lepw_mu is at the same point now (Y113).
5. svc_lo declared OUT on an M9-only reading although the 12-18 owner entry already allowed M11 "immediately"; the family got its first M11 run only after the owner repeated the order (Y119).
6. KV v3 split into three sub-lanes before one dry run of the move tool; all three refused; geometry from the wrong plan lineage (Y117).
7. #607 merged with a known fail-open and a reference line written to fit the check (Y124, Z40).
8. QC325 work allowed to continue after the unit was ruled out (Y131).
9. Codex stop-candidates table received at 16:42, no ruling; the hd_ctl deck passed up as an owner question (Y133).
10. Still standing from R96-R98: COLUMNS-STAGE2 on the hub (now 10 GB/h against a 5.9 h floor), the 136 h placer, the 45 h mdrc runs (Y132, Y133).
Right calls: overriding the windowed hd_ctl_n acceptance once M8.S.8 proved project-wide; t6 option (b) on the existing GRT (keeps the M9 pair); the PIN-MOVED re-read before any rebuild; running the positive control.

**Duplicate, ownerless, conflicting lanes.** Duplicate: PLAN-GROWTH, -2, -3, -4 and S81-SVC-PLAN (same plan, same tool, same host); KVPVR-V3A1 / A2 / A3 (one blocker); seven column arms; M9-RSW and ARM H on an M11 day; two lanes on QC325. Ownerless: the plan of record under growth; the plateau-allowance PR; the ot-run allow-list PR; the eight Codex containers; c1x t5 / t7 / t8, c3x, kv512, lepe_mu, svc_hi x9 (no arm post); STAGE2-ECO-FIX (not reachable from the column lane, `p/S81-COLUMNS-1221.md:211`). Conflict: S81-SVC-PLAN's table calls t10 OUT while S81-C1X-DEAD registers its growth arm; the hold stops KV and not S81 (Z39).

---

## 5. Replication outlook per die (ESTIMATE)

| Die | Stage 1 now | By Dec 31 | Signed / proven now | By Dec 31 |
|---|---|---|---|---|
| HEAD | 32 of 32 (1 old-stack) | 32; net 31 | 29 / 17 | 29 / 17 to 18 (hd_ctl_n on the M8.S.8 ruling) |
| QC | 195 of 195 | 195 | 175 / 58 | 175 / 58 to 59 (sle_sc_v2 or cbf_q00 if ruled countable); seven signed parents rest on another database |
| S81 | 438 of 474 | 440 to 444 (lepe_nh_mus, then t6 / lepw_mu, then one of t9 / svc_lo) | 117 / 36 | not a goal |
| KV | 174 of 177 (3 old-stack) | 174 to 176 (hub_C, v1n); v3 unlikely | 88 / 46 | not a goal |

Whole-die replication is not in reach on any die: no current die kit (none at all for S81), stand-in flops and unqualified reset relays in every kit measured, no die detail route (EXTRACTED `p/DIE-MEASURE-R2-1221.md:1,23`; `h/BLOCKERS.tsv:8,10-13`). The growth plans move S81 further from it: 241 partitions shift and 25 counted types change shape per cut.

---

## 6. New vs R98

1. Counts unchanged: 839 / 835 / 409 / 75.
2. Owner orders: M11 for all unrouted types, then growth and M11 together; svc_lo reopened.
3. #607 merged and live on 8 hosts at 18:48; first owner-unrouted row (t6) written.
4. 11 containers launched, 2 count-capable; 0 gated growth plans; KV 0 launched.
5. t6 route cancelled by the watchdog at iteration 18 with no checkpoint; lepw_mu at 10,585 in iteration 17.
6. lepe_nh_mus routed (2 violations), record not yet ROUTED, not exported.
7. svc_lo die cost: +4.8 mm at 1.71x, +7.1 mm at 2.5x; lane odds 0.1-0.2 per unit.
8. armW falsified; column M11 GRT reads total 0 in 3 minutes (unverified control).
9. Y51 finished: 75 / 75 and 15 / 15 unchanged. DUMP-REVERIFY 13 / 13.
10. Positive control run; M8.S.8 is a project-wide deck versus tech-LEF mismatch; hd_ctl_n waits on the owner.
11. hd_spn stopped after arm 3; the tap screen is not a predictor.
12. Seven signed QC parents are signed on another database than the counted one.
13. The archive host ran a Dec 17 exporter for four days (silent fallback), fixed.
14. OT_AUTO_EXPORT=0 before ot-run is dropped; the M11 recipe uses that form.
15. Hub disk falling 24 GB/h, floor in 5.9 h.
16. Five PIN-MOVED units re-read as tap class; four further PIN-MOVED rows unexplained.

## 7. What moves the counts most, and the honest projection (ESTIMATE)

For stage 1 the next three days are decided by four things that are not plans: keeping the watchdog off the three production routes, merging #606 so a finished route is counted in minutes and not after the next bulk copy, turning the hand-made die-PG sequence into flow, and launching v1n when its rebind passes. The owner's order adds real chances only where the gap is small: t9, t8 and t5 with a small cut plus M11; the large growth arms (svc_lo, t4, t10, iq_t1) cost 4.8 to 7.1 mm of die for about one expected unit and cannot report before 12-24. I expect **842 to 846 gross, 837 to 841 net of 878**, against a need of 3.8 a day. For HEAD+QC proven I expect **75 to 77 of 227** against a need of 14.9 a day; the one decision that adds a unit is the M8.S.8 ruling. The owner should get three questions tonight: M8.S.8 width-qualified or not; do M11 units count in NET; and the die-size line for svc_lo.

---
# Codex review: NOT AVAILABLE (usage limit until Dec 27th 10:26 PM)


---
# Codex review: NOT AVAILABLE (usage limit until Dec 27th 10:26 PM)
