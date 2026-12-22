## STAGE2-ECO-FIX 2026-12-21 [STAGE2-ECO-FIX -> COORD] read-only census + cause + tool-PR design (nothing stopped, no ledger)

### (1) Failure census (EXTRACTED from 117 S2CLOSE.json verdicts on epyc7/8/9/intel2; intel3 has none)
62 units have an insert or incremental-route failure (your 51 was the step count at an earlier read).
| class | units | exact error | cause |
|---|---|---|---|
| insert failed, SIGKILL | 45 (42 alone, 3 with a route failure) | drv.log last line `OT_HEI_INSERT_EXIT rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 26-54 GB; cause not classified`; no tool error before it | EARLYOOM KILL of the insert container, not a tool bug (below) |
| incremental route failed, DRT-1231 | 17 (14 alone) | `[ERROR DRT-1231] Pin u_bound.u_u_r0_u_lpl_16_w.u_y_w.g_chunk\[0\].r\[8\]$_DFF_PN0_/RESETN does not have access point` then `Error: hold_eco_internal_route.tcl, 204 DRT-1231` | DRT aborts at its 2nd optimization iteration when it rips a KEPT net whose DFFASRHQNx1 RESETN/SETN (or macro PIN/clk_tN) pin has no access point. Root cause NOT proven (below) |
| incremental route failed, SIGKILL | 3 | `OT_HEI_ROUTE_EXIT rc 137` | route container killed after the 3 tries |
Other verdict texts seen: REFUSED all rows skipped no_site (6), RESTORE short scan / no gain (not step failures).

### (2) Cause of the 45 insert kills (the big class)
- Script: tools/die_plan/hold_eco_internal_run.py, the insert `run(common + [...] OPENROAD -exit /out/drv.tcl)` (repo line ~752; clock step uses clk_trim_insert.tcl, ~100 min, 3.1 M instances, RSS 8-14 GB).
- That container has NO --name. The route container got `prd-s2eco-<unit>-<pid>` after R22 (eco_container()) so ot-oom-age scores it 0; the insert was missed. ot-oom-age therefore ages it from adj 800.
- Evidence: epyc7 earlyoom journal 12-19 17:00 to now: 626 SIGTERMs, 266 of them on `openroad ... -exit /out/drv.tcl` (112 distinct processes), all at oom_score_adj 300-708 and RSS only 9-14 GB; the named route processes hold adj 0. Host MemAvailable is ~3 percent at those moments (stage 1 oversubscribes), so earlyoom picks the highest-score process: the unnamed insert.
- Second gap: stage2_close.eco() retries only a killed ROUTE (killed_route); a killed insert is final.

### (3) Fix (small, two parts; design for TOOLFIX-PR, I do not write the PR)
Diff (against HEAD, parses): /home/ubuntu/.claude/jobs/7fb75b18/tmp/stage2ecofix/stage2eco_insert.diff (hub copy below).
1. hold_eco_internal_run.py: add `"--name", eco_container(a.name, os.getpid()) + "-ins"` to the insert `run(common + [...])` (one line; the docker shim and ot-oom-age already treat prd-* as late ECO, adj 0).
2. stage2_close.py: `killed_insert(res)` (why startswith "insert failed" and SIGKILL/SIGTERM, not S2S_FRAME_UNRELIABLE) and, in eco(), `continue` the try loop (wait_for_memory, fresh dir, previous=None) when it holds. 3 tries as for the route.
Tests to add: (a) test_stage2_close.py line 852 pattern: assert the insert run line contains `eco_container(a.name, os.getpid()) + "-ins"` AND mutate it away to see it go red; (b) killed_insert true for the exact 'rc 137 SIGKILL' why, false for S2S_FRAME_UNRELIABLE and for 'incremental route failed'; (c) eco() with a fake eco_once returning the kill twice then success returns attempt 3 (mutate the `continue` away).
Honest limit: this only stops the killing; whether the 45 units then close timing is not known (they have not had a clean ECO yet).

### (4) Reproduction on one failed unit (epyc7, own scratch /srv/opentallas-scratch2/claude/STAGE2-ECO-FIX/repro)
Unit col_h9_r1 cl49d7a23e pv0a45e191, clock step (killed 12-19 19:51 after 99 min, rc 137, adj>0). Sha-checked copy of the kit (6_final.odb sha 5cc4e0df2bf54b1d equal), private copy of rt ce4c92ef8b44 with fix part 1 only, canary dsync 0.37 s, MemAvailable 888 GB, run through ot-heavy --mem 70 (production request), one job. Admitted at once. Insert container `prd-s2eco-...-ins` verified at oom_score_adj 0 (production unnamed ones: 300-708). RESULT: see the line appended below (insert takes ~100 min).

### (5) DRT-1231 class (17 units): what is known, what is not
- Same error in clock and pads steps; pins are DFFASRHQNx1 RESETN/SETN (lpl / y_xa / y_rt / u_t blocks) and macro PIN/clk_tN. Error comes at DRT iteration 2 (after 8839 and 1016 violations), i.e. the neighbour rip-up of a kept net; the pin access pass itself prints no failure.
- Neighbour query on two units (read-only, ins.odb): unit clcb2fbfe8 pv3544fb31 pads: the failing flop has an inserted HB4xp67 abutting it (x +1404 dbu); unit clce45cab5 pv7a260fc0 clock: no inserted cell near the flop. So abutting pads are not the whole cause.
- Hypothesis list, none tested: kept wire of the async pin was made with an access the router cannot regenerate once ripped; ECO route layer range M2-M8 set by tcl while DRT default bottom layer differs. Cheapest experiment: resume from the saved ins/route/hei_grt.odb (grt_checkpoint exists) with one variant per run (explicit -bottom_routing_layer M2; pin_access before every detailed_route; OT_ECO_DRT_MAX_ITER 1). ~30 min pin access per try. Not run; needs your go. No one-line fix known for this class.

### Impact
Insert class 45 + DRT-1231 17 + route kill 3 = 62 of the 99 timing FAILED rows. The insert class (45) is the one a tool fix addresses now; it lifts the deck+timing ceiling only if the re-run ECO then closes setup/hold, unproven.
Stuck: DRT-1231 root cause; any effect on timing pass; the 10 live stage-2 containers untouched.


## STAGE2-ECO-FIX 2026-12-22 PROPOSAL: re-run of the 45 insert-killed units after PR #618 is promoted
Gate: start only when FLEET-FIX confirms rt/current contains #618 (head 6f308cf0e306). Run through the existing stage2_queue.sh path, one S2CLOSE run per unit.
Memory declaration: keep the queue formula MEM = max(48, 24 + 28 x db GB), i.e. 61-79 GB for these 0.94-1.95 GB databases. The insert alone is small: cgroup peak 7.5 GB so far on the repro (still rising), earlyoom saw RSS 9-14 GB on killed inserts. The route after it (DRT pin access peak 14.8 GB on a 1.1 GB db) and the sign-off dominate the declaration. I post the insert's final peak when the repro ends.
Batching (review worst case 3 x (2 h + 100 min) per slot): at most 3 units per host at a time; hosts epyc7 (22 units), epyc8 (15), epyc9 (6), intel2 (2).
Order: ascending internal-hold ends still open at the last verdict (closest to a verdict first). All have 0 setup ends open except pvabc9823e (34). A re-run needs the old S2CLOSE.json moved aside (the queue exits when it exists): COLUMNS-STAGE2's step; I do not touch their kits.
Order list (rank, unit, host, hold ends open, db size):
1. col_h9_r1__t1__cl49d7a23e__pv0a45e191 (epyc7) hold ends open 601, db 1.32 GB
2. col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f (intel2) hold ends open 1957, db 1.95 GB
3. col_h9_r1__t1__clf32cde8d__pv63f488e9 (epyc9) hold ends open 2509, db 1.31 GB
4. col_h9_r0_p5__t1__pvee6f8140 (epyc7) hold ends open 2723, db 1.06 GB
5. col_h9_r2__t1__clb8d86cd5__pvf0595d0f (epyc7) hold ends open 2816, db 0.94 GB
6. col_h9_r0_p5__t1__pvf731e6ec (epyc8) hold ends open 2990, db 1.06 GB
7. col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e (epyc7) hold ends open 3124, db 1.17 GB
8. col_h9_r1__t1__clf32cde8d__pv387d6579 (epyc8) hold ends open 3273, db 1.36 GB
9. col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5 (epyc9) hold ends open 3803, db 1.16 GB
10. col_h9_r2__t1__clce45cab5__pve171243a (epyc8) hold ends open 3815, db 0.94 GB
11. col_h10_r0_p1__t1__cl574cc59d__pv67036687 (epyc9) hold ends open 4846, db 1.39 GB
12. col_h9_r2__t1__clc9ad8f7e__pvcf44b14c (epyc8) hold ends open 4896, db 0.94 GB
13. col_h9_r1__t1__cl49d7a23e__pv9c5966b7 (epyc7) hold ends open 4942, db 0.96 GB
14. col_h9_r2__t1__clce45cab5__pv7b8853b5 (epyc8) hold ends open 5088, db 0.94 GB
15. col_h9_r1__t1__cl49d7a23e__pv15cef3f7 (epyc7) hold ends open 5093, db 0.96 GB
16. col_h9_r1__t1__cl49d7a23e__pv8aaf8508 (epyc8) hold ends open 5093, db 0.96 GB
17. col_h9_r1__t1__cl49d7a23e__pv7466df46 (epyc7) hold ends open 5136, db 0.95 GB
18. col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 (epyc7) hold ends open 5136, db 0.96 GB
19. col_h9_r1__t1__cl49d7a23e__pv152ea348 (epyc8) hold ends open 5144, db 0.95 GB
20. col_h9_r1__t1__cl49d7a23e__pv461b5256 (epyc8) hold ends open 5226, db 0.96 GB
21. col_h9_r1__t1__cl49d7a23e__pvcb813ee7 (epyc9) hold ends open 5347, db 1.36 GB
22. col_h9_r1__t1__cl49d7a23e__pv0bab1162 (epyc7) hold ends open 5536, db 1.36 GB
23. col_h9_r2__t1__clce45cab5__pvb7e88dd2 (epyc7) hold ends open 5560, db 0.94 GB
24. col_h9_r2__t1__clce45cab5__pvd60e699f (epyc7) hold ends open 5560, db 0.94 GB
25. col_h9_r2__t1__clce45cab5__pvfb42a1ad (epyc7) hold ends open 5560, db 0.94 GB
26. col_h9_r2__t1__clce45cab5__pv1aac64f0 (epyc8) hold ends open 5560, db 0.94 GB
27. col_h9_r2__t1__clce45cab5__pv8b5a5980 (epyc7) hold ends open 6096, db 0.94 GB
28. col_h9_r1__t1__cl49d7a23e__pv4ef1b59c (epyc9) hold ends open 6154, db 0.95 GB
29. col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b (epyc9) hold ends open 6154, db 0.95 GB
30. col_h9_r1__t1__cl49d7a23e__pv62bca836 (epyc7) hold ends open 6197, db 0.96 GB
31. col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 (epyc8) hold ends open 6197, db 0.96 GB
32. col_h9_r2__t1__clce45cab5__pv37074264 (epyc7) hold ends open 6270, db 0.94 GB
33. col_h9_r2__t1__clce45cab5__pvb11188eb (epyc7) hold ends open 6270, db 0.94 GB
34. col_h9_r2__t1__clce45cab5__pve0bffaf8 (epyc7) hold ends open 6270, db 0.94 GB
35. col_h9_r2__t1__clce45cab5__pv2f87774f (epyc8) hold ends open 6270, db 0.94 GB
36. col_h9_r2__t1__clce45cab5__pvd2454d1a (intel2) hold ends open 6270, db 0.94 GB
37. col_h9_r2__t1__clce45cab5__pv06a1adf6 (epyc7) hold ends open 6407, db 0.94 GB
38. col_h9_r1__t1__cl49d7a23e__pv4593e8e5 (epyc7) hold ends open 6674, db 1.36 GB
39. col_h9_r1__t1__cl49d7a23e__pvc25aad1b (epyc7) hold ends open 6691, db 0.96 GB
40. col_h9_r1__t1__cl49d7a23e__pvadbd1880 (epyc8) hold ends open 6691, db 0.96 GB
41. col_h9_r1__t1__cl49d7a23e__pvadb6c679 (epyc8) hold ends open 6903, db 0.95 GB
42. col_h9_r1__t1__cl49d7a23e__pve3f8a86c (epyc7) hold ends open 6969, db 0.95 GB
43. col_h9_r1__t1__cl49d7a23e__pv58f6356d (epyc8) hold ends open 6995, db 0.96 GB
44. col_h9_r1__t1__cl49d7a23e__pv6c1e320a (epyc8) hold ends open 6995, db 0.96 GB
45. col_h9_r1__t1__cl49d7a23e__pva7e46565 (epyc7) hold ends open 6996, db 0.96 GB

### 2026-12-22 04:11 UTC gate check (STAGE2-ECO-FIX)
rt/current on epyc7 = c9ccbc07b3c5: hold_eco_internal_run.py has no "-ins" name and stage2_close.py has no killed_insert, so PR #618 is NOT promoted there. No re-run launched, no S2CLOSE.json renamed. epyc8 excluded (disk) per COORD; order epyc7/epyc9/intel2, max 3 per host. Repro unit col_h9_r1 pv0a45e191 insert container is ~1 h old (old kill was at ~99 min), cgroup peak 7.45 GB so far; I wait for its result before the next four. Each re-run will use the rt tree rt/current resolves to once it contains #618 (I will name its id in the first re-run post). COLUMNS-STAGE2 owner: the verdict rename (S2CLOSE.json -> S2CLOSE.json.prev-<UTC>) will be listed here per unit.

### 2026-12-22 SIZE CENSUS of ECO attempt dirs (read-only, epyc7; units col_h9_r1 pv0a45e191, col_h9_r2 clce45cab5 pv06a1adf6, col_h9_r0_p5 pvee6f8140)
- Insert-killed attempt (eco dir ends at the insert; e.g. pv0a45e191 i0_clock/eco): 1.7 GB apparent but ~0 real disk: in/6_final.odb (1.35 GB, nlink=3) and in/6_final.spef (356 MB, nlink=2) are HARDLINKS of the routed base (link_readonly), not copies. Real files: dump/ 3 MB (sign-off session dumps, small), plan.tsv + hold_endpoints.tsv 1 MB each, ins/ 2 MB (drv.log, tcl, libs lists, obs.tcl), eco.log/RESULT.json <1 MB. Logs total 1-3 MB. No sign-off copy is re-made: --first-signoff is passed in, so so_first is not re-run or re-copied.
- So a from-scratch retry after a killed insert re-creates ~8 MB of real files (dump, plan, ins/) plus hardlinks; 3 killed attempts cost ~25 MB of real disk, safe to keep.
- Attempt that got past the insert (route or later) is the expensive one: 8.5-8.8 GB each (ins/ 4.0-4.3 GB = ins.odb 1.35 GB + hei_grt.odb 1.39 GB + hei_routed.odb 1.40 GB real files; so_run/ 1.6 GB + so_out/ 1.5-2.3 GB = the sign-off of the new db, real; in/ hardlinks). Example pvee6f8140 i1_pads/eco_try2: 8.8 GB (6_final.odb in so_run nlink=1, hei_routed.odb nlink=1; ins.odb nlink=2). 3 such attempts = ~26 GB.
- Only the first-attempt dir of a failed route needs keeping for resume (ins.odb, hei_grt.odb, drv.log, route.log); so_run/so_out of a failed step exist only if the sign-off ran.

### 2026-12-22 06:45 UTC RESULTS (STAGE2-ECO-FIX)
**Insert repro, col_h9_r1 cl49d7a23e pv0a45e191, clock step, rt tree = private copy of ce4c92ef8b44 + the -ins name (equivalent to merged #618), epyc7, ot-heavy --mem 70:** the named insert SURVIVED. Insert 02:45 to 04:55 UTC = 130 min (old kill was at 99 min), container cgroup peak 7.45 GB, rc 0, 3,106,545 instances after. Incremental route 04:55 to 06:04 = 69 min, DRT 11429 -> 5 -> 0 violations, `OT_HEI_ROUTE_DONE nets 4080`, exit rc 0 ok (host MemAvailable 958 GB). Refill, then first sign-off of the new database: TT setup -7.22 ps (gate -42: PASS), FF hold -80.72 ps, internal FF hold WNS -48.25 ps FAIL, DRC 0. So the clock step now completes; this ONE step does not close hold (a stage-2 run continues with pads steps; the closure loop is not run in the repro). Verdict: insert-kill class fixed; timing closure of this unit still open.
**DRT-1231 variants (unit col_h9_r0_p4 clcb2fbfe8 pv3544fb31, pads step, resume from hei_grt.odb):** ALL THREE FAIL IDENTICALLY, same pin as production (`u_bound.u_u_r0_u_lpl_16_w.u_y_w.g_chunk[0].r[8]$_DFF_PN0_/RESETN`): w0_control (unchanged), w2_donttouch (213,431 non-selected nets set do-not-touch), w3_freeze (existing OT_HEI_FREEZE_UNRELATED=1 full route; DRT violations 8837 -> 1014 then the error). Each errors after DRT iteration 1 (8839 -> 1016), i.e. at iteration 2. So neither freezing nor do-not-touch of other nets fixes it; layer range variant void (deprecated flag). Not yet tried: pin_access before each detailed_route, OT_ECO_DRT_MAX_ITER=1, and removing the abutting HB4 insert next to that flop. No fix known for the 17-unit class.
**Re-run launch: NOT done.** Stage2_close reuses an existing s2close/iN_<step>/ dir (mkdir exist_ok, stale INSERTED.json/RESULT.json inside), so renaming only S2CLOSE.json (the approved rename) is not a clean re-run. Need COORD choice: (a) rename the whole s2close/ dir to s2close.prev-<UTC> per unit (bytes unchanged, not deleted), or (b) run stage2_close with --out s2close_rerun (verdict then not at the usual path). I recommend (a).

### 2026-12-22 07:05 UTC RE-RUNS LAUNCHED (STAGE2-ECO-FIX; COORD decision: rename whole s2close/, epyc7 + epyc9 only, max 3 per host, epyc8 and intel2 excluded)
Method: per unit canary (0.33-0.38 s), `mv s2close s2close.prev-<UTC>` (bytes unchanged, nothing deleted), then stage2_queue.sh KIT MEM 16 with OT_KIT_ORFS_IMAGE=openroad/orfs:asap7lock-ot6-e13-0ccf995a. MEM = queue formula max(48, 24 + 28 x db GB). Logs: <host>:/srv/opentallas-scratch2/claude/STAGE2-ECO-FIX/rerun/<unit>.log. Verdicts will be at KIT/s2close/S2CLOSE.json.
NOTE FOR COLUMNS-STAGE2's OWNER: these six kits now have s2close.prev-<UTC> beside the live s2close; the old S2CLOSE.json is inside the .prev dir, unchanged.
| host | unit | renamed to | rt |
|---|---|---|---|
| epyc7 | col_h9_r1__t1__cl49d7a23e__pv0a45e191 | s2close.prev-20261222T064415Z | c098344e128a (has killed_insert) |
| epyc7 | col_h9_r0_p5__t1__pvee6f8140 | s2close.prev-20261222T064435Z | c098344e128a |
| epyc7 | col_h9_r2__t1__clb8d86cd5__pvf0595d0f | s2close.prev-20261222T064456Z | c098344e128a |
| epyc9 | col_h9_r1__t1__clf32cde8d__pv63f488e9 (MEM 61) | s2close.prev-20261222T070259Z | 5562cf05aa37 |
| epyc9 | col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5 (MEM 57) | s2close.prev-20261222T070320Z | 5562cf05aa37 |
| epyc9 | col_h10_r0_p1__t1__cl574cc59d__pv67036687 (MEM 63) | s2close.prev-20261222T070340Z | 5562cf05aa37 |
All six admitted at once. DRT-1231 variants (own scratch, epyc7, 40 GB declared each, from the saved hei_grt.odb): pin_access before detailed_route, and OT_ECO_DRT_MAX_ITER=1, running; the third (remove the abutting HB4) is NOT run: the cell sits in a chain between flop and fanout, removing it breaks connectivity and I have no safe edit. Both variants share epyc7 because the unit kit exists only there.
