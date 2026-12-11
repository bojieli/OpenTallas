# REVIEW R44 (Fable, independent, read-only) - 2026-12-11 ~04:00 PST

Bundle: `rev44/hub` (posts to 03:52 PST). Live read-only checks 03:56-04:05 PST on intel2 (hub), epyc7, epyc8, epyc9, epyc10, epyc13, epyc14, intel3 (cat / ls / grep / df / free / docker ps only). Nothing was written, stopped, paused or messaged.

Labels: EXTRACTED = I read it in a file or on a host (path given). ESTIMATE = my own figure or a lane's figure that I did not read at the source. Deadline: Dec 31 = stage 1 (exported detailed route) on all four dies + sign-off (TT >= -42 ps, internal hold >= 0, DRC 0, routed export) on HEAD and QC. Time left: 20.8 days.

## 0. Verdict

- The published number is real as arithmetic: signed 401 / routed 702. I recounted the live `STAGE1-TALLY.tsv`: S81 117/363, HEAD 29/32, QC 166/192, KV 89/115 (EXTRACTED).
- Signed is softer than 401. Five counted units have a fresh DRC check with real markers: four kitless QC units (8, 9, 32, 8) and hd_serdes (4). Strict signed = 396 (QC 162, HEAD 28). A sixth, slw_su_l1__cla2a78701, is counted and has no fresh DRC queued at all.
- The hd_serdes repair job failed at 01:39 PST and nobody has noticed: two later posts (03:02, 03:34) still call it pending.
- The KV varF2 bind failed again at about 03:11 PST (3 EMIT errors), inside a unit that exited 0. The last post (02:55) says "bind running". 25 PV types wait on it. This is the fifth failure.
- No die has an exported die route. HEAD: T3/T4 still run on a stand-in roster. QC: 7 of 22 seam bands merged, none since 01:31 PST. S81: die plan unbound and now 34.24 mm wide (limit 34). KV: no bound plan for PV, no routed example for hg or hub.
- New-database sign-offs: 1 on 12-10, 0 on 12-11 (`SIGNED-DAILY.tsv`). All other signed movement is lifts.
- Hub scratch disk is at 211 GB and falling about 40 GB/h: about 4 h to the 50 GB floor. The hub writes the count and schedules the fleet.

## 1. Headline claims checked against raw files (14)

| # | Claim | Raw source read | Result |
|---|---|---|---|
| V1 | signed 401 / routed 702 | hub `~/coord/lanes/STAGE1-TALLY.tsv` (03:43), my own awk recount | MATCH: S81 474/363/117, HEAD 32/32/29, QC 195/192/166, KV 177/115/89 |
| V2 | kitless QC real DRC 8/9/32/8 | epyc14 `SIGN-HQ-DRC/slw_su_l1__clcc9d0155/result.json`; epyc9 `SIGN-HQ-DRC/{sle_su_l1__cl5ea486db,sle_su_l1__clc6d66f5b,slw_su_l0__cl1e5219ea}/result.json` | MATCH: real_candidates 8, 9, 32, 8; odb_sha256 equals the tally odb for all four |
| V3 | the four are still counted signed | live tally rows | signed=yes on all four; `drc_router` column still 0.0; mark text "DRC FAIL: N real markers" |
| V4 | hd_serdes 7853 real 4 | epyc14 `SIGN-HQ-DRC/serdes7853/result.json` | MATCH: 797 markers, real_candidates 4 |
| V5 | hd_mesh_e ECO 19b4 real 0 | epyc9 `SIGN-HQ-DRC/mesh_e_19b4/result.json` | MATCH: 5 markers, real 0 |
| V6 | hd_serdes fix "running" (MARKS-JOBS 03:02, DIE-ASSEMBLY 03:34) | hub `journalctl --user -u layers2-serdesflip` | WRONG: `ECO_REROUTE REFUSED STUCK: DRC-RESIDUAL x8`, unit oth-ubuntu-2467736-1796978329 exit 1 at 01:39:45 PST |
| V7 | varF2 "bind running, ETA 11:25 UTC" (KV-AREA-HUB 02:55) | epyc8 `KV-AREA/hgiland/c5land/varF2/otrun13.log`, `otrun14.log`, `otrun15.log`; `out/bind/` | WRONG: `EX bind rc 1 errors 3 {'EMIT': 3}` then `ot-run ... exit 0`; rerun 14 `reset_refresh failed rc 1` (UNRESOLVED kv3_pv_v6e rst_n_t92); run 15 at bind again; no `bind_report.json` |
| V8 | S81 die 34.24 x 25.98 mm | epyc7 `DIE-S81-KV/courtrows/row138p_die_report.json` | MATCH: die_outline_um [32996.16, 25980.48] -> [34240.32, 25980.48]; types_changed 115 |
| V9 | S81 chain Q "launched", port precheck 0 errors | epyc7 `courtrows/logs/q_all.out` | Port class clean, but hopfix rc 1, fstart scan rc 1 (MISMATCH 103, UNCHECKED 4), fstart fix rc 1 (unfixed 4); chain went on to G0 at 11:35 UTC |
| V10 | counted-DB delete guard is in WARN mode | epyc14 `~/.local/state/ot-delete-guard/counted_dbs.txt` header `# built 1796989801 enabled 2`; `ot_delete_guard.py` line 1186 "2 WARN (alert line, delete proceeds)" | CONFIRMED: deletes are not blocked |
| V11 | epyc14 disk and memory | epyc14 `df`, `free`, `docker ps` | 837 GB free (89%), 117 GB available, swap 7/7 GB used, 26 of 53 containers paused, load 159 |
| V12 | epyc13 "I/O restricted, at most 2 heavy writers" | epyc13 `free`, `/proc/pressure/io`, `docker stats` | 535 GB available, 20 containers, io some avg10 1.60 / full 0.00: no I/O stall; memory is idle |
| V13 | hub disk | intel2 `df` at 03:58 | scratch2 211 GB free (94%), root 85 GB; FLEET-OPS-R read 261 GB at 02:05 and 249 GB at 03:03 |
| V14 | QC seam bands | epyc14 `QC-CL622B/band_*/connectivity.json` | 7 band dirs (r0_1 ... r12_13), newest 09:31 UTC; 2,005 `routed.odb` in 2,209 tile dirs |

Also read: epyc9 has 43 GB free / 101 GB available; epyc8 409 GB disk free (95%), 94 GB available; the S81 plan file `S81-INT-R3/formG/.../plan_s81_formG2g_nonsvc_1203.json` exists on epyc7/8/9/10/13, intel2, intel3 and is gone on epyc14.

## 2. Problems (one per item)

### A. Count integrity

**R44-01 | QC | four counted signed units have real DRC markers**
- Evidence (EXTRACTED): V2, V3. slw_su_l1__clcc9d0155 8, sle_su_l1__cl5ea486db 9, sle_su_l1__clc6d66f5b 32, slw_su_l0__cl1e5219ea 8. `COUNT-CHANGES.tsv` 00:42 counted them as "hold or exclusion lifted".
- Why: the owner definition is DRC 0. QC signed is 162, not 166. The same archive receipt ("DRC 0 UNBOUND") may sit under other QC units.
- Owner: RECORDS-HYGIENE (count line), AUTO-CLOSE2 (ECO drill oth-ubuntu-2906055-1796983868).
- Next: print "strict signed 396 (QC 162, HEAD 28)" in the HEADLINE; set `drc_router` from the fresh result; hold the four until a re-run of drc_truth reads 0.

**R44-02 | QC | fifth counted kitless unit has no fresh DRC at all**
- Evidence (EXTRACTED): tally slw_su_l1__cla2a78701 signed=yes, mark "DRC by archived record, UNBOUND; face_guard not run"; RECORDS-HYGIENE 01:05 drv FAIL. SIGN-HQ 03:42 queue unit 5 is sle_su_l0__cl7a55c676 (not counted). No result dir on epyc9 or epyc14. AUTO-CLOSE.md line 413 (12-09) read TT -143.49 and 4,624 hold ends on attempt_4 of this unit (which database: not bound by me, ESTIMATE that it is an older one).
- Why: four of four checked siblings failed; this one is most likely the fifth.
- Owner: SIGN-HQ. Next: queue drc_truth on odb 1ba48cf83597 now.

**R44-03 | HEAD | hd_serdes fix failed, still listed as running**
- Evidence (EXTRACTED): V6. `MARKS-JOBS.tsv` 03:02 and DIE-ASSEMBLY 03:34 ("ECO result pending"). `UNIT-FAIL.md` 03:25 lists layers2-serdesflip.service as failed.
- Why: hd_serdes is in the frozen T4 roster and counted signed with 4 real markers. The fix got worse (4 -> 8 residual). No job is live.
- Owner: HEAD-FIX. Next: read `LAYERS2/serdes_flip/eco/phys_response.json`, post the 8 markers, pick a new rung or a local rebuild; RECORDS-HYGIENE corrects MARKS-JOBS.

**R44-04 | all | the published file has no strict-DRC total**
- Evidence (EXTRACTED): `PUBLISHED-COUNT.txt` ALTERNATIVE line gives 401 / 401 / 389. The 389 line shows "QC 164": 12 units are withheld but only 2 are QC; the other 10 are not named by die.
- Why: readers cannot see which signed units fail a fresh check.
- Owner: RECORDS-HYGIENE. Next: add a line "fresh DRC real > 0: 5 units (list)" and the per-die split of the 389.

**R44-05 | HEAD | signed 29 is not "29 types ready for the die"**
- Evidence (EXTRACTED): `MARKS-TO-CLEAR-SUMMARY.tsv` HEAD keepout 26 of 32. Tally: hd_mesh fc0e0d70 "641 of 2032 clock spots occupied, being rebuilt"; hd_ctl "123 of 856"; hd_serdes "808 spots with signal wire". Replacements are not signed: hd_mesh ada281f28eab (15,929 hold ends, DIE-ASSEMBLY 03:34); hd_host_e rebuild TT -468.77, 554 setup ends, 7,968 hold ends (AUTO-CLOSE 01:01). T4 roster = 8 swapped signed databases + 19 base + 1 stand-in.
- Why: HEAD die sign-off needs databases that are signed AND legal on the die. That set is about 8 of 27 types today (ESTIMATE from the roster text), and hd_tile is 609 of 851 tiles.
- Owner: DIE-ASSEMBLY + HEAD-FIX. Next: one table per HEAD type: signed db sha | roster db sha | same? | spot fails | fresh DRC real.

**R44-06 | S81 | hidden-pad columns: same defect, two count treatments**
- Evidence (EXTRACTED): COL-CREDIT 01:29-01:30. pvf71da13a is counted on the pre-fix database f6f1ca21d9ab (sha computed). pvc1b82625 (same family, same die_pads class) is not counted because its short scan fails. Five more counted units (pv0c1de895, clac068e56, pv0012ba28, pvcc166a6d, pv082a7609) are "pre-fix" by ESTIMATE only.
- Why: the count rule is applied by accident of which scan ran.
- Owner: COL-CREDIT + RECORDS-HYGIENE. Next: run the fixed short scan on the six counted databases; hold those that fail.

**R44-07 | KV | two fresh stage-1 credits need a database check**
- Evidence (EXTRACTED): `COUNT-CHANGES.tsv` 01:23 kv3_pv_v12e counted on f19dbf0c2db0, tally drc 0.0, outline mark "1080 -> 2160", parameters default. PLACE-KV 01:10 and 02:10 say the routed pv2 of kv3_pv_v12e has 54 router DRC, 66 real candidates and "is not a stage-1 record". kv3_pc__cl254f2e73__r872e39b5a is counted on 13c0b8691bc7 with router DRC 1; R43-C12 (clock wires lost in ECO, credit on a different database) is NOT STARTED.
- Why: KV +7 in 24 h may include units that do not meet the stage-1 rule. I did not open f19dbf0c2db0 (ESTIMATE that it may be the pv2 route).
- Owner: RECORDS-HYGIENE + PLACE-KV. Next: state which kit made f19dbf0c2db0 and its router DRC; answer C12.

**R44-08 | HEAD, QC | sign-off production is near zero**
- Evidence (EXTRACTED): hub `SIGNED-DAILY.tsv`: new run / lift: 12-08 10/2, 12-09 1/4, 12-10 1/9, 12-11 0/4.
- Why: QC needs about 33 more (29 unsigned + 4 to repair), HEAD 4. Lifts are finite.
- Owner: AUTO-CLOSE2, SIGN-HQ. Next: daily line in the headline: "new-database sign-offs today".

**R44-09 | all | 45 routed databases have no stage-1 record**
- Evidence (EXTRACTED): `BLOCKERS.tsv` 03:20 ROUTED-DB-NO-STAGE1-RECORD S81 34 (32 same as the previous run), KV 9 (8 same), QC 2 (2 same). R42 had 53.
- Why: either cheap stage-1 credit or a known defect; today the table does not say which. Several are known-bad (KV PC unrepaired clock-pin rect; hidden pads; outline mismatch t3, t57, t2_att).
- Owner: COL-CREDIT (S81), KV-PVPC (KV), QC-CL622B (QC). Next: one reason per unit in GAP-UNITS (record now / rebuild / held with cause); remove the ones that will never record.

**R44-10 | S81 | open pins are filed as "outside Dec 31 scope"**
- Evidence (EXTRACTED): `STAGE1-SUMMARY.txt`: 65 of 169 counted columns have open pins on cfg7_seq; 169 have no valid deck; 105 databases held CFG7-CLOCK-OPEN; router DRC > 0 on 28 (27 at R43). `MARKS-JOBS.tsv`: open-pins and merged-deck "no job: outside Dec 31 scope (S81 sign-off)".
- Why: an open pin is a routing fact, not a sign-off fact. Stage 1 on the S81 die needs these nets connected.
- Owner: COL-CREDIT. Next: move open-pins-cfg7_seq back in scope with a job id.

**R44-11 | all | a second headline is still written**
- Evidence (EXTRACTED): OPS-WRITEUP.md 03:15 "639 any / 495 current". HOURLY-WRITEUP.md says RETIRED but changed at 03:09.
- Owner: COORD decision, RECORDS-HYGIENE. Next: stop the OPS-WRITEUP writer or make it print the HEADLINE line.

**R44-12 | all | viewable count flat, pack backlog growing**
- Evidence (EXTRACTED): viewable 506 (R43: 506); awaiting pack 196 (R43: 190). "explorer searched 12-10 19:25" is 8 h old.
- Owner: FLEET (pack batch) + RECORDS-HYGIENE. Next: one pack batch unit id; refresh the snapshot each count run.

**R44-13 | QC, KV, S81 | 42 counted child views have no live copy**
- Evidence (EXTRACTED): QC-PUB.md VIEW-CANARY alert, identical at 12-10 13:17, 20:17 and 12-11 03:17. QC-PUB has no agent.
- Why: kits that bind these views fail INFRA-VIEW-MISSING; die assembly needs them.
- Owner: FLEET (R42 T23). Next: restore the 42 from AGIdock to the staged path; post the list with sha.

**R44-14 | KV | every counted KV record is the narrow die netlist**
- Evidence (EXTRACTED): KV-AREA.md lines 455-459: all records bound so far are NARROW; wide die raises the vport RT bound 31 -> 159 (+12,192 cells, +8,192 flops over 16 vports), hub_C +99 flops and +3 macro pins.
- Why: counted KV types that change with the wide switch must be rebuilt; no list exists. KV must stay within 26 x 33 mm.
- Owner: KV-AREA-HUB + TOKEN. Next: list counted KV types whose netlist or pins change with the three wide switches; state the die size after.

**R44-15 | KV, HEAD | 12 old-stack units still counted, no running job**
- Evidence (EXTRACTED): `MARKS-JOBS.tsv` old-stack "NO RUNNING JOB"; STAGE1-SUMMARY lists 11 KV + hd_lep0N.
- Owner: KV-HG, HEAD-LEP0N. Next: date for the first hg rebuild.

**R44-16 | all | epyc14 deletes vs counted units: partial audit only**
- Evidence (EXTRACTED): RECORDS-HYGIENE 02:28 and 02:34: 3 counted databases sat under deleted trees; AGIdock copies sha-matched (I did not re-hash them). Not covered: other hosts; the epyc7 file of sle_hc0...pv48712631 was not checked.
- Owner: RECORDS-HYGIENE. Next: the same join for every host; list counted units whose cited path no longer exists.

### B. Checks that pass without looking

**R44-17 | KV | a failed bind inside a unit that exits 0**
- Evidence (EXTRACTED): V7. Errors: kv3_pv_v4e reset phase differs (rst_n_t110 != rst_n_t112); kv3_pv_v4ne reset tap rst_n_t126 absent; kv3_pv_v6e reset tap rst_n_t162 absent.
- Why: any watcher that reads the unit exit code sees success. 45 min passed with no post.
- Owner: KV-AREA-HUB, TOOL-CHECKS. Next: the chain script exits non-zero when any EX step is rc != 0; run the reset-tap check offline before the 30 min bind.

**R44-18 | S81 | chain Q runs G0 after three failed steps**
- Evidence (EXTRACTED): V9. Also `seqhost__t1 LandingError: clock landing observer ... found 0` (UNCHECKED).
- Why: runs P1-P3 failed G0 the same way. The 03:03 post "ports off 0, G0 errors 0" covers one class only.
- Owner: DIE-S81-KV. Next: treat hopfix / fstart rc 1 as stop; fix the 4 unfixed types and the 5 long hops before G0.

**R44-19 | KV | 3_place review judged on numbers**
- Evidence (EXTRACTED): KV-PVPC 02:04 "issues 0" for 8 PC kits, "picture read for r8422a4b86 only"; 02:07 its own sitecheck finds 146 sites within 4 um of a macro face on the same kits.
- Why: the lane corrected itself, good; but 8 + 2 kits stay paused 13-14 h on epyc14 holding memory (live `docker ps`).
- Owner: KV-PVPC. Next: decide on the halo before the example ends; stop (not pause) the kits that will be regenerated anyway.

**R44-20 | QC | keepout example: counted "DRC 0" database has 1,737 seed markers**
- Evidence (EXTRACTED): epyc13 `QC-KEEPOUT/slw_hc1__cl68f9248e__cle683a076/eco/run.log`: "SEED route report 0, check_drc 1737". Two launches failed on kit details (no MAX_ROUTING_LAYER; root-owned seed_shorts). Timing donor is a capsule of a different sha (the lane says so).
- Why: route report 0 is not a DRC result; this unit has never had drc_truth. The PLACE-KV pv2 keepout ECO made things worse (router 54 -> 773, 1 geometry short), so keepouts added after routing are not proven to hold.
- Owner: QC-KEEPOUT, SIGN-HQ. Next: the gate for the example is census 0 AND drc_truth on the output database, not the route log; run drc_truth on the seed too.

**R44-21 | QC | a disk trigger that pauses nothing**
- Evidence (EXTRACTED): DIE-QC.md 02:22 "HARD TRIGGER ... paused 0 containers ... ids: ."; 03:06 "resumed the same 0 containers".
- Owner: DIE-QC. Next: the trigger must name the writers it would pause, or be removed.

**R44-22 | QC | hourly refresh that repeats one line**
- Evidence (EXTRACTED): QC-REPIN.md hourly lines 21:09 to 03:09 are identical ("RUNNING i0_pads so0"). Four closers run since 12-10 19:04 on intel3.
- Owner: AUTO-CLOSE2 (QC-REPIN is a script). Next: print margin and failing ends from S2CLOSE.json, or stop the script.

**R44-23 | S81 | PLACE-S81-LEAF watch posts the same text every 15 min**
- Evidence (EXTRACTED): PLACE-S81-LEAF.md lines 330-334 identical; a37-court GRT FAIL overflow 9,769; b57-growN IO_FAIL. File is 502 KB.
- Owner: PLACE-S81-LEAF. Next: post only on change; act on the two FAIL rows.

**R44-24 | HEAD, QC | the stage-2 queue re-times passed units**
- Evidence (EXTRACTED): AUTO-CLOSE.md 02:14 hd_spn_wshim_rx, hd_st_n3_transit, hd_st_n3_turn and 03:23 sle_hc0__cl05696ed1, each "timed from fresh (no record of this database)". hd_spn_wshim_rx is "signed already" (MARKS-JOBS).
- Why: R43-51 again; each run takes memory on hosts at 5-10 % available.
- Owner: FLEET (queue). Next: skip a queue row whose unit is signed and whose database is not the selected one.

**R44-25 | all | LIVE-LANES marks a lane live by file change time**
- Evidence (EXTRACTED): `LIVE-LANES.tsv` evidence column is "post <time>". DIE-QC, QC-STAGE, HEAD-FIX show 01:16-01:17: that line is a RECORDS-HYGIENE message written into their files. PLACE-HEAD last own post 12-10 22:42; KV-REFLOW 23:33; QC-TILES 23:11; ATTEND 21:17.
- Why: dead lanes read as live; their rows have no working owner.
- Owner: RECORDS-HYGIENE. Next: count only lines whose author is the lane.

**R44-26 | S81 | record loop deleted its own evidence**
- Evidence (EXTRACTED): COL-CREDIT 01:30 "record FAIL ... repeated many times"; 02:24 "old stage1 dirs were deleted by each rerun (rm -rf stage1*)". Fixed 02:25 by keepprev.sh in the lane copy only.
- Owner: COL-CREDIT, STACK-TOOLS. Next: put the keep step in rt; stop re-recording a database after the first FAIL with a reason.

**R44-27 | all | block-pin scan is pins-only and has expected pins for one QC unit**
- Evidence (EXTRACTED): STAGE1-SUMMARY "mode pins-only ... 693 scanned, 9 pending"; R43-22 update: one QC database scanned 1064/1066.
- Owner: TOOL-CHECKS. Next: run on the staged S81 dsfd_node_LLfd and 10 more per die.

### C. HEAD

**R44-28 | HEAD | no exported die route; insurance cut ended with 8 failed tiles and no worker**
- Evidence (EXTRACTED): DIE-ASSEMBLY 01:07 and 01:11: 778 done = 761 clean + 17 with violations; 65 empty tiles; 8 tiles failed DRT-0255 on clock/START nets; "no worker running"; "HEAD is NOT routed, nothing exported"; not proven: wired-net coverage, all-layer shorts, die PG.
- Owner: DIE-ASSEMBLY. Next: a route arm for the 8 tiles now; a merge of the 778 to get the first exported database and a wired-net number.

**R44-29 | HEAD | T3 and T4 relaunched after input and path errors; T5 waits**
- Evidence (EXTRACTED): DIE-ASSEMBLY 01:11 (T3 chain relaunched 00:58 "after a path bug"), 01:51 (T4 "first two launches failed within 2 min on missing inputs"), 03:34 (T5 only when >= 2 candidates are signed). T4 ETA 06:50 + 3.5 h (lane ESTIMATE).
- Owner: DIE-ASSEMBLY. Next: an input manifest check before each chain start.

**R44-30 | HEAD | hd_tile: first rebuilt route exported, no hold plan, owner lane silent**
- Evidence (EXTRACTED): AUTO-EXPORT 03:40 hd_tile__ax_1f69d65bc2 from HDTILE-REBUILD/v2 (TT None). Old database: 7,208 hold ends at -366 ps (R43-47). PLACE-HEAD last post 12-10 22:42. HDTILE-REBUILD.md is 0 bytes.
- Why: hd_tile is 609 of 851 HEAD tiles.
- Owner: AUTO-CLOSE2 + HEAD-FIX. Next: start the stage-2 close on 1f69d65bc252 today with a unit id; spot census and drc_truth on it first.

**R44-31 | HEAD | hd_lep0N has five arms**
- Evidence (EXTRACTED): HEAD-LEP0N.md: v8 (untouched), v8c, v8d, v8g (paused, 36 GB), v8h (routing, epyc9). BLOCKERS HEAD-LEP0N-ARMS since 12-06.
- Owner: HEAD-LEP0N. Next: stop v8g (die cannot adopt its list) and decide v8/v8c/v8d.

**R44-32 | HEAD | 808 signal-wire spots: owner question open**
- Evidence (EXTRACTED): HEAD-FIX reconciliation; R43-TRIAGE D9.
- Owner: COORD. Next: put D9 to the owner with a recommendation today.

**R44-33 | HEAD | keepout fix path fails timing**
- Evidence (EXTRACTED): AUTO-CLOSE 01:01 hd_host_e rebuild FAILED (TT -468.77, 7,968 hold ends). MARKS-JOBS: HEAD keepout "no job for the keepout mark itself".
- Owner: HEAD-FIX. Next: rank the 26, launch two example arms (already asked by COORD, no post).

**R44-34 | HEAD, QC | parent hold tool is report-only on a stand-in sender**
- Evidence (EXTRACTED): SIGN-HQ 01:36: sle_su_l1__clc6d66f5b FAIL -110.26, slw_su_l0__cl1e5219ea FAIL -80.74; "not on rt/current"; HEAD -128 / -52 not run.
- Owner: TOOL-CHECKS, SIGN-HQ. Next: run it on hd_mesh_e and hd_serdes; COORD rules whether the stand-in is enough.

### D. QC

**R44-35 | QC | seam merge stopped at 7 of 22 bands**
- Evidence (EXTRACTED): V14; QC-CL622B 01:08 and 01:11: rows 0-9: 299 opens (all die clock nets), 46 seam spacing violations (M12 clock vs clock, gap 0.260 um), about 38k of 187k nets checked. Combine step not written. No post since 01:38.
- Why: this is the only path to a QC die database.
- Owner: QC-CL622B (needs its own lane, R43-54). Next: run the remaining bands on epyc13 (535 GB available); write the combine pass; classify the M12 gap against the real rule.

**R44-36 | QC | 19 keepout units have neither capsule nor kit**
- Evidence (EXTRACTED): QC-KEEPOUT TABLE post; MINIMAL ECO KIT post: "the golden SDC is NOT derivable".
- Why: the timing gate after the ECO cannot be run for them.
- Owner: COORD decision, then QC-KEEPOUT. Next: decide: regenerate SDC from the plan row (gen_phys.py), or accept ECO + DRC + old timing with a mark.

**R44-37 | QC | sle_ctl, cbf_q00_s2, cbf_q01_s2, tile sliver fix: no owner or no start**
- Evidence (EXTRACTED): R43-TRIAGE summary item 3; QC-GLUE.md last change 12-10 22:10; DIE-QC 18:42 "PASS 54 FAIL 39".
- Owner: COORD names owners. Next: one lane for sle_ctl review, one for the sliver fix.

**R44-38 | QC | kit-wave runs replica routes of signed QC types**
- Evidence (EXTRACTED): COORD.md 01:43 and 01:45 (7 epyc14 units of qwen_compute_qc_r002t_cland23_1209, "no goal file", owner KIT-WAVE-12 -> QC-PLAN; "56 SIGNED qwen_compute types"). Live epyc14: dpkit-tt_ctlm, sle_st_a_v1, cbn_q11, cbn_q01, slw_hc3, sle_hc0 paused 2-5 h.
- Why: paused replicas hold memory on the HEAD critical host. Purpose not stated (ESTIMATE: plan-change rebuilds).
- Owner: DIE-QC (alias of QC-PLAN). Next: state the purpose per type or hold the rows.

**R44-39 | QC | PG-field run 85 of 128; 27 lost to a driver bug**
- Evidence (EXTRACTED): SIGN-HQ 01:05 (rc 127, bare ot-run name), 03:42 re-run started on epyc7.
- Owner: SIGN-HQ. Next: post the 43 remaining.

**R44-40 | QC | M10 die clock on 124 tiles still has no rule**
- Evidence (EXTRACTED): R43-61 NOT STARTED, no newer post.
- Owner: COORD, STACK-TOOLS.

### E. S81

**R44-41 | S81 | die is over the 34 mm limit and still not bound**
- Evidence (EXTRACTED): V8: 34,240.32 x 25,980.48 um. `OWNER-RULES-1206.md` 12-09 22:05: "S81 die at most 34 x 28 mm". DIE-S81-KV 02:56 later steps: PVG_E height +604.8 um (26.59 mm, lane ESTIMATE), t60 channels, courts (34.45, worst 34.9 mm, ESTIMATE).
- Why: 0.24 mm over now, up to 0.9 mm over later. The owner allowed growth but set this limit; it needs a plain question. Every step is a new plan sha and rebind.
- Owner: DIE-S81-KV, COORD. Next: one combined map (stretch + PVG_E + courts + t60) and one owner question with the final size.

**R44-42 | S81 | counted work under later growth steps is not assessed**
- Evidence (EXTRACTED): R43-37 "0 counted of 115" is for row138p only. Routed units with an outline that differs from the plan: t3 (1918.08 x 2039.04 vs 1512 x 1278.72), t57, svc_hi_dsdv_svc_rs__t2_att (`GAP-UNITS.tsv`).
- Owner: DIE-S81-KV + S81-RECORDS. Next: the counted list for each later step.

**R44-43 | S81 | seam merge: diagnosis falsified, no ETA**
- Evidence (EXTRACTED): S81-COLMERGE 01:11: arm 2 exit 1 with no database; 3 arms 7 h in GRT on one core; "six tiles already fill 1.755 mm2" of 1.77.
- Why: 12 counted + about 170 column types rest on it.
- Owner: S81-COLMERGE. Next: post the diagnostic output; cap GRT arms at 2 h.

**R44-44 | S81 | die never global routed**
- Evidence (EXTRACTED): BLOCKERS S81-DIE-NEVER-GLOBAL-ROUTED, first seen 12-06.
- Owner: DIE-S81-KV. Next: one GRT on the plan of record (32,996.16) now, in parallel with the growth work.

**R44-45 | S81 | 55 dead and 12 never-started units, almost all unchanged**
- Evidence (EXTRACTED): `GAP-UNITS.tsv`: DEAD 55 (after CTS 17, GRT 7, floorplan 6, synth 4, place 6, routed-no-record 14), same_as_prev_run nearly all.
- Owner: S81-RESUME, PLACE-S81-SVC, S81-WIDEN-BIND successor. Next: resume from the last stage file; 10 per day.

**R44-46 | S81 | S81 leaf closes hold memory on hosts at 3-9 % available**
- Evidence (EXTRACTED): COORD.md 02:01 epyc9 3 % with leaf t14, t57, t10, t56 closes at 48-57 GB each; AUTO-CLOSE 01:15 t17 TT -537.39, 3,718 hold ends.
- Why: S81 sign-off is not in the Dec 31 scope; HEAD/QC closes and die jobs wait for the same memory.
- Owner: COORD decision (R43-40). Next: order by scope when memory is short (stop and resume, not pause).

**R44-47 | S81 | epyc14 lost the S81 plan-of-record tree**
- Evidence (EXTRACTED): COORD.md 02:14 and 03:08 (formG-S81-INT-R3 deleted, "HEAD-FIX says formG is NOT its tree"); COL-CREDIT.md 12-10 lines 292-334: ten DRIVER-FAILED "plan .../S81-INT-R3/formG/.../plan_s81_formG2g_nonsvc_1203.json unreadable"; my host read: present on all other hosts, gone on epyc14.
- Why: S81 private-spec drivers placed on epyc14 will fail at once (ESTIMATE). The epyc9 copy has a 47 h marker.
- Owner: FLEET. Next: put the small plan subtree back on epyc14 or pin S81 private-spec work off epyc14.

**R44-48 | S81 | leaf resite fails on 4 grown types**
- Evidence (EXTRACTED): S81-WIDEN-BIND tail: t34, t35, t65, t71 "resite FAIL: soft banks off their station".
- Owner: S81-WIDEN-BIND successor.

**R44-49 | S81 | no-die-bay read-back: 12 units no job; owner question open since 12-09**
- Evidence (EXTRACTED): `MARKS-JOBS.tsv`; `OWNER-RULES-1206.md` last line.
- Owner: COORD.

### F. KV

**R44-50 | KV | PV waits on a plan that has failed five times**
- Evidence (EXTRACTED): V7; R43-27 (four failures). 25 of 31 PV types depend on varF2.
- Why: KV needs 62 units + 11 reroutes; PV is 30 of them.
- Owner: KV-AREA-HUB. Next: fix the three reset-tap errors offline; consider binding the 6 unchanged types plus the PV types without reset errors first.

**R44-51 | KV | START-SETTLE marks were set and withdrawn four times**
- Evidence (EXTRACTED): KV-AREA 07:45, 09:25, 10:15 UTC; PLACE-KV 02:30, 03:10, 03:25 PST; KV-PVPC 02:12.
- Why: final answer (only the die-level kv3_hub_C part carries 763) is sound, but three lanes wrote marks before the grep.
- Owner: KV-AREA-HUB. Next: none on the marks; fix hub_C in the next die bind.

**R44-52 | KV | hg and hub have no routed example**
- Evidence (EXTRACTED): PLACE-KV 02:10 table; KV-HG 06:40 UTC (hg band overlaps a hard blockage; 9 rows held).
- Owner: KV-HG, PLACE-KV. Next: fix the band / blockage overlap in the plan.

**R44-53 | KV | pv2 M5 shorts: fix must be at generation**
- Evidence (EXTRACTED): PLACE-KV 01:10. Arms A/B still placing.
- Owner: PLACE-KV.

**R44-54 | KV | channel need is a constant, not a measurement**
- Evidence (EXTRACTED): PLACE-KV 02:10: need 14.88 um "ESTIMATE-REPO-CONSTANT"; placed hg 8.20, hub 2.16, pv 8.65-10.78 um.
- Owner: PLACE-KV. Next: count crossings per channel on one family.

**R44-55 | KV | die clock sites, plan fork: unchanged since 12-06**
- Evidence (EXTRACTED): BLOCKERS KV-PLAN-FORK, DIE-CLOCK-PLACEHOLDER-NO-LEGAL-SITES.
- Owner: KV-AREA-HUB.

**R44-56 | KV | 83 holds: no evidence of an edit**
- Evidence: R43-33; no newer post (ESTIMATE that nothing changed).
- Owner: KV-PVPC.

### G. Disk, memory, safety

**R44-57 | hub | scratch disk will reach its floor in about 4 h**
- Evidence (EXTRACTED): V13; FLEET-OPS-R 03:03 "floor 50 GB in 5.4 h"; a deleted-but-open 16.9 GB `git archive HEAD tools` (pid 2320158).
- Why: the tally, posts and scheduler live here.
- Owner: FLEET. Next: end the stale git archive; move ot-jobs output off the hub; hold new build jobs on the hub below 150 GB (owner floor, 12-06).

**R44-58 | fleet | 1,519 GB sits in paused jobs**
- Evidence (EXTRACTED): `FAIRSHARE-STATUS.txt` 03:52: own paused 536 GB (epyc14 283, intel3 232, epyc9 21) + paused by others 983 GB (epyc9 272, epyc8 250, epyc10 214, epyc7 146, localhost 93, epyc14 8). R43 had 1,145 GB.
- Why: a pause frees nothing; epyc9 is at 43 GB free with die-class units.
- Owner: FLEET, COORD. Next: stop-and-resume (not pause) for jobs paused over 2 h; list them by lane.

**R44-59 | fleet | epyc13 memory idle**
- Evidence (EXTRACTED): V12.
- Owner: FLEET. Next: lift the writer limit; move band merges and closes there.

**R44-60 | fleet | counted databases can be deleted**
- Evidence (EXTRACTED): V10; COORD.md 02:28: evidence tarballs never hold routed databases; ot-sweep runs hourly with --apply.
- Why: 196 counted units await pack. A counted database with no live process and no marker goes within the hour.
- Owner: COORD decision. Next: either REFUSE mode for counted databases that are not archived, or archive first; say which.

**R44-61 | fleet | thread cap and admission**
- Evidence (EXTRACTED): FLEET-OPS-R 03:07: epyc14 226/192, intel3 220/224, epyc9 193/192; 02:07 epyc14 254/192. DIE-ADMIT after 600 s regardless (R43-15) not changed.
- Owner: FLEET.

**R44-62 | fleet | epyc8 disk 95 %**
- Evidence (EXTRACTED): my read 409 GB free; COORD.md 03:50 412 GB.
- Owner: FLEET.

**R44-63 | hub | host watch reports the hub down while it answers**
- Evidence (EXTRACTED): HOST-WATCH.md 03:45 "HOST-DOWN intel2 since 11:41 UTC: timeout"; I read intel2 at 03:56 and 03:58 (load 88).
- Owner: FLEET. Next: longer timeout; the hub is overloaded as a build host (22 jobs).

**R44-64 | hub | tracked files are reverted at every sync**
- Evidence (EXTRACTED): COORD.md 01:55 and 02:55: `git checkout -q -- lanes/NOPROG-TABLE.md` by hub_git_sync.sh at 01:02, 01:32, 02:02, 02:17, 02:46; `git checkout -q -- lanes/VISUAL-QUEUE.tsv` by coord-commit.sh at 01:16.
- Why: same mechanism class as the 12-10 21:46 loss; the guard only logs.
- Owner: FLEET. Next: remove the two checkouts or move those files out of the tracked tree.

**R44-65 | fleet | launches keep failing on kit and input details**
- Evidence (EXTRACTED): in 6 h: QC-KEEPOUT x2, T4 x2, T3 path bug, PG driver rc 127 (27 results), varH PRE x2 (wrong launch tree), COL-CREDIT "Permission denied NO-RESULTs", kitless OpenRCX crash x2, layers2-exp1 failed.
- Owner: STACK-TOOLS. Next: one preflight (inputs exist, config keys, writable work dir, tool on path) run before every ot-run.

**R44-66 | fleet | earlyoom kill list, zombie t17, gate policy record**
- Evidence: R43-66, R43-67, R43-C07: no newer post.
- Owner: FLEET, COORD.

### H. Lanes, ownership, waste

**R44-67 | all | mark classes without a job**
- Evidence (EXTRACTED): `MARKS-JOBS.tsv` 03:02: die-obligation NO JOB, mdrc-recheck NO JOB, old-stack NO RUNNING JOB, slot-fit no job, layout-to-replace about 60 of 81 no job, HEAD keepout no job, QC keepout one example. HEAD + QC marks without equivalence: 158 rows (R43: 157).
- Why: owner 12-09: "other marks should be fixed and rerouted".
- Owner: COORD. Next: decide which HEAD/QC mark classes must clear by Dec 31 and give each a lane with capacity (DIE-QC is overloaded).

**R44-68 | all | duplicates**
- Evidence (EXTRACTED): t11 two paused closes (75 + 63 GB, epyc8); cl622: arm A, B80 frozen on epyc14 + B80 copy on epyc13, D frozen, plus QC-CL622 reroute; cl19 four decks; hd_lep0N five arms; kitless ECO asked of both AUTO-CLOSE2 and QC-CL622B.
- Owner: COORD. Next: one line per unit: keep / stop.

**R44-69 | all | 30+ open decisions**
- Evidence (EXTRACTED): R43-TRIAGE D1-D11 and Q1-Q23; 51 of 91 rows NOT STARTED at 01:15.
- Owner: COORD.

**R44-70 | all | empty and oversized post files**
- Evidence (EXTRACTED): 0 bytes: QC-TOOLS, HDTILE-REBUILD, TOKEN-PAIR, SIGN-HQ-DRC, SIGN-HQ-PG. Size: SMELL-WATCH 3.1 MB, KIT-WAVE 1.8 MB, ORPHAN-WATCH 1.8 MB, FLEET-OPS-R 1.3 MB, COORD 1.0 MB (a disk line every 10 min), PRECHECK-1119 641 KB, NOPROG-FIX-1115 561 KB.
- Owner: FLEET, RECORDS-HYGIENE.

**R44-71 | all | no dated plan**
- Evidence (EXTRACTED): `MILESTONES.md` last entry 12-06.
- Owner: COORD. Next: four die dates and two sign-off dates.

**R44-72 | all | stamps and labels**
- Evidence (EXTRACTED): S81-PORTCHECK "2026-12-11 11:10 PST" (written at 03:10 PST); KV-AREA headings in UTC; HEAD-LEP0N v8d "12-11 02:35" for a 12-10 event; DIE-QC lines with no date. Unlabelled: DIE-QC half-hour numbers, HEAD-LEP0N "ETA about 17:30 PST" (8 h from 01:01 is 09:00), FLEET "T3 adds 100-150 GB/h".
- Owner: FLEET (post.sh), all lanes.

### I. Codex

**R44-73 | Codex | Codex jobs have no reader and no tally path**
- Evidence (EXTRACTED): CODEX3-HICHAIN.md last own post 12-08; its t11 close is paused with 75 GB; R43-77 NOT STARTED; R43-C13 (R40/R41 ledger) NOT STARTED.
- Owner: COORD. Next: name a reader or stop by exact id; one DIE-BOUND row per accepted Codex database.

## 3. R43 status table (all 91 rows: 77 Fable + 14 Codex)

Status is mine, from the newest post or my live read. "no newer post" means nothing after the 01:15 triage; the status is then the triage one.

| ID | Item | Status now | Evidence (newest) |
|---|---|---|---|
| R43-01 | hd_serdes real DRC | IN PROGRESS, set back | fix unit exit 1 at 01:39 (V6); no live job; see R44-03 |
| R43-02 | hd_mesh_e fresh DRC | DONE | real 0 (V5) |
| R43-03 | 5 kitless QC sign-offs | IN PROGRESS | 4 fresh results 8/9/32/8 (V2), still counted; ECO unit 1 running; cla2a78701 not queued |
| R43-04 | 9,228 registers without clock arrival | NOT STARTED | no post |
| R43-05 | port-start hold / parent STA | IN PROGRESS | SIGN-HQ 01:36: tool report-only, 2 FAIL, not on rt/current |
| R43-06 | tally arithmetic | DONE | my recount equals the headline (V1) |
| R43-07 | signed_record column | DONE | column present in live tally |
| R43-08 | second headline | NOT STARTED | OPS-WRITEUP 03:15 "639 any / 495 current" |
| R43-09 | daily signed split | DONE | hub SIGNED-DAILY.tsv |
| R43-10 | marks grow, no job ids | IN PROGRESS | MARKS-JOBS 03:02: 5 classes NO JOB; HEAD+QC 158 rows |
| R43-11 | columns without deck / open pins | NOT STARTED | declared out of scope; router DRC > 0 now 28 |
| R43-12 | units not viewable | NOT STARTED | viewable 506 flat; awaiting pack 196 |
| R43-13 | 3 swept counted S81 units | DONE | archive sha-matched (lane read) |
| R43-14 | old-stack rebuild | NOT STARTED | MARKS-JOBS "NO RUNNING JOB" |
| R43-15 | DIE-ADMIT policy | NOT STARTED | no post |
| R43-16 | CHANNEL-AUDIT measure failed | NOT STARTED | tool has no owner |
| R43-17 | MISS arms keep building | NOT STARTED | owner declined; no COORD answer |
| R43-18 | v8g bay-legal fail | DONE | paused; row-parity check on main |
| R43-19 | v8h gate | DONE | legalizer 1 cell; v8h routing |
| R43-20 | stale die BLOCKERS rows | IN PROGRESS | rows still in BLOCKERS 03:20, first_seen 12-06 |
| R43-21 | parent plan sha in bind | DONE | bind.py change on rt |
| R43-22 | expected-pin scan QC, S81 | IN PROGRESS | 1 QC unit done; S81 staged |
| R43-23 | 65 opens before more bands | IN PROGRESS | opens are die clock nets; 299 over rows 0-9 |
| R43-24 | combine step | NOT STARTED | not written; 7 of 22 bands (V14) |
| R43-25 | START-SETTLE rebuild | DONE | type kits carry no SETTLE (KV-AREA 10:30 UTC); hub_C only |
| R43-26 | varP6 posted | DONE | view path posted |
| R43-27 | varF2 failures | IN PROGRESS, set back | fifth failure (V7) |
| R43-28 | growth arms | IN PROGRESS | G2a/G2b parked |
| R43-29 | PC kits paused unseen | IN PROGRESS | example r8422a4b86 in detail route; 8 + 2 still paused |
| R43-30 | 3 varP5 regens src_manifest | NOT STARTED | no post |
| R43-31 | pv2 real DRC | IN PROGRESS | ECO rung worse (54 -> 773) |
| R43-32 | pdram pitch probes | DONE | stopped |
| R43-33 | 83 holds | IN PROGRESS | no newer post |
| R43-34 | KV rate | IN PROGRESS | +7 in 24 h |
| R43-35 | S81 die width | IN PROGRESS | 34,240.32 um, unbound; chain Q at G0 after 3 failed steps |
| R43-36 | court growth in the size line | NOT STARTED | listed as "later plan events" |
| R43-37 | counted units under growth | DONE for row138p | later steps not assessed (R44-42) |
| R43-38 | static tap pass | DONE | 15 of 15 before chain Q |
| R43-39 | t60 detail route | DONE | stage 1 exported a0a75cb9f288 (AUTO-EXPORT 03:40); not in the 03:43 tally yet |
| R43-40 | S81 stage-2 closes vs memory | NOT STARTED | t17 close ran 01:15; epyc9 at 3 % |
| R43-41 | t11 duplicate, 233 GB paused | NOT STARTED | epyc8 paused-by-others 250 GB |
| R43-42 | 3 COL-FP drivers lost | DONE | own stops |
| R43-43 | superseded rows relaunched | IN PROGRESS | no newer post |
| R43-44 | S81 dead rows | NOT STARTED | same_as_prev_run nearly all |
| R43-45 | seam merge, die GRT | NOT STARTED | seam: diagnostic only; die GRT: none |
| R43-46 | court +33 % width | NOT STARTED | no post |
| R43-47 | hd_tile hold plan | IN PROGRESS | new route exported 1f69d65bc252; no close unit |
| R43-48 | hd_lep0N_w, hd_lep0N | IN PROGRESS | v8h routing |
| R43-49 | combined cut | IN PROGRESS | T3 chain, T4 kit running; cut ended 778 + 8 failed |
| R43-50 | hd_ctl | IN PROGRESS | no newer result |
| R43-51 | re-closes of passed units | NOT STARTED | again at 02:14 and 03:23 |
| R43-52 | spot disagreement | IN PROGRESS | table done; owner question open |
| R43-53 | two lanes on cl622 | NOT STARTED | arms A, B80 x2, D |
| R43-54 | QC-CL622B four jobs | IN PROGRESS | QC-KEEPOUT lane took keepout; merge not split |
| R43-55 | sle_ctl review | NOT STARTED | no post |
| R43-56 | cbf_q00_s2, cbf_q01_s2 | NOT STARTED | no owner |
| R43-57 | 2 kitless crashes | IN PROGRESS | no newer result |
| R43-58 | stale queue entries, slw_fw_v3 | IN PROGRESS | slw_fw_v3 not signed |
| R43-59 | tile export | IN PROGRESS | 1,237 -> 1,808 exported (DIE-QC 03:38) |
| R43-60 | tile sliver fix | NOT STARTED | no owner |
| R43-61 | M10 die clock rule | NOT STARTED | no post |
| R43-62 | PG-field run | IN PROGRESS | QC 85 of 128; 27 re-run from 03:42 |
| R43-63 | disk | IN PROGRESS | epyc14 837 GB (better), epyc8 409 GB, hub 211 GB (worse) |
| R43-64 | memory at earlyoom line | NOT STARTED | epyc9 3 % at 02:01; epyc13 535 GB idle |
| R43-65 | thread cap | NOT STARTED | epyc14 226/192 at 03:07 |
| R43-66 | earlyoom kill list | NOT STARTED | no post |
| R43-67 | zombie t17 | NOT STARTED | no post |
| R43-68 | records loss guard | IN PROGRESS | log-only; tool checkouts continue (R44-64) |
| R43-69 | rt/current sync | DONE | promotions rc 0 at 01:45 and 02:46 |
| R43-70 | epyc14 cleanup pass | DONE | ot-sweep log: applied, 85-98 s per pass |
| R43-71 | failed units on intel2 | IN PROGRESS | 2 failed now (layers2-exp1, layers2-serdesflip) |
| R43-72 | alert noise | REOPENED | cron removed, but COORD.md gets a disk line every 10 min |
| R43-73 | stamps | NOT STARTED | S81-PORTCHECK "11:10 PST" |
| R43-74 | MILESTONES | NOT STARTED | last entry 12-06 |
| R43-75 | labels | DONE | LABELS line; lanes still post unlabelled numbers |
| R43-76 | wasted agents | NOT STARTED | R44-70 |
| R43-77 | Codex jobs silent | NOT STARTED | R44-73 |
| R43-C01 | no die export proof | NOT STARTED | DIE-ASSEMBLY 01:11 lists the gaps itself |
| R43-C02 | routed proof join | IN PROGRESS | 62 aliases, 196 awaiting pack |
| R43-C03 | kitless record ids, DRC marks | IN PROGRESS | marks carry fresh counts; still counted |
| R43-C04 | slw_sc_v1, slw_sc_v3 | IN PROGRESS | no newer result |
| R43-C05 | earlyoom losses | DONE | t68 attributed |
| R43-C06 | cap and admission | NOT STARTED | paused memory 1,145 -> 1,519 GB |
| R43-C07 | gate policy record | NOT STARTED | no post |
| R43-C08 | checkpoint and disk safety | IN PROGRESS | guard built but WARN (V10); audit for epyc14 only |
| R43-C09 | superseded scopes | NOT STARTED | BLOCKERS ORPHAN-JOBS row unchanged |
| R43-C10 | channel cross-sections | IN PROGRESS | PLACE-KV table; demand not measured |
| R43-C11 | hd_st_m / hd_spn_end spot lists | IN PROGRESS | roster frozen with list shas; hd_spn_end 3 PG spots open |
| R43-C12 | PC r872, hub_Wo | NOT STARTED | declined; see R44-07 |
| R43-C13 | R40/R41 ledger | NOT STARTED | no post |
| R43-C14 | dates per die | NOT STARTED | no post |

Totals (mine): DONE 19, IN PROGRESS 34 (2 set back), NOT STARTED 37, REOPENED 1 (triage at 01:15: 9 / 31 / 51).

### R42 items (72): not closed by the R43 rows above

R42 triage at 22:37 on 12-10: HANDLED 6, HANDLED-PARTIAL 8, ASSIGNED 53, other 5. Through the `r42_ref` column most R42 items map to an R43 row and carry that status. R42 items with no closing evidence in the newest posts:

| R42 | Item | Status now | Evidence |
|---|---|---|---|
| T05 | 4 su_lane cores counted with NOT-EQUIVALENT | NOT STARTED (owner question) | STAGE1-SUMMARY now says NOT-EQUIVALENT 0 and "equivalence unproven 11": the change of class has no post I could find (ESTIMATE that it was relabelled) |
| T10 | M10-M11 exception file | NOT STARTED | no post |
| T22 | routed databases with no record | IN PROGRESS | 53 -> 45 |
| T23 | 42 child views without a live copy | NOT STARTED | alert again 03:17 |
| T29 | records without PG field | IN PROGRESS | HEAD 24/24, QC 85/128 |
| T35 | sle_sc_v3 PASS not counted | IN PROGRESS | QC-REPIN: signed minimal, export spooled; not checked in tally by me |
| T41 | leaf growth side | IN PROGRESS | chain Q die-frame stretch |
| T43 | relay spot tap pitch | IN PROGRESS | 53 override rows in chain Q |
| T46 | DSDV revival | IN PROGRESS | "kv512-revive9 queued" (OWNER-ALIAS) |
| T54, T57, T58 | KV launchers, hg, holds | IN PROGRESS | KV-HG one arm; holds unchanged |
| T59, T60, T61, T62 | DIED posts, swap, coord repo size, host watch | NOT STARTED | swap 7/7 on epyc14; host watch false DOWN |
| T64, T65 | waste posts, ownerless rows | IN PROGRESS | alias map done 02:52; files still grow |
| T67, T68, T69, T70 | Codex tally path, review line, holds matcher, pad checks stale inputs | NOT STARTED / IN PROGRESS | T70: hidden-pad class confirmed on 6 counted columns |

## 4. Required vs observed rates

Time left 20.8 days. Observed = EXTRACTED from `STAGE1-SERIES.tsv` (12-10 03:42 to 12-11 03:43) and `SIGNED-DAILY.tsv`. "Required (freeze 12-24)" assumes unit work must end 12-24 to leave 7 days for die assembly (ESTIMATE).

| Measure | Left | Required / day to 12-31 | Required / day, freeze 12-24 | Observed last 24 h | Observed last 12 h | Note |
|---|---|---|---|---|---|---|
| S81 unit stage 1 | 111 | 5.3 | 8.0 | +42 | +8 | most of the 42 are record intake of old columns; 55 dead units; 34 routed without record |
| HEAD unit stage 1 | 0 (+1 reroute hd_lep0N) | 0.05 | 0.1 | 0 | 0 | fine |
| QC unit stage 1 | 3 | 0.15 | 0.2 | +1 | 0 | fine |
| KV unit stage 1 | 62 (+11 old-stack reroutes) | 3.5 | 5.3 | +7 | +7 | PC records; PV 30 blocked on varF2; narrow netlist |
| Four dies, unit stage 1 | 176 (+12) | 9.0 | 13.6 | +50 | +15 | |
| HEAD units signed (strict) | 4 (hd_tile, hd_lep0N, hd_lep0N_w, hd_serdes repair) | 0.2 | 0.3 | 0 new (2 lifts) | 0 | plus 26 keepout marks to clear for die use |
| QC units signed (strict) | 33 (29 unsigned + 4 with real DRC), 34 if cla2a78701 fails | 1.6 | 2.4 | 0 new database (13 by lift, 4 of them now DRC FAIL) | 4 lifts | net strict: +9 |
| HEAD + QC marks to clear | 158 rows | 7.6 | 11.4 | 0 cleared (+1) | 0 | most classes have no job |
| Die-level stage 1 (exported die route) | 4 dies | 4 in 20.8 d | - | 0 | 0 | HEAD: stand-in roster; QC: 7/22 bands; S81, KV: no die GRT |
| Die sign-off HEAD, QC | 2 | 2 in 20.8 d | - | 0 | 0 | no die STA, no die DRC |
| Signed total trend | - | - | - | 386 -> 401 | +4 | strict 396; 421 on 12-08 |

## 5. Replication outlook per die (ESTIMATE)

- HEAD: units 32/32 routed, 28 strict signed, but about 8 types are both signed and die-legal. hd_tile has a new route with no timing. T4 result due about 10:30 PST on a stand-in roster. Die stage 1 by Dec 31: about 35 %. Die sign-off: about 15 %.
- QC: units 192/195 routed, 162 strict signed. Tiles 2,005 of 2,194 routed, 1,808 exported. Seam merge 7/22, 299 clock opens, combine step missing. Die stage 1: about 40 %. Die sign-off: about 15 % (4 + 1 kitless repairs, 37 keepout units of which 19 have no SDC, parent hold).
- S81: units 363/474 but 169 columns carry no valid deck and 65 have open pins. Die plan unbound, over 34 mm, three more growth steps to come, never global routed. Die stage 1: about 10-15 %.
- KV: units 115/177, all on the narrow netlist; PV plan failed again; hg and hub without a routed example; die clock sites not solved. Die stage 1: about 10 %.

## 6. What would make Dec 31 fail (10 lines)

1. No die gets an exported route before about 12-20: today 0 of 4, and every first attempt has found new classes.
2. KV varF2 keeps failing one new check per 2 h loop; 25 PV types and all siblings wait; the failure hides behind exit 0.
3. S81 die keeps growing (34.24 mm now, PVG_E and courts next) with no owner decision on the 34 mm limit and no bound plan.
4. HEAD sign-off is counted on databases the die cannot use (26 keepout marks); the die-legal rebuilds fail timing (hd_host_e -468 ps, hd_mesh 15,929 hold ends); hd_tile has no hold plan.
5. QC sign-off rests on archived "DRC 0" receipts: 4 of 4 fresh checks failed; a full fresh sweep late in December would remove more.
6. Fixes fail unseen: hd_serdes repair dead since 01:39, lanes marked live by other lanes' messages, hourly lines that repeat.
7. QC seam merge stays at 7 of 22 bands with no combine step and 299 clock opens.
8. Memory: 1.5 TB held by paused jobs, epyc9/epyc10/epyc14 at 3-12 % available while epyc13 has 535 GB idle; earlyoom takes examples.
9. Disk and deletes: hub scratch 211 GB falling 40 GB/h; counted-database guard only warns; 196 counted units not yet packed.
10. Decisions: 30+ open COORD/owner questions, mark classes with no job, no dated milestones since 12-06.
