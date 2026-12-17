# DIE-GEOM-MEASURE 2026-12-17 (Sonnet, read-only COORD lane)

Labels: EXTRACTED = read from a named file (path + sha) by a script run read-only (`nice`, python3 -I, json.load only) on the host named; ESTIMATE = my arithmetic or a post's claim not re-read. Nothing was stopped, killed, written or copied on any host except my own /tmp/dg_*.py scripts (removed at the end). No repo extract was needed.

## 0. Bottom line

- The S81 die the launcher AND the counter use is formG2g: **33030.72 x 25980.48 um = 33.0307 x 25.9805 mm** (EXTRACTED). That is 0.969 mm under the 34 mm width ceiling and 2.020 mm under the 28 mm height ceiling. The 34.24032 mm figure in R77/R80 is a DIFFERENT plan lineage (q6c, sha 3f554b071d84, die 34240.32 x 25980.48), 1209.60 um wider (EXTRACTED), that neither the launcher nor the counter reads.
- KV: the counter's plan (C5, sha 8357b39a47656d5b) is **19077.12 x 27043.2 um = 19.077 x 27.043 mm** (EXTRACTED), margin 6.923 mm in width and 5.957 mm in height inside 26 x 33. The 12-13 numbers are unchanged. The launcher still points at a different KV plan (REFLOOR-KV, 11404.8 x 27043.2 um, 1080-wide pv).
- HEAD 17712.00 x 17737.92 um, QC 31216.32 x 25643.52 um (EXTRACTED; no ceiling recorded for either, "as planned").
- KV clock-cell-to-tap reach: the only proto is still the 12-13 one (plan f9, not C5). I recomputed it: the 12-13 numbers reproduce exactly. No proto exists on the current C5 plan.

## 1. S81

### 1.1 Plan files and which one is live (EXTRACTED)

| copy | size B | sha256 (first 16) | where | read by |
|---|---|---|---|---|
| plan_s81_formG2g_nonsvc_1203.json | 292,960,720 | 33aebeb712b43bdd | epyc7/epyc8/epyc13 /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/ (hardlinked: 5/9/3 links, mtime 12-03 18:34, read-only) | **launcher** (autopilot/kit_wave.json dies.s81.plan, file mtime 12-16 06:47) AND **counter** (lanes/SLOT-OUTLINES.tsv, 475 S81 rows, same path) |
| plan_of_record_33aebeb712b4.json | 292,960,720 | 33aebeb712b43bdd | epyc7 .../S81-SVC-STACK13/rs__t3_s13place/ (12-16 07:40) | S81-SVC-OWNER private candidates (same bytes) |
| plan_s81_trim_die_q6c.json | 139,615,465 | 3f554b071d84ad80 | epyc13 .../S81-SVC-DSDV-LANE/q6c/ (12-12) | NOT read by launcher/counter; die lineage "q6c", die 34240.32 x 25980.48 |
| q6d_cand.json | 139,615,185 | 90f4648d3d506214 | epyc7/epyc10/epyc13 .../S81-T9-BIND/q6d/ (12-14) | candidate, die 34240.32 x 25980.48 |

PLAN-RECONCILE (hub posts/PLAN-RECONCILE.md) already records launch = counter for S81 (403/403 partition-type rows equal). I did not find any other copy of formG2g with a different sha on epyc7/8/13 (epyc14 and intel3 do not hold it). Hosts epyc9 and the other hosts were not searched for stray copies (no full-fleet find: epyc9/10/intel3 finds timed out in earlier lanes).

### 1.2 Die outline (EXTRACTED, partitions[] + partition_types[].outline_um, 406 partitions, 403 types)

| plan | die.outline_um | partition max right | max top | min x / min y | width left to die edge |
|---|---|---|---|---|---|
| formG2g 33aebeb7 (live) | 33030.72 x 25980.48 | 32927.04 (fE0_p6_b0) | 25876.80 (lk_WN0, serdes row) | 250.56 / 103.68 | right 103.68 (seal ring), top 103.68 |
| q6c 3f554b07 | 34240.32 x 25980.48 | 34136.64 (fE0_p6_b0) | 25876.80 | 216.00 / 103.68 | right 103.68, top 103.68 |
| q6d_cand 90f4648d | 34240.32 x 25980.48 | 34136.64 | 25876.80 | 216.00 / 103.68 | same |

The abutted extent (max partition edge, which is what the sum of band maxima has to equal for an abutted die) is 32927.04 (formG2g) and 34136.64 (q6c). I did not compute a per-band sum (no plan band table exists; the plan has no bands, only partitions): ESTIMATE that the band sums equal the max-right extent because every column is flush; verified only for the 4320 extremes above.

Margins vs ceiling 34 x 28 (advisory; S81 may exceed reticle, owner 12-07/12-12):

- formG2g: width 33.0307 -> margin **+0.9693 mm**; height 25.9805 -> margin **+2.0195 mm**.
- q6c lineage: width 34.2403 -> **-0.2403 mm over**; height +2.0195 mm.
- Difference q6c minus formG2g: +1209.60 um in width, 0 in height. (Cause: the q6 lineage added width steps; the serdes row shows WN3's east edge 11940.48 -> 12121.92 (+181.44) and lk_EN0's west edge 24122.88 -> 25332.48 (+1209.60); I did not attribute the full 1209.60 to named types.)
- R80/Codex "33.90 x 26.53" is the 12-09 t41 candidate (+146.88 width on an earlier base, KV-AREA-style row from DIE-S81-KV 12-09 17:24): a third lineage; no plan file of it was read here (post claim, ESTIMATE).
- R80/Codex "34.57296 x 26.300" is DIE-S81-KV's disjoint-cut composition (sum of x deltas +332.64, y deltas +319.68 on q6): ESTIMATE, upper bound, from a post.

So the answer to R80 "S81 width 34.24 mm vs 34 mm": true only for q6c/q6d lineage. For the plan the counted records and launcher use it is 33.03 mm; the over-width appears only if the grown q6 lineage is adopted as the die plan. COORD must say which is the die plan before any width judgement (PLAN-RECONCILE said the same on 12-15).

### 1.3 Growth arms and what each adds (against formG2g unless noted)

| arm | adds to width | adds to height | evidence | die-level cost |
|---|---|---|---|---|
| svc rs__t4_att +120.96 um (7 row cuts x 17.28) | 0 | 0 (lands in an existing 129.6 um gap, 8.64 um left) | S81-SVC-OWNER-1217.md section D (EXTRACTED there from plan 33aebeb7; I did not re-run its scripts) | none; plan row OUTLINE MISMATCH owed |
| svc rs__t5_att +181.44 (3 rows; 120.96 for 2) | 0 | +181.44 (flush-top, column of 16 partitions moves) | same, section A | 33 broken seam pairs, 51,158 port bits: rejected by the lane |
| pvso_entry__t1 arm G +423.36 (2877.12 -> 3300.48 tall, running intel3 -3319573, plan 29ae52f6cdc2d22d) | 0 | +423.36 if seated (flush-top like t5_att): 25980.48 -> 26403.84 um, margin to 28 mm 1.596 mm (ESTIMATE) | S81-SVC-OWNER-1217.md lines 326-328 | needs a die-level push of ~16 partitions + lateral seams; lane calls arm G an in-isolation experiment, not countable |
| t41 leaf +146.88 width (12-09, west side) | +146.88 (formG2g 33177.60: ESTIMATE; DIE-S81-KV measured 33.90 on its own base) | +0 to +0.55 mm per DIE-S81-KV (26.53 vs 25.98) | post claim, not re-read | 132 types change outline, 44 counted rebuild |
| t29 height +69.12 / arm-2 +17.28 (q6c lineage) | 0 | +69.12 / +17.28 | post claim | 3 partitions shift |
| t44 +138.24 x / +77.76 y (q6c lineage, DIE STEP mkrow3) | +138.24 | +77.76 -> die 34378.56 x 26058.24 (post) | post claim | 39 of 403 types change |
| dsdv outline arms (S81-DSDV-OUTLINE: t4 XOUT arm + same-plan control) | 0 | 0 | S81-DSDV-OUTLINE.md: both arms run on formG2g at the plan-of-record outline (kit DIE_AREA 1494.72 x 1226.88 is the type, not the die) | none |
| dsdv street/corridor widening (S81-DSDV-CHANLARGE, within a type) | 0 die | 0 die | S81-DSDV-OUTLINE.md reading; it retracts "widening is the lever" | none found at die level |

Lane ownership: DIE-S81-KV (the die-plan lane; R80 and the BLOCKERS rows say it has no live agent); S81-SVC-OWNER carries arms t4_att/t5/pvso_t1; S81-DSDV-OUTLINE the dsdv arms.

## 2. KV

### 2.1 Plans (EXTRACTED)

| plan | sha256 (first 16) | size B | where | die.outline_um | read by |
|---|---|---|---|---|---|
| plan_row_KV-AREA-C5.json | 8357b39a47656d5b | 53,439,825 | epyc10 .../KV-AREA/hgiland/c5land/varF8/out/.cow-upper/physical/die_plan/qwen_kvsys/plan_of_record/ (12-12 11:09; not on epyc7/8/13) | **19077.12 x 27043.2** | **counter** (SLOT-OUTLINES: 91 KV rows) |
| plan_row_REFLOOR-KV.json | 5974a7f6a57773dd | 101,418,856 | epyc7 and epyc8 .../kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/... (12-04 13:06) | **11404.8 x 27043.2** | **launcher** (kit_wave.json dies.qwen_kvsys.plan, file mtime 12-16 06:47; 84 SLOT-OUTLINES rows) |

The two KV plans still differ (launch vs counter), as PLAN-RECONCILE found on 12-15. I did not re-read the live kit_wave beyond its 12-16 06:47 copy on the hub.

C5 die: 175 partitions, 93 types, max extent 19077.12 x 27043.2 (equals the die; minx/miny 0), area use 99.477% (abutted). REFLOOR: 175 partitions, 93 types, area use 99.126%.

### 2.2 Margin vs 26 x 33 mm (reticle, KV may not exceed)

- C5 (counter): width 19.0771 -> margin **6.9229 mm** (26.62 %); height 27.0432 -> margin **5.9568 mm** (18.05 %). Fits.
- REFLOOR (launch): width 11.4048 -> 14.5952 mm; height same. Fits.
- The width grew 7672.32 um from REFLOOR to C5 (pv 1080 -> 2160 wide, hub_C 2160 -> 4320, hub_Eo 1278.72 -> 3818.88, io_ft 1200.96 -> 3741.12): so "pv units now count on 2160 and hub_C is 4320" is already inside the 19.077 mm figure.

### 2.3 Slot table (selected types, EXTRACTED; C5 = counter slot, REFLOOR = launch slot)

| type | C5 slot | REFLOOR slot | counted/needed | note |
|---|---|---|---|---|
| kv3_io_cor, kv3_io_cor_v1 | 1494.72 x 1036.8 | 1278.72 x 1036.8 | 1278.72 (owner 12-12 shrink) | C5 slot is 216 um WIDER than the 1278.72 kit: the kit fits the slot with 216 um to spare; no "cannot seat". The shrink would narrow the row by 216 um; no die effect computed (ESTIMATE: only reduces) |
| kv3_hub_Ei | 1494.72 x 1676.16 | 1278.72 x 1676.16 | 1278.72 | same |
| kv3_hub_Eo | 3818.88 x 1676.16 | 1278.72 x 1676.16 | | |
| kv3_hub_C | 4320.0 x 1676.16 | 2160.0 x 1676.16 | 4320 x 1676.16 (KV-HUBC.md 12-16 line 554 correction; sha d933236c on plan_hubC_seatprune.json) | counted slot = C5; matches |
| kv3_pv, v1.. v8 (36 types) | 2160.0 x 1520.64 | 1080.0 x 1520.64 | 2160 | counted on C5; the 1080 kits (launcher) are OUTLINE-OWED |
| kv3_pv_v1n | 4320.0 x 1520.64 | 2160.0 x 1520.64 | | |
| kv3_io_ft / io_ft_v1 | 3741.12 / 3818.88 x 1036.8 | 1200.96 / 1278.72 | counter: "plan row unknown" | |
| kv3_hroot (4 inst.) | 2013.12 x 838.08 | not extracted | | |

So within the C5 plan no type's slot is smaller than its counted/needed outline for the types asked about: the R79/R80 wording ("require 1278.72 slots") is about kits built at 1278.72 against a slot that is 1494.72 in C5 and 1278.72 in REFLOOR; the real mismatch is plan-vs-launch (C5 vs REFLOOR), which makes every pv/hub_C/hub_Eo/io_ft kit built on the launch plan the wrong width for the counter (OUTLINE MISMATCH, owed-plan-row mark). I did not recheck pairwise overlaps or the 93-type C5F bind (the bind is a bind-tool result, not a plan property; KV-AREA claims 0 overlaps on C5).

## 3. HEAD and QC (EXTRACTED)

| die | plan (sha) | outline_um | partitions/types | max edge | area use |
|---|---|---|---|---|---|
| HEAD s81_head | kw45/snap_s81_head/.../prep_r18w14a_int_1130/source_plan.json (24ed59fea755d023, 9,399,777 B, epyc8/10/13) | 17712.00 x 17737.92 | 359 / 27 | 17608.32 x 17634.24 (103.68 seal margin) | 89.3 % |
| QC qwen_compute | kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205 and ..._cland23_1209 (7180415f8a947cf4, 147,775,996 B, identical bytes; epyc8/10/13) | 31216.32 x 25643.52 | 377 / 130 | 31216.32 x 25643.52 | 97.7 % |

The counter's QC rows read the 1205 path and the launcher reads the cland23_1209 path: same sha, so no divergence. HEAD-WEST2 (12-06) mentions a private grown West W3af at die height 18161.28 um: a private arm, not the plan of record. No ceiling is recorded for HEAD or QC ("as planned"); QC's 31.2 mm width is above a conventional 26 mm reticle and the rules file gives no limit, flagged only.

## 4. KV clock-cell-to-tap reach

- Only proto: epyc14 /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/kvdie/proto/clock/tree.json, 4,099,534 B, 12-13 05:57, sha256 f3d98207b0fae170..., plan f9 (70402f4b, not C5 8357b39a), meta leaf_um 600, rep_um 250, DO_NOT_COUNT. Same-size copy at .../kvdie/s13/clk/tree.json; `short/clock/tree.json` (14,244,210 B) is another arm.
- Re-measured today from tree.json (Manhattan distance of each of 24269 taps to its node buffer's site): **24269 legs, 2599 over 405 um, max 674.412 um, median 257.24 um** (EXTRACTED, identical to BLOCKERS row KV-DIE-NOTE-TAP-LEG-REACH). Nothing changed because the file is the same.
- No proto exists on the current counter plan (C5 8357b39a) or on the launch plan (REFLOOR); DIE-CLKSITE 12-16 reported the search for current kits was incomplete. What is missing for a current measure: a KV die kit built from C5 (die_trial with `--rep-actual-max 405` armed) with its clock/tree.json. The BLOCKERS row itself says 3 of 4 arms from the same plan already show 0 legs over 405 with the gate armed, 405 is a convention below the measured 600-750 um reach, nothing reads edges_over, so it is a forward guard only.

## 5. One-page table

| die | outline now (plan sha) | ceiling | margin | what pushes it | owner |
|---|---|---|---|---|---|
| S81 (live plan formG2g 33aebeb7) | 33.0307 x 25.9805 mm | 34 x 28 mm advisory | +0.969 mm W, +2.020 mm H | svc/pvso growth is height only: pvso_t1 arm G +0.423 (die 26.404 if seated), t5_att +0.181, t4_att 0; leaf/t44 arms +0.138..0.147 W | DIE-S81-KV (no live agent per R80); S81-SVC-OWNER |
| S81 (q6c/q6d lineage 3f554b07/90f4648d, not live) | 34.2403 x 25.9805 mm | 34 x 28 | -0.240 mm W (over), +2.020 H | q6 width steps, +1209.60 um vs formG2g; composed estimate 34.573 x 26.300 | DIE-S81-KV; COORD to name the die plan |
| KV counter plan C5 8357b39a | 19.0771 x 27.0432 mm | 26 x 33 (hard) | +6.923 W, +5.957 H | pv/hub_C/hub_Eo slot widening already in; io 1494.72 -> 1278.72 shrink only reduces | KV-AREA/KV lanes; launcher repoint = COORD |
| KV launch plan REFLOOR 5974a7f6 | 11.4048 x 27.0432 mm | 26 x 33 | +14.595 W, +5.957 H | none (but 1080 pv kits mismatch the counter) | COORD (PLAN-RECONCILE) |
| HEAD 24ed59fe | 17.7120 x 17.7379 mm | as planned | none recorded | W3af private growth 18.161 mm tall (not the plan) | HEAD lanes |
| QC 7180415f | 31.2163 x 25.6435 mm | as planned | none recorded | none seen | QC lanes |
| KV clock reach | proto (plan f9): 2599/24269 legs > 405, max 674.4 | 405 um convention | n/a, no current-plan proto | row KV-DIE-NOTE-TAP-LEG-REACH; forward guard | UNOWNED in BLOCKERS (this lane re-measured, no owner change) |

## 6. Not verified

- No per-band sum computed (plans have no band table); max-right used.
- Other hosts (epyc9, intel3, epyc14) not searched for stray formG2g/C5/REFLOOR copies; only epyc7/8/10/13/14 were queried.
- Kit_wave pointers read from the hub copy of 12-16 06:47; the pushed copies on epyc8/10 were not re-hashed.
- Growth-arm numbers except the formG2g/q6c/C5/REFLOOR/HEAD/QC outlines and the tap-leg recompute are from the lane posts cited, not re-derived.


---

# ADDENDUM 2026-12-17 (after COORD rulings)

## A0. Retired: the R80 "S81 34.24 mm" worry

COORD ruling: S81 die plan = the LIVE plan formG2g (sha 33aebeb712b4...): **33.0307 x 25.9805 mm, +0.969 mm to 34, +2.020 mm to 28**. q6c/q6d (34.240 mm, shas 3f554b071d84 / 90f4648d) is a different lineage nobody reads and is NOT the die plan. The R80 / R77 "34.24032 mm exceeds 34 by 0.24032 mm" finding is therefore RETIRED: it measures a plan that is not the die plan. KV die plan = the counter's C5 (sha 8357b39a, 19.0771 x 27.0432 mm, +6.923 / +5.957 mm). Section 1.2 above (q6c rows, "-0.240 mm over") and the q6c row of the section 5 table are history only.

## A1. KV launcher pointer: who writes it, and what was built on which plan

Who. `autopilot/kit_wave.json` dies.qwen_kvsys.plan (REFLOOR-KV, plan_sha256 5974a7f6a577...) was written by `apply_reviewed_tree_marker` in hub commit bed49138b0e (12-04 06:27, "atomic apply qwen_kvsys KV-A5t9-g6v6r3-c2100m-refloor-1204 (written by apply_reviewed_tree_marker)"), found with `git log -S` on the plan path (EXTRACTED). No later commit has changed the plan key; the only later qwen_kvsys edits are d025af20454 (auto_cong_m9, 12-14), bd1e258a69c (hold sys_c, 12-13, which cites 8357b39a but only as a hold), and host-list commits. A search of the file history for 8357b39a finds only bd1e258a69c. So the pointer is NOT hand-edited: it is the output of the normal adopt path from 12-04 and was never repointed. PLAN-RECONCILE (12-15) proposed the repoint (Option A: seal varF8 tree, publish_gate, apply_reviewed_tree_marker) and listed the risks; the post says it was not applied. I found no evidence it was applied since (kit_wave.json at 12-16 06:47 still REFLOOR; I did not re-hash the epyc8/epyc10 pushed copies).

What was built (EXTRACTED: all 85 `spec.json` under hub ~/coord/autopilot/private_specs/*/qwen_kvsys_*/ with mtime under 10 days, plan key read):

| plan in spec | specs | by type |
|---|---|---|
| C5 (8357b39a) | 66 | pv_v3e 7, pv_v4n 7, pv_v3 6, pv_v6 6, pv_v4ne 5, pv_v2ne 4, pv_v4 4, pv_v2e 4, pv_v12 4, pc 3, pv_v3ne 3, pv_v1 3, pv_v6n 2, pv_v1n 2, pv_v1e 2, pc_v1 1, hg_v3 1, pv_v7 1, pv_v5n 1 |
| REFLOOR (5974a7f6) | **14** | pv_v3e 3, pv_v1n 3, pv_v4ne 2, pv_v4n 2, pv_v1 2, pv_v2ne 1, pv_v1e 1 |
| other private plan | 5 | hub_C on plan_hubC_seatprune.json 3 (counted outline 4320 x 1676.16, OK), hub_Wi on plan_hubWi_wq4.json 2 |

All 14 REFLOOR specs are pv types, which means 1080-wide kits where the counter wants 2160 (4320 for v1n: REFLOOR 2160). Not counted here: kits launched by the wave itself (kit_wave, not private-spec) which use the REFLOOR pointer by default; I found no wave-run table that carries the plan sha per kit, so that population is NOT enumerated (ESTIMATE: any wave-built KV kit since 12-04 is REFLOOR-wide).

OUTLINE MISMATCH marks (EXTRACTED, lanes/STAGE1-TALLY.tsv 12-16 22:41, 177 KV rows):
- `outline` column non-empty: **3** KV rows, all counted stage1=yes: kv3_hub_Eo PRIVATE-KIT (record 1278.72 x 1676.16 vs plan 3818.88), kv3_sys_c PRIVATE-KIT (record 2160 x 1036.8 vs plan 4320), ot_qwen_tp8_pv_join_t#172.8x172.8 PRIVATE-OUTLINE. Plus kv3_hub_Wo carries slot_fit OUTLINE-OWED (1278.72 vs 3818.88) without the PRIVATE tag: **4** KV units total with an owed-outline mark. None is a pv type.
- layout_replace "KV outline change <old> -> <C5>" marks (old-width record counted, layout to be replaced): **38** KV units: 22 pv (1080 -> 2160), 11 hg (1278.72 -> 3818.88 wide x 1520.64), 2 hub (1278.72 -> 3818.88 x 1676.16), 1 io_ft, 1 io_ft_v1, 1 sys_c (2160 -> 4320). 8 of the 38 say "counted db already at the new width". So 30 counted KV units hold a wrong-width (REFLOOR-lineage) record with a replace mark.
- So: no REFLOOR-built (1080) pv kit has become a counted unit with a mismatch tag; the 14 REFLOOR pv specs have not turned into mismatch marks in the tally (by unit name; I did not map each spec to its unit's tally row one-to-one).

Consequence. A counted unit on the wrong slot width carries the mark; today that is the 4 + 30 units above. The remaining exposure is the 14 REFLOOR pv private specs (if they finish they come out OUTLINE-OWED) and wave kits (not enumerable here). One-line fix per PLAN-RECONCILE: repoint via the normal apply path, or make private-spec refuse the wave plan for qwen_kvsys when it differs from the counter's plan.

## A2. S81 width arms combined on the live plan

Question: would t41 / t44 / t29 (+138..147 um) and the other width arms fit in the 969.28 um of width margin of the live plan (33030.72 -> 34000)?

Method (EXTRACTED plan, ESTIMATE model): on formG2g, each leaf type below is a single partition. The arm rows (S81-LANE 12-14 R56 table, S81-T9-BIND, DIE-S81-KV) give ABSOLUTE target outlines on the q6c base, where the leaf types are already wider than the live plan. So the delta vs the live plan is larger than the post's delta. Die width growth = the largest sum of width deltas of grown partitions that share a horizontal line (abutted monotone step map), scanned over every grown partition's y mid-line.

| type | live width | arm target | delta on live | q6c width (for reference) |
|---|---|---|---|---|
| t8 | 1598.40 | 1866.24 (post) | +267.84 | 1814.40 |
| t6 (t6c) | 1512.00 | 1784.16 (post; variant 1909.44 = +397.44) | +272.16 | 1728.00 |
| t7 (t7c) | 1512.00 | 1771.20 (post) | +259.20 | 1728.00 |
| t72 | 1494.72 | 2099.52 (post, ESTIMATE only, no row) | +604.80 | 1676.16 |
| t41 | 1442.88 | 1589.76 (12-09 row, +146.88 on the old base) | +146.88 | 1615.68 |
| t44__clf4ea6d4b | 1442.88 | 1598.40 (the q6c value) | +155.52 | 1598.40 |
| t44__clf6cf8492 | 1442.88 | 1615.68 (the q6c value) | +172.80 | 1615.68 |
| t29 | 1494.72 | height-only arm (+69.12 y) | 0 width | 1658.88 |
| t3, t13 | | no growth / withdrawn | 0 | |

Result (EXTRACTED partitions, ESTIMATE model): the worst horizontal line (y about 20330) carries t8 + t72 = +872.64 um; next lines: t6 + t41 at y about 16597 = +419.04 um; no other line exceeds 330 um. So **all width arms together would take the die to about 33903.36 um (33.903 mm): 96.64 um UNDER 34 mm** (this equals the old "33.90 x 26.53" candidate figure). With the t6 variant 1909.44 the worst line is unchanged (t6 is not on the t8/t72 line). Without t72 (it has no row) the worst line drops to +419.04 um (33.450 mm). If t72 rides the t8 line as modelled, the margin is thin: 96.64 um (10 % of the 969.28).

Caveat: this is NOT the post's own sum (+332.64 um, a q6c-base sum that cannot be added to the live width because the live types are narrower than q6c's by 165 to 216 um each). Combining the q6c widths (33030.72 + 1209.60) is the 34.240 lineage that COORD retired: the live plan reaches q6c-like leaf widths only if every one of these rows lands, and then not additively. Height: on the live plan the y-arms (t8 +138.24, t6c +25.92, t29 +69.12, t7c +86.4 = +319.68, assumed in different columns, upper bound) plus pvso arm G +423.36 = +743.04 um gives about 26723.52 um (26.724 mm), 1.276 mm under 28 (ESTIMATE, upper bound).

Verdict: all of these width arms together fit under 34 mm on the live plan, by 0.097 mm in the worst modelled case. The model assumes monotone step cuts with no slack and the rows landing exactly at the posted absolute targets; a die-level plan (mkrow3) on the live plan has never been run, so treat 96.64 um as ESTIMATE and re-run the scan on the actual composed plan.

## A3. C5F 93-type bind: does it seat every slot?

- Bind report (EXTRACTED): epyc10 /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/varF8/out/view/bind-rebase/bind_report.json (197,755 B, 12-12 12:23, sha256 12e03d2fd8cbd9c3...), plan_sha256 8357b39a47656d5bfb01246003379ced6919405708c0294d0fd0e67a10b67850, parent_plan_sha256 9a46b0f1...: **errors [] , n_errors 0**, 175 partitions, proof {unbound 0, tied 0, undriven 0, multiply_bound 0, straps 3094}, lanes planned 2840 / carrying 2746 / unused 94, lane_asbuilt 2746/2746 PASS, unmapped 0, findings [].
- Open items in the same report: advisory n=1 (PARAM_REGEN: pair image stale for this bind, record K [174,162,155,3] vs bind K [179,174,167,3], HOST_REC_RT 158 vs 170), warnings include OPEN_INPUT_NESTED 226 inputs left open in leaf bodies, open_outputs 42, landing_phase_sign UNMEASURED (ADVISORY). The varF8 view is "EXAMPLES ONLY, equivalence pending", no publish_gate run (PLAN-RECONCILE).
- What the bind proves: connectivity (ports/buses/straps) on the 175 partitions of plan 8357b39a; it does not check outline or slot geometry. Slot geometry I checked directly on the plan: 175 partitions, 93 types used, **0 pairwise overlaps, 0 partitions outside the 19077.12 x 27043.2 die** (EXTRACTED, box check using partition_types outline_um and orient; sha 8357b39a, epyc10). So in the plan every instance sits in a slot of exactly its own type outline, with no overlap: "every slot seated" holds for the plan geometry and the bind errors list is empty. What it does NOT show is that a built kit fits its slot: 30 counted old-width units and 4 owed-outline marks (A1) are exactly where a kit is narrower than the C5 slot, and the 14 REFLOOR pv specs would be the same.

## A4. Updated summary rows

| die | outline now | ceiling | margin | note |
|---|---|---|---|---|
| S81 (live formG2g) | 33.0307 x 25.9805 mm | 34 x 28 | +0.969 / +2.020 mm | all width arms combined: about 33.903 mm (+0.097 mm margin, ESTIMATE); heights up to about 26.72 mm |
| KV (C5) | 19.0771 x 27.0432 mm | 26 x 33 | +6.923 / +5.957 mm | bind errors [], 0 overlaps; launcher pointer still REFLOOR since 12-04 (adopt path, never repointed) |

Temp files: /tmp/dg_*.py scripts removed from epyc7/10/13/14/8 and the hub after the runs (my own files only). Nothing else was written.
