# EXPORT-NOW

## 2026-12-15 18:54 PST EXPORT-NOW: 0 exports. Every target already has a stage-1 record from the sanctioned tool, and each one fails on a real defect or a marker

Method: I read the newest stage-1 record of each routed db (stage1_backfill.py plan on rt/current, then the record json).
- Sanctioned path = `tools/autopilot/stage1_backfill.py run <kit>`. It runs `signoff.py stage1` (short scan + PG) through ot-run and spools a passing record for auto_export.
- Every db below is really routed: 6_final.odb is present, 5_2_route.log ends with "Elapsed", and 5_2_route.json exists.
- Every record below was written after the current 6_final.odb's mtime and cites the same ODB sha. A rerun would scan the same database and give the same NOT-ROUTED verdict, so I ran no export.
- No ECO-RUNNING units were touched. Nothing was deleted, stopped or edited. No writes on intel3 (scratch2 has 0 bytes free).

| unit | host:db | record (newest) | short scan | PG | router DRC | exported | blocks counting |
|---|---|---|---|---|---|---|---|
| kv3_pv_v2e | epyc14 KV-PVPC/sibF8/kv3_pv_v2e | stage1_bf_20261214_095035, odb f27a7cc08277 | FAIL 8 (all M5 VSS vs signal) | PASS | 36 | no | M5 VSS strap slivers at y 1418.8/1500.9. Owner KV-REC-B shorts ECO (plan posted 12-14 02:21) |
| kv3_pv_v3n | epyc7 KV-PVPC/sibF8e7/kv3_pv_v3n | stage1_bf_recA, odb e28ab84a8a5b | FAIL 14 (M5 VSS vs signal, y 1500.9) | PASS | 57 | no | KV-PV-TRIM pg_strap_trim chain t2_pv_v3n on epyc7 (post19) |
| kv3_pv_v3ne | epyc14 KV-REC-B/v3ne_rec | stage1_bf_20261214_103814, odb 0782d95304ac | FAIL 16 (M5 VSS vs signal, y 1500.9) | PASS | 54 | no | Same class. KV-PV-TRIM: waits on KV-REC-B |
| kv3_pv_v5 | epyc7 KV-PVPC/sibF8e8/kv3_pv_v5 | stage1/ (12-13 22:04), odb 16ea27b0f1a4 | FAIL 13 (M5 VSS vs signal, y 1500.9) | PASS | 57 | no | Same class. In the KV-PV-TRIM queue |
| kv3_pv_v4e | epyc10 KV-PVPC/sibF8e7d35/kv3_pv_v4e | stage1_bf_20261215_022119, odb ef6686a92251 | FAIL 30 (M5 VSS vs signal, y 1500.9) | PASS | 90 | no | Same class. No trim owner seen in the posts: hand it to the KV-PV-TRIM queue |
| bk_sel__t2 | epyc14 S81-LANE/bksel_fin/trialB | stage1_bf_20261214_100308, odb 41944e103f3f | FAIL: shorts 0, 4 macro-pin opens | PASS | 0 | no | 4 connections on u_bound.u_core.u_tx end on abstract metal that is not pin metal (opens): vi[215], vo[139], vo[199], vo[45]. Real opens: the pin landing on u_tx needs fixing (S81-LANE). Not an export gap |
| col_h9_r0_p5__t1__pv5c8f2166 | intel3 CODEX-VISUAL-1212/r8/padB/5c8f2166 | none | not run | not run | n/a | NO, by rule | DO_NOT_COUNT present: "Codex private canary, never export". Never export. It should leave the export-gap rows |
| col_h9_r0_p1__t1__pv697f40c9 | epyc14 S81-COL-LANE/recu_pv697f40c9 | stage1x, odb 83bc475c5f82 | PASS 0 | PASS | 0 | no | (a) DO_NOT_COUNT "Codex private canary, never export" (inherited from the source kit, see below). (b) m9_reservation FAIL "no floorplan PDN log". Diagnosis below |
| kv3_pc_v1__cl7f648944__r8f64f1de3 | intel3 PLACE-KV/pc/C/gen__s2r1/... | stage1_bf_20261213_202640, odb f7d1abacee3d | FAIL 24 + 4 macro-pin opens | PASS | 7 | no | The short is found, see below |
| kv3_hub_Wo | epyc10 KV-LANE/hubWo_route | held record odb edf4290de338 | 0 (pinsweep REST33) | n/a | 7 | (already in tiers) | tally_blocker = CITES-HELD-RECORD, see below |

### col_h9_r0_p1__t1__pv697f40c9: the PDN gap is missing evidence, not a missing keepout
- resume.json: start=grt, reused_steps=[synth, floorplan, place, cts], source = intel3:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/697f40c9, n_copy 0.
  - The resumed kit's log dir therefore starts at 4_2_tapbal_grt and has no 2_4_floorplan_pdn.log.
  - signoff.py m9_reservation (tools/die_plan/signoff.py:2700-2704) fails whenever there are 3-5 stage logs but no 2_4 log.
- The source kit's 2_4_floorplan_pdn.log says: `STACK13 keepout: 97608 PG stack sites and 110 clock tap pads on M8`. It has the same stack13 block, and MAX_ROUTING_LAYER is M8 there too.
- The stage1x geometry check on the routed db (mode enforce) found pg_hits 0 / tap_hits 0 over 97314 PG pads + 110 tap pads, and 109758 shapes checked. The keepouts are in the database.
- So no floorplan regeneration is needed for M8. The source kit also carries the same DO_NOT_COUNT "Codex private canary, never export" file. The S81-COL-LANE copy inherited it (mtime 12-13 05:54, before the kit dir's).
  - While that marker stands, the unit must not be exported. COORD/owner decides whether a non-Codex resume of a Codex canary floorplan may drop it.
- Code fix for COORD (not made, repo untouched): in `stack13 m9 check` (signoff.py ~2700), when no 2_4 log is present, read resume.json.
  - If "floorplan" is in reused_steps, accept the source kit's 2_4_floorplan_pdn.log keepout line when it is readable locally.
  - Or: kit_resume.py should copy the logs of reused stages into run/logs.
  - Alternative: accept the routed-db geometry check (enforce, pg_hits 0, tap_hits 0, tap_pads == len(taps)) as evidence.

### kv3_pc_v1__cl7f648944__r8f64f1de3: where the short is
The scan.log lists 24 shorts in 10 pairs, all on M5:
- **16 shorts: clock net between the VSS/VDD M5 strap pair.** The 4 macro clock nets clk_c4_tb1_tree, clk_c5_tb0_tree, clk_c6_tb0_tree, clk_c7_tb0_tree each overlap both the VSS and the VDD M5 strap.
  - Positions: x 1038.42-1038.73 and x 109.04-109.36; y 378.5-381.8 and y 1138.8-1141.6.
  - Pieces are 120 x 793 nm and 120 x 1321 nm.
  - These are exactly the 4 macro-pin opens: u_bound.u_kvpc{0,1,2,3}_f ck[0] end on abstract metal that is not pin metal.
  - The kvpc macro ck[0] pin sits under the M5 PG strap pair. The router reached it through the straps and landed on obstruction metal instead of pin metal.
- **8 shorts: VSS/VDD vs `<open>` metal.** Each is 120 x 54 nm, at (390.0, 310.0), (390.0, 1070.3), (757.7, 450.3) and (757.7, 1070.3). They are unnetted slivers beside the same strap pair.
- Fix class: floorplan. Either a PDN cut or keepout over the kvpc ck[0] pin, or move the pin off the strap pair. A reroute does not fix it. This matches the queued pc_v3 arm-D rebuild under KV-PC.

### kv3_hub_Wo: why the tally does not count it
- STAGE1-TALLY.tsv row: `CITES-HELD-RECORD`, odb edf4290de338c77e.
- The hold is COUNT-DO-NOT-COUNT.tsv:989 `db:edf4290de338c77e/ HOLD KNOWN-DEFECT[C-RECORD-WIDTH]`, placed 12-13 via OPS-LANE. The record is 1278.72x1676.16 um and the plan row is 3818.88x1676.16 um.
- That hold is only an outline mismatch. The OWNER ruling of 12-13 evening ("that's fine and should be counted because plan change is separate from type routing") named kv3_hub_Wo explicitly.
- stage1_tally already handles this as OUTLINE-OWED (OPS-LANE 12-14), but a HOLD row still keeps the unit out.
- COORD action: convert or lift HOLD db:edf4290de338c77e to the owed-plan-row mark under the owner rule. No code change is needed. Router DRC is 7 and the REST33 pinsweep shows shorts 0. Verify PG on the held record before lifting.

### Asks to COORD
1. The 5 KV pv rows (v2e, v3n, v3ne, v5, v4e) are the M5 VSS strap-sliver short class, not export gaps. Re-class them NOT-ROUTED-SHORT so the hourly push stops sending them as exports. pv_v4e needs a KV-PV-TRIM queue slot.
2. bk_sel__t2 should be re-classed to its real defect: 4 u_tx macro-pin opens, owner S81-LANE.
3. col_h9_r0_p5 (pv5c8f2166) is a Codex canary and is never exportable. Drop it from ROUTED-DB-NO-EXPORT-RECORD.
4. pv697f40c9 needs two things: a ruling on the inherited Codex DO_NOT_COUNT, and the signoff.py evidence fix above. No floorplan regen is needed.
5. kv3_hub_Wo: lift or convert hold :989 under the owner 12-13 outline rule.

## 2026-12-15 19:05 PST EXPORT-NOW: COORD rulings carried out. hub_Wo now counts (+1 routed). Codex lift added for pv697f40c9 and pv5c8f2166

### 1. kv3_hub_Wo: COUNTED at stage 1 (OUTLINE-OWED)
- The PG check on the held record is confirmed (RE-MEASURED 12-15).
  - Record: epyc7:/srv/opentallas-scratch2/claude/KV-LANE/Wo_cand/stage1_out/signoff.json (sanctioned signoff.py stage1, tier ROUTED).
  - pg_connectivity PASS: open_after 0, untouched pins 0, unreached 0.
  - short_scan PASS, 0 shorts. Router DRC 7 INFO. Only remaining reason: stage 2/3 not run.
  - Both checks are bound to odb edf4290de338c77e. I re-hashed Wo_cand/base/6_final.odb today and the sha256 is equal.
- COUNT-DO-NOT-COUNT.tsv:989, `db:edf4290de338c77e/`, changed from HOLD to CLEARED. This follows the ledger convention: "RELEASED ... | was: <old text>".
  - The row cites OWNER 12-13 evening: "that's fine and should be counted because plan change is separate from type routing".
  - Backup: COUNT-DO-NOT-COUNT.tsv.bak-exportnow-20261215-1856. The diff is that one line only.
  - Correction to COORD's first message: the KV slot shrink to 1278.72 (12-12) named io_cor/io_cor_v1/hub_Ei, not hub_Wo, so it is not cited.
- Tally run through ~/.local/bin/count-tally-after-scan.sh (flock, rt/current), run 1215185810-eeba0922, rc 0.
  - STAGE1-TALLY: kv3_hub_Wo stage1 **yes**, basis EVIDENCE, signed no, mark "OUTLINE-OWED: plan row owed: record 1278.72x1676.16 vs plan 3818.88x1676.16".
  - COUNT-CHANGES has exactly one row for this run: kv3_hub_Wo stage1 no -> yes.
  - PUBLISHED-COUNT: routed 771 (KV 142), signed 402 (unchanged).

### 2. col_h9_r0_p1__t1__pv697f40c9: Codex lift added. Still NOT-ROUTED until the PDN-log PR is merged and promoted
- The COORD rebuild ruling was withdrawn. It is superseded by OWNER 12-13 17:55 "yes, lift every codex unit" (posts/OPS-LANE.md:938).
- CODEX-DNC-LIFT.tsv: appended a row for sha 83bc475c5f821a90fd84445c67c1db4e816ac069800b3d7cadf1f0506b889cfc. I re-hashed it on epyc14 today and it matches the stage1x record.
  - Backup: CODEX-DNC-LIFT.tsv.bak-exportnow-20261215-1858.
  - The sha had no row in COUNT-DO-NOT-COUNT / EXPORT-HOLD / CODEX-DNC-SHAS / INDEXED, so nothing else needed clearing.
- I did not patch the evidence or signoff.py. The m9_reservation "no floorplan PDN log" FAIL stays until the PDN-log PR lane's fix is merged and promoted to rt/current.
- NEXT: re-run `stage1_backfill.py run` on epyc14:/srv/opentallas-scratch2/claude/S81-COL-LANE/recu_pv697f40c9/col_h9_r0_p1__t1__pv697f40c9. The existing record already has shorts 0, PG PASS and DRC 0.

### 3. col_h9_r0_p5__t1__pv5c8f2166: Codex lift added. Stage-1 run is queued on intel3 and waits for disk
- CODEX-DNC-LIFT.tsv: appended a row for sha ba02a68a535b09e76bf90218449c0e736371e27a130e81bbcf07cbb4b2535c60 (6_final.odb re-hashed on intel3 today). Same backup as above.
- The sanctioned path only runs on the kit host: ot-run --hosts <self> --dir <kit>, writing <kit>/stage1_bf_*. So it cannot run from another host.
- A run writes about 460 KB (measured on a previous intel3 stage1_bf dir), and intel3 now has 19 GB free on scratch2. I launched it:
  - intel3 pid 320268, OT_LANE=EXPORT-NOW, log intel3:/tmp/exportnow-5c8f2166.log.
  - The command is `stage1_backfill.py run <kit>`, which runs ot-run with --mem 40 and then signoff.py stage1, from rt/efa44bfba381.
- ot-run status: PIN-WAIT. The ot-run scratch floor is 50 GB, intel3 has 19 GB, and it re-checks every 120 s. It starts by itself when the reclaim frees space. I did not override the floor.
  - For COORD: this floor gates a 460 KB, memory-light job by disk. That may conflict with OWNER 12-06 "export never blocked by disk" and "admission = memory only".
  - Your call: either lift it for this job (OT_RUN_SCRATCH_DISK_FLOOR_GB) or wait for the reclaim.
  - Note: posts/DISK-RECLAIM-R2.md does not exist. The disk posts present are DISK.md, DISK-R2.md and DISKCLEAN.md.

### 4. Reassigned by COORD (no action by EXPORT-NOW)
- KV pv M5 VSS strap-sliver shorts (v2e, v3n, v3ne, v5, v4e) go to the new KV strap lane.
- bk_sel__t2: the 4 u_tx macro-pin opens go to a new lane. Note posts/S81-LANE.md:505: under the Codex lift, its db sha is already lifted.
- kv3_pc_v1__cl7f648944__r8f64f1de3: the clock-pin-under-strap short goes to KV-OVF.

### Correction to my 18:54 post
pv5c8f2166 is not "NO, by rule". Under the owner 12-13 Codex lift the DO_NOT_COUNT marker does not block it. Only the evidence gates decide.

## 2026-12-15 19:12 PST EXPORT-NOW: pv5c8f2166 floor override tried, refused by ot-run's hard minimum. The job stays queued
- COORD 12-15 ruling: lift the floor for this one job only.
  - I stopped my own waiter by exact PID, SIGTERM: ot-run child 320302 first, then launcher 320268. It had not started any job.
  - Relaunched with OT_RUN_SCRATCH_DISK_FLOOR_GB=5, set on that one command only. No global or config change.
  - New pid 440998, log intel3:/tmp/exportnow-5c8f2166-r2.log.
- ot-run refused it: "FLOOR-OVERRIDE refused: OT_RUN_SCRATCH_DISK_FLOOR_GB=5 GB is below the 50 GB minimum; using 50 GB".
  - Source: tools/fleet/ot-run:1069 `HARD_SCRATCH_FLOOR_GB = 50`, with the comment "COORD 11-17: lanes lowered OT_RUN_SCRATCH_DISK_FLOOR_GB to launch on full disks; a value below this is refused".
  - No environment variable lowers it. I did not route around it (no signoff.py outside ot-run, no soft pin).
- Status: PIN-WAIT on intel3, re-checked every 120 s. Scratch free went from 19 GB to 33 GB during the reclaim. The job starts by itself at 50 GB and then writes <kit>/stage1_bf_* (about 460 KB).
- To run it before then, there are two options, both COORD decisions:
  - a tool change to ot-run, e.g. exempt jobs under a declared write size from the scratch floor, in line with OWNER 12-06 "export never blocked by disk";
  - a written COORD exception to the 11-17 hard minimum.
- Stage-1 result: not yet. The tally is unchanged by this unit until the record exists.

## 2026-12-15 20:20 PST EXPORT-NOW: pv697f40c9 and pv5c8f2166 are stage-1 ROUTED but NOT exported (kit-dir canary marker blocks the spool). kv3_sys_c bump offset: connected, mark added, still counted

### pv5c8f2166 (intel3)
- The disk reclaim brought intel3 scratch to 231 GB, so the queued run (pid 440998) was admitted at the normal 50 GB floor. The floor override was never used. Unit oth-ubuntu-1039404-1797390658, DONE rc 0, rt efa44bfba381.
- Record: intel3:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/5c8f2166/stage1_bf_20261216_030055/signoff.json, **tier ROUTED**, odb ba02a68a535b.
- Checks: short scan PASS 0 (tech_top 13). PG PASS. Router DRC 0. macro-pin opens 0. m9_reservation PASS from 2_4_floorplan_pdn.log.
- For COORD: the kit and PDN log list 256 tap pads, but the database die pad scan found 130, with tap_hits 0. On the log path this count is not compared. On the geometry path PR #22 would FAIL it.

### pv697f40c9 (epyc14), with PR #22
- I checked epyc14 rt/current: it is 26fbd46b9d10 and signoff.py md5 793c1f19ab3c equals origin/main, so it carries the PR #22 merge.
- Ran on epyc14 (96 GB free, admitted with no override): unit oth-ubuntu-3857740-1797393436, DONE rc 0.
- Record: epyc14:.../S81-COL-LANE/recu_pv697f40c9/col_h9_r0_p1__t1__pv697f40c9/stage1_bf_20261216_035715/signoff.json, **tier ROUTED**, odb 83bc475c5f82.
- Checks: short scan PASS 0. PG PASS. Router DRC 0.
- m9_reservation **PASS on geometry**: stack 13 = scan tech_top 13; 110 tap pads in the database = 110 in the kit; 97314 PG sites; pg_hits 0, tap_hits 0. The file check FAIL (no PDN log) is kept in the record as file_check, as designed.

### Neither unit counts yet: not exported
- Tally run 1215201003-c4b28d35: both units stage1 **no**.
- The cause is the kit-dir `DO_NOT_COUNT` ("Codex private canary, never export"). Both export entry points refuse on it:
  - signoff.py auto_export_enqueue (line ~4763) does not spool when DO_NOT_COUNT is in the report dir or its parent.
  - auto_export.enqueue / the drain's unit() use marker_defect(), which matches "canary|never export".
  - release_held only frees units already in the ledger. These two never entered it.
- The owner's Codex lift exists only in CODEX-DNC-LIFT.tsv, and no live code reads that file (OPS-LANE 12-13: "no reader").
- I changed no markers. COORD has to choose one of these:
  - (a) Rule that the two kit-dir markers be neutralised. For example, rename DO_NOT_COUNT -> DO_NOT_COUNT.lifted-owner-1213 in epyc14 .../recu_pv697f40c9/col_h9_r0_p1__t1__pv697f40c9 and intel3 .../CODEX-VISUAL-1212/r8/padB/5c8f2166. Then run `auto_export.py enqueue <record>` on each host.
  - (b) A code fix (PR lane): make marker_defect and the signoff.py spool check accept a database whose sha is in CODEX-DNC-LIFT.tsv.
  - Earlier lifted Codex units were exported only via copies in marker-free dirs.

### kv3_sys_c bump offset (COORD records check, read-only)
1. **Counted database:** STAGE1-TALLY credits record 9237da85c352, odb f948c5ee8853. That is the epyc13 KV-GATES/kv3_sys_c_1206215236 kit, now deleted from epyc13. It is not the epyc14 attempt_3 kit, which is not counted.
   - I streamed the archived copy AGIdock:/archive/opentallas-signed-1114/qwen_kvsys/kv3_sys_c__ax_f948c5ee88/6_final.odb to epyc8:/srv/opentallas-scratch2/claude/EXPORT-NOW/sysc_ro/. sha256 re-hashed = f948c5ee8853..., an exact match.
   - The counted database has the same defect: u_ucie_rom (ot_qkvd_ucie_x64_phy, LOCKED at 691.308, 60.48) has 1168 bump BTerms (bump_ucie_rom_link_flit[583] + far_flit[583] + 2). Each sits **dx 0.108 um** off its macro pin on M5. Example: bump x 1193.376-1193.400 vs macro pin x 1193.484-1193.508, both 24 nm wide, so an 84 nm gap.
2. **Connectivity (read-only OpenROAD, orfs:latest, scripts and outputs in the same dir):**
   - In this netlist no bump connects by sitting on its macro pin. Each bump is its own net through an I/O buffer. Example: bump_ucie_rom_link_flit[0] -> output5152 (buf) -> net5151 -> u_ucie_rom/link_flit[0].
   - Routed wires: on **1168/1168** bump nets the wire lands on the bump pin (V5 via on the M5 bump). On 1168/1168 buffer->macro nets the wire lands on the macro pin (bump_open.out).
   - No bump overlaps any macro pin, its own or a neighbour's (0 of 1168), so the offset causes no short.
   - Router DRC 0. The record's short scan (older tool b91b82323cd9, net/net, every layer) = 0. That record has no macro-pin-landing or pin-pair field.
   - **Electrically connected: no open, no short. Not a stage-1 defect, so no HOLD.**
3. **Mark added.** DIE-OBLIGATION.tsv row KV/kv3_sys_c: "bump offset 0.108um, connected ... Owed: kit regen with bumps at the placed macro pin after PR #26". Backup: DIE-OBLIGATION.tsv.bak-exportnow-20261215-2017.
   - A DIE-OBLIGATION row replaces the auto "plan row owed ... (OWNER 12-13)" text (tally_marks.py:633-635), so I put that text at the front of the row. Both obligations now show.
   - slot_fit OUTLINE-OWED is unchanged.
   - Tally run at 20:17: kv3_sys_c stage1 **yes**, die_obligation shows both. Published routed 773 (KV 143), signed 409. The kv3_sys_c count is unchanged.

## 2026-12-15 21:10 PST EXPORT-NOW: COORD rulings 12-15 (markers, tap check, epyc8 copy) carried out. Both Codex units exported

### 1. col_h9_r0_p1__t1__pv697f40c9 (epyc14): marker renamed, exported
- epyc14 .../S81-COL-LANE/recu_pv697f40c9/col_h9_r0_p1__t1__pv697f40c9:
  - `mv -n DO_NOT_COUNT DO_NOT_COUNT.lifted-owner-1213`. Content unchanged ("Codex private canary, never export"), mtime kept.
  - Sibling README.DO_NOT_COUNT.lifted-owner-1213 cites OWNER 12-13 "yes, lift every codex unit" (posts/OPS-LANE.md:938) and the CODEX-DNC-LIFT.tsv row (line 2448, sha 83bc475c5f82...). It also gives the record evidence and states that the lift covers that db sha only.
- `auto_export.py enqueue .../stage1_bf_20261216_035715/signoff.json --die s81 --element col_h9_r0_p1__t1__pv697f40c9 --kind t` (rt/current on epyc14) wrote spool d3106326490a1291.json.
- Drained: unit col_h9_r0_p1__t1__pv697f40c9__ax_83bc475c5f. The ledger went meta (20:21) then done (by 20:37), and the AGIdock INDEX row is present (record d3106326490a, sha256 83bc475c5f82...).

### 2. col_h9_r0_p5__t1__pv5c8f2166 (intel3): 130 tap pads is legitimate, so marker renamed and exported
Read-only investigation (OpenROAD on the routed db, scripts and outputs in intel3 kit dir exportnow_tapcheck/):
- **The unit's plan has 130 tap ports and the db has all 130.**
  - plan_pins.json: 126 clock-tap ports + 4 reset ports = 130.
  - Routed db: 130 M7 tap pins (126 clock + 4 reset).
  - The names are identical except that the plan spells `rst_o_0/1/2` and the db spells `rst_o_0[0]/1[0]/2[0]`. These are the same ports.
  - Every db tap pin sits on a kit keepout site. No db tap pin lacks a kit site. The scan has tap_hits 0.
- **The kit's "256 taps" is not 256 pads.** stack13_kit.json has clock_taps 252 + reset_pin_pads 4 = 256 entries, but only **157 distinct sites** within 0.2 um:
  - 99 sites are listed twice, a near-duplicate pair of plan position and track-snapped position (e.g. y 154.44 / 154.46, 463.32 / 463.33).
  - 58 sites are listed once.
  - 130 of the 157 sites are this unit's pins.
  - The other 27 are points 17.28 um in from the die edge or corner (e.g. (17.28, 17.28), (1425.6, 1183.68), (17.28, 971.976)). They are not ports of this unit: not in plan_pins.json and not in pins.taps (126 lines).
- **The source PDN log's "256 clock tap pads" counts the kit list entries**, i.e. the keepouts drawn, not pins. The kit's own pdn.tcl STACK13 block draws one keepout per stack13_kit.json entry. The extra 126 keepouts (duplicates + 27 edge points) are harmless extra obstruction.
- Conclusion: no clock or reset tap of this unit is missing. Not a stage-1 defect.
- For COORD and the PR lane: the kit generator lists each tap twice and adds die-edge lattice points. On the PR #22 geometry path this unit would read 130 vs 256 and FAIL although nothing is missing. The kit-side count should be distinct sites that are ports of this unit.

Then the same steps as for pv697f40c9:
- intel3 .../CODEX-VISUAL-1212/r8/padB/5c8f2166: `mv -n DO_NOT_COUNT DO_NOT_COUNT.lifted-owner-1213`, plus a README with the same citations and the tap-check explanation.
- Enqueue of stage1_bf_20261216_030055/signoff.json wrote spool 8b1c350d69a60f00.json.
- Drained: unit col_h9_r0_p5__t1__pv5c8f2166__ax_ba02a68a53 reached ledger done, and its AGIdock INDEX row is present (sha256 ba02a68a535b...).

### 3. Systemic fix (export code to honour CODEX-DNC-LIFT.tsv by db sha)
Left to the PR lane, as ruled. Not touched.

### 4. kv3_sys_c epyc8 copy
- The evidence stays beside it in epyc8:/srv/opentallas-scratch2/claude/EXPORT-NOW/sysc_ro/: bump_check/probe/probe2/open/dump .py, plus bump_check.out, bump_probe2.out and bump_open.out.
- `ot-delete --dry` gave WOULD-DELETE. Then `ot-delete .../sysc_ro/6_final.odb` deleted only that file. Manifest: ~/.local/state/delete-manifests/2026-12-16/042139-ot-delete-...6_final.odb.jsonl.gz. df went 167.4 GB -> 169.4 GB.

### Tally
- The first tally after export (20:41) did not show them: the archive-index snapshot (fleet-viz/agidock_archive_index.json, pushed from rtx-pro) was from 20:34, before the INDEX rows existed.
- The 20:49:35 snapshot has both rows. Tally run 1215205055-558fec44 via count-tally-after-scan.sh, rc 0.
- **col_h9_r0_p1__t1__pv697f40c9: stage1 yes** (EVIDENCE, signed no). Tier ROUTED+DRC: router DRC 0, short scan 0, powered.
- **col_h9_r0_p5__t1__pv5c8f2166: stage1 yes** (EVIDENCE, signed no). Tier ROUTED.
  - Note: routed+DRC is withheld for it. An existing sweep lists 28 real DRC candidates (class A 1275, class B 3300). It counts at the routed tier only.
- COUNT-CHANGES has 2 rows (S81, both "stage1 no -> yes, new record / database").
- PUBLISHED-COUNT: routed **775** (S81 406, HEAD 32, QC 194, KV 143), up 2 from 773.

## 2026-12-15 21:20 PST EXPORT-NOW: col_h9_r1__t1__cl49d7a23e__pv637e5d47 (epyc13), not exported: real shorts. Not an export gap
All checks were read-only on epyc13. Nothing was written there.
- **Kit:** epyc13:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/637e5d47/clear/col_h9_r1__t1__cl49d7a23e__pv637e5d47.
  - It is a Codex reroute trial: the parent `clear/` holds reroute.tcl, trial.odb, in.odb and record.log.
  - DO_NOT_COUNT "Codex private canary, never export" is present in both the kit dir and its parent `clear/`.
  - The db sha cdb009ba98b6 is not in CODEX-DNC-LIFT.tsv, COUNT-DO-NOT-COUNT or EXPORT-HOLD.
- **Record:** the kit has a stage-1 record, stage1_private/signoff.json (12-13 04:37, written after the 6_final.odb of 03:27, odb sha256 cdb009ba98b64ab6...).
  - **Tier NOT-ROUTED.** Short scan **FAIL, 41 shorts (37 pairs)**, all signal/signal on M5-M8 and V7.
  - Examples: M7 net115447|net115554 at (1282.58, 177.45); M7 net115450|u_bound.rst_rl_255; M6 u_bound.u_u_y_x2_4_0.i[391]|i[421..425]; M5 frame_int_i1[126]|[127] at (33.71, 0.26), at the die edge.
  - Router DRC **268**. PG PASS. macro-pin opens 0. Die pads: tap_hits 0 / pg_hits 0, 99 tap pads.
- **Stack:** config.mk has MAX_ROUTING_LAYER M8 and no STACK13 block, and the scan shows tech_top 9. So this is a 9-layer (old stack) database, not a stack13 one.
- **Verdict:** not legitimately routed, so a real stage-1 defect. The Codex lift would not change that: evidence gates stay.
  - I did no marker rename, no enqueue and no backfill. The tally is unchanged: STAGE1-TALLY says stage1 no, "COLUMN-FLAT-BUILD (waits its own flat route record)".
- **For COORD:** please reclass the row from ROUTED-DB-NO-EXPORT-RECORD to NOT-ROUTED-SHORT, with owner S81-COL-LANE for a flat route or reroute of this unit. It should not come back as an export gap.

## 2026-12-15 22:30 PST EXPORT-NOW: S81-RECORD-BOUND (c)2: three unexported newer routed dbs

### col_h9_r1__t1__clf32cde8d__pv387d6579: live db ec409be1 exported, waiting on rtx-pro
- Record epyc10:.../CODEX-VISUAL-1212/drive/h9r1/387d6579/fix/col_h9_r1__t1__clf32cde8d__pv387d6579/stage1_bf_20261212_164943/signoff.json, **tier ROUTED**, odb ec409be14dba (current).
- Checks: short scan PASS 0, 3352 block-pin shapes, macro-pin opens 0, PG PASS, router DRC 0. 9-layer (tech_top 9).
- The db sha is in CODEX-DNC-LIFT.tsv:325. The kit-dir Codex DO_NOT_COUNT is still present, but the 21:01:40 drain exported it anyway: the ledger unit carries `codex_lift`, so the lift-by-sha path is live.
- The old HOLD/deck rows (COLUMN-DECK, MDRC) cite the old db d04d72d950cd only. Nothing cites ec409be1. Under PR #29 a merged-deck FAIL would be a mark anyway.
- **What COLUMN-FLAT-BUILD needs:** a tiers row for this unit's own exported record, i.e. an AGIdock INDEX row present in the rtx-pro archive-index snapshot. Today tiers only holds the held old export d04d72.
- **Status:** ledger unit col_h9_r1__t1__clf32cde8d__pv387d6579__ax_ec409be14d is **meta** since 21:01 and is in pending_rtx.json (22 pending). rtx-pro has pulled other units since (21:11, 22:00) but not this one yet. The tally runs once it is done; see below.

### col_h9_r2__t1__cl774acf45__pv858fb2ba (epyc7 rb1g, 632f7afb) and pve3ab90e7 (epyc7 = epyc8 rb1g, f7a1bd49): not exported, by COORD ruling
- Both have clean stage-1 ROUTED records: shorts 0, PG PASS, DRC 0, 1920 / 1914 block-pin shapes. Both are 9-layer.
- Both kit dirs carry the lane marker DO_NOT_COUNT "S81-DIE-BIND-LANE private diagnostic for S81-COL-LANE, never export" (12-13 14:53 / 15:00). This is not a Codex marker, so the owner lift does not apply.
- Per S81-DIE-BIND-LANE.md:414 they are "COL3-PDN fixed, otherwise as delivered": false clk[0] LEF (no clock_pin_reconcile row), no pad hook.
- **COORD 12-15 ruling:** do not lift. They are diagnostic arms with a known defect, and the CFG7 clock-open hold would apply anyway. They go to a fixed-tool 13-layer rebuild under S81-NOMOVER (sibling pv11b6518d). Markers left untouched. No enqueue.

### Why pv387d6579 does not count yet: epyc10 pulls are slow and intermittent (CORRECTED 22:45 per COORD)
- CORRECTION: my earlier text here claimed "rtx-pro has not pulled from epyc10 since 12-14 08:23 (~38 h)". That was **wrong**.
  - I inferred it from the hub's ~/.local/state/ot-auto-export/rtx_done.jsonl.* files, which do not record every rtx-pro completion.
  - COORD read rtx-pro's own ~/bin/ot-auto-export/rtx.log: epyc10 pulls completed tonight. kv3_pv_v4e, v7e and v3n done 22:05; v5 21:40; v6e 21:00.
- Actual cause (COORD, from rtx.log): epyc10 is CPU-saturated (load ~200), and its ssh intermittently times out during the banner exchange. Some pulls fail on a cycle and are retried.
  - Separately, three old s81 dsfd_node_LL* units fail every cycle with "This does not look like a tar archive" (investigated below).
- At 22:26, ledger unit col_h9_r1__t1__clf32cde8d__pv387d6579__ax_ec409be14d is still meta. It should complete on a later cycle with no lane step.
  - The next rtx-pro archive-index snapshot then carries its INDEX row, and the count-hub tally (:05/:35) judges it.
  - Expected: stage1 yes. It is a routed export with router DRC 0 and short scan 0, and the old-db deck rows do not apply.
- Tally: not re-run (no input changed). STAGE1-TALLY still shows pv387d6579 stage1 no (COLUMN-FLAT-BUILD), pv858fb2ba no (S81-COL-RECORD-MDRC-FAIL), pve3ab90e7 no (WAITS-FAMILY-ROUTE).

## 2026-12-15 22:55 PST EXPORT-NOW: why the 3 dsfd_node_LL* rtx pulls fail every cycle ("This does not look like a tar archive")
All checks were read-only on epyc10 and the hub. Nothing was changed.
- **Units:** dsfd_node_LLfd__ax_08a0b4869b, dsfd_node_LLfu__ax_486a264b03, dsfd_node_LLd__ax_d68ed7431a. They are s81 kind c, exported 11-26 via the drain scan from epyc10:/srv/opentallas-scratch2/claude/LEC-R2/archived_n6_1126/dsfd_node_LL*/. The ledger state has been meta since 11-26.
- **Cause: the source is gone, so the build-host tar emits nothing.**
  - On epyc10, the whole `native/` tree of each unit is gone, including `.../native/results/asap7/opentallas_dsfd_node_LL*_..._n6_13d6772ae/base/` and its 6_final.odb/def/spef/v/sdc. `find` finds no 6_final.odb anywhere under archived_n6_1126.
  - Also, `kit/signoff_exactlibs/signoff.json` no longer exists. What remains: the ff/tt .lib, kit/lec_routed/lec.json, a top-level 6_final.v, collision_free/ and lec/.
  - rtx-pull with small-first defers the bulk files (.odb .def .spef .v .lib ...). The missing signoff.json is substituted (probe state 'diagnostic').
  - That leaves **6_final.sdc**, which is not a bulk suffix, in the stream group for the deleted base dir. host_tar then runs `tar chf - -C <deleted base dir> 6_final.sdc`.
  - Reproduced read-only (stream piped into `tar tf -`):
    - epyc10 side: "tar: .../base: Cannot open: No such file or directory / Error is not recoverable".
    - Receiver side: "tar: This does not look like a tar archive", rc 2. That is the rtx.log error.
- **The record was also demoted.** kit/signoff_exactlibs/SIGNOFF-DIAGNOSTIC-REF.json (11-27 05:48) says: original signoff.json preserved as diagnostic_signoff.json, reason "Historical n6 diagnostic capture held for native open logical power terminals" (record 2237431c07ab, odb 08a0b4869b85).
  - So it is a diagnostic record with a PG defect, not a sign-off of record.
  - The kit's .keep says "FLEET-OPS-R6 11-29: signed-off record 2237431c07ab927f has no archive INDEX row (AGIdock full); do not delete until it has one". The native/ databases were deleted anyway, so the full record can never be pulled again.
- **Why it repeats every cycle instead of being set aside:** after a stream failure, rtx-pull calls source_missing(host, files), and mark_lost() should write the key to pending_lost.txt on rtx-pro so it is never retried.
  - source_missing returns [] ("unknown is not lost") when the ssh probe does not answer within 60 s. On epyc10, ssh times out intermittently during the banner exchange (load ~200), so the likely reason is that the probe keeps timing out.
  - The other possibility is that the copy running on rtx-pro (~/bin/ot-auto-export) predates FLEET-LOAD 12-06 source_missing/mark_lost.
  - COORD can check on rtx-pro whether pending_lost.txt has these 3 keys, and grep rtx.log for "source gone".
- **For COORD:**
  - These 3 units cannot complete: no database exists, and the record is a diagnostic with "native open logical power terminals".
  - Set them aside: add their unit keys to pending_lost.txt on rtx-pro (the tool's own lost list), or mark the ledger units lost/err on the hub, rather than let them retry against an overloaded epyc10.
  - The diagnostic and PG-open reason means they should not count either way.
  - Optional tool fix (PR lane): make source_missing's verdict sticky after N stream failures with the same "Cannot open" stderr, instead of depending on one probe answering. The `tar -C` stderr already proves the directory is gone.

## 2026-12-16 EXPORT-NOW: R74 check, dsfd_node_LLd/LLfd/LLfu: what the counter credits (read-only, no ledger edits)

**Result: no unit is counted on the demoted diagnostic record.** The R74 premise does not hold.
- The demoted records (SIGNOFF-DIAGNOSTIC-REF.json 11-27, epyc10 LEC-R2/archived_n6_1126, native/ db deleted) are all tier **NOT-ROUTED** in tiers.tsv ("hashless record") and are not credited:
  - LLd 0e654ef057c9 / odb d68ed7431adf
  - LLfd 2237431c07ab / odb 08a0b4869b85
  - LLfu 62ff9b48a574 / odb 486a264b03a4

STAGE1-TALLY credits these records (stage1 yes, signed yes, basis EVIDENCE, signed_record = record):

| unit | record | odb sha256 | source (spool) | AGIdock / rtx copy |
|---|---|---|---|---|
| dsfd_node_LLd | 4b00224bb4ca | 932488f00d60 | epyc7 S81-REGDROP/lld_native_kits/dsfd_node_LLd_rn_pg1126/dsfd_node_LLd_rn/signoff/signoff.json, R-MINIMAL SIGNED 11-27 01:47 | s81/dsfd_node_LLd__ax_932488f00d: full 6_final.odb (sha256 re-hashed today = 932488f00d60...), def.zst, spef.zst, v, libs, signoff.json. INDEX status RTX-FULL-AGI-META |
| dsfd_node_LLfd | 0673fecd0116 | f9cb03b476b4 | epyc7 S81-INT-R3-SEAM/work/genout3/dsfd_node_LLfd_rn/signoff/signoff.json, SIGNED 11-27 19:29 | s81/dsfd_node_LLfd__ax_f9cb03b476: full copy, sha re-hashed = f9cb03b476b4..., RTX-FULL-AGI-META |
| dsfd_node_LLfu | 58632840934a | db095894cb86 | epyc7 S81-INT-R3-SEAM/work/genout_fu/dsfd_node_LLfu_rn/signoff/signoff.json, SIGNED 11-27 19:42 | s81/dsfd_node_LLfu__ax_db095894cb: full copy, sha re-hashed = db095894cb86..., RTX-FULL-AGI-META |

- None of the three counted signoff.json files has a diagnostic key or reasons. DRC 0, antenna 0 and PG PASS in each. The databases are safe in the archive even though the epyc10 diagnostic copies are gone.

**One real question on LLd (not the R74 one).** The credited LLd record 4b00224bb4ca has `hold_ff` verdict **PASS with WNS -53.46 ps, TNS -5159.69 ps**, and `io_hold_parent NOT RUN`.
- tiers.tsv carries ff_ps -53.46 with signed_off True.
- The count rule wants internal FF >= 0. From the record alone I cannot tell whether the -53.46 is internal or masked IO-only hold.
- A second signed LLd record exists in tiers: **da1572354c21 / odb 625a3c960387** (epyc13 S81-NNCORE/lld/x4/kit/signoff_min, TT 38.95, **FF +5.38, LEC EQUIVALENT**).
- If the -53.46 is internal, COORD should switch the credited LLd record to da1572354c21. That is a record pick, not a count change. Owner: whoever keeps RECORD-PICK. I made no edit.
- LLfd (FF +11.15) and LLfu (FF +9.07) are clean on timing.
- Side note: S81-PAD-CENSUS.tsv:212 lists the credited LLd db 932488f00d60 as "no-short_scan".

## 2026-12-16 EXPORT-NOW: "~21 counted S81 column DBs only on epyc8": all already archived on AGIdock and sha-verified. 0 copies needed
- **Inputs named by COORD do not exist.** No `e8_on_e14.sh` and no `VIEW-REBUILD-net1454-sweep.tsv` on the hub (~/coord), epyc14 or epyc8 (find, maxdepth 5). The only VIEW-REBUILD files are posts/VIEW-REBUILD.md, posts/VIEW-REBUILD-cfg7-6e0fd4d7-parents.tsv (no host column) and posts/VIEW-REBUILD-gapped-kits.txt.
- **So I built the set from the counter's own data (read-only):**
  - STAGE1-TALLY gives 205 counted (stage1=yes) S81 col_* parents. All 205 have an export-ledger entry.
  - **33** of them have source host **epyc8** (ledger state done, INDEX status RTX-FULL-AGI-META).
- **AGIdock check:** each of the 33 unit dirs /archive/opentallas-signed-1114/s81/<unit>__ax_<sha10>/ holds a 6_final.odb (1.5-1.8 GB) and the export record signoff.json.
  - I hashed every 6_final.odb on AGIdock (nice/ionice, read-only): **33/33 MATCH** the tally's counted odb_sha256.
- **Result: archived count needed = 0.** Every epyc8-sourced counted column parent already has its DB and record on AGIdock, verified against the tally today. Losing epyc8 copies would not lose any counted DB.
- Why the sweep may have said "only on epyc8":
  - With small-first exports, a failed rtx bulk copy is logged only in rtx-pro's rtx.log ("FAILED (record kept, row counted)"). The INDEX still says RTX-FULL.
  - So "no rtx copy" can be true on rtx-pro for some units, but the AGIdock copy, where the owner rule 12-06 puts bulk, is present for all 33.
  - If the sweep lane has a specific list of ~21, send it and I will check those names against this table.
- Nothing launched, copied or edited.

## 2026-12-16 02:57 PST EXPORT-NOW: AGIdock reachability (read-only)
- The archive is up. The export tools reach AGIdock by IP: `ubuntu@155.103.253.53`, key ~/.ssh/agidock_ot. This is the AGI constant in auto_export.py, and it is the route I used for the 33-DB hash check, run from intel2.
- Now (~02:55 PST): ssh works from rtx-pro (this host) and from intel2, answering as vm-3mx02ghccp. epyc7 TCP 22 is open. intel2 ping is 54 ms.
- The failing target is a different host: **ot-pve1 155.103.252.242**. intel2 ping gets 100% loss, and epyc7 TCP 22 fails. The name "agidock" does not resolve from intel2, but the tools never use that name.
- Exports are not queuing or failing on AGIdock: hub drain AGIdock exports at 02:48:48 and 02:54:48, rtx-pro rtx.log "rtx done" at 02:50:13 and "rtx bulk ok" at 02:52:48. The hub drain log has 0 "No route"/AGIdock errors in the last 6 h.
- Whatever lepw_mus needs from ot-pve1 / "agidock" by name, it is not the export archive path. Point it at 155.103.253.53 with the agidock_ot key.
