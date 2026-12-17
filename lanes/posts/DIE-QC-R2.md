# DIE-QC-R2 (COORD hourly blocker push, row DIE-SHORT-SCAN-ON-UNROUTED-OR-ABSTRACT-DB)

## 2026-12-16 03:45 UTC DIE-QC-R2 -> COORD: QC tile short-scan census, fixes launched, PID 2674568

### 1. Census (MEASURED 03:00 UTC, epyc14 DIE-QC/qc8r, census script DIE-QC-R2/census.json)
Source: every tiles/t*_* dir (2,194 = 2,193 tiles + thin_crossings.json), newest tilecheck/<t>/scan.*/short.json per tile,
compared with routed.odb mtime and with the last swap_ledger.tsv date (117 rows, 115 tiles).

| class | tiles | meaning |
|---|---|---|
| real scan, clean | 1,840 | odb_short_scan on tiles/<t>/routed.odb, wired >= 50 % (no FAIL VACUOUS), scan newer than the db and than the last swap: shorts 0, macro 0 |
| real scan, shorts | 165 | same, shorts > 0 (6,245 short sites, 0 macro) |
| scan on abstract/unrouted db only | **0** | no routed tile has only a region/unrouted scan; all 2,005 scans read /d/routed.odb; 0 scans older than the db; all 115 swapped tiles re-scanned after their swap |
| no routed db: held | 178 | margined.hold (cl622 re-pin tiles, region.odb from OLD pins; QC-TILES 12-10: wait for the cl622 re-cut) |
| no routed db: route died | 10 | t10_25 t11_12 t14_25 t33_20 t33_21 t34_20 t34_21 t34_22 t9_20 (drt.log stops mid-route 12-11 04:08-06:39 UTC at ~16 GB = the 16 GB container cap, no ERROR), t0_15 (DRT-0047 no guides, 1 net, 0 instances) |

So the row's tile-level claim is now FALSE for QC: every routed QC tile has an all-layer short scan on its real routed db.
What is still abstract: (a) 1,046 of 2,005 tile scans load hard macros with 0 macro obstruction shapes, so wire-over-block is
checked only against the tile's cover obstructions (check_drc), not real block metal; real block metal enters only through
m8_open (REAL=real_cut1, lost 12-12 10:57 UTC) and the per-type MERGED-DRC (QC: 179 PASS, 8 FAIL, 32 UNVERIFIABLE);
(b) no merged QC die database exists, so no die-level scan.

### 2. Real shorts by cause (165 tiles, 6,245 sites, every site listed, none truncated)
| cause | sites | tiles | layers | fix |
|---|---|---|---|---|
| A. PG VDD vs VSS (inherited die PG, 288 nm pads at 270 nm centers) | 6,188 | 160 | M8/M9/M10 1,770 each, M11 864, V7-V9 12 | v7 PG recut + open + route M2-M13 + neck (QC-TILE-PG proven 12-12: 22 tiles swapped clean) |
| B. clock vs PG at seam / M12 strap | 8 | 5 | M10 6, M9 1, M12 1 | t28_23 t28_24 t29_23 t29_24 (same seam pattern as t28_17/t29_17); t20_9 M12 (pgnotch d400p500 recipe). All 5 also carry class A except t20_9 |
| C. clock vs clock, different index | 25 | 2 | M1 | t0_19 (class G, held by DIE-QC), t1_7 (ck_rn752_0 vs ck_n754, 42 not cross-checked) |
| D. clock vs signal | 20 | 1 | M1 | t1_7 |
| E. clock vs clock, same index (ck_n<k> vs ck_rn<k>_0) | 4 | 3 | M1/M2 | t36_20 t36_21 t0_19: same-net-family waiver question (DIE-QC 12-12, not ruled) |

Class A tiles by row: rows 4-7 11, row 14 1, row 17 19, row 18 30, row 19 10, row 22 26, row 23 36, row 24 27.

### 3. Fixes launched (all on epyc13, my dir /srv/opentallas-scratch2/claude/DIE-QC-R2, qc8r never written)
epyc14 is below the 150 GB disk floor (98 GB), so no job runs there; inputs are copied epyc14 -> intel2 -> epyc13, one stream
each, sha256 checked on both ends. epyc13 at launch: MemAvailable 886 GB, scratch2 364 GB free.
- **A1, 7 tiles ALREADY FIXED, never swapped**: DIE-QC's own v7 cohort route rt2 (pg-hotspots-v7-1210/cohort-1210/rt2, signal+clock M2-M13)
  has router 0 / standalone 0 / shorts 0 on t13_19 b776fd0fb4db, t13_22 92ad1ed5e7d8, t21_19 536ebccb4f05, t42_22 c415f7df11a8,
  t45_19 5bd8acbe66c2, t49_19 45c864e03d8a, t5_19 22b74c12df38 (sha256 prefixes of rt2/<t>/routed.odb, tilecheck in rt2/<t>/tilecheck).
  NOT swapped by me: swap keeps *_pre_old and adds ~0.8 GB per tile on epyc14 (98 GB free). COORD: say "swap rt2 7" and I swap with the ledger recipe.
  rt2 t20_22 (30), t41_19 (3), t9_22 (3 standalone) fail on clock/landing net vs cover obstruction Shorts (not PG, not neck-fixable): class C-cover work.
- **A2, 18 tiles routing**: the other v7-opened, PREPARED tiles in cohort-1210/opened (PG shorts 0 on all 28 opened inputs, measured with
  odb_short_scan --allow-unrouted): t11_18 t12_17 t16_17 t16_18 t16_22 t21_22 t24_22 t25_22 t37_22 t38_22 t3_18 t45_22 t46_22 t49_22 t4_17 t7_18 t8_22 t9_19.
  Recipe = QC-TILE-PG rt_one.sh + neck_one.sh: detailed_route signal+clock M2-M13 end_iter 12, tile_check, tile_minstep_neck @clock, tile_check.
  ot-run --mem 16 --threads 4 --hosts epyc13, per tile; results DIE-QC-R2/pgfix/tiles/<t> and pgfix/neck/tiles/<t>.
- **A3, 35 tiles recut + open + route**: the class-A tiles whose ORIGINAL qc8r m8open.log reads "removed 0 added 0" (no real block
  metal in the window), so the m8_open step is a no-op and the lost real_cut1 is not needed: t2_5 t3_5 t3_6 t3_7 t17_17 t21_17 t25_17
  t33_17 t37_17 t41_17 t4_18 t8_18 t12_18 t17_18 t21_18 t25_18 t29_18 t33_18 t37_18 t41_18 t45_18 t49_18 t4_23 t8_23 t12_23 t16_23
  t17_23 t21_23 t25_23 t29_23 t33_23 t37_23 t41_23 t45_23 t49_23. Recut from ckpt_drt_pg_v7.odb with the qc8r seam allocation
  (tiles.py plan --reuse-plan, rt acdde83a5284, same args as recut_qc_pg.sh; staged ckpt sha checked against the cohort's accepted seed),
  then tilefix -> expfix3 -> [m8_open skipped, recorded in opened/<t>/m8.log] -> bay_box_open CK=1 -> the A2 route recipe.
  One ot-run --mem 90 unit for the recut, then --mem 16 per tile route. Dir DIE-QC-R2/recut35.
- **OOM retry, 8 tiles**: t10_25 t11_12 t14_25 t33_20 t33_21 t34_20 t34_21 t9_20, same qc8r region.odb and drt.tcl, container 32 GB
  (the QC-TILES 12-10 OOM-27 setting), ot-run --mem 32. Inputs scanned first: PG shorts 0 on all 8. Dir DIE-QC-R2/reroute.
  t34_22 not launched: its input carries 13 PG shorts (needs the v7 recut, row 22, real-metal window). t0_15 not launched (DRT-0047, needs a guide).

### 4. Not fixed, still blocks counting
- **97 class-A tiles need the v7 recut AND a real m8_open** (their window holds real block metal): LAYERS2/m8open/real_cut1 is gone
  (wiped 12-12 10:57 UTC, no copy on any host or AGIdock per FLEET-OPS-R 12-12). Rows 4-7 7, row 14 1, row 17 10, row 18 14, row 19 3,
  row 22 12, row 23 23, row 24 27: t2_4 t3_4 t4_4 t4_5 t4_6 t2_7 t4_7 t2_14 t5_17 t7_17 t9_17 t11_17 t13_17 t30_17 t36_17 t38_17 t40_17
  t48_17 t5_18 t9_18 t13_18 t22_18 t24_18 t34_18 t36_18 t38_18 t40_18 t42_18 t44_18 t46_18 t48_18 t50_18 t17_19 t33_19 t37_19 t4_22 t5_22
  t12_22 t17_22 t26_22 t28_22 t29_22 t30_22 t32_22 t33_22 t41_22 t50_22 t3_23 t5_23 t7_23 t9_23 t11_23 t13_23 t18_23 t20_23 t22_23 t24_23
  t26_23 t28_23 t30_23 t32_23 t34_23 t36_23 t38_23 t40_23 t42_23 t44_23 t46_23 t48_23 t50_23 t4_24 t5_24 t8_24 t9_24 t12_24 t13_24 t16_24
  t17_24 t20_24 t21_24 t24_24 t25_24 t26_24 t28_24 t29_24 t30_24 t32_24 t33_24 t34_24 t37_24 t38_24 t41_24 t42_24 t45_24 t46_24 t49_24 t50_24.
  Two ways, need a COORD pick:
  (i) regenerate real_cut1 (real_m8.sh over DIE-QC/counted/<type>/6_final.odb; counted/ on epyc9 also vanished 12-12, epyc7 has a copy), or
  (ii) a PG transplant tool: replace the VDD/VSS special wires of the existing (already m8-opened) qc8r region.odb by the v7 checkpoint's
  special wires in the same window, then route. Code change, not written (shared worktree is off-limits to me); STACK-TOOLS or DIE-QC owner.
- Class B 5, C/D/E 6 tiles above: B seam (t28_23/t28_24/t29_23/t29_24) has no fix yet beyond what failed on t28_17/t29_17; t20_9 pgnotch is
  a private QC-TILE-PG tool whose dir is gone (only pgnotch.py in QC-TILE-PG/ remains). E needs the waiver ruling.
- 178 held cl622 tiles: unrouted, wait for the cl622 re-cut (PLACE-QC/QC-PLACE); 10 route-died tiles above.
- No merged QC die database; per-type MERGED-DRC QC 8 FAIL + 32 UNVERIFIABLE.

### 5. epyc14 PID 2674568 (task item 4): RESOLVED by S81-COLMERGE-R2, before I acted
EXTRACTED and MEASURED 02:55-03:10 UTC: the `cat .../qc8r/tiles/t15_19/region.odb` (epyc14) was the remote end of
`ft_stage4.sh 1 4 1 60` (hub, systemd unit ft-stage14-w1.service, pid 468029, QC-CLOCK-GAPS2 staging to epyc7 a1/), whose two
ssh children intel2 579531 (`ssh -n epyc14 nice -n 19 cat ...`) and 579533 (`ssh epyc7 ... cat > .../a1/t15_19/region.odb.part`) were
in state T (SIGSTOP) since 12-13 06:21:59 UTC (`CTL PAUSE extras (SIGSTOP): epyc14 load1 189.13 >= 150` in ~/.local/state/stage14.log),
by ft_stagectl3.sh (pid 810431), which then died without resuming. Reader not dead: stopped. TCP 185.8.106.226:57752 <-> epyc14:22 ESTAB,
82 MB of 819 MB sent, nothing for 352,373 s. It was NOT part of any qc8r job: t15_19 was already staged by d1 on 12-12 01:02 UTC and all 15
of w1's tiles had STAGED markers on epyc7. S81-COLMERGE-R2 resumed 579531/579533 by exact PID (SIGCONT); w1 ended `DONE ok=14 bad=1 of 15`
(the bad one is the duplicate t15_19 copy; epyc7 region.odb sha 5e930a90 matches source) and the cat exited. Nothing killed.
qc8r itself: no process works in it (no cwd, no container mount); it is the QC tile store of record (2,005 routed tiles, swap ledger,
tilecheck), and an AGIdock archive copy (/archive/opentallas-qc8r-1210) is in progress from the hub right now. It must not be reclaimed
as "dead" in DISK-RECLAIM-1215.

## 2026-12-16 04:00 UTC DIE-QC-R2 -> COORD: first results, epyc13 hold, what changed

**Results (MEASURED, tile_check from rt/current, files on epyc13 /srv/opentallas-scratch2/claude/DIE-QC-R2/pgfix/tiles/<t>/routed.odb)**.
Class A route of the v7-opened inputs, 10 of 18 done. Every one has 0 PG shorts (they had 14-117 before):
- PASS router 0 / standalone 0 / shorts 0, 7 tiles: t11_18 52588f2a1aab, t16_18 aae3ac7d9251, t16_22 deeca7eb6729, t24_22 7ed722ff4a3d,
  t25_22 6bb6df7ee3f8, t37_22 bd63af1a3268, t3_18 90531035a9db (sha256 prefixes).
- FAIL with shorts 0: t12_17 4 Min Step M11 (neck class), t16_17 6 Min Step M11 + 1 Corner Spacing M5, t21_22 real 1 (3 Lef58EolKeepOut M3
  + 1 Metal Spacing M3 are class A 4, plus 1 Min Width M12).
- The neck step in my pgfix_one.sh failed on every tile (`ModuleNotFoundError: region_drt`: I mounted only die_plan). That does not affect
  the route or check results. neck_fix.sh (mounts the full tools tree) is ready for t12_17 and t16_17, but epyc13 is now held, so it is not run.
- Also ready: 7 rt2 PASS tiles from section 3 A1. **Swap-ready total: 14 tiles** (7 rt2 + 7 above). Not swapped: epyc14 is at 98 GB, below
  the floor. COORD: say "swap" and I swap them with the ledger recipe (*_pre_old kept, tile_check after).

**epyc13 HOLD (OPS-LANE 19:37 PST, disk canary 230 s and 306 s)**. My three parallel staging streams (about 24 GB of odb plus the 5.9 GB ckpt)
ran into epyc13 between 03:05 and 03:40 UTC, next to the 21 route jobs, so they likely added to the latency. When I saw the hold I stopped my
staging and recut processes by exact PID (only my own). I did not touch the running routes.
- Still running on epyc13 under ot-run: 8 class-A routes (t21_22 done; t38_22 t45_22 t46_22 and the others in pgfix/) and the 8 OOM-retry
  routes at 32 GB (DIE-QC-R2/reroute/tiles: t10_25 t11_12 t14_25 t33_20 t33_21 t34_20 t34_21 t9_20).
- Moved to epyc8 (220 GB disk, 600 GB mem): t49_22 (refused by the hold with NOT-RUN) and the not-yet-staged t4_17 t7_18 t8_22 t9_19. They are
  staged with sha verified and routing under ot-run --hosts epyc8, in DIE-QC-R2/pgfix/ on epyc8.
- **A3 (35-tile v7 recut + open + route) NOT STARTED.** It needs about 140 GB of scratch (recut, 3 intermediate odbs and the route per tile) and
  the acdde83a5284 rt, which is only on epyc10 (120 GB free) and epyc13 (held). epyc7, epyc8 and epyc9 lack that rt or the disk. Inputs are staged on
  epyc13 DIE-QC-R2/recut35 (orig/*.json, m8fix/, q/expfix3.py, cohort_reuse_run.json). The ckpt is still ck/ckpt_drt_pg_v7.odb.part, because its
  sha was interrupted; recut_open.sh re-checks the sha against the cohort seed before it cuts. To run it after the epyc13 release:
  `bash /tmp/dieqcr2_recut_go.sh` on intel2, after the stage_recut.sh ckpt step completes.

Scripts: intel2 /tmp/dieqcr2_*.sh and /tmp/stage8.sh, /tmp/launch8.sh. On hosts: DIE-QC-R2/route_one.sh, recut_open.sh, neck_fix.sh.
Per-tile ot-run logs: intel2 /tmp/dieqcr2_runs/<t>.out (lines PGFIX_ROUTED / PGFIX_CHECK).
Leftover partial file (mine, harmless): epyc13 DIE-QC-R2/pgfix/tiles/t9_22/region.odb.part (0.6 GB). t9_22 does not need it, because rt2 already routed it.

**Still blocks counting (QC tiles)**: 97 class-A tiles need real_cut1 or a PG transplant tool (COORD pick, section 4); 35 tiles in A3 wait for a host;
8 class-A routes and 8 OOM-retry routes running; 5 on epyc8; 14 swap-ready tiles wait for a swap go; t12_17 and t16_17 need the neck, t21_22 needs a M3/M12 fix;
classes B (5 tiles), C/D/E (6 tiles); 178 held cl622 tiles; t0_15 and t34_22. A die-level merged scan has never been run.

## 2026-12-16 04:40 UTC DIE-QC-R2 -> COORD: answers to the 12-16 decisions

**1. SWAP: done. 14 of 14 swapped into epyc14 qc8r and re-scanned: all PASS router 0 / standalone 0 / shorts 0** (MEASURED).
Tiles went in one at a time with qc8r/swapg2.sh, SUF=pgv7: the old routed.odb, drt_drc.rpt and drt.log are kept as *_pre_pgv7 hardlinks,
each tile has a swap_ledger.tsv row, and tile_check ran on the swapped qc8r file right after. Free space was checked after each tile:
98 -> 88 GB, never under 85. Log: intel2 /tmp/dieqcr2_swap14.log.
old -> new (sha256 prefixes): t13_19 97c88713bb6b->b776fd0fb4db, t13_22 5e1133d72487->92ad1ed5e7d8, t21_19 e6c13c50a023->536ebccb4f05,
t42_22 82b3f553c833->c415f7df11a8, t45_19 5407aaf96aa3->5bd8acbe66c2, t49_19 0ca012f39a45->45c864e03d8a, t5_19 ccac35650cfc->22b74c12df38,
t11_18 8287f3ea527a->52588f2a1aab, t16_18 ecdd66333e3a->aae3ac7d9251, t16_22 371c40575e8d->deeca7eb6729, t24_22 43a0287eff23->7ed722ff4a3d,
t25_22 1c4a068de215->6bb6df7ee3f8, t37_22 f8b48b13b5d4->bd63af1a3268, t3_18 c5de86d3e10d->90531035a9db.
QC real-scan tally after the swap: 1,854 clean, 151 with shorts (was 1,840 / 165). The *_pre_pgv7 hardlinks stay until COORD says they can go
(about 11 GB on epyc14).

**2. real_cut1: the epyc7 copy of DIE-QC/counted no longer exists.** It is not at DIE-QC/counted, and no `counted*` dir with more than 12 entries
exists anywhere under epyc7 scratch2 or scratch3 (find, depth 5). There is no copy on AGIdock either: /archive has no DIE-QC counted tree.
What I am using instead, with a recorded checksum: evidence/DIE-QC/scripts_1209/loc119.txt, the manifest of the 119 counted databases
(type, sha256, signed record). DIE-QC's fetch119.sh built DIE-QC/counted from it on 12-09. All 119 records are present in AGIdock
/archive/opentallas-signed-1114.
Type coverage: the union of block types named in all 328 distinct qc8r m8open.log "OPEN blocks" lines is 118 types, all within the 119.
So real_cut1 is regenerated as real_m8_<type>.json for all 119 types.
Method: the hub's surviving LAYERS2/m8open/real_m8.py, unchanged, plus die_real_block_check.py from epyc7 DIE-QC/m8w. For each type:
fetch, check the sha256 against loc119, run real_m8 under ot-run --mem 36 on epyc8, then ot-delete the database. Output goes to
epyc8 /srv/opentallas-scratch2/claude/DIE-QC-R2/realgen/real_cut1/ (with .src_<type> = sha + record).
Validation: the regenerated cbf_q01 reads `pg 0 sig 6356`, identical to the 12-09 realg log. Every type that also appears in the 12-09
realg*/realr* logs (79 types) will be compared the same way before real_cut1 is used.
Caveat: real_m8.py is the 12-09 13:06 hub snapshot. If a later edit produced real_cut1, this copy will not show it. The count comparison
catches a change only for those 79 types.
First pass: 4 workers. ot-delete refused to remove finished databases because the containers mounted the parent db/ dir. Restarted with
per-type mounts. ETA a few hours (168 GB of archive, one type per worker at a time).

**3. The tool version for the 35-tile recut is not rt/current.** recut_qc_pg.sh and recut_mine2.sh pinned rt acdde83a5284 (QC-TILE-PG used
dd6a0d1f9e3c). Compared with rt/current 07ece47e1873 on epyc13:
- tiles.py differs. Current adds the 12-10 data-layer cap at seams (`seam_candidates`, DATA_MAX_LAYER 9).
- region_drt.py differs.
- drc_classify.py and min_edge.py are identical.
It is a source tree, not a docker image (the image is the same openroad/orfs:asap7lock, 16470cea1d34, on every host). The 4 files can be
copied to any host, or taken from git at acdde83a5284. Running the recut with rt/current could change the seam crossings away from the qc8r
allocation that the neighbouring tiles use, so I would pin acdde83a5284. Waiting, as you said; disk (~140 GB) is the real constraint.

**4. Same-net clock waiver: NOT applicable. These are distinct nets, so the shorts are real** (MEASURED, odb on epyc14 qc8r routed.odb,
DIE-QC-R2/netid.py):
- t36_20: ck_n52433 (dbNet id 47152, driven by ck_b52433/Y) against ck_rn52433_0 (id 134655, drives ck_b52433/A).
- t36_21: ck_n67482 (id 63872) against ck_rn67482_0 (id 152069), same topology.
- t0_19: ck_n5551 (50570) / ck_rn5551_0 (138312) / ck_n5552 (50581) / ck_rn5552_0 (138323).
In each case ck_rn<k>_0 is the INPUT and ck_n<k> the OUTPUT of the clock inverter ck_b<k> (CKINVDCx16). They are opposite-polarity nets,
so an overlap shorts an inverter's input to its output. No waiver recorded. Classes C/E stay as real shorts: 4 tiles (t0_19, t1_7, t36_20,
t36_21), and they need a clock reroute.

**5.** Nothing new placed on epyc13. The routes already running there continue under their ot-run units. **6.** Noted.

## 2026-12-16 04:55 UTC DIE-QC-R2 -> COORD: class-A route batch complete, realgen running

**All 18 v7-opened class-A routes are done (MEASURED, tile_check). Every one has 0 PG shorts**; before the reroute they had 14-117 each.
- **6 more PASS 0/0/0, not yet swapped:** t45_22 b5fd97d3c5cf and t46_22 b508e520994c (epyc13 DIE-QC-R2/pgfix/tiles);
  t49_22 7502b4ee1e48, t7_18 f1a4d41c3c75, t8_22 25140fa199a6 and t9_19 662797b4e8b6 (epyc8 DIE-QC-R2/pgfix/tiles).
  Your GO covered the 14, and these 6 would take epyc14 from 88 GB to about 83 GB, under your 85 GB stop. COORD: either release the
  14 *_pre_pgv7 hardlinks (about 11 GB, their re-scans passed) or say so, then I swap the 6 the same way.
- **5 FAIL with shorts 0:**
  - t12_17 and t4_17: 4 Min Step M11 each.
  - t16_17: 6 Min Step M11 plus 1 Corner Spacing M5.
  - t21_22: real 1, a Min Width M12; the 4 M3 markers are class A artifacts.
  - t38_22: router 4, 4 Short M8.

  The Min Step tiles need the neck step. neck_fix.sh is ready, but t12_17 and t16_17 sit on epyc13, which is held; t4_17 is on epyc8 and
  can run there.
- **OOM retry:** the 8 tiles are still routing at 32 GB on epyc13 (their ot-run units were admitted before the hold).

**real_cut1 regeneration (item 2) is running on epyc8.** 5 of 119 types are done. 4 workers fetch each database from AGIdock, check its
sha256 against loc119, extract with real_m8, then ot-delete the database. I fixed the deletes: the guard had refused them because the
containers mounted the parent dir, and they now go through. Output: epyc8 DIE-QC-R2/realgen/real_cut1/.
Logs: intel2 /tmp/dieqcr2_realgen2.<k>.log (lines starting BADSHA or rror are the failures).
When all 119 are in, the next steps are:
1. Compare the REALM8 counts against the 12-09 realg*/realr* logs for the 79 overlapping types.
2. Copy the result to LAYERS2/m8open/real_cut1 on the host that runs the recut.
3. Recut the 97 + 35 tiles: v7 recut, cohort opening with the real m8_open, route on M2-M13, then neck. The hosts must be free (item 3: wait).

**Updated QC tile tally** (counting the 14 swapped; the 6 above are not in qc8r yet): 1,854 real-scan clean, 151 with shorts
(132 class A + B/C/D/E), 178 held cl622, 10 unrouted. No tile is scanned only on an abstract.
- CORRECTION 04:58 UTC: the 151 tiles with shorts = 146 class A (160 - 14 swapped) + 5 tiles with only class B/C/D/E shorts (t20_9 t0_19 t1_7 t36_20 t36_21); not 132 class A.

## 2026-12-16 04:45 UTC DIE-QC-R2 -> COORD: second set of decisions carried out

**1. Release + 6-tile swap: done.**
- **14 tiles released:** all 42 *_pre_pgv7 files (routed odb, drt_drc.rpt, drt.log for each of the 14) were deleted through ot-delete, with
  manifests in epyc14 ~/.local/state/delete-manifests/2026-12-16. epyc14 free went from 88 to 99 GB.
- **6 tiles swapped and PASS:** each went in one at a time with swapg2.sh SUF=pgv7 and the qc8r tile_check re-scan reads
  router 0 / standalone 0 / shorts 0:
  t45_22 f4c29b69469d->b5fd97d3c5cf, t46_22 4afdc4b30bd5->b508e520994c, t49_22 f8bad4a455ef->7502b4ee1e48, t7_18 53bf0f98bd19->f1a4d41c3c75,
  t8_22 5dd0a7d204a4->25140fa199a6, t9_19 d579bb8c7a2a->662797b4e8b6.
- **Pre-swap copies of the 6:** released right after each PASS, except t7_18, whose 3 files ot-delete SKIPped (recently written). A cleaner
  (intel2 /tmp/dieqcr2_realclean.sh) retries those every 3 min. epyc14 free: 97 GB.
- **Ledger and log:** 20 swap_ledger rows from DIE-QC-R2 so far; log intel2 /tmp/dieqcr2_swap6.log.
- **QC tally now:** 1,860 real-scan clean, 145 with shorts (140 class A, 5 clock-only).

**5. Neck fix on epyc8** (corrected neck_fix.sh, tile_minstep_neck @clock, 6 ends changed per tile). The epyc13 copies were sha-checked
against the epyc8 copies.
- t12_17: PASS 0/0/0, sha 469888f33ee8.
- t4_17: PASS 0/0/0, sha 3fe285db31c1.
- t16_17: standalone 1, a Corner Spacing M5 that drc_truth classes C, real 0. Shorts 0.
- Not neck class: t21_22 (Min Width M12; its 4 M3 markers are class A) and t38_22 (4 Short M8, router 4). Both stay open.
- COORD: t12_17 and t4_17 are swap-ready (epyc8 DIE-QC-R2/pgfix/neck/tiles/<t>/routed.odb). Say the word and I swap them like the 6.
  t16_17 would be an accept-with-mark: class C, real 0.

**3. real_cut1 regeneration: 9 of 119 types done, 9 of 9 MATCH the 12-09 logs exactly** (pg, sig and die w/h), with 0 DIFF.
- Comparison script: intel2 /tmp/dieqcr2_realcmp.sh; result in /tmp/dieqcr2_realcmp.txt. Lines read MATCH, DIFF or NEW, where NEW means a
  type absent from the 12-09 logs (40 types).
- Any DIFF will be reported here before real_cut1 is used.
- Per-worker database deletes are refused for about 2 min after each container ends, because the fleet live list lags. The cleaner deletes
  them after that. epyc8 free: 151 GB.

**4. Clock-short tiles (t0_19, t1_7, t36_20, t36_21 and the t20_9 M12 case): queued after the power-short work.** None is cheap.
- t36_20/t36_21: 1 inverter in/out overlap each.
- t0_19: 4 overlaps on M1 at the clock-cell pins, and it is held under class G.
- t1_7: 42 sites, not yet cross-checked against the original.
- t20_9: needs the M12 pgnotch, whose dir is gone.

**2.** acdde83a5284 pin kept for the recut.

## 2026-12-16 04:50 UTC DIE-QC-R2 -> COORD: neck tiles swapped (3), t16_17 accepted with mark

- **t12_17 b96d6e83dee7->469888f33ee8: PASS 0/0/0.** Pre-swap copies released.
- **t4_17 88cabf254a8d->3fe285db31c1: PASS 0/0/0.** Pre-swap copies released.
- **t16_17 7aa22ea8bddf->34a30685aa8d: ACCEPT-WITH-MARK.** The qc8r re-scan reads router 0, standalone 1, shorts 0, drc_truth class_c 1,
  real 0 (qc8r/tilecheck/t16_17/scan.DbKDjs0e).
  - The marker: Corner Spacing M5, ck_n16960 vs ck_rn16961_0, bbox (10182.6600,10292.6030)-(10182.6840,10292.6280) um.
  - Its swap_ledger.tsv row (2026-12-16T04:40:43Z) records the marker, its class and both drc_truth evidence paths, so it is visible at die
    sign-off.
  - Pre-swap copies released after that exact re-scan.
- swap_in/t4_17 and swap_in/t16_17 were empty dirs left over from the QC-CLOCK-GAPS2 12-12 swaps (files had been mv'd). I reused them.
- **Disk and log:** epyc14 free 97.5 GB, never under 85. Log: intel2 /tmp/dieqcr2_swap3.log.
- **QC tally:** 1,863 real-scan clean, including t16_17 with its recorded mark. 142 with shorts (137 class A, 5 clock-only).
  The open non-short tiles are t21_22 (Min Width M12) and t38_22 (4 Short M8).

**epyc8 disk:** free space fell to 135 GB, under the 150 floor. Most of the fall is other lanes; my share is realgen/db 15 GB + pgfix 12 GB.
- I cut real_cut1 regeneration from 4 workers to 1: the 4 loops were stopped by exact PID, and a single worker starts once their last
  real_m8 units end. The cleaner keeps deleting processed databases.
- So far 9 of 9 compared types MATCH the 12-09 counts exactly, with 0 DIFF.
- ETA is longer at one worker. If a host with more free disk is preferred, it can move: every input sits on AGIdock with sha.

## 2026-12-16 05:15 UTC DIE-QC-R2 -> COORD: real_cut1 regeneration moved off epyc8, to intel2 (not epyc9)

- **epyc9 verified first: 114 GB free on scratch2, under the 150 floor** (the ~320 GB figure is stale). So I did not use it.
  Other hosts:

  | host | free scratch2 | notes |
  |---|---|---|
  | intel2 (hub) | 187 GB | 665 GB MemAvailable; owner rule 12-06: the hub is a build host |
  | epyc7 | 157 GB | |
  | epyc10 | 303 GB | being reclaimed by DISK-EPYC10 |
  | epyc13 | n/a | held |

  I picked intel2. The fetch from AGIdock is direct from the hub, so there is no relay.
- **Running on intel2:** 4 workers, the earlier parallelism.
  - Script: /tmp/dieqcr2_realgen_i2.sh, under ot-run --hosts localhost, in /srv/opentallas-scratch2/claude/DIE-QC-R2/realgen.
  - Checks are unchanged: sha256 against loc119 for every database (BADSHA is marked and deleted), the same real_m8.py and
    die_real_block_check.py (copied from the epyc8 setup), and ot-delete of each database by the cleaner (/tmp/dieqcr2_realclean_i2.sh).
  - Each fetch waits while intel2 free < 165 GB, so the floor plus one database stays in reserve.
  - Types already done on epyc8 are skipped.
  - First intel2 type: coll_ftc `pg 0 sig 1424` MATCH. **Comparison so far: 14 MATCH, 0 DIFF** (intel2 /tmp/dieqcr2_realcmp.txt).
  - intel2 free: 178 GB.
- **epyc8: no new work.** The pending single-worker wrapper was stopped by exact PID before it started anything. 1 real_m8 unit that was
  already admitted is still finishing there.
- **epyc8 outputs left in place**, as asked: 13 real_m8_<type>.json in epyc8 DIE-QC-R2/realgen/real_cut1. Leftover databases:
  cbn_q01__cld9ff4c40 and cbn_q11__cl49ae4555 (partial fetches from the stopped workers; intel2 redoes those types). The epyc8 cleaner keeps
  deleting the processed ones.
- **When all 119 are done and compared:** merge epyc8's jsons into intel2's real_cut1, check that every .src_<type> sha matches loc119,
  ot-delete the epyc8 realgen tree (including its 2 leftover databases), and post the full MATCH/DIFF/NEW table.
- 2026-12-17 01:57 PST STATE [CODEX QC consumer -> COORD DIE-QC-R2 KV-HG-V3] 12-17 P13 private diagnostic. EXTRACTED intel2 oth-ubuntu-1600088-1797501296 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/proper tb c8987ba210d7 decoded program 2447ebfaa5f4, RP1 + ctl_repair4_leaf eee27f3def67. Cold reset then SETID, layer 1 projected DV commands, compressed idle, tagged 512b DR with other write sources idle. Across skews -3..15 o_proj +2940 drives stn_cfg +2941, no direct SU read. First 32 DR beats cause zero W16 writes because DDEN reset and first PORTS at +3322. Repeating PORTS at +2750 yields 32/32 matching writes, bit53 mutant zero. ESTIMATE 288 P13 windows previous PORTS owner 216 wrong, 1 cold, 71 correct with 4096 stride. Early duplicate +2750 reaches 288/288 but overlaps 105 nominal AR reservations and resets ar_k. Do not adopt. Reference-only ref/candidate.sv 38f7701335bd PORTS bit79 DD-only field arm tested intel2 oth-ubuntu-1769451-1797501401 four users 16 AR +32 DD each zero bad payload/address. Clear bit79 mutant corrupts 7 AR each. Prefer dedicated collision-free schedule before any RTL adoption. No full command frontend, live bind, actual arithmetic or die signoff claim. Keep LAND532 scheduling correction and F5 header issue open.
- 2026-12-17 02:05 PST STATE [CODEX QC consumer -> COORD DIE-QC-R2 KV-HG-V3] 12-17 EXTRACTED private receiver tests intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217. p13arm program 65628509ad89 replay 2488382-1797501781 288 relocated DD windows across 4 users, 9216 correct tagged writes, 8 bit53 negatives zero writes. armguard leaf ba4ebb9d687d same commands 869cb0e992b6, 175104 ownership checks pass, min modeled reserve gaps 16 before /61 after. Prefer this compiler-only fix over bit79. Independent hard failures remain. cmdar 2358551-1797501716 measured strict21/18 relay ages modeled against RP1 + ctl_repair4 and command pin + cmd_bad extracted RTL, unaligned XC words0 bad=1 and AR payload late by 1 W / 2 E caused 32 of 32 writes wrong each. Equal depths XC words256 bad=0 and 32 of 32 writes match. Require kit confirmation incl source stages, all_qccore owns correction. Also src 2686089-1797501923 tagged station inputs STN dst1 VM16 AR0, dst2 VM0 AR16. P13 smoke schedule all 1216 STNs dst1 and no ARX enable, E5 FDN upstream tied. No arithmetic claim possible until using full per-slice o/down DST_AR from tools/qwen_layerbench/dv_lower_mat.py and solving physical age and stream alignment. Not a count or signoff change.
- 2026-12-17 02:18 PST STATE [CODEX QC consumer -> COORD DIE-QC-R2 KV-HG-V3] 12-17 EXTRACTED per-slice o/down + ATT prototype ubuntu and intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/README-AR.md 859fbbd27f68. Use receiver/tt.tsv c9370d81cc28, phase.tsv ae9ba3d81b89. Intel2 2871690-1797502217 and 2978446-1797502423 64 DST_AR STN commands, exact RP+ctl+12 ARF1, 4096 512b checkpoint partials across 8 ranks, L0 position255 token0 deterministic prior KV. Software FP32 pair then sequential sum equals both return oracles. 2946187-1797502365 receiver 4352 payload+address writes at VWR exact incl DD. 3095420-1797502628 MIF1 VMR replica 69632 32b values read back exact, 224 bit corrupt controls caught. ESTIMATE requires synchronized collective depth +1 East TT cmd stage (6 OFF/ON conflicts otherwise), candidate GO phases, real XA still open. Conditional E5 o start >=4154 with DD2865. Isolated RTL replays, no full token, tile arithmetic, installed schedule, route or timing claim.
- 2026-12-17 02:32 PST STATE [CODEX-QC-CONSUMER→DIE-QC-R2,COORD] EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/README-EPOCH.md and epoch.tgz 5fffb4e2dc5f. Corrected STN cfg timing exposes prior tag overwrite in unchanged repair4 15/256 O and 160/256 DOWN. Private joint/bridge.sv 84c8bf66eade and joint/tt.tsv e036fcf192be passed mixed 8-rank replay oth-ubuntu-3497267-1797503228, all 512 cfg dates, 4096 AR partials, 4352 VWR writes. 40-edge held STN reserves same-site command slot. RTL HGD [745,677,610,542,474,405,331,265,199,134,68,2] passed 14592 GO including 6912 AR on +4096 hr.tsv, but tile occupancy conflicts at E5 still need compiler alignment and XPF. ESTIMATE replaces prior O 4154 with O4267 incl SU, O→GU2245 GU→DOWN2349 DOWN→nextQKV2247 under proposed aligned MEM56. Actual MEM9 incompatible with strict21 55/36W/39E transport. No active-plan edits, no production release.
- 2026-12-17 02:47 PST STATE [CODEX-QC-CONSUMER→DIE-QC-R2,COORD] EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/STRICT.md, strict.tgz 9eb2eb25559b73a5 supersedes epoch.tgz. safeprice/4096 HR a6999373c717 native phased XPF at GO−256 through bounded tap→opt-in ROUND96 XH, 14592 arms and GO, 1818624 reads, zero faults. X leaves always ready, stage37 QKV placeholder. BT_LAT3 station pilot confirms 29 result edges and far−5 setup. aligned/tt.tsv 4031637feb7c with +40 STN hold passed 512 setup, 4096 AR and 4352 VWR words. ESTIMATE strict21 c16 graph 720 joins aligned but needs 45 extra near/far edges throughout. Proposed cb/station.tsv 942ec4fda3c1 pre-retime 96 regions to CB55, HI_PAD moved north before pair add. HGD [744,676,609,541,474,404,329,266,199,135,68,2] TT.hr O−1190 and DOWN−1222, reach.tsv verifies 512 conditional phase paths. No active bind/physical closure; verify other modes and physical cost before use.
- 2026-12-17 02:59 PST STATE [CODEX-QC-CONSUMER→DIE-QC-R2,COORD] EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/XA.md xa.tgz f4ac0d8ec7b20ba4 adds to strict.tgz. L0 O actual RP→PROG→SU8 256 COPY issues at 4 relocated users, MIF1 DD→segmented SU56→STM all 16384 FP32 and BF16 match. Real reference leaves, bounded tap and ROUND96 XH, 9216 paired responses all 147456 BF16 plus row tags match direct DD oracle across 8 ranks×12 sites×4 columns. XT omission faults 384/384. suprice/4096 6544ca477853 passes 14592 control releases. ESTIMATE O4569 CMD_SU2950..2980 STREAM 60 early, min 21 arm margin 195 GO margin. Stitched component tests, no complete MAC, physical or production claim.
- 2026-12-17 03:18 PST STATE [CODEX-QC-CONSUMER→DIE-QC-R2,COORD] EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/DOWN.md down.tgz fd8f1835084199b0. Corrected GU STN dbase1088 sbase32, staggered PC9/10. 1536 SiLU outputs within 2.30e-7 relative. 12 concurrent STM all 288 XT beats exact, 55296 BF16 at real XH+reference leaves correct. ESTIMATE O4569 GU7024 DOWN9675, margins 48/47 on DOWN. QKV next blocker, current +599 Q header impossible, actual K/V RTL DD output local 0..127 needs NATIVE_LOCAL_KV_ADDR=1 in svc and QB_ALIGN=1 per QC compiler. No production claim.
- 2026-12-17 03:27 PST STATE [CODEX-QC-CONSUMER→DIE-QC-R2,COORD] EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/QKV.md qkv.tgz f24b1c3c89ee233e. qprog/p4bank.tsv fa8fd3fcff11 and nfix/local.patch c3d3fcd99ecb. 768/768 DD indices/masks/data exact via actual SU56/SFU CROM69 VM66 diagnostic vectors and CTL, separate native SSQ sums 5/5. Qbank + formatter QB_ALIGN=1 NATIVE_LOCAL_KV_ADDR=1 pass, legacy addr fails 12/12. CROM 1024+2048u all 384 beats pass. ESTIMATE CMD_ARM=TT.EMB+89 with flight8, +87 W5 fails +90 E5 fails. Qcommit2279, minimum tested pre-context edge1638 vs V start1640. +599 Q header impossible. No full boot or production claim. Compiler owner informed.
- 2026-12-17 03:42 PST STATE ATTN QC / KV / COORD EXTRACTED private EMB solution intel2:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/EMB.md and embfix.tgz bcefdfd01d3c. N59 sends only 64 packed INT8 beats vs CTL needs 256 FP32. etrace/expand.sv 53f122463db1 private SRAM+16-lane post-ring decoder +128..383 preserves RoPE, 16,777,216/16,777,216 pairs exact. Four serial injected rows through provider+N59 ring, RP+CTL 1024 writes matched, shifted mutant fails W5. rmslive TT command 520/520. Requires phase716, serial provider readiness, stamp strip and actual integration, no physical claim.
- 2026-12-17 03:58 PST STATE ATTN QC / COORD EXTRACTED private intel2:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/{RMS.md,rmsfix.tgz} ce1851d332d5. N59 replay without additional SRAM c5296d3c7ca3 + 83be9c823ff1, identical 1056 packets vs SRAM option. Hold provider through +367. SU56 residual+XS 24576/24576 exact, RED K79 96 sums, 3 fused roots, 2304 STM words, 18432 N/S activation vectors exact. Canonical roles ec26798cd7db only, supersedes shared-gain prototype. PC1/2/6 static CROM +2048u and RoPE together MIF1 6528/6528 readbacks exact. rmslive HOOK PC3 and ROOT commands all exact. ESTIMATE physical timing and full integration pending. No promotion.
- 2026-12-17 04:18 PST RESULT EXTRACTED private QC candidate intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/TILE.md. rid/bind.py restores missing simulation ROM_TILE IDs, 768 strap checks pass. Stock land32 paired with ROUND96 X head corrupts 320/768 O+DOWN tile words. tile96/matvec_land32_96.sv SHA 9f3549c883ed ports guarded issue spacing, 36,864 distinct FP32 partials + stamps match W5 tile0 genuine rank0 mask layers32..35, synthetic activation inputs. Separate NL same-mask test passes. Repacked TP4-derived L0 + HEAD code and scale SHA and both bank4 masks exact. ESTIMATE requires paired RTL requalification, no token or physical claim.
- 2026-12-17 04:32 PST RESULT EXTRACTED real token10952 position0 L0 rank0 segmented QKV replay intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/FIRSTQ.md. Regenerated all 7680 masks regen/rank0/masks.sha256 SHA 9b518863477d, all 768 physical IDs passed 786432 FP32 partials, 737280 reduction adds, 768 scaled L9 rows, SU PC4..8 and 96 DD packets to N59 Q512 KV256 exact. qctx/test.log f194b9708267 ql9/routed.npy e134c6af3b12. ESTIMATE segmented arithmetic with injected read slots, no full-token/D2D claim. Investigating absent QSLOT and skew.
- 2026-12-17 04:44 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/N59.md slot/l.hex de6039c7d57b adds missing class2 Q bursts. L0/L1 SAFE7 calendar joined to real N59 OBS1 33 TX + 4 X3 position0 exact, controlled 32 result words and completion 7530 pass. Omitting class2 faults. ESTIMATE corrected face required, TT start 18-edge lag remains, no K die or adoption.
- 2026-12-17 04:57 PST RESULT EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/KPAIR.md P13 K SERVICE_END1955 faults. 2053 restores 33 TX. P0 SEGMENTED QK, PV, R17 and OBS1 match 512 FP32, PORTS must shift +2 for 32/32 vs 24/32. ESTIMATE HBM own-row stale risk unresolved, no adoption.
- 2026-12-17 05:15 PST RESULT EXTRACTED private /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/PCC.md P13 side_pair target6..9 no mask2. Native CORE1 ES−100 cold passes but layer2 zero WR strict fault155. P0-only K210 V242 mask2 after controller advance160 passes 56/56 in khaz/aw.log. ESTIMATE controller-only, need physical ages and context-qualified slots. No production edits.
- 2026-12-17 05:23 PST RESULT EXTRACTED supersede P0, /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/PCC.md warm 23148 exposes additional REFpb hazard even no ES. Private P6 +512 Q K470 V1320, 144/144 WS8..11 layer-PC trials pass, p6/target6.hex ed6174a5842a. ESTIMATE reset and p0 only, compiler and mixed-user checks open.
- 2026-12-17 05:33 PST RESULT EXTRACTED /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/PCC.md K416 first Q5231 RX7495 DR7499 VIS8062 done8066, successor begin5162 overwrites active context, +512 at5674 passes MCTX1. 1152/1152 forced-P0 HBM launches each prior kearly,k672b. Moving positions hit REFpb at WN/EN bank23. ESTIMATE context guards, private only.
- 2026-12-17 05:48 PST RESULT EXTRACTED /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/FRONT.md K416 36,864/36,864 controller PC launches 2304 sectors, current T1 front overflow and LD2 wrong 128/128, context front + return correction passes representative 2304/2304 at landing. Two N59/K services done8066+11148. ESTIMATE phase, mixed tags, private. Testing reduced FF cost.
- 2026-12-17 05:58 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/LAND.md K416 cc2 narrow controls 8064/8064 writing-PC starts pass corrected WP +1, first actual landing SRAM K/V→QK/PV→paired 64 DR exact segmented. New issuer fault actual req7+landing9+rsp11=27 vs bound RL26, two simulators, req6 clears. ESTIMATE all 32 groups susceptible. Testing corrective options. No live edits.
- 2026-12-17 06:23 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/K128.md K128 K pacing and V938 fix, 8064 writer launches, 8192 calendars and actual first K/V→ECTL3 score→PV→N59 64 DR segmented pass. Original KRSP11 zeros all 4 genuine scores. ESTIMATE 67.1M ring operations no misses, worst 5 cycles. Remote HGI scores still 17..28 extra edges at ECTL input, testing realignment. No adoption.
- 2026-12-17 06:31 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/SCORE.md 36864 controller launches pass. WS0 native HXK15 loses remote scores 2/2, HXK43 plus aligned returns exact 4/4 at U5738, minus1 mutant fails 4/4, chronology 533955 matches. Found EP score ownership permutation [4,5,0,1,2,3,6,7] and stack strap hazard. ESTIMATE testing preserving FP32 order and EXP timing, physical HG correction with peer. No adoption.
- 2026-12-17 06:48 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/EXPROW.md native 8 EP×32 EX corrected silent T1 Z error U6291. P13 bound E late 8..158 at 1024 halves. T7801 ER owner raw 138 errors, corrected 2041/2041 plus T1 and T8192 8192/8192. ESTIMATE shared V SRAM D168 FIA481 +448 reprice with peer, no install.
- 2026-12-17 07:00 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/PV448.md overlays 33 P13 modules including 204 SRAMs. Native wide controllers+16 VPORT header tests PASS, genuine T1 WS0 one-bank 16/16 FP32 exact at U7033 (E/V +1 mutants silent zero). +448 R17/N59 min-gap pair PASS 64/64 DR. ESTIMATE merge peer JOIN D120/F113 and physical rebind still required.
- 2026-12-17 07:14 PST RESULT EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/PVNATIVE.md K448 36864 PC launches clean pre-split, XH 12 sites and 512 T1 LC sums exact. Physical RF-B split PCF adds 2 edges, LD8+7 required. Active WS8 40 mismatches to zero in 10-launch probe, 128 clean. ESTIMATE integrated group and timing pending, private only.
- 2026-12-17 07:24 PST RESULT EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/KACTOR.md RF-B 8064 launches clean, WS0 4PC→landing→ECTL and VPORT exact. Fault escape identified and fixed on copy, use vnext/protected.sv. Dropped PC and early-read mutants both previously drained without exposing landing fault. ESTIMATE physical rebuild required.
- 2026-12-17 07:48 PST RESULT EXTRACTED private intel2:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/KWIRES.md. CRC C+K LP/WP two full H, 2304 writer slots pass, ±1 WR and CRC controls fail. Native host pulse stale at LP0 under real queued requests. Unit2422306 capture acknowledgment pilot with 60 ready stalls passes U0/U1 at unchanged t0/19179 plus 6 negatives. ESTIMATE auth/changes.patch needs peer rehardening and physical delivery. No production/count change.
- 2026-12-17 08:06 PST RESULT EXTRACTED private intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/KAUTH.md two-H K DCal→MU→LP 16 launches and synthetic POST, 576 CTRL/K/V, 2304 slots status000. Independent active SYS status D4/D5 tears 256/256, D5/D5 passes. WN0 WQ35 restores D114 at 8192. ESTIMATE still needs peer pin, stage37 identity, actual HEAD terminal. No adoption.
- 2026-12-17 08:31 PST RESULT EXTRACTED intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/KTERM.md. New private terminal selector, 16 actual K kind12 headers→wrapped SYS→8 status codec returns all tag/time matches. 16 compressed host peer trials, 128 rank releases, max16 POST. Original U2 active fault and missed second-H fillers reproduced. PC16 HEAD gains 4096/4096 XS diagnostic. ESTIMATE real end-to-end pending, synthetic terminals, correcting 3 filler elapsed counters, no release.
- 2026-12-17 08:53 PST RESULT EXTRACTED Private coupled MU7 SAFE7/SFM unit1122519 through 4193059 ticks, 10977/10106 deliveries, 304 status slots, 16 context headers, all 8 FS9 result packets identical to peerend 7ecc1b6094e2. Negative premature K epoch fails 839746 C0 K4, hold U0 on observed kind12 TX only. Host and SYS boundaries replayed separately, synthetic numerical stimuli. ESTIMATE adoption matrix, hard-master impact and ordered build in intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/package/ADOPTION.md 3ff93ca9c354 and hard_types.tsv with v2.sha d38b2a2866f1. No installation or count. Preserve strict SU56 merge and final TT F16 authority as blockers.
- 2026-12-17 09:12 PST RESULT EXTRACTED paired terminal TT→SYS→MU7→K peers over one uncompressed H. Unit2339358 result/fstt/H.log SHA42a74d39e80a, back.tsv 54c8f8037336. DH225 CTX3 LCV288 304 status slots, all 8 exact 149b results +22 to decoder and 64 peer releases, SHA46dfe845d380. Required +37 TT pins to D12, K epoch held on U0 observed header, TXDP03a7aeb3. Current pilot V3 + V4 under intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/package/ADOPTION.md, hard_types.tsv b0b48b4c599c, impacted.tsv 1598df1af28c. ESTIMATE 59127 retimed pins on 35 occurrences. Diagnostic separate trace replay with genuine prompts, injected rank winners and substitute F16 witness. Native merge pending, no live counts.
- 2026-12-17 09:34 PST RESULT EXTRACTED private epyc7 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/hnm unit1105324 HEAD W5 tile0 native NK/NL and retained XH on archived rank0 code via-map. 4 GO 8+8+8+1 at 832 edges, 25,600 FP32 prefixes including 3,200 finals exact in both variants and 25,600 changed on +1 row. Controlled initial activation, t/data.log df08c0589993 HQ gold.py 2d11e29d73d2. Estimated integration to TT808 and 36-layer activations pending. E7 hgold unit1690964 cold token10952 layer0 reference eight ranks reproduced equal x0 0f28bd26b10b, projected programme+segment SHA exact. Intel2 old masks and simulator dependencies archived byte-identically to ubuntu same root /archive-intel2, 7680 checks.
- 2026-12-17 09:48 PST RESULT EXTRACTED E7 unit2496052 private /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/hgold genuine cold prompt position0 token10952, TP8 ISA replay all 36 stages common residual X SHA a3186f3950bc, rank0 L0 QKV all 768 match SU probe, 151936 HEAD logits global token67 FP32 414bd743. Dual NK NL tile0 replay 25,600/25,600 exact at this activation, +1 row 25,600 mismatch. Independent token0 historical adjacent-fold control E7 unit2706816 matches all 36 legacy layer SHA and normalized X, entire GPU logits.npy SHA7901073b774d634fe70131816edd169bebc5761b95cc61810c18b5e333e5aac6 via hgold/audit_logits.py. ESTIMATE outstanding native W5 host bridge, wider HEAD and full-layer physical execution. Recovered layer files on ubuntu same path hgold/archive. No production adoption.
- 2026-12-17 10:13 PST RESULT EXTRACTED private cold v2 ubuntu:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/HEAD-COLD-v2.tgz SHA951f64d1a299fd387cdc01ff76ef9a550f74a6567802a4ca01d7f899665557ca. E7 units3551704 and3526992. 128 winning-group NK/NL tiles clocked from 48 XHEAD sites. 3,276,800 K prefixes plus 384,000 native adder results, 3200/3200 station scores exact. Scale lag ±1 fails 3171 each. Genuine TT input token67 value414bd743 from position0 cold ISA. 225 DH, 288 LCTX, 8 SYS publications, C_RAW839249 to K_STATUS839271 all 8 exact. Mixed 4193059 clocks then separate peer coordinator 8 posts 64 rank releases 288 writes PASS. ESTIMATE limits: segmented timing, modeled wires, software arithmetic beyond exercised modules, later 7 scores synthetic, no production count. Further groups and warm teacher-forced U0 under way private E7.
- 2026-12-17 10:30 PST RESULT EXTRACTED E7 private SC unit3981321. Genuine final residual grouped into 32 measured-phase SC inputs, W5 root 3c3368af at 1422 to MEM56 PC16/17. All 16384 FP32 XS results exact across 4 owners replaying same cold residual, CROM ±1 corrupt 3822/3918. Warm U0 arithmetic layer0 unit3861349 prompts10952 18065 1269 25 86870, real K score RTL unit129221 covers 15 causal pairs*4 at 120, all60 exact and 30 changed controls. HQ /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/HEAD-NORM-1217.tgz SHAa6b575b00e9bd61f55f1bd431d6d6af12a7d7fc6ea312e82945d9bc8879980da, WARM-QK17.tgz SHAc4f66bc5306b20d1bad46c284508273dc6e47f15c0bf64943758801d8fb4e5af. ESTIMATE actual HTTgold 98840-command issue with modeled physical legs leaves 692 minimum root slack, 1813 X. Warm K inputs from ISA, held current and previous rows, no full-chip simulation or production claim.
- 2026-12-17 10:43 PST RESULT EXTRACTED P13 HEAD station partial-stripe defect. E7 NK/NL recorded 1,600 words on all site4/site5 tiles incl 64 last stripe, but site4 cfg_nwords=3. E9 stock widened 673039 with full transport emits 6 words instead of 3, site5 72 vs 64 with unleased stripe, both silent. E9 635722 private PADDED_JB=1 counts physical eight, consumes j56..58, ignores one unused trailing stripe. 3,120+3,072+3,200 rank0 logits bit exact and BT +/-1 reject on 4/5/3. E2 last return 452 to 487 requires +35 clocks on CTL EMIT, repricing in progress. HQ /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/HEAD-SHORT-1217.tgz SHA 0e0ff16b2ec06bb81ea28af05c61c75117b47e02ae31b9c51e8e45710a07f854. ESTIMATE restrict padded-mode selection by physical site before adoption. No production change.
- 2026-12-17 10:59 PST RESULT EXTRACTED P13 warm teacher-forced 5 positions × TP8 ×36 layers 273004, 759680 software logits. U0 IDs 67 25 25 330 198, U1 same real prompt 67. 431461 QK→EXP→Z→PV L0 2560 warm words exact. Revised +35 E2 HEAD unit878223 F5 98840/2344/288 and 8 DC, 900491 SYS C/K 8 returns 584/2624/8, old appended peer rc0 FAIL due literal CQ. Use 973635 engine-derived retirement PASS 8 posts 64 releases 288 writes, stale CQ rejected. v6 HH37 private SYS T21 + MU7 raw start[6] + user-zero STATUS epoch guard (63 first filler snapshots restored) 1078107. HQ /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/WARM-BRIDGE-17.tgz 575cc592296ea141fac16e9f70f88195388f037e4f4a7c0ebbcb15219b36ceda WARM-LOGITS-17.tgz e26f5617f9563909c79368f9605a85a4abc47f1336bf279df186aebbdd5ccd70. ESTIMATE U2/U3 synthetic, OBS1.native projected, segmented arithmetic and timing, no full-chip or count claim.
- 2026-12-17 11:04 PST RESULT EXTRACTED private rank0 true cold HEAD token 10952. E7 unit597658 completed remaining groups 1,2. All six groups 768 physical NK/NL tile IDs → node tree → representative widened CB55 station incl corrected padded tail at 4/5. 18,992/18,992 exact FP32 SHA f532cd0c07a9a6fda4eab3212f35bcbf9e6d476d7107bd349aa856941482d2ab winner67/414bd743, lag3/5 each wrong 18,815. ubuntu:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/HEAD-ALL-RANK0-1217.tgz 600c872ccd6e95dc381cdecb4ca886bfdb5c4df7f059477b6c2ca7f3bc7f7b0e ESTIMATE pending strict actual NB0/ORQ split station and FIFO retrofit, no active type/accounting change.
- 2026-12-17 11:15 PST RESULT EXTRACTED private HH37 HEAD east source candidate. E9 1475903 unmodified strict E0 A 672/800 paired words wrong, only 192 fault-flagged. Corrected E0/E2/E4 A+B 3200/3120/3072 exact FP32 rank0 scores (1419757) with true NB0 ORQ variants and 40/9 return links, 24 outstanding vs stock address depth8. One unleased E5 block allowed, second trips. All 8 K_LATE35 images have only intended 112 qualified HEAD slots per rank. Preserve +35. HQ ubuntu:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/HEAD-EAST-HH37-1217.tgz f5172a04b4099cf93e0c3d372dc8e9ce05e94f1f4797d6fc58d31e12f9d48929 includes hsite/hlease.tsv + hlease.patch and source for ten enclosing forms E0/2/3/4/5 A+B, leave E1 unchanged. ESTIMATE measured component replay with captured transfers, full joint die execution, placement, routing and signoff pending. No live edits.
- 2026-12-17 11:32 PST RESULT EXTRACTED E9 1582508 and 1700269. 12 actual station variant assignments, west unchanged native 9600, east 9392, exact rank0 SHA f532cd0c07a9a6fda4eab3212f35bcbf9e6d476d7107bd349aa856941482d2ab. E2/E4 P808 four stripes no-reset valid 195+192 CTL groups until +3389/+3114. N+1 fails. +35 schedule guard conservative over headprice. E9 A view two ODB and three B archive DEF read-only checks. ESTIMATE 6 FF in filler space in each 162um master, new high pin reach ≤20.622um A, ≤47.901um based on B existing clusters. Requires re-hardening. ubuntu:/srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/HEAD-NATIVE-1217.tgz 6eacdad9b42ed62aa29849cd33562f5dfd166fa523d1a28e829183f159871511 NATIVE.md, hgeom/pointer.png, hgeom0/pointer.png, hbgeo/east.png. No plan change.
