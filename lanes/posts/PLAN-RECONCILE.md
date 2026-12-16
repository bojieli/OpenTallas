## 2026-12-15 19:15 PST PLAN-RECONCILE -> COORD (read-only; nothing changed, nothing stopped)

Question: do the launch pipeline (kit_wave.json dies.<die>.plan) and the counter (lanes/SLOT-OUTLINES.tsv, read by routed_tier.load_outlines -> stage1_tally) use the same plan for each die? Everything below is EXTRACTED (sha256 of the files, plan JSON outline_um values, STAGE1-TALLY 18:58, GAP-UNITS 18:20, DB-OUTLINE + pinsweep die_um) unless marked.

### 0. Which file the live pipeline reads (task item 5)
- ~/coord is a symlink to /srv/opentallas-scratch2/claude/hub-coord. autopilot.service on intel2 runs with AP_DIR=%h/coord/autopilot, and kit_wave.read_config_text reads `git show HEAD:autopilot/kit_wave.json` of that checkout.
- sha256 matches in every copy: working file = HEAD blob = origin/coord/state blob = pushed copy on epyc8/epyc10 (~/.local/share/ot-wave/kit_wave.json) = e37a5694e0bd29cf. Last commit to the file: d025af20454 (12-14 23:46, auto_cong_m9). The private-spec runners (run-item, AP_DIR=hub-coord/autopilot) read the same file.
- kit_wave_live_plan.py --all (hub HEAD) gives the same plan paths as below. Every die's plan file is NOT-GIT-TRACKED (scratch-tree files).
- So ~/coord/autopilot/kit_wave.json is the live file. There is no other live copy.

### 1. Where the counter's plan is set
- There is no setting in code. routed_tier.load_outlines reads lanes/SLOT-OUTLINES.tsv (die, unit, w, h, source_plan) and compares each record's DB outline (DB-OUTLINE.tsv, else the pinsweep stats.die_um, else the scan die_um) with the w/h of that row. Column 5 is only a label.
- No generator for it is checked in. The KV rows were rewritten 12-13 07:56 by OPS-LANE's hub script /tmp/regen.py, which copies partition_types[*].outline_um from plan 8357b39a for the KV units in that plan. The header says "per COORD". Backup: SLOT-OUTLINES.tsv.bak-opslane-1213-kvplan. Units that are not partition types kept their old rows.
- kit_wave's note_plan_sha256 says "the release-tree counter counts the origin/main plan with this sha". That is not how stage1_tally works today: stage1_tally never reads dies.<die>.plan_sha256.

### 2. Per die
| die | kit_wave plan (sha) | SLOT-OUTLINES source (sha) | verdict |
|---|---|---|---|
| S81 | S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/.../plan_s81_formG2g_nonsvc_1203.json (33aebeb712b43bdd, matches the cfg value) | same path, same sha | AGREE: 403/403 partition-type rows equal; 72 rows are not partition types (not compared) |
| HEAD | kw45/snap_s81_head/s81_head_r18w14a_1130/.../NF15f/prep_r18w14a_int_1130/source_plan.json (24ed59fea755d023, matches the cfg value) | same path, same sha | AGREE: 27/27 equal; 5 rows not in the plan |
| QC | kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209/.../plan_roll_qwen_compute_r002t.json (7180415f8a947cf4) | .../qwen_compute_qc_r002t_1205/... (other directory, byte-identical: 7180415f8a947cf4) | AGREE: 130/130 equal; 69 rows not in the plan |
| KV | kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/.../plan_row_REFLOOR-KV.json (5974a7f6a57773dd, 12-04, die 11404.8 x 27043.2) | KV-AREA/hgiland/c5land/varF8/out/.cow-upper/.../plan_row_KV-AREA-C5.json (8357b39a47656d5b, 12-12, die 19077.12 x 27043.2; on epyc10 only, not on intel2) for 91 rows; 84 non-partition rows still say REFLOOR | DISAGREE |

Note on S81 (not a launch/counter split, but the same kind of identity problem): S81-LANE posts call q6c (3f554b071d84, die 34240.32 wide) the "plan of record", but kit_wave and the counter both use formG2g 33aebeb7 (die 33030.72). COORD should say which one it is before any S81 growth kits are judged.

### 3. KV per-type diff, REFLOOR 5974a7f6 (launch) vs C5 8357b39a (counter)
- 93 types in each plan, the same set of names, 175 partitions each. Only 53 of the 175 partitions keep the same origin.
- **64 of 93 types have a different outline_um.** In all 64 the hard_cores origins also change; the contents rows are almost the same.

| family | REFLOOR (launch) | C5 (counter) | types |
|---|---|---|---|
| kv3_pv, v1, v12, v12e, v1e, v2, v2e, v2n, v2ne, v3, v3e, v3n, v3ne, v4, v4e, v4n, v4ne, v5, v5e, v5n, v5ne, v6, v6e, v6n, v6ne, v7, v7e, v8, v8e, pve | 1080 x 1520.64 | 2160 x 1520.64 | 30 |
| kv3_pv_v1n | 2160 x 1520.64 | 4320 x 1520.64 | 1 |
| kv3_hg + 11 hg variants | 1278.72 x 1520.64 | 3818.88 x 1520.64 | 12 |
| kv3_hgi + 10 hgi variants | 1278.72 x 1520.64 | 1494.72 x 1520.64 | 11 |
| kv3_hub_Eo, kv3_hub_Wo | 1278.72 x 1676.16 | 3818.88 x 1676.16 | 2 |
| kv3_hub_Ei, kv3_hub_Wi | 1278.72 x 1676.16 | 1494.72 x 1676.16 | 2 |
| kv3_hub_C | 2160 x 1676.16 | 4320 x 1676.16 | 1 |
| kv3_sys_c | 2160 x 1036.8 | 4320 x 1036.8 | 1 |
| kv3_io_cor, kv3_io_cor_v1 | 1278.72 x 1036.8 | 1494.72 x 1036.8 | 2 |
| kv3_io_ft / kv3_io_ft_v1 | 1200.96 / 1278.72 x 1036.8 | 3741.12 / 3818.88 x 1036.8 | 2 (SLOT rows commented out 12-13, "no slot compared") |

- The other 29 types have the same outline and the same hard_core origins. Only the clock block differs: kv3_hroot, the 4 kv3_pc__cl*, the 20 kv3_pc_v1__*, kv3_pc_v3, kv3_phy, kv3_phy_v1, kv3_sys_SD, kv3_sys_SD_v1.
- Companions also differ between the two trees:
  - sidecar_kvdie_row6_1201.json: 4594f1de1aed vs 3c1b7044a233
  - asbuilt_C3_ROW6.json: 8ad03fb85a0a vs 99dce3df3990
  - bind: REFLOOR-KV/gate4/bind vs varF8/out/bind. The relocated copy is varF8/out/view/bind-rebase, whose bind_report.json gives plan_sha256 8357b39a, n_errors 0, 93 types.
- **Units affected (the 64 types):**
  - **Open units:** 29 of the 36 KV rows in GAP-UNITS.tsv (live file, 18:20): kv3_hg_v1__r889141819, kv3_hg_v3, kv3_hub_C, kv3_hub_Wi, kv3_hub_Wo, kv3_pv, v1, v12, v1e, v1n, v2e, v2ne, v3, v3e, v3n, v3ne, v4, v4e, v4n, v4ne, v5, v5e, v5n, v5ne, v6, v6e, v6ne, v7e, v8. The other 7 open KV rows are kv3_pc* units: same outline in both plans, so not affected. STAGE1-TALLY shows 28 of these types at stage1=no.
  - **Counted units:** 36 KV units (stage1=yes) are on affected types. 21 counted DBs are already at the C5 width (hg, hg_v1p3 x3, hg_v1p6, hgi x11, hub_Ei, io_cor, io_cor_v1, pv_v12e, pve). 4 are at the REFLOOR width and count under the OWNER 12-13 outline-owed mark: hub_Eo, sys_c, io_ft, io_ft_v1. For 11 there is no DB-OUTLINE or pinsweep row: hg_v1__r88f4bfb40, r8dffc461a, hg_v1p2, v1p4, v1p5, hub_Wo, pv_v2, v2n, v6n, v7, v8e. Their marks read "KV outline change 1080/1278.72 -> ...", so most likely the REFLOOR width (ESTIMATE).
- **What is producing 1080-wide kits right now (RE-MEASURED 19:0x, config.mk DIE_AREA on epyc10):**
  - KV-PV-REBUILD kv3_pv_v4ne (…/KV-A5t9…refloor-1204/private/KV-PV-REBUILD/kv3_pv_v4ne_1215184736): DIE_AREA 0 0 1080 1520.64. kv3_pv_v3e was started at the same time on the same plan; its kit dir has no config.mk on epyc10 yet. Plan file: KV-PV-REBUILD/m9grant/plan_row_REFLOOR-KV.v4ne_v3e_m9grant.json, which is REFLOOR plus the M9 grant and gives v4ne/v3e 1080 wide.
  - KV-PV1 kv3_pv_v1 (KV-PV1/kv3_pv_v1_por_1215b): DIE_AREA 0 0 1080 1520.64. kv3_pv_v1e was started too, also with spec plan = REFLOOR.
  - These are private specs. `kit_wave.py private-spec` uses dies.<die>.plan unless --plan is given ("default: the wave plan"). That is how the desync reaches production.
  - The autopilot wave itself launches none of the 62 compared types: dies.qwen_kvsys.hold_items holds all of them. The 12-09 hold text says "a lifted hold launches the old-plan wave".

### 4. Which plan is meant to be the KV plan of record
- For C5 8357b39a:
  - KV-AREA-HUB 12-12 04:23: full 93-type strict bind PASS, 0 errors.
  - From 12-12 KV-DIE-LANE, KV-LANE, KV-AREA-R59, KV-PC, KV-HG-EXEC, KV-PV3E-F8 and GRT-LOCALDENSITY all call it "plan of record".
  - OPS-LANE 12-13 08:15 rewrote SLOT-OUTLINES from it "per COORD".
  - kit_wave commit bd1e258a69c (12-13 19:03, OPS2) holds sys_c because "plan of record 8357b39a47656d5b says 4320; COORD order". So COORD's own order names 8357b39a, but it was carried out as a hold, not a repoint.
  - The OWNER 12-14 lineage ruling: old-lineage records count with a mark, and new-form kits are built "on the plan of record". KV-LANE applied this as 8357b39a.
- Against (formal adoption never happened):
  - The varF8 view LIMITS.txt still says "EXAMPLES ONLY. Equivalence pending. No ROW-READY, adoption or die assembly."
  - No publish_gate PASS or apply_reviewed_tree_marker apply was done for it. adopt_seen.qwen_kvsys is still the REFLOOR event, switched=false.
  - kit_rtl.plan_bind_note (KV-PV 12-08) planned a per-family move "when the wider KV plan gets its first bind with the pair image". That step never happened.
  - R62, R63 and R64 each asked COORD for a one-line naming of the KV plan of record. I found no such line in COORD.md. Open questions in KV-PV5N.md and KV-PV3.md ("kit_wave.json still names REFLOOR-KV") have no answer.
- **Conclusion:** C5 8357b39a is the de facto plan of record (counter, lanes, COORD's own 12-13 order, the owner's 12-14 ruling). The kit_wave repoint was not done. It was replaced by holds plus private specs. That worked until private-spec runs started without --plan; the 12-15 "rebuild at 1080" orders came from reading kit_wave as the plan of record.

### 5. Proposed change (NOT applied; COORD decides)
Option A (recommended): point the launch side at C5 through the normal adopt path, not by hand-editing two keys.

1. Seal the varF8 view tree first. view/tree/.fork.json has src_sealed=false, and .src-manifest.sha256 = 744a24e0…, the parent REFLOOR manifest. So a manifest check passes on the old file list and does not cover the changed plan, sidecar and asbuilt. Re-seal (src_manifest) to a new manifest hash, then run tools/autopilot/publish_gate.py on that tree and plan 8357b39a.
2. Apply with apply_reviewed_tree_marker.py --expect-source <REFLOOR src> --expect-event KV-A5t9-g6v6r3-c2100m-refloor-1204, using a candidate like this:
   - src: /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/varF8/out/view/tree (epyc10 only, 70 GB; other gen hosts need a copy, and epyc10 scratch2 is 97% full, 292 GB free)
   - plan: <src>/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-AREA-C5.json
   - plan_sha256: 8357b39a47656d5bfb01246003379ced6919405708c0294d0fd0e67a10b67850
   - note_plan_sha256: "PLAN-RECONCILE 12-15 (COORD <rNN>): repoint REFLOOR 5974a7f6 -> KV-AREA-C5 varF8 8357b39a = the plan SLOT-OUTLINES counts (OPS-LANE 12-13). UPDATE IT ON EVERY REPOINT."
   - event: a new label, for example KV-C5-varF8-8357b39a-1212 (the apply adds it to gate_events_extra)
   - kit_rtl.asbuilt: <src>/…/plan_of_record/asbuilt_C3_ROW6.json (99dce3df) or view/bind-rebase/asbuilt.json (bfb9a552). The bind owner (KV-AREA-HUB) must say which asbuilt the varF8 bind used.
   - kit_rtl.bind_out: …/varF8/out/view/bind-rebase (relocated to the view tree)
   - kit_rtl.plan_bind: delete the 5 entries that point to REFLOOR-KV/gate4/bind (hub_Eo, hub_Wo, pc, pv, pve). If they stay, those types bind against REFLOOR.
   - gen_args --clock-landing: <src>/…/plan_of_record/sidecar_kvdie_row6_1201.json (3c1b7044, not 4594f1de)
   - src_sha / queue_src: dd297e39 (same main as REFLOOR; the fork came from it)
   - Keep hold_items as they are. Rewrite their reasons in a separate edit, because "a lifted hold launches the old-plan wave" stops being true.
3. Optional, independent of A: make private-spec refuse to fall back to the wave plan for qwen_kvsys while the counter's plan sha is different (or require --plan), so a run without --plan cannot make 1080-wide kits again.

Option B (not recommended): point SLOT-OUTLINES back to REFLOOR. That turns 21 counted DBs at C5 width into OUTLINE MISMATCH and goes against the owner 12-14 ruling and every KV lane since 12-12.

Risks of A:
- **Running kits.** Already-launched private-spec runs keep their own spec.plan and are not changed by a repoint: KV-PV-REBUILD v4ne/v3e (pids 670395/670408), KV-PV1 v1/v1e (1211355/1211358). They make 1080-wide kits that the counter will mark OUTLINE MISMATCH. COORD decides whether to stop them; I stopped nothing. The apply sets cancel_superseded=false and moves REFLOOR to bound_trees / rollback_tree, so wave items on REFLOOR keep running (BIND-STALE rows).
- **Lineage rows that are not in 8357b39a.** These rows are built on top of 8357b39a, and 8357b39a alone does not contain them:
  - aad524cf: hub_Wi repack
  - 58dbc382: owner shrink of io_cor, io_cor_v1, hub_Ei to 1278.72
  - e6fa3554: hg ectl widen
  - 854ef6d4, f58f8393, 050f19c4: pv_v3 band
  - 89415e5a: pv_v6 tap_group
  - 04337ec4: varF9
  - KV-PV-REBUILD m9grant: built on REFLOOR, not C5. The v4n/v4ne M9 grant has to be ported to C5.
- **Owner shrink conflict.** In C5, io_cor, io_cor_v1 and hub_Ei are 1494.72 wide. The 12-12 owner shrink wants 1278.72 (SLOT-OUTLINES-OWNER-SHRINK-PENDING.tsv; bound only in 58dbc382). Today the REFLOOR launch plan happens to be 1278.72 for these three. After the repoint, launch and counter agree at 1494.72, which is not the owner's size.
- **Types whose rows differ in other ways.** All 93 types have a different clock block. All 64 re-outlined types have moved hard cores. The 29 same-outline types (pc, phy, hroot, sys_SD) get a new kit_rtl and sidecar, so the wave re-generates them as changed: tool_skew / BIND-STALE / retry_fix releases on 22+ pc units that are already counted or running. Stage-1 records already counted stay counted (the counter does not change), but expect relaunch churn.
- **Inputs not fully proven.** The varF8 bind is "EXAMPLES ONLY, equivalence pending". R52 listed 226 nested open inputs (one hub_Wi leaf), 42 open outputs, a stale PARAM_REGEN pair, and HOST_REC_RT 158 vs 170. publish_gate can refuse. If COORD uses the optimistic path, those warnings become accepted risk.
- **Hosts and disk.** The tree is only on epyc10. apply verifies every gen host. kv_r6 REFLOOR is staged on epyc8/9/10/11/intel1/intel2; varF8 is not. gen_hosts is epyc10 (derive_gen_hosts 12-14).
- **Bind/asbuilt companions.** Set plan, plan_sha256, kit_rtl.asbuilt, kit_rtl.bind_out, kit_rtl.plan_bind, gen_args sidecar and src together. adopt_guard and bind_preflight refuse a plan whose sha does not match the bind's plan_sha256 (KV-LANE 12-13: "kit_wave refuses a plan that differs from the bind sha").

### Evidence / scripts
- The per-type diff was a read-only python run on epyc10 over both plan files. The table is in my local /tmp/plrc_kvdiff.tsv. Re-running it is a json load of both files and a compare of partition_types[*].outline_um and hard_cores[*].origin_um.
- OPS-LANE regen script: hub /tmp/regen.py (12-13 07:56).
- Live-config check: kit_wave_live_plan.py --all; sha256 of the working file, the HEAD blob, origin/coord/state, and the epyc8 and epyc10 pushed copies.
