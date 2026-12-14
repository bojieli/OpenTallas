# REVIEW R62 (Fable, independent, read-only) — 2026-12-13 15:55 PST

Inputs: the bundle in /tmp/codex_race_r62 only. No host was contacted. Nothing was changed except this file.
Labels: EXTRACTED = read from a bundle file (path given); ESTIMATE = my inference or arithmetic; BRIEF = stated only in BRIEF.md.
"posts L<n>" = line n of posts/latest-posts-tails.txt. "GAP" = GAP-AUDIT/GAP-UNITS.tsv. "TALLY" = STAGE1-TALLY.tsv. "PUB" = PUBLISHED-COUNT.txt. "SUM" = STAGE1-SUMMARY.txt. "BLK row n" = nth data row of BLOCKERS.tsv.
Severity: H = can change a count, lose data or miss Dec 31; M = wastes capacity or hides state; L = hygiene.

Headline state (EXTRACTED, PUB run 1213154339, 15:43): routed 765 of 878 (S81 409/474, HEAD 32/32, QC 193/195, KV 131/177); signed 401 (S81 117, HEAD 29, QC 166, KV 89), unchanged since 12-11; strict DRC 264 = proven 86 + unknown 178; DRC fail 137. Open 113 (S81 65, KV 46, QC 2).

---

## 1. Problems (all found, numbered)

### A. Count integrity

1. **The DRC number 264 is two-thirds unlooked.** 264 = 86 proven + 178 with no sweep result (PUB three-number table). Of the 223 signed units that were looked at, 137 fail (61 %). ESTIMATE: if the 178 fail at the per-die measured rates (S81 5/12, HEAD 14/27, QC 105/146, KV 13/38), about 155 of 401 are clean, not 264. Ruling "unknown counted as passing" is owed since R60-D19. Label: EXTRACTED numbers, ESTIMATE projection. Severity H. Owner: COORD (ruling), SIGNED-DRC-SWEEP2 (sweep).
2. **The signed DRC sweep has stalled.** SIGNED-DRC-SWEEP2 hourly post at 15:39 says "newest result row 2026-12-13T07:40:15" (posts L119): no new result for 8 h; QC 20 not run, 22 failed runs; HEAD 5 failed runs. S81 swept 12 of 117, KV 38 of 89 (PUB "swept" row). EXTRACTED. H. Owner: SIGNED-DRC-SWEEP2, S81-SIGNOFF-OTHER-LANE.
3. **hd_ctl disagrees between the sweep and the tally.** Sweep lists hd_ctl under HEAD real > 0 (posts L119); TALLY row hd_ctl says "fresh drc_truth (real 0 twice)", signed = yes, and PUB's withheld list does not contain hd_ctl. One of the two is on a different database or wrong. HEAD fail may be 15, not 14. EXTRACTED. H. Owner: HEAD-FIX, OPS-LANE.
4. **Sweep totals do not reconcile with PUB.** HEAD: sweep real-0 12 / real>0 10 / failed 5 against PUB proven 13 / fail 14 / unknown 2. QC: sweep 36 / 82 / 22 against PUB 41 / 105 / 20. The derivation (marks plus sweep) is not written anywhere in the bundle; failed sweep runs appear to land in "unknown" and so count as passing. EXTRACTED numbers, ESTIMATE on cause. M. Owner: OPS-LANE.
5. **KV outline rule still not uniform; it got worse.** TALLY: 11 counted KV units carry "KV outline change ... (gate C3 plan d4d0f9ec)" (kv3_hg, hg_v1p3 x3, hg_v1p5, hg_v1p6, io_ft, io_ft_v1, pv_v12e, pv_v8e, pve) while 4 units of the same class are withdrawn as OUTLINE MISMATCH (hg_v1p2, hub_Eo, hub_Wo, sys_c). kv3_hg_v1p5 was added at 15:12 with this mark (COUNT-CHANGES last rows), after R61-D1 asked for one rule. io_ft and io_ft_v1 are signed at the old outline. BRIEF mentions "Rule B", OPS-LANE mentions "Rule A ... 130 -> 129 (ESTIMATE)" (posts L276); neither rule is applied in the tally. EXTRACTED. H. Owner: COORD, OPS-LANE.
6. **The family example kv3_hg_v1p5 is a weak example.** Counted with router DRC 22 and the old-outline mark (TALLY); BLK rows 18, 25, 38 make five hg siblings "wait for the example kv3_hg_v1p5, then rebuild with halo-clear rects". If the mark is true the siblings copy a dead outline; if the mark is stale the mark table is wrong. EXTRACTED / ESTIMATE on consequence. H. Owner: KV-LANE.
7. **Marks cite plan d4d0f9ec; plan of record is 8357b39a; BLK row 2 says the lineage ends at 99cab437 (bound); KV-AREA chain also holds aad524cf (hub_Wi state) and 58dbc382 (shrink).** Five KV plan shas live in one bundle (posts L283-L289, BLK row 2, TALLY layout_replace). COORD has not named the plan of record; only the lane did. EXTRACTED. H. Owner: COORD, KV-AREA-R59.
8. **Codex lineage check is by hand and blind to derived databases.** S81-COL-LANE checked sha 27f1e05557c3 against CODEX-DNC-SHAS.tsv by hand (posts L301, L306). The live drain has no such check (BRIEF: OPTD patch private, off live). A padloop or ECO changes the sha, so a database derived from a Codex DO_NOT_COUNT database passes a sha-identity check. For pv11b73b67 the lane did not state that the source sha 2cb2f800ac2d is absent from the list. EXTRACTED / ESTIMATE on the gap. H. Owner: OPS-LANE.
9. **An export spool record was edited by hand before the drain.** S81-COL-LANE set die = "s81" in spool/76c8047f7cb08ce5.json because OT_EXPORT_DIE did not reach the tool (posts L307). The record was then counted at 14:43. Any other ot-run export since the allow-list was introduced may have die = null rows; nobody has counted them. EXTRACTED. H. Owner: OPS-LANE (patch OPTF), AUTO-EXPORT.
10. **OPTF patch is untested and incomplete by its own text.** "syntax-checked with ast.parse; not run against a job"; in-container path "not verified" (posts L281). Until it is live the lesson recorded is "edit the spool" (posts L308), which is the wrong habit. EXTRACTED. M. Owner: OPS-LANE, COORD (yes/no).
11. **pv11b73b67 was credited against R61-D18.** R61 asked for one rebuilt column per family through the merged deck before further column credit. The unit was counted at 14:43 with "controls not passed; merged deck not run" (TALLY). SUM: all 201 counted columns have no valid deck; 65 have open pins; BRIEF: two columns fail merged DRC physically. EXTRACTED. H. Owner: COORD, S81-COL-LANE.
12. **Columns are 201 of the 409 S81 routed units (49 %) and none is signed** (TALLY: 216 column rows, 201 stage 1, 0 signed). The column seam merge has never produced a database (BLK row 6: DRT-0073 no access point, tile pins under the spine's own M6-M8 obstruction). The S81 routed number rests on units whose assembly path does not yet route. EXTRACTED. H. Owner: S81-COL-LANE, S81-LANE.
13. **ot_s81sl_leaf__t74 is counted routed with 19 M5 shorts on the counted database** (TALLY die_obligation: merged DRC FAILED 31 markers incl. 19 M5 shorts and 4 wrong-net contacts). The stage-1 short scan is "pins-only, not a whole-design check" (SUM). Ruling owed since R60-D19. EXTRACTED. H. Owner: COORD, S81-LANE.
14. **Routed under the current pad gate is 609 of 765** (S81 253 of 409). 156 S81 units count only because they predate the gate; 146 carry DIE-PAD-HITS "in report mode" (TALLY die_obligation). Ruling owed since R60-D19. EXTRACTED. H. Owner: COORD.
15. **ot_s81sl_leaf__t13 is counted on a record whose die-bay read-back failed, and its replacement cannot route.** TALLY: "die-bay read-back FAIL (windows 20, pinface 152.31)"; S81-LANE: new t13 arm FINAL_OVERFLOW 1,559, "dead, needs a taller row" (posts L20). 15 units are counted with a failed read-back (TALLY die_obligation), 15 with none (SUM "NO READBACK"). EXTRACTED. M. Owner: S81-LANE, DIE-S81-KV.
16. **Two ot_s81sl_leaf__t44 rows are both counted** (__clf4ea6d4b and __clf6cf8492; the second has a failed read-back). Ruling owed since R60-D19. EXTRACTED. M. Owner: COORD.
17. **ot_s81_kp4_dchn is counted twice with one database** (S81 and HEAD rows, same sha 3afdd80f74ad, both in PUB's DRC-fail list). 765 routed = 764 distinct databases; 401 signed likewise holds one database twice. EXTRACTED. L. Owner: OPS-LANE.
18. **"Same-database aliases 62" cannot be derived from the tally.** SUM states 62 aliases (HEAD 1, KV 30, QC 26, S81 5) but the alias_of column is empty for all 765 and only one sha repeats. EXTRACTED. M. Owner: OPS-LANE.
19. **hd_tile has no mark in the tally.** BRIEF: clock-spot check fails 3,016 / 3,756, SIGNED-EXCLUDE stays. TALLY row hd_tile: no die_keepout, no die_obligation. It inflates "clean routed, no mark: 262". R61-D8 item not done. EXTRACTED + BRIEF. M. Owner: OPS-LANE.
20. **Owner-accepted cland waiver is not in the tally.** qc_cland_w515_n_d8_local32_codex and sle_cland_w2104_s_s34 still carry "DRC FAIL: 1 real markers" and sit in PUB's withheld 137, although the owner accepted the waiver for exactly these two on 12-13. R60-D7 / R61-D8 not done. EXTRACTED. M. Owner: OPS-LANE.
21. **hd_ctl_n still DRC FAIL, no 2-cycle row.** Owner accepted the ctl_n 2-cycle contract; TALLY still shows real 1 and no MCP note. R60-D9 / R61-D13 not done. EXTRACTED. M. Owner: HEAD-FIX.
22. **30 signed S81 units have no database (PUB); S81-SIGNOFF-OTHER-LANE says 62 (S81-SIGNED-DB-GONE-62.tsv) and "30 unreachable: 22 no plain 6_final.odb + 8 other sha"** (posts L122, L131). Three different figures; "8 other sha" means the counted sha is not the database found. EXTRACTED. H. Owner: S81-SIGNOFF-OTHER-LANE, OPS-LANE.
23. **63 signed units have no record id in the tally; 17 have "no independent signed-record entry"; 62 are signed on "a different record of the same database than the cited"** (TALLY record / signed_record_note). The signed count is tied to databases, not to the cited records. EXTRACTED. M. Owner: OPS-LANE.
24. **64 counted routed units have an empty router-DRC cell; 36 have router DRC > 0** (TALLY drc_router; SUM). Routed is a valid tier for both, but the empty cells are unknown, not zero. EXTRACTED. M. Owner: OPS-LANE.
25. **Outline column is still empty for 739 of 765** (TALLY). R60-D10 / R61-D8 asked for PASS or a reason per row. KV withdrawal of hub_Wo was made on "record width from tally note, not re-measured" (COUNT-CHANGES 07:11). EXTRACTED. M. Owner: OPS-LANE.
26. **Slot check never read the units the shrink plan depends on.** TALLY slot_unchecked = "NOT-CHECKED: not read" for kv3_hub_Ei and kv3_io_cor, two of the three units of plan 58dbc382. EXTRACTED. H. Owner: OPS-LANE, KV-AREA-R59.
27. **33 counted units have no block-pin short scan (S81 21, QC 1, KV 11); it was 30 at R61.** Units are counted before the scan and the backlog grows. The list is still not published. EXTRACTED. M. Owner: OPS-LANE.
28. **"Resolved on explorer 765 / 765, not in the snapshot 0" with an explorer search dated 12-10 19:25** (SUM). About 80 units were added after that search. The line cannot be true as measured; PUB labels it EXTRACTED. Viewable is 509; 256 await pack. EXTRACTED / ESTIMATE on the contradiction. M. Owner: OPS-LANE.
29. **kv3_pc_v1 units are counted routed while stage 2 says they cannot close.** AUTO-CLOSE: TT WNS -992 ps, 5,621 setup ends, "register stage needed" (posts L292); TALLY has 15 units marked "kv3_pc_v1 family reset recovery/slew defect"; a new one (r8e7d31598) was exported at 14:05 from a gen__s2r1__s2r1 directory (posts L252). These 16 will be replaced by a re-registered design. EXTRACTED. M. Owner: KV-LANE.
30. **svc_hi_dsdv_svc_rs__t3_rs is counted and svc_hi_dsdv_svc_rs__t3 stays open as a separate row** (TALLY). Whether _rs / _att rows are replacements or separate plan types is unanswered (R61-D10); the denominator 474 depends on it. EXTRACTED. M. Owner: COORD, S81-SVC-DSDV-LANE.
31. **eng__t1: fail-closed SDC lint FAIL waived by word.** "sdc_lint FAIL (multicycle ... forbidden / unknown SDC command (fail-closed)) ... not a blocker per COORD"; FF hold -96.57 ps FAIL; face_guard not run (posts L130). The owner accepted a 2-cycle contract for hd ctl_n buses only. EXTRACTED. M. Owner: COORD, S81-SIGNOFF-OTHER-LANE.
32. **Old count writers still post hourly.** OPS-WRITEUP and HOURLY-WRITEUP post "639 any / 495 current" every hour (posts L216-L267) beside "One writer" in PUB. 495 = 401 + HBM 94 (consistent); 639 any-plan has no derivation in the bundle. R60-D22 / R61-D20 not done. EXTRACTED. L. Owner: OPS-WRITEUP, HOURLY-WRITEUP.
33. **Signed 401 is flat for 2.6 days** (COUNT-CHANGES: signed +11 on 12-10, +4 on 12-11, 0 on 12-12, 0 on 12-13). EXTRACTED. H. Owner: COORD.

### B. Checks that can pass without looking

34. **Shrink-plan bind "PASS" ran with G0 advisory.** "I ran the bind with G0 advisory (EX_G0_ADVISORY=1), so the bind result does NOT mean G0-clean"; G0 FAIL 31 errors (30 hops over the 405 um reach, worst 506 um; 1 station spacing 410 > 405) (posts L287). EXTRACTED. H. Owner: KV-AREA-R59, COORD.
35. **The no-progress watchdog claims to stop jobs; an 87.6 h job runs.** "the separate noprog.timer watchdog DOES ot-heavy-stop NO-PROGRESS jobs" beside "parent_deck s2close.queue ... no new meaningful log line for 87.6 h" (posts L11-L12). R60-D16 / R61-D15 not done. EXTRACTED. M. Owner: NOPROG-FIX-1115.
36. **Plateau rule v2 is still report-only** ("no lanes/PLATEAU-V2.live", posts L57-L60). Four cancel-eligible kits run on. EXTRACTED. M. Owner: PLATEAU-ACT, COORD.
37. **Disk-rate writer table reads 0 GB/h while the disk falls 39 GB/h.** intel3: every listed lane "0 GB/h", free falling 39 GB/h, "AUTO-RETIRE rc 3 ... deleted 0" (posts L146). intel2: "free 86 GB" and "df before: 75G / df after: 75G; deleted 0" in one line (posts L145). EXTRACTED. H. Owner: FLEET-OPS-R.
38. **PLACE-S81-LEAF status prints the table header instead of the overflow value** for about 20 arms ("PSL_GRT_FINAL Layer Resource Demand Usage (%) Max H / Max V / Total Congestion ...", posts L42). The lane's own state is unreadable. EXTRACTED. M. Owner: PLACE-S81-LEAF.
39. **Thread-cap and host-cap checks are empty.** FLEET table shows "job threads / fairshare cap: ? / ?" and still cites FAIRSHARE-STATUS (posts L135-L144), which is retired (FAIRSHARE-STATUS.txt). "HOST-CAPS ok (0 owned caps)" (posts L133). EXTRACTED. L. Owner: FLEET-OPS-R.
40. **GAP "fix running: yes" means a process exists, not that it addresses the class.** Example: t8 "RUNNING-IN-GRT, 1 job" is one Codex job after 22 attempts while S81-LANE says "t8. No job ... dead" (GAP row t8; posts L21). EXTRACTED. M. Owner: GAP-AUDIT.
41. **GAP misses or misstates live jobs.** t72: GAP DEAD, 0 jobs; S81-LANE: t72d running plus one Codex (posts L20, L22). kv_leaf__t2: state RUNNING, class DEAD. t69: class "S81-GOAL-DONE-NOT-DEAD", text "logs deleted", while it was exported 15:13 and counted 15:43. hub_Wi: class RUNNING-GRT, evidence "floorplan". EXTRACTED. M. Owner: GAP-AUDIT.
42. **Lane attribution by path is wrong for long jobs.** kv3_pv_v12 (21.3 h cpu) and svc_lo_dsdv_svc_rs__t1 (54.6 h cpu) are tagged "[COREGDS-PACK ]" (BLK rows 27, 65). EXTRACTED. L. Owner: GAP-AUDIT.
43. **Stage-1 record of a private column kit fails closed for a tool reason.** pv4cfde03b: "short_scan: NOT RUN ... odb_short_scan.py not in this sign-off bundle", "die_bays: FAIL 0 of 294" (posts L273). Failing closed is right; the bundle is incomplete, so every F5 private kit will fail the same way. EXTRACTED. M. Owner: F5-S81-COLUMNS-FABLE, S81-COL-LANE.
44. **GRT int32 guard is not called at die level** (BLK row 13: die_trial does not call grt_usage.py). Die GRT totals are unguarded. EXTRACTED. M. Owner: OPS-LANE.
45. **Die views are abstracts never compared with the real databases; merged die short scan never run on any die** (BLK rows 5, 9: "taken, not started; COORD 12-11 06:20"). Two days without a start. EXTRACTED. H. Owner: OPS-LANE.

### C. ESTIMATE / EXTRACTED labelling

46. **BRIEF is stale and mixed.** Header says "~12:55 PST" and "759 -> 762"; the files are from 15:20-15:53 and show 765. The R62 additions carry no label. BRIEF lists MILESTONES_and_OWNER_tail.txt, posts/*.md and REVIEW-R59; none is in the bundle. BRIEF. M. Owner: COORD.
47. **Hub free disk has five values in one hour.** 67 GB (BRIEF), 75 GB (df in posts L145), 80 GB (posts L144), 86 GB (posts L145), 88 GB (posts L279). The FLEET load table prints "214GB free disk 98% used" for intel2, mixing memory and disk in one phrase (posts L32). M. Owner: FLEET-OPS-R.
48. **OPS-LANE and DISK-RATE disagree on hub writers, both as measurements.** OPS-LANE: "only grower is moved/.../.git, +1.7 GB/h (ESTIMATE from one 90 s sample)", "I cannot name 5 writers" (posts L279); DISK-RATE: KV-HG-REBUILD 13 GB/h, F3-S81-LEAF 8 GB/h (posts L145). M. Owner: OPS-LANE, FLEET-OPS-R.
49. **Unlabelled time zones.** S81-COL-LANE stamps "12-13 21:50", "22:35" (posts L299, L304) and S81-LANE "19:32", "19:15" (posts L20) are ahead of the wall clock (15:53 PST), so they are UTC without saying so; BLK row 38 and row 45 carry "2026-12-13 19:46" and "18:06". Order of events across lanes cannot be read safely. EXTRACTED. L. Owner: all lanes, COORD.
50. **Non-standard labels.** "RE-MEASURED" (posts L127, L299, L305) and "provisional" under EXTRACTED (posts L48) are used in place of the two agreed labels. L. Owner: S81-COL-LANE, S81-SIGNOFF-OTHER-LANE, CODEX-VISUAL-REVIEW.
51. **PUB labels "viewable / awaiting pack" EXTRACTED from a three-day-old snapshot** (PUB LABELS line; SUM "explorer searched 12-10 19:25"). Should read ESTIMATE until re-searched. L. Owner: OPS-LANE.
52. **KV count effects of Rule A are ESTIMATE and were not followed by a measured run** (posts L276). M. Owner: OPS-LANE.

### D. Wrong tracks

53. **Density and spread arms on units that overflow by one to two orders of magnitude.** t6a: iteration 1 of 10 at 270,752 (stop level 20,000). t72d: 1,472,508 at iteration 6, lane's own ESTIMATE "will not reach ... a stop is likely". t8: 59,127 = 59 x the limit, 22 attempts (posts L20-L21; GAP). These need a row / outline change, as the lane itself says. EXTRACTED. H. Owner: S81-LANE, S81-DIE-BIND (bind lane).
54. **t6 still has two stories.** BLK row 58: "PLACE-S81-LEAF e6-growW arm replaces it"; S81-LANE runs the density arm t6a. R61-D11 not done. EXTRACTED. M. Owner: S81-LANE, COORD.
55. **M9 guide undecided for the third round.** "M9 guide is COORD's decision and needs die route guides" (posts L21). R60-D12, R61-D12. t8 has no lane job. EXTRACTED. H. Owner: COORD.
56. **DSDV c1x family ignores example-first.** Nine c1x siblings are open; t7 died at overflow 60,546 "NOT-CONGESTED fix:none"; t6 dead; t1, t3, t4, t8, t10 are in synth, t5 silent in placement, t9 in GRT (GAP; BLK rows 16, 17, 20, 30). Five to seven kits run a recipe that already failed on a sibling. EXTRACTED. H. Owner: S81-SVC-DSDV-LANE.
57. **Service rs family the same.** 15 open svc rows; seven died at the GRT overflow stop; next-action text is still "[OPS-LANE 12-12 R55: service rows]" (BLK rows 16, 24, 36). No named structural fix. EXTRACTED. H. Owner: S81-SVC-DSDV-LANE.
58. **Stage-2 closes run against the owner's routing focus and end without a result.** AUTO-CLOSE at 14:18-14:39: pc_v1 "register stage needed", t47 rc 137 with 15,153 hold ends open, hd_ctl failed (posts L292-L294). FLEET: 72 GB s2eco rs__t4 on epyc8 and 59 GB s2eco t28 on epyc10, both hosts under the memory alarm (posts L25, L33). EXTRACTED. H. Owner: AUTO-CLOSE, COORD.
59. **Only 47 of 153 containers are in global or detail route** (BLOCKERS header: grt 17, route 30, "other" 89). 77 jobs serve the 114 open units (GAP sums); the other half of the fleet is stage 2, sweeps and Codex arms. EXTRACTED. H. Owner: COORD.
60. **HEAD hd_ctl rebuild with clock-spot reservation fails timing** (clkspot-v2: 5 setup ends, 74 internal hold ends, posts L294) while the signed record has 123 of 856 clock spots occupied (TALLY). 24 HEAD/other units carry "die clock spots not reserved". The fix path for signed HEAD units is not converging. EXTRACTED. H. Owner: HEAD-FIX.
61. **hd_lep0N: two candidates, neither chosen.** v8h 76 real markers (44 shorts), lep0N_w 10 real; "pick one candidate" is the next action since 12-12 (BLK row 1). It is the old-stack unit and the only HEAD clock cell without a legal site (BLK row 4). EXTRACTED. H. Owner: HEAD-LEP0N, HEAD-FIX.
62. **S81 die strap run fails on a known precondition.** q6c strap stack13: "DRD_FAIL: the kit abstracts are not opened over the die clock cells" (posts L48). Run launched by the Codex runner, result addressed to S81-DIE-LANE. EXTRACTED. M. Owner: DIE-S81-KV.
63. **t9: hand-edited split-layout arm** (BRIEF) while a bound plan c288d500 exists. R61-D10 asked to stop it or label it a probe; no receipt. BRIEF. M. Owner: S81-LANE.

### E. Stuck, duplicate, ownerless, conflicting

64. **58 of 114 open units have no job** (GAP: 57 DEAD + 1 QUEUED; S81 31, KV 26). 103 of 114 rows are "same" as the previous run. EXTRACTED. H. Owner: KV-LANE, S81-SVC-DSDV-LANE, S81-COL-LANE, S81-LANE.
65. **Two lanes own 82 of 114 open units.** KV-LANE 46, S81-SVC-DSDV-LANE 36 (GAP live_owner). Owner 12-11: independent items get their own lane. EXTRACTED. H. Owner: COORD.
66. **S81-LANE split not executed.** The lane posted the hand-over list and agreed (posts L22); no second lane is named. R61-D9. EXTRACTED. M. Owner: COORD.
67. **14 KV units have a routed database and no export.** Dead with a final database: pc_v3, pv_v2, pv_v2e, pv_v2n, pv_v6n, pv_v7, pc_v1__cl4ea58a5c__r877307f5d (queued). ECO running: pv, pv_v3n, pv_v3ne, pv_v5, pv_v6e, pv_v8, pc_v1__cl7f648944__r8f64f1de3 (GAP; BLK rows 15, 22, 29). R60-D5 and R61-D6 asked for the scans "today"; no post. BRIEF: 47 VSS M5 slivers on five units wait for the pv_v7 trim, PG unproven. EXTRACTED + BRIEF. H. Owner: KV-LANE.
68. **S81 routed databases without export:** bk_sel__t2 and gunit__t1 (both "PG unpowered"), pv637e5d47, plus t32, t67, pv697f40c9, pv4cfde03b with jobs (GAP). bk_sel, pv637e5d47, pv697f40c9, pv4cfde03b sit under Codex paths and need a lift. EXTRACTED. M. Owner: S81-COL-LANE, S81-LANE.
69. **Same unit, same stage, two hosts.** svc_hi_dsdv_svc_rs__t1 is in the diamond-search legalizer on intel2 (15.7 h, silent 12.1 h) and on epyc10 (10.7 h, silent 6.4 h) (posts L14, L17). R60-D16 asked to stop the first. EXTRACTED. M. Owner: S81-SVC-DSDV-LANE.
70. **svc_lo_dsdv_svc_rs__t1: two placement jobs on epyc9** (8.2 h and 54.6 h cpu, BLK row 65). EXTRACTED. M. Owner: S81-SVC-DSDV-LANE.
71. **kv3_hub_Wi: two builds by two lanes.** KV-AREA-R59 kit on epyc10 at floorplan and KV-LANE resume from GRT on epyc8 (BLK row 41; posts L290). The KV-AREA chain was switched to the shrink state while the hub_Wi kit runs on the backed-up aad524cf state. EXTRACTED. M. Owner: KV-LANE, KV-AREA-R59.
72. **ot_s81sl_leaf__t36: four Codex GRT jobs on four hosts, no lane job**; t5: two Codex jobs; sle_ctl: three Codex jobs, two plateau-dead at 250 and 255 violations for 14 h (GAP; posts L58, L60). Eight open units are Codex-only (GAP), same as R61. EXTRACTED. H. Owner: COORD (assign), S81-LANE, QC-HEAD-LANE.
73. **t7 is worked twice.** S81-LANE t7h on epyc10 and Codex t7ctshot / t7CC on epyc14 (rc 75) (posts L20, L49-L50). t32: three jobs, two Codex, 24 attempts. t67: three jobs. EXTRACTED. M. Owner: S81-LANE.
74. **t29h and t7h lost a cycle to the lane's own config.** config.mk overrode PRE_DETAIL_PLACE_TCL, the blockage was never removed, both failed at detail placement (posts L20). Self-reported and fixed. EXTRACTED. L. Owner: S81-LANE.
75. **Five s2close jobs silent 7-87 h on epyc9** (parent_deck 87.6 h; three "kit s2close.queue" at 7-8.7 h in hold_eco_intern) and slw_su_c__cl92142dac 26.5 h on epyc14 (posts L12-L16). EXTRACTED. M. Owner: AUTO-CLOSE, NOPROG-FIX-1115.
76. **HEAD T4 kit chain failed 38.8 h ago and nobody restarted it.** DIE-ASSEMBLY posts hourly "FT4 chain failed Sat Dec 12 08:59:04 UTC", "newestlog_age_s=139859" (posts L249). Last tile result 09:17: 849 of 851 routed, 18 with violations and rising (12 -> 18) (posts L243). EXTRACTED. H. Owner: DIE-ASSEMBLY.
77. **DIE-QC posts only disk; QC die tiles are static.** "exported 2004 tiles, region.odb deleted 1164" unchanged in every post from 02:41 to 15:42 (posts L64-L116). EXTRACTED. H. Owner: DIE-QC.
78. **S81-SIGNOFF-OTHER-LANE silent 12.5 h** (last post 03:15, 9 of 55 swept, posts L129). KV-SIGNOFF-LANE waits on the shrink decision (posts L288). R61-D19 not done. EXTRACTED. M. Owner: COORD.
79. **Notices go to dead or absent lanes.** PLATEAU-ACT and SMELL-WATCH redirect to QC-PUB, KV-INT-R3, QC-INT-R3 ("dead lane per LIVE-LANES.tsv", posts L56, L150, L154, L156); two cancel notices for sle_ctl go to CODEX-VISUAL-REVIEW (posts L58, L60); pv_v12e went to NOPROG-FLOW-RESUME, not KV-LANE (posts L57). EXTRACTED. M. Owner: PLATEAU-ACT, SMELL-WATCH.
80. **20 or more orphan processes 208-233 h old** from lanes silent for 9 days (PG-AUDIT, NETPIPE, CONG-ARCH, PHYSLOOP, TOOL-SINKLAT, SVC-SCHED, PV-JSRC, LEAF-VIEWEOL), including five PG-AUDIT ot-run clients on epyc7 holding 8-14 GB declarations (posts L170-L189). Reported hourly, never stopped. EXTRACTED. M. Owner: ORPHAN-WATCH, COORD.
81. **An ot-run client has been blocked 8,866 min (6.2 days) on --disk 20 GB** (BLK row 35). EXTRACTED. L. Owner: S81-SVC-DSDV-LANE.
82. **Hub containers 7-15 h old not mapped to lanes** (ids 8e5a76f48602, 4a5572de6050, 0bbe8d706ecf, 8d9ed8ec2d89; posts L279). EXTRACTED. M. Owner: OPS-LANE.
83. **BLOCKERS die rows 1-14 are stale.** Rows 4, 5, 7, 9, 10, 12, 14 carry next actions "reword", "DELETE this row", "keep" from 12-12 02:48 UTC; row 2 is RESOLVED and still listed. About 40 unit rows still say "[OPS-LANE 12-12 R55 ...]" or "COORD next action text to follow". R61-D5 not done. EXTRACTED. M. Owner: GAP-AUDIT, COORD.
84. **svc_hi_dsdv_svc_rs__t3 row still reads "routed database exists, no exported record"** with the path of t3_rs, which is counted (BLK row 64). R61-D5 item not done. EXTRACTED. L. Owner: GAP-AUDIT.
85. **FLEET gives contradictory launch advice within 25 minutes.** 15:07 "launch on epyc13, epyc8, epyc10 first"; 15:28 "epyc10 MEM<100GB, redirect"; 15:30 "stop new launches on epyc8 (queue them on epyc7/epyc14)" while epyc14 is in floor alarm and epyc7 has 152 GB disk (posts L134, L28, L29, L26, L30). EXTRACTED. M. Owner: FLEET-OPS-R.
86. **NOPROG says PAUSED 1; BLOCKERS says paused 0** (posts L11; BLOCKERS header). Owner 12-13: no pausing. R60-D13 (container 8b66517925d4) has no receipt. EXTRACTED. M. Owner: FLEET-OPS-R.
87. **epyc8 auto-hold of S81 stage-2 containers under 150 GB is still armed** ("the auto-hold ... starts only under 150 GB", posts L34) at 179 GB free. This is a pause mechanism the owner removed on 12-13. R60-D13 not done. EXTRACTED. H. Owner: FLEET-OPS-R.

### F. Wasted capacity, agents included

88. **Memory is idle where disk is free and exhausted where jobs are pinned.** epyc13: 751 GB available, 848 GB disk, load 47 of 96. epyc7: 561 GB, load 71. epyc10: 63-76 GB available, load 153-164 of 96. epyc8: 91-141 GB, load 188-225 of 96 (posts L28, L35, L137-L141). S81-LANE pinned t29h and t7h to epyc10 (posts L20). EXTRACTED. H. Owner: COORD, FLEET-OPS-R.
89. **kv3_hg_v1p5 is counted but its 86 GB container still ran on epyc10 at 15:20** (dpkit-kv3_hg_v1p5-910185, posts L25), the largest consumer on the host in memory alarm. BRIEF: a 20 h congfix job and a 44 h abstract job exist for this unit. R61-D7 stop not receipted. EXTRACTED + BRIEF. H. Owner: KV-LANE.
90. **A 31.5 GB bind runs outside ot-run on epyc10** (bind.py for S81-T9-BIND rows/t3, posts L27), unadmitted, on the host with 63 GB available. EXTRACTED. M. Owner: S81-T9-BIND (bind lane).
91. **Kernel and earlyoom kills are happening.** yosys killed by earlyoom at 43 GB on epyc8 (BLK row 54); AUTO-CLOSE clock step rc 137 with host MemAvailable 25 GB, "cause not classified" (posts L293). Swap free is 0 GB on epyc10, epyc13, intel2, intel3 (BLOCKERS header). EXTRACTED. H. Owner: FLEET-OPS-R, COORD.
92. **Codex round 8 runs unattended.** "Round 8 hour 18: 70 registered arms running, 3871 finished, 33 candidates for owner gate, 59 blocked. No count credit." (posts L52). 33 of 3,871 = 0.9 % candidates; nobody is processing them; the runner still launches (15:27-15:33 posts) while Codex is out until Dec 18 21:59. 22 Codex jobs sit on open units (GAP). EXTRACTED. H. Owner: COORD.
93. **Watchers that repeat one line.** CBC-RULES-1119 "CBC-FALLBACK unsigned none" 24 times (posts L191-L214), copied to dead lanes; DIE-ASSEMBLY WATCH 10 times; DIE-QC disk line 27 times; two 639/495 writers 16 times each; FLEET repeats the epyc8 and epyc14 alarms every 10 min. Each is an agent or cron turn with no decision. EXTRACTED. M. Owner: COORD.
94. **Yield per window is not measurable.** +3 routed since R61 for 145-154 running jobs and about 30 posting lanes; agent token use is in no file. R61-D21 not done. EXTRACTED. M. Owner: COORD.
95. **Attempt counts without a change of class.** t32 24 attempts, t8 22, pv5c8f2166 17, pv291547b4 13, pv4cfde03b 10, pv5b02e93b 10 (GAP attempts). EXTRACTED. M. Owner: S81-LANE, S81-COL-LANE.
96. **KV-AREA hub_Wi kit lost 303 min to the scratch3 floor with no alert**, then moved its work directory to scratch2 by symlink (posts L290), adding load to the fuller volume. EXTRACTED. M. Owner: KV-AREA-R59, FLEET-OPS-R.

### G. Disk, memory, safety

97. **Six of eight hosts are at or near the 150 GB floor.** scratch2 free at 15:25-15:42: intel3 55 GB, intel2 67-86, epyc7 152, epyc14 155-156, epyc10 113-174, epyc8 179-180; only epyc9 255 and epyc13 848 are clear (posts L26, L116, L137-L144). Fall rates: intel3 39 GB/h, intel2 31 GB/h, epyc14 25-29 GB/h (posts L145-L147, L116). EXTRACTED. H. Owner: FLEET-OPS-R, OPS-LANE.
98. **intel3's prune service has failed** (UNIT-FAIL: "intel3: ot-disk-autoprune.service", posts L168) and AUTO-RETIRE returns rc 3 there (posts L146), with 55 GB free and falling. EXTRACTED. H. Owner: FLEET-OPS-R.
99. **Below 150 GB the sweep ignores keep markers and deletes unregistered live directories.** pv_v3e: "epyc10 KV-PVPC/sib was removed by ot-sweep at 15:10:35Z 12-13 (no holder entry; marker ignored under 150 GB free)" (BLK row 46); KV-AREA: "gate3/logs/pre.log was swept as well (restored from epyc8...)" (posts L289). With six hosts near the line this now threatens every unregistered kit. Registration is still manual (R60-D14). The owner keeps the autoclean; the missing part is automatic registration at enqueue. EXTRACTED. H. Owner: OPS-LANE.
100. **KV stage-2 hg closes still write 13 GB/h on the hub** (KV-HG-REBUILD, posts L145). R61-D4 asked to stop or move them; they are non-routing work. EXTRACTED. H. Owner: KV-LANE.
101. **The hub's largest item is a 138.6 GB git directory growing 1.7 GB/h** (moved/home__ubuntu__OpenTallas/.git, posts L279-L280). OPS-LANE calls it "the hub's real lever". The queue repository depends on these objects through alternates (standing lesson); deleting or pruning it breaks the queue. The growth itself (41 GB/day, ESTIMATE from the lane's one sample) needs a cause: hourly bulk commits are the likely one. EXTRACTED / ESTIMATE. H. Owner: OPS-LANE, COORD.
102. **Six safe-to-delete hub items are refused by the guard as "in use"** although their units are closed (posts L280). Either processes still hold closed units or the guard is too wide. EXTRACTED. L. Owner: OPS-LANE.
103. **No single disk-floor table.** Floors quoted: 50 GB (DISK-RATE), 150 GB (sweep, scratch3 ROOTSCR, auto-hold), 200 and 230 GB (epyc8), 600 GB (epyc14) (posts L29, L30, L34, L145, L290). R60-D13 / R61-D14 not done. EXTRACTED. M. Owner: FLEET-OPS-R.
104. **Bulk copies eat the same disks.** svc_hi run-items re-pinned after an 80 GB source copy to epyc9 scratch3 (BRIEF); S81-SIGNOFF-OTHER fetched 55 databases to epyc9 and copied 52 to epyc10 (posts L126, L131). BRIEF + EXTRACTED. M. Owner: S81-SVC-DSDV-LANE, S81-SIGNOFF-OTHER-LANE.
105. **256 counted units await pack** (PUB). Their only full copies are on hosts at 97-99 % with a lease-blind sweep. EXTRACTED / ESTIMATE on risk. H. Owner: AUTO-EXPORT, OPS-LANE.
106. **Central checkout is dirty.** Nine modified tracked files (KV recipes, S81 link RTL, die_plan tools) and about 80 untracked files, many shell-redirect accidents ("=", "COORD,", "10620.72", "q[W-1:0]") in /home/ubuntu/OpenTallas (git status snapshot given to this review). AGENTS.md: merge finished work at once; stage by explicit path. EXTRACTED. L. Owner: COORD.

### H. Die size and plan risk

107. **KV fits today with margin, but the growth trend is steep and unpriced.** Die 19,077.12 x 27,043.2 um = 19.08 x 27.04 mm, 515.9 mm2 (posts L286); limit 26 x 33 mm; margin 6.92 mm in x, 5.96 mm in y. Outline changes already taken: hg 1278.72 -> 3818.88 wide, io_ft 1200.96 -> 3741.12, pv 1080 -> 2160, sys_c 2160 -> 4320 (TALLY marks). Open KV work asking for more area: 8 GRT-overflow deaths with fix class spread-rows / LOCAL-DENSITY (BLK rows 25, 28, 44, 46), "wider reserved band (pv_v3)", pc_v1 register stage. No lane states the die size after these. EXTRACTED / ESTIMATE on trend. H. Owner: KV-AREA-R59, KV-LANE.
108. **Shrink plan 58dbc382 trades width for 31 G0 errors and waits on the owner.** Option 1 (accept as advisory) lets KV sign-off start on three units; a 506 um hop against a 405 um reach is a timing risk at die level, not only latency (ESTIMATE). Option 3 shrinks the die by 103.68 um only. EXTRACTED / ESTIMATE. H. Owner: COORD (owner question), KV-AREA-R59.
109. **S81 grows without a size line.** t3 record 1918.08 x 2039.04 against plan 1512 x 1278.72 (2.0 x area); t57 +146 um; t2_att +121 um; t13 and t8 need taller rows; 34.24 mm width recorded at R60. S81 may exceed the reticle, but the owner asked for the size to be reported; no post in the tails gives it. R60-D11 not done. EXTRACTED. M. Owner: DIE-S81-KV, bind lane.
110. **QC cbf_q00_s2 record is 1952.64 x 3352.32 against plan 1235.52 x 2531.52** (2.1 x area; BLK row 49). No ruling (R61-D9). EXTRACTED. M. Owner: QC-HEAD-LANE.
111. **174 counted units are marked "layout to be replaced"** (S81 84, QC 46, KV 43, HEAD 1; SUM), mostly NARROW-CHANNEL and LONG-DATA-LEG. Each replacement can change an outline. EXTRACTED. M. Owner: die lanes.

### I. Codex lanes

112. **No one can lift DO_NOT_COUNT until Dec 18 21:59.** Held behind it: cld01bb4ae, pv5b02e93b (both routed-exported-not-counted, BLK row 32), pv637e5d47, bk_sel__t2, pv697f40c9, pv4cfde03b, pv1619ecc6 (Codex paths), plus the 33 round-8 candidates. R60-D3 / R61-D3 asked the owner question; no receipt. EXTRACTED. H. Owner: COORD.
113. **The Codex runner addresses work to lanes that did not ask for it.** Three ATTN lines to S81-LANE in five minutes, others to S81-DIE-LANE, S81-SVC-DSDV-LANE, QC-SU-PADECO-LANE (posts L44-L51). No lane acknowledges them in the tails. EXTRACTED. M. Owner: COORD.
114. **Codex arms occupy the hosts at the floor.** CODEX-VISUAL-1212 units run on intel3 (55 GB) and epyc14 (155 GB) (posts L146-L147); a 67 GB Codex container (otc-2956881) is the second largest on epyc10 (posts L25). EXTRACTED. M. Owner: COORD.
115. **No Codex review exists for R60, R61 or R62** (BRIEF; R60-D24 launcher approval mode not fixed). The "two independent reviews" premise is one review. BRIEF. M. Owner: COORD.

---

## 2. R61 decisions: receipt or not

Receipt = a post or table in this bundle shows it done. "None" means none in the bundle.

| R61 # | Subject | Receipt | Evidence |
|---|---|---|---|
| 1 | One KV outline rule; plan of record; die size line | PARTIAL: size line and plan named by the lane only; rule not applied (11 counted, 4 withdrawn) | posts L283, L286; TALLY |
| 2 | Codex sha check on live drain; lift-reference column; hash epyc13 | NONE (patch off live) | BRIEF |
| 3 | Codex one-line status; who lifts; hand over 8 Codex-only units | NONE (still 8 Codex-only units, 22 Codex jobs) | GAP |
| 4 | Disk within the hour, intel3 first; stop hub hg closes | NONE (intel3 55 GB, prune failed; hg closes write 13 GB/h) | posts L26, L145, L168 |
| 5 | Split GAP classes; fix rs__t3 row; replace 12-12 texts | NONE | BLK rows 15-66 |
| 6 | PV trim owner + deadline; scan pc_v3, pv_v2, pv_v2n, pv_v6n | NONE | GAP |
| 7 | hg_v1p5: stop congfix, do not hold the export | PARTIAL: exported and counted 15:12; 86 GB container still running 15:20 | COUNT-CHANGES; posts L25 |
| 8 | OPS-LANE queue (5 items) | NONE of the five | TALLY; PUB |
| 9 | Split S81-LANE; rule t3, t57, t2_att, cbf_q00_s2 | PARTIAL: hand-over list posted; no second lane, no rulings | posts L22 |
| 10 | _rs / _att meaning; t9 arm; fix class in launch posts | PARTIAL: fix class now in launch posts; rest none | posts L19-L20 |
| 11 | t6 one story | NONE | posts L20; BLK row 58 |
| 12 | M9 guide; t8 | NONE (third round) | posts L21 |
| 13 | Focus note to HEAD/QC; adopt 8 repairs; hold census; hd_ctl_n row | NONE | TALLY |
| 14 | epyc7 / epyc13 open; one floor table; no launches to epyc8 / epyc9 | PARTIAL: epyc13 named first once; epyc8 and epyc10 named in the same line; no table | posts L134 |
| 15 | Exact-unit stops; plateau v2 live | NONE (parent_deck 87.6 h; rs__t1 now on two hosts) | posts L11-L17, L57-L60 |
| 16 | Hub cull list with shas | PARTIAL: a 32-row TSV is cited, not in the bundle | posts L280 |
| 17 | Count rulings (pad gate, unknown = pass, t74, t44, 30 no-db, hd_tile) | NONE | PUB; TALLY |
| 18 | Column deck question; one rebuilt column per family before credit | NONE; a column was credited at 14:43 | COUNT-CHANGES |
| 19 | S81 / KV sign-off lane status; owner's date | NONE | posts L129 |
| 20 | Stop repeating watchers and 639/495 writers; 68 QC holds | NONE | posts L191-L267 |
| 21 | Agent token use per lane | NONE | - |

Score: 0 done in full, 7 partial, 14 none. Still open from R60 and not repeated above: D13 (epyc8 auto-hold, paused container), D14 (automatic registration), D15 (admission ageing, thread cap), D24 (Codex launcher).

---

## 3. Rates against Dec 31 (18.3 days left from 12-13 16:00 PST)

Achieved rates are EXTRACTED from COUNT-CHANGES.tsv (net per day); needs are arithmetic on PUB.

| Measure | Now | Target | Left | Need / day | Achieved | Verdict (ESTIMATE) |
|---|---|---|---|---|---|---|
| Stage 1, four dies | 765 | 878 | 113 | 6.2 | +17 on 12-12, +21 on 12-13 to 15:43; +3 in the last 3.5 h | Rate is enough on paper; 13 of today's 20 S81 adds are column re-records; 58 of the 113 left have no job |
| Stage 1 S81 | 409 | 474 | 65 | 3.6 | +17 net today | At risk: 31 dead, svc and DSDV families lack a working recipe |
| Stage 1 KV | 131 | 177 | 46 | 2.5 | +4 net today (8 added, 4 withdrawn) | Reachable if the 14 routed databases are exported; 11 counted are at the old outline |
| Stage 1 QC | 193 | 195 | 2 | 0.1 | 0 | cbf_q00_s2 needs an outline ruling; sle_ctl is Codex-only |
| Stage 1 HEAD | 32 | 32 | 0 | - | - | Done at unit level; hd_lep0N is old-stack with 76 real markers |
| Signed (timing), HEAD + QC | 195 | 227 | 32 | 1.7 | 0 for 2.6 days | Not on track |
| Signed with DRC not failing, HEAD + QC | 76 | 227 | 151 | 8.3 | 0 | Not on track |
| Signed with DRC proven, HEAD + QC | 54 | 227 | 173 | 9.5 | 0 | Not on track |
| Signed (timing), four dies | 401 | 878 | 477 | 26 | 0 | Not reachable at any rate seen since 12-08 |
| Signed with DRC proven, four dies | 86 | 878 | 792 | 43 | 0 | Not reachable |
| Die-level route + merged scan | 0 dies | 2 (HEAD, QC) | 2 | - | HEAD tiles 849 / 851, 18 with violations, chain dead 38.8 h; QC tiles static | Not on track |

Replication outlook per die (ESTIMATE on outlook, facts EXTRACTED as cited above):

- **HEAD**: nearest. Unit routing complete. Open: hd_lep0N (two candidates, 76 / 10 real markers, one clock cell without a legal site), clock spots not reserved in the signed kits and the reserved rebuild failing timing (hd_ctl), hd_tile clock-spot fail, 465,858 stand-in flops and unbound reset spine at die level (BLK row 10), T4 chain not restarted. Replication of tiles works (849 / 851); the 18 violating tiles and the two unrouted ones need a lane.
- **QC**: units routed, but 105 of 166 signed fail fresh DRC and the sweep has stopped. 46 layouts to replace, 37 keepout marks, no block-metal comparison (BLK row 9), five types to re-pin (BLK row 12). Die tiles exported (2,004) with no progress today. Replication depends on a mass DRC repair recipe, not on new builds; only two repairs have an owner waiver.
- **S81**: 201 columns counted with no valid deck and a seam merge that does not route; 156 leaf units outside the current pad gate; 65 open with two families (svc rs, DSDV c1x) failing global route by 10-60 x; die clocks out of reach on 14 forwarded clocks and q6 bind errors (BLK row 7). Replication is the weakest here: the counted leaf and column records are largely not the ones the die can take.
- **KV**: 46 open, 14 of them one export away; PV power-trim (47 shorts) unproven; plan identity unsettled (five shas); hg example at the old outline; pc_v1 family needs a register stage; five old-stack hgi units. Die size is inside 26 x 33 mm today. Replication of pv siblings should follow quickly once one trimmed, exported pv unit passes PG.

---

## 4. Decisions COORD should take now

1. Stop counting on unknowns: publish the DRC number as proven 86 with unknown 178 beside it, and restart the signed sweep today on epyc13 (751 GB free). Ask SIGNED-DRC-SWEEP2 why no result since 07:40.
2. Apply one KV outline rule to all 15 marked units in the next tally run and say which: either withdraw the 11 counted (KV 120) or restore the 4 with the same mark. State the plan of record in one COORD line (8357b39a) and correct BLK row 2 and the d4d0f9ec marks.
3. Put the shrink plan to the owner as one question with a recommendation: accept the 31 G0 items as advisory only if a die-level timing check of the 506 um hop is added to KV sign-off; otherwise option 2. Before either, have OPS-LANE run the slot check on hub_Ei, io_cor and io_cor_v1.
4. Disk, in this order within the hour: repair ot-disk-autoprune on intel3; stop or move the KV-HG-REBUILD stage-2 closes off the hub; stop new launches on intel3 and intel2; send new work to epyc13 and epyc9 only. Do not approve deletion or pruning of the 138.6 GB hub git directory; ask OPS-LANE for the cause of its 1.7 GB/h growth.
5. Make input-holder registration automatic at enqueue today (R60-D14). Until then every lane registers its live kit directories now, because the sweep ignores keep markers under 150 GB and six hosts are near that line.
6. Remove the epyc8 auto-hold and the one paused container (owner 12-13: no pausing). Publish one floor table.
7. Move memory, not jobs: tell lanes to stop pinning epyc10 and epyc8; place the next launches on epyc13 and epyc7. Stop the 86 GB kv3_hg_v1p5 container by exact unit after KV-LANE confirms the counted record does not depend on it. Put the S81-T9-BIND bind under ot-run.
8. Codex: decide in one line whether round 8 keeps running unattended. Recommended: stop launching new arms, keep the arms in detail route, hand the 8 Codex-only units (t36, t5, t8, sle_ctl, pv697f40c9, pv4cfde03b, iq_C__t1, pvso_entry__t1) to named lanes, and ask the owner who may lift DO_NOT_COUNT until Dec 18.
9. Turn the Codex check on in the live drain and make it follow lineage (source sha), not only byte identity. Have OPS-LANE state the source-sha result for pv11b73b67 and scan the INDEX for rows written with die = null.
10. Approve or reject the OPTF patch after the one-job test OPS-LANE proposed; forbid hand edits of spool files in the meantime.
11. KV-LANE: export, short-scan and PG-check the seven dead routed databases today; one owner and a time for the pv_v7 trim proof. Split KV-LANE: PV, PC and hub / hg each get a lane.
12. Split S81-SVC-DSDV-LANE (36 units) into service and DSDV. Enforce example-first: stop the c1x siblings still in synth and placement until one c1x routes; the same for the rs family. Each family posts a named structural fix, not a density value.
13. S81-LANE: stop t6a and t72d now (270,752 and 1,472,508 overflow); send t6, t8, t13, t72 to the bind lane as row-growth cases with a size line each. Name the second S81 lane for t36, t5, t3, t57, bk_sel.
14. Decide the M9 guide today (third request). If no die route guides exist, say so and re-class t8 as an outline change.
15. Columns: no further column credit until one rebuilt column per family passes the merged deck; state how the 201 counted will be re-proven. Fix the F5 sign-off bundle (odb_short_scan.py missing).
16. Count rulings, one line each: t74 (19 shorts), pad gate (765 against 609), second t44, ot_s81_kp4_dchn counted twice, the no-database figure (30, 62 or 55), hd_ctl sweep conflict, hd_tile mark, the two cland waivers, the hd_ctl_n 2-cycle row, _rs / _att rows.
17. Stage 2 under the routing focus: stop AUTO-CLOSE runs on units that end "register stage needed" or sit on hosts under the memory alarm; keep HEAD and QC DRC repairs on epyc7 and epyc13.
18. Stops by exact unit after the owner lane confirms: parent_deck (87.6 h), the three silent epyc9 s2close jobs, slw_su_c__cl92142dac, both rs__t1 legalizer runs, the second svc_lo rs__t1 placement, the two plateau-dead sle_ctl arms, kv3_pv_v12e and kv3_pv_v5ne (or name their end-of-route ECO owner). Turn plateau v2 live. Correct the watchdog claim.
19. HEAD: restart or close the T4 chain; pick the hd_lep0N candidate; say what replaces clkspot-v2 for hd_ctl. Ask DIE-QC for a tile status line, not a disk line.
20. Retire the repeating writers (two 639/495 writers, CBC-RULES-1119, DIE-ASSEMBLY watch, DIE-QC disk line, duplicate FLEET alarms) and stop the orphan processes listed by ORPHAN-WATCH after one confirmation round.
21. GAP-AUDIT: fix job detection (t72, t8, t69, hub_Wi), the COREGDS-PACK attribution, and replace every 12-12 next-action text. Delete or rewrite BLK rows 2, 4, 5, 7, 9, 12, 14 as their own notes say.
22. Ask S81-SIGNOFF-OTHER-LANE and KV-SIGNOFF-LANE for a status line; get the owner's date for S81 + KV sign-off in writing. On this evidence sign-off of all four dies by Dec 31 is not reachable, and HEAD + QC sign-off needs 8-10 clean units a day against 0 today.
23. Require every post to state its time zone, and only the two labels EXTRACTED and ESTIMATE.
24. Record agent token use per lane per window (R61-D21) so the next review can judge yield.

---

## 5. Limits of this review

- No host, database or tool was touched; nothing was re-measured.
- Only the tails of 24 lane posts were available. KV-LANE, HEAD-FIX, QC-HEAD-LANE, S81-SVC-DSDV-LANE, hub-coord, CODEX-VISUAL-1212 and F3-S81-LEAF have no text in the tails, so "no receipt" means none in this bundle; a lane may have posted outside it.
- MILESTONES_and_OWNER_tail.txt, posts/*.md and the full R59-R61 problem lists are named in BRIEF.md but absent; R60 and R61 were checked from their decision lists only, not from their 113 items.
- Facts marked BRIEF (hub 67 GB, culls, the hg_v1p5 jobs, hd_tile 3,016 / 3,756, the pv_v7 trim, Rule B, OPTD) rest on BRIEF.md alone.
- Item 5-6: the "KV outline change" mark is read as "the counted record is at the old outline". If those records were rebuilt at the new width the marks are stale and the problem is mark hygiene, not count.
- Item 8: I could not check whether 2cb2f800ac2d is in CODEX-DNC-SHAS.tsv; the table is not in the bundle.
- Item 1 projection and the outlook paragraphs are ESTIMATE; per-die failure rates come from small samples (S81 12 swept).
- Item 89 assumes the 86 GB container is the congfix or abstract job named in the brief, not a job the counted record needs.
- Item 101: the cause of the git growth is a guess; only the size and one 90 s sample are in the post.
- Stamps in several posts are UTC without a label; event order across lanes was inferred.
- Agent token use is in no file.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
