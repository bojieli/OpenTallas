# GRT12-FAMILY-TABLE-1217 (lane RELAUNCH-ALL) — **REV 2, corrected 2026-12-17 ~02:10 UTC**

Twelve stage-1 open units whose last attempt stopped at a GRT overflow. Rev 2 withdraws or re-sources several
Rev 1 claims after corrections from S81-OVFSTOP-10, KV-PV-REBUILD, S81-SVC-HPWL-ARMS and COORD. Where a figure
is still quoted, the file that says it is named. **Nothing has been launched from this table.**

## Corrections to Rev 1 (read before reusing any Rev 1 number)

1. **WITHDRAWN — the t6_rs rt-pin citation and the word "reproduced".** Rev 1 said both t6_rs arms were "pinned to
   rt/bd437f4fff75, bound 07:01:56 UTC, i.e. after the 02:46 promotion", and that they "reproduced the cap twice".
   Both are wrong. `07:01:56` is the **mtime of `run_kit.sh`**, carried into armB by `cp -a`; `run_route.log`
   records **no rt id** in either arm; the job's real pin, read by S81-SVC-HPWL-ARMS from armA's `/proc/<pid>/environ`
   while it ran, was `OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/**89366b2ad51f**` (the 10:39 snapshot).
   And armB is a `cp -a` of armA resuming from armA's CTS checkpoint (`reused: synth, floorplan, place, cts`) under a
   different GRT de-rate, marked EVIDENCE-ONLY — so it is **one placement measured twice**, not two relaunches.
   **Method lesson:** `.rt_pin_run.json` is a file in the kit dir, so `cp -a` / `rsync -a` carries it; it records the
   *source* kit's pin. The authoritative sources are the job's `/proc/<pid>/environ` while it lives, or an rt id in
   the log. A directory or file mtime is not a binding time. Every rt pin in Rev 1 came from `.rt_pin_run.json` and
   is therefore unverified for the run it sits beside.

2. **RE-LABELLED — the "overflow" column is a CAPPED-REPORT SUM, not true overflow.** Every `NEXT_ITERATION.json`
   here names its source as `congestion-10.rpt` (one names `5_1_grt.tmp.log`), and that report caps at 10,000 records
   per direction, so the figure saturates. Measured counter-examples from the owning lanes:
   - `t10`: the `OT_GRT_RESID_REFUSE` line says **68,380** (Rev 1's figure) against a final GRT-0096 table total of
     **709,605**.
   - `t6_rs`: `cong_total` from `OT_GRT_OVERFLOW_ABORT` is 82,887 / 80,633 (Rev 1's figures); the router's own
     GRT-9130 2D overflow at iteration 9 is **665,831 / 577,292**. armB moves −2.7% on the capped metric and 13.3%
     on 2D overflow — the signature of saturation.
   **Rule:** when a report is at the cap, quote the last GRT-0096 table total instead. Treat every number in the
   table below as a capped sum unless marked otherwise, and never difference two capped sums.

3. **WITHDRAWN — "t9 is capped-low, bounds nothing".** My 113 / 331 / 2241 were the **per-layer** `Total Congestion`
   column for M2 / M3 / M4, which I wrongly read as the unit's totals. S81-OVFSTOP-10 measured the t9row arm
   (`epyc8:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t9row/dsdv_slice_c1x_C__t9`) **uncapped**: 2,930 H /
   645 V markers, 5,223 + 1,187 = **6,410**, equal to the GRT-0096 final table total and the `OT_GRT_RESID_REFUSE`
   figure — three metrics agreeing. 6,410 is a real total, well under the cap. A second t9 kit exists at
   `epyc10:/srv/opentallas-scratch3/claude/S81-SVC-DSDV-LANE/t9row/…` (scratch3 mount) and is unmeasured.

4. **WITHDRAWN — "F1 is owned by KV-PV-REBUILD".** That was inferred from `bind_P9_c5_pvreach`,
   `bind_P8_c5_v3_band` and `bind_P5_c5_v2ne_m9` containing `out/native_internal_stations/{kv3_hg_v3,kv3_pv_v1e}`.
   KV-PV-REBUILD reports those are **whole-die strict binds** that emit all 93 types (`bind.log: EMIT 93/93 types`),
   so every type appears in every bind and the mtimes are just when the binds ran. No kit of theirs uses them for
   these two types. Inferring ownership from a directory's presence was the same path-based mistake this lane has
   warned others about. Current ownership: **`kv3_hg_v3` UNOWNED** (COORD to assign); **`kv3_pv_v1e`** is on the
   KV-PV2NE lineage (lane `a38f6e353d1650b12`), which recommends against an unchanged rerun and has the go to build
   a ring-child move plan event — **do not relaunch it**.

5. **NOT EVIDENCE — OVFSTOP's `t1_m9` arm does not support "M8 grant alone → M8".** Its M9 routing came from a
   deliberate `MAX_ROUTING_LAYER=M9` **make command-line override** (one edit to its own `run_kit.sh`, original kept
   as `run_kit.sh.orig-M8`, documented in `OVFSTOP10_M9_OVERRIDE.md`); config.mk was left at M8 on purpose because
   `kit_resume.py` has no VAR_STAGE entry for the routing-layer variables and editing config.mk would have forced a
   full re-synthesis (PR #126). So it is an override the census cannot see, not an instance of the grant mechanism.
   Its result: final overflow 10,881 at M9 against ≥42,908 at M8 at iteration 10.

## What survives Rev 1, and what it rests on

- **All twelve reached their verdict at M9, not M8.** LAYER-CENSUS-1217 marks all twelve `M9-OK` at the paths
  measured here. Independently confirmed for t6_rs by S81-SVC-HPWL-ARMS, whose logs show
  `[INFO GRT-0021] Max routing layer: M9` and `OT_GRT_LAYERS: odb signal range = config M2-M9` in both arms. The M8
  mass in that census is the S81 **columns** (209 column kit dirs) — the deck-FAIL bucket, a different set.
- **`config.mk` is not proof of the layer a run used; only the route log is.** Agreed by all three owning lanes.
  Counter-example above (t1_m9: config M8, router M9); converse case `col_h9_r1__t1__cl49d7a23e__pv88891f20`
  (config M8 **and** `Max routing layer: M8`) genuinely routed at M8. Consequence for the census: its 231
  `M8-CEILING` figure is a config.mk count and an **upper bound** on kits that actually routed at M8.
  KV-PV-REBUILD reports its own P9 kits agree on both sources (v1 M8/M8, v2ne M8/M8, v3 M8/M8, v3e M9/M9), so those
  reruns are genuine M8→M9.
- **These `NEXT_ITERATION.json` files belong to the runs beside them** — checked against OVFSTOP's `rsync -a`
  stale-verdict trap. Each file's self-recorded `utc` precedes its own route log's final write by a uniform
  **+20 s** (+21 s for kv512): hg_v3 13:16:28/13:16:48, t7 09:10:48/09:11:08, t8 11:45:44/11:46:04,
  kv512 13:36:50/13:37:11, rs__t3 13:28:16/13:28:36, t4_att 07:33:28/07:33:48, t6_rs 15:35:00/15:35:20,
  lo_rs__t6 21:00:53/21:01:13. That is the watchdog writing the verdict and the log then closing. Not carried-in.

## Table (figures are capped-report sums — see correction 2)

| die | unit | layer | rule | capped sum | class | H/V | hotspot box_um | dens |
|---|---|---|---|---|---|---|---|---|
| KV | kv3_hg_v3 **UNOWNED** | M9 (5/5) | FINAL_OVERFLOW | 3203 | LOCAL-DENSITY | 2078/1125 | [2193,516,2236,559] | 0.35 |
| KV | kv3_pv_v1e (KV-PV2NE) | M9 (5/5) | ITER_OVERFLOW | 22265 † | LOCAL-DENSITY | 17726/4539 | [43,172,86,215] | 0.35 |
| S81 | dsdv_slice_c1x_C__t7 | M9 (5/5) | ITER_OVERFLOW | 60546 | NOT-CONGESTED | 35963/24583 | [387,473,430,516] | 0.2 |
| S81 | dsdv_slice_c1x_C__t8 | M9 (5/5) | ITER_OVERFLOW | 47229 | NOT-CONGESTED | 27005/20224 | [473,43,516,86] | 0.2 |
| S81 | dsdv_slice_kv512_C__t1 | M9 (5/5) | ITER_OVERFLOW | 139997 | NOT-CONGESTED | 70187/69810 | [387,387,430,430] | 0.5 |
| S81 | svc_hi_dsdv_svc_rs__t3 | M9 (0/5) | ITER_OVERFLOW | 21998 | NOT-CONGESTED | 17599/4399 | [387,1075,430,1118] | 0.5 |
| S81 | svc_hi_dsdv_svc_rs__t4_att | M9 (5/5) | ITER_OVERFLOW | 44784 | LOCAL-DENSITY | 22437/22347 | [0,1075,43,1118] | 0.35 |
| S81 | svc_lo_dsdv_svc_rs__t6 | M9 (5/5) | ITER_OVERFLOW | 50509 | LOCAL-DENSITY | 23680/26829 | [731,2107,774,2150] | 0.35 |
| S81 | svc_hi_dsdv_svc_rs__t6_rs | M9 (5/5) | ITER_OVERFLOW | 80633 (2D: 577,292) | OVER-MACRO | 27341/53292 | [602,688,645,731] | — |
| S81 | dsdv_slice_lepw_mu_C__t1 | M9 (5/5) arm_B | GRT-0116 | 12704 ‡ | — | H-dominant | — | 0.2 |
| S81 | dsdv_slice_c1x_C__t10 | M9 (5/5) | GRT-0116 | 68380 (table total: 709,605) | — | mixed | — | — |
| S81 | dsdv_slice_c1x_C__t9 | M9 (5/5) | GRT-0116 | **6410 uncapped** | — | 2930 H / 645 V | — | — |

† `kv3_pv_v1e` has **three unreconciled figures**, none of which this lane resolves:
  **22,265** — cited: `epyc14:/srv/opentallas-scratch2/claude/KV-PV-FLOORPLAN/pv1e_fp/kv3_pv_v1e/work/gen/kv3_pv_v1e/NEXT_ITERATION.json`,
  1,264 B, md5 196f4fb3b985, mtime and internal `utc` both `2026-12-13 06:26:27`. COORD reported this figure as
  having no traced source; the file is present at that path on **epyc14** (Rev 1 did not name the host, which is the
  likely cause of the miss). **72,389** — `NEXT_ITERATION.json` in the KV-PV2NE kit. **124,355** —
  that kit's `5_1_grt.log` at iteration 9. Different attempts and different metrics; the owner should pick.
‡ `12704` is the **post-widening** number: CHANLARGE doubled a street from 10.776 to 19.416 um on this lineage and
  total overflow rose 12.6% (11,278 → 12,704). See the next section — this directly contradicts Rev 1's F2 fix.

Every hotspot box is 43x43 um — one GRT bin, not an area. `axis_share` exists for `kv3_hg_v3` only (0.649), so
shares bound nothing here.

## The objection that supersedes the family fixes

S81-OVFSTOP-10 reports, and this lane has not contradicted it, that **the placements themselves fail the geometry
gate**, which puts every fix below the level of the real problem:

- Every placement checked in that bucket fails AUTO-GEOM: t1 fill 0.0747 / r2r_count 7,613; t9 fill 0.0771 /
  r2r_count 18,353; t15 fill 0.019 / r2r_count 347; both t5 arms. S81-DSDV-PREFLOOR's roster of 102 hand-built kits
  is 59 FAIL, 0 PASS.
- **Regenerating from the plan of record does not fix it**: c1x_t4 rebuilt through the real kit_wave chain with no
  edits still failed kit_wave's own AUTO-GEOM gate on 12 rules (fill 0.069 vs ≥0.15, r2r 2,074 vs ≤405, 10,300
  violations). About 30% of the die is macro and standard cells fill under 7% of the rest.
- **The one clean width test points the wrong way** (the ‡ figure above): widening raised overflow 12.6%.

So an arm from F1–F6 would most likely produce *routing of a failing placement* — a number that cannot say whether
the unit routes. The live question is **outline sizing for the S81 dsdv plan**, which belongs to the plan owner.
The one thing in this table worth carrying there: **`kv512_C__t1`, `rs__t3` and `t7` all hotspot at x=387**, a
geometric fact about three failing placements and a candidate shared corridor.

## Families (retained for the plan owner as input, NOT as launch proposals)

- **F1** KV / H-dominant / channel + edge, LOCAL-DENSITY 0.35 — `kv3_hg_v3` (UNOWNED), `kv3_pv_v1e` (KV-PV2NE, no rerun).
- **F2** S81 / H-dominant / open, NOT-CONGESTED at 0.2 — `t7`, `t8`, `lepw_mu_C__t1`. Rev 1 proposed grow-plan +
  widen-channel; the ‡ width test contradicts the widen half.
- **F3** S81 / mixed / open, NOT-CONGESTED at 0.5 — `kv512_C__t1`, `rs__t3`. The x=387 corridor.
- **F4** S81 / balanced-to-V / channel + pin-face, LOCAL-DENSITY 0.35 — `rs__t4_att` (hotspot on the die edge x=0),
  `lo_rs__t6`.
- **F5** S81 / V-dominant / macro, OVER-MACRO — `rs__t6_rs`. **COORD ruling: NO-GO.** It moves macros and the plan
  width change is blocked on provenance — nothing records which script set the slot width, and face-patching
  `hard_cores[].origin_um` is forbidden. S81-SVC-HPWL-ARMS has released the unit; the decision is COORD's.
- **F6** S81 / no NEXT_ITERATION — `t10` (capped 68,380 / table total 709,605), `t9` (6,410 uncapped, agreed on
  three metrics). Both want `reclass_next_iteration.py` before any fix is chosen.

## Status

Launched: **nothing**. S81-OVFSTOP-10 recommends no-go on all nine of its units and COORD holds the decision;
KV-PV-REBUILD disclaims the two KV units; S81-SVC-HPWL-ARMS released `t6_rs` and COORD has ruled it NO-GO.
`kv3_hg_v3` is unowned pending COORD. This table is input for the plan owner, not a claim on any unit.

---

## Addendum 2 — per-unit family fix and what each needs from the outline owner (2026-12-17 ~02:55 UTC)

COORD 12-17: the nine S81-OVFSTOP-10 units stay in bucket (c), reason **"GRT overflow / iteration cap at M9, plus
AUTO-GEOM FAIL on the plan of record"**. No bare relaunch, no experiment registered. Option (a) — per-unit family
structural arms by plan regeneration at M9 — starts when S81-DSDV-OUTLINE reports. This addendum is the readiness
list so (a) can start that minute.

Two of the nine (`t5`, `iq_C__t1`) were running during the earlier census and so were absent from the Rev 2 table.
Their `NEXT_ITERATION.json` is now read and both pass the carried-file check (internal `utc` equals file mtime and
precedes the route log's final write by +20 s / +21 s).

| unit | class / fix | dens | overflow | H/V | hotspot box_um | family | needs from the outline owner |
|---|---|---|---|---|---|---|---|
| dsdv_slice_c1x_C__t5 | NOT-CONGESTED / none | 0.2 | 63,637 | 26,383 / **37,254** | [430,215,473,258] 12% | **F2** | grown outline; **V-dominant, unlike t7/t8** |
| dsdv_slice_c1x_C__t7 | NOT-CONGESTED / none | 0.2 | 60,546 | **35,963** / 24,583 | [387,473,430,516] | **F2** | grown outline; kit is DO_NOT_COUNT |
| dsdv_slice_c1x_C__t8 | NOT-CONGESTED / none | 0.2 | 47,229 | **27,005** / 20,224 | [473,43,516,86] | **F2** | grown outline; hotspot on the y edge |
| dsdv_slice_kv512_C__t1 | NOT-CONGESTED / none | 0.5 | 139,997 | 70,187 / 69,810 | [387,387,430,430] | **F3** | target density + is x=387 a plan feature |
| svc_hi_dsdv_svc_rs__t3 | NOT-CONGESTED / none | 0.5 | 21,998 | **17,599** / 4,399 | [387,1075,430,1118] | **F3** | same; no routed db of its own |
| svc_hi_dsdv_svc_rs__t4_att | LOCAL-DENSITY / spread-rows | 0.35 | 44,784 | 22,437 / 22,347 | **[0,1075,43,1118]** | **F4** | west-face treatment: hotspot is ON the die edge x=0 |
| svc_lo_dsdv_svc_rs__t6 | LOCAL-DENSITY / spread-rows | 0.35 | 50,509 | 23,680 / **26,829** | [731,2107,774,2150] | **F4** | may spread-rows alone, or outline change needed |
| dsdv_slice_c1x_C__t10 | (no NEXT_ITERATION) | — | capped 68,380 / table 709,605 | mixed | — | **F6** | **nothing — needs a reclass first** |
| dsdv_slice_iq_C__t1 | **OPEN-HOTSPOT / grt-discriminator** | 0.2 | 8,128 | **5,591** / 2,537 | [516,387,559,430] 22% | **not F2-F4** | **nothing — not an outline question** |

### Two of the nine are NOT blocked on the outline owner

- **`dsdv_slice_iq_C__t1` is a different class entirely.** Its own evidence line gives the share breakdown:
  *"report share over macros 0% channels 0% pin faces 1% open 99%"*. Ninety-nine per cent of its overflow is in
  **open area** — not over macros, not in channels, not at pin faces. Widening a channel or spreading rows would
  address something that is not happening here, which is why its classifier fix is `grt-discriminator` rather than a
  geometry move. Its layer profile is the H layers again (M4 1,951, M6 1,419, M8 1,936, against M9 703). This one
  should go to whoever owns the GRT discriminator, not to outline sizing, and it can start now.
- **`dsdv_slice_c1x_C__t10` needs `reclass_next_iteration.py` before any fix is chosen**, and that is a
  prerequisite, not an outline question. Note its kit is S81-OVFSTOP-10's and the reclass writes a
  `NEXT_ITERATION.json` into it, so that lane should run it or explicitly hand it over — RELAUNCH-ALL will not write
  into another lane's kit.

### One family boundary that the new data puts in question

F2 was defined as *H-dominant* NOT-CONGESTED at density 0.2. `t5` matches on class and density but is
**V-dominant** (26,383 H / 37,254 V), the opposite of `t7` (35,963/24,583) and `t8` (27,005/20,224). If the F2 fix is
directional — widening in the starved direction — then `t5` needs the orthogonal growth and does not belong with
`t7`/`t8`. The honest position is that one arm cannot represent both directions, so F2 should probably be run as
F2-H (t7, t8) and F2-V (t5), which is three arms across F2-F4 becoming four. Direction here comes from capped sums,
so it is indicative, not a bound — but the sign is consistent and the two groups disagree on it.

### What (a) will need on the day

Per family, from S81-DSDV-OUTLINE: the sanctioned grown outline per type (F2), a target density and a ruling on
whether x=387 is a plan feature to widen (F3), and whether spread-rows alone is permitted without an outline change
(F4), plus the west-face treatment for `t4_att`. Independent of all of that: **AUTO-GEOM has to pass on the
regenerated placement.** S81-OVFSTOP-10 measured `c1x_t4` regenerated from the plan of record through the real
kit_wave chain still failing 12 rules, so a grown outline that does not fix fill (0.069 vs >= 0.15) and r2r
(2,074 vs <= 405) will produce routing of a failing placement and answer nothing. That gate, not the layer, is what
makes or breaks option (a).

---

## Addendum 3 — CORRECTION: the outline fix direction is SHRINK, not grow (2026-12-17 ~03:05 UTC)

Addendum 2, posted minutes earlier, says F2 needs a "grown outline". **That is the wrong direction**, on
S81-DSDV-OUTLINE's measurement. Correcting it here rather than leaving it to be read.

AUTO-GEOM fill = placed std-cell area / (outline area − macro bounding boxes). The outline is the *denominator*, so a
larger outline makes fill **worse**. Measured by S81-DSDV-OUTLINE across the 16 open `dsdv_slice` types:

- placed fill **0.04–0.09** against the gate's **≥ 0.15**;
- the macro footprint is the same **540,401 um²** for every C-type, i.e. **28.5–30.5% of the die**;
- placed std-cell area is about **1.9x** the synth figure, so the synth number understates what placement sees;
- at fixed macro positions, fill 0.15 needs a height of about **800–840 um** and fill 0.10 about **1010–1075 um**,
  against today's **1226.88**.

So these slices are **oversized for their logic**, and the lever is to shrink the outline, not grow it. My F2/F3/F4
entries assumed the opposite and should not be used as written.

**And shrinking is not a plan key edit.** For t4, the slot `s_2N_C` is abutted with zero gap by kv512 (east),
leaf t28 (north) and kv_leaf t2 (south); only the west side (t10) has a 302 um gap. Its 47 macros reach y=1158 of
1226.88, so any height under about 1160 forces the plan's macro origins to move, and the north-face pin windows run
to x=1375 so the width cannot shrink either. That makes option (a) a **die-level re-pack plus a macro re-seat in the
plan plus plan regeneration with receipts** — not a per-unit arm RELAUNCH-ALL can run off a family label.
S81-DSDV-OUTLINE's recommendation is t4 at about 1494.72 x 960 (fill ~0.10 at fixed macros), with its own
pre-registered prediction that r2r stays above 1,400 um against the 405 limit and GRT overflow stays above the
1,000 gate even then.

**Consequence for this table:** F2/F3/F4 remain valid as a *classification* of how the nine fail — direction,
hotspot class, density — but their stated fixes are superseded by the outline work. The nine stay in bucket (c)
with COORD's reason ("GRT overflow / iteration cap at M9, plus AUTO-GEOM FAIL on the plan of record"). The two
units that are not outline-blocked are unaffected by this correction: `iq_C__t1` (OPEN-HOTSPOT, open 99%,
fix `grt-discriminator`) and `t10` (needs `reclass_next_iteration.py` first).

### t6_rs slot-width provenance (partial, and one part explicitly UNVERIFIED)

Asked of S81-DSDV-OUTLINE per COORD. Read-only from `plan_s81_formG2g_nonsvc_1203.json`:

- **Slot width in the plan of record: `outline_um = [656.64, 2911.68]`.**
- The type note reads "S81-SVC-J8-private-vertical_t6: piece 0 of svc_hi_dsdv_svc_rs__t6 (x 0.0..622.08 of the type
  frame, shifted by -0.0)", and cites "svc band +293.76 um Y (delta_svc_band_1104): 45 macro sites to y 2548.8" and
  "DIE-S81-85 svc provider form A 11-09".
- `hard_cores` rows are the 8 `dsdv_svc_sx_hrow` instances (R0, obs_max M5) plus the SML/SMD/SMC/SMR provider cores,
  noted "S81-SVC-SPLIT-1119 H8 provider form A ... (signed view ...)".
- So `origin_um` traces to **two named authors**: provider-core placement to S81-SVC-SPLIT-1119 (H8 provider form A),
  and the 45 macro sites to `delta_svc_band_1104.py`. The J8 private-vertical_t6 split cut the type frame to 656.64.
- **The 656.64 width itself** (frame 622.08 plus about 34.56) **has no producing script that could be confirmed** —
  the note names a lane tag, not a tool.
- **UNVERIFIED, and must not be reported as settled:** whether any per-row receipt or manifest exists.
  S81-DSDV-OUTLINE's receipt search for `J8-private-vertical_t6` **timed out and is still running**, and it asked
  explicitly that "no receipt exists" not be reported as the answer until it finishes. Recording it that way here.
- svc types are outside the dsdv slice-outline task; that lane does not own a width change for t6_rs, and any change
  would go through plan regeneration, not a face-patch. The decision is COORD's. F5 therefore stays NO-GO.

---

## Addendum 4 — the x=387 corridor has a structural cause; fill and r2r are not outline problems (2026-12-17 ~03:20 UTC)

S81-DSDV-OUTLINE measured the corridor this lane reported, and both halves of the answer matter.

**The corridor is real and is a plan feature.** The x≈387–430 bin column sits on **a stack of SRAM macros at
x≈380–475 in the plan's macro rows**, and the `kv512_C__t1` and `t7` hotspots sit on that stack. `rs__t3`'s hotspot
is the same x band ([387,1075,430,1118]). So the shared x across three units is a structural feature, not a
coincidence and not an artefact of the capped reports — which is the confirmation this lane could not produce on its
own and flagged as unresolved in Rev 2.

**But t4 is the wrong unit to test it with.** t4's own worst bins are **x 562–648, y 346–432**; its x=605 column
carries 12,032 of 19,635 at iteration 10, almost all horizontal, while the x=387–430 bins carry about **26**. So a
t4 example would not exercise the corridor at all. (Shares from capped reports: indicative, not a bound.)

**Fill 0.15 is geometrically unreachable for this family.** With all 47 macros packed to the bottom, x fixed and no
streets, they still reach **y=893**; fill 0.15 needs H≈760, which is below that floor. Fill 0.10 at H≈960 leaves
67 um above a zero-street floor with macros at 37.7% of the die, and the streets already fail (channel demand
2–4.5) at 29.5%. The AUTO-GEOM fill gate therefore cannot be met by any outline for these types — it needs a change
of macro content, or the gate stays advisory as the owner ruled.

**r2r is a reach problem, not an outline problem.** r2r is set by the 405 um reach rule, and shrinking the outline
does not shorten the 1,400–2,000 um paths. The indicated fix is **relay registers along the over-405 paths**, which
is one of the owner's named structural fixes and matches the standing rule to build or extend tooling (retiming)
rather than hand-seat relays.

**Consequence for the nine.** Addendum 3 corrected the direction (shrink, not grow); this addendum removes the
outline as the lever altogether for the two AUTO-GEOM gates that actually fail. The nine stay in bucket (c). Option
(a) as originally framed — per-unit family structural arms by plan regeneration — has no remaining per-unit fix that
RELAUNCH-ALL can run: F2/F3/F4's geometry moves do not address fill (impossible by outline) or r2r (needs relays).
What survives from this table is the **classification** and the **corridor**, both of which are inputs to a
floorplan/retiming task owned elsewhere.

**Host note, since COORD suggested epyc13/epyc14 for placement-heavy work:** S81-DSDV-OUTLINE read epyc13 at
**126 GB** free and epyc14 at **135 GB**, against intel3's ~585 GB. Both are **below COORD's 150 GB floor**, so
neither is eligible on disk regardless of memory. Not re-measured by this lane.

---

## Addendum 5 — the corridor is VERIFIED on all three units, and the x is 406.08, not 380.16 (2026-12-17 ~03:35 UTC)

Addendum 4 asserted the corridor "is a plan feature" on S81-DSDV-OUTLINE's evidence. That evidence came from
**t4's type and t9's kit**, not from the three units this lane reported, and that lane said so explicitly and asked
for `macro_place.tcl` to be checked before the claim was relied on. It was right to. Checked now, read-only, on each
unit's own kit:

| unit | hotspot bin x | macro column in its own macro_place.tcl | u_mem x values inside the bin |
|---|---|---|---|
| dsdv_slice_kv512_C__t1 | [387, 430] | **x=406.08, n=10 macros** | 406.08 |
| dsdv_slice_c1x_C__t7 | [387, 430] | **x=406.08, n=5 macros** | 406.08 |
| svc_hi_dsdv_svc_rs__t3 | [387, 430] | **x=423.47, n=5** (plus columns at 544.43, 604.91) | 397.44, 406.08, 410.40, 423.36 |

**Confirmed: all three carry an SRAM/`u_mem` macro column inside their own reported hotspot bin.** The shared
coordinate is **x = 406.08 um**, present in all three. S81-DSDV-OUTLINE's x=380.16 is t4's column, a different unit;
both lie in the 370–480 band it described, so the finding holds while the exact figure for these three is 406.08.

Supporting detail: the `u_mem` y-pitch in kv512 and t7 includes repeated **43.2 um** steps, which is the macro pitch
that lane described and is the same size as a GRT bin (43 um) — so a column on that pitch lands on bin boundaries,
which is consistent with the hotspot being one bin wide in every case.

**Why this strengthens rather than merely repeats the observation.** `svc_hi_rs__t3` is an **svc** type, not a dsdv
slice, and it has 50 `u_mem` instances against the dsdv types' 24 — a different family, a different macro count, and
the same column x inside the same hotspot bin. Three units across two type families sharing a structural feature at
one x is a stronger statement than three dsdv siblings sharing an inherited floorplan.

**What it does not establish.** It does not show the column *causes* the overflow; the hotspot shares come from
capped reports and all three placements fail AUTO-GEOM, so the column could be a common feature of commonly-bad
placements. And per Addendum 4 the two gates that actually fail (fill, r2r) are not fixable by outline work. The
honest status is: a verified shared structural feature, offered to the floorplan owner as a candidate, not a
diagnosis.

---

## Addendum 6 — closing the corridor finding: why 380.16 and 406.08 both appeared, and what the column does (2026-12-17 ~03:50 UTC)

S81-DSDV-OUTLINE has resolved the discrepancy Addendum 5 corrected, and the explanation is worth keeping:

- **The plan of record puts t4's `g_bank[2]` SRAM column at x = 406.08–500.9.** The epyc13 kit that lane analysed
  has it at **380.16**, so *that kit does not match the plan of record's macro x* — consistent with its separate
  finding that the kit is built from older source geometry. (It has not diffed the other macros, so 380.16 may not
  be the only mismatch in that kit.)
- So **406.08 is the plan-of-record value**, which is what this lane measured independently in all three of its own
  units' `macro_place.tcl`. The two figures were never in conflict about the feature, only about which artefact was
  being read — an old-geometry kit versus the plan. That is the same adjacent-artefact trap as the earlier
  `.rt_pin_run.json` and bind-directory errors, arriving from the other direction.

**And the column is a congestion obstacle, not an r2r cause.** The AUTO-GEOM r2r check measures Manhattan distance
between **flop centres**, and SRAM macros are not endpoints in it because the memory-reach option is off by default.
A column that forces detours therefore contributes nothing to r2r; it could only matter by pulling flops toward the
memories. The long legs run the full die width rather than around the column (`roe_d`→`bout_xring_o0` ≈ 1,100 um to
the east-face register at x≈1435; `xw_d`→`bout_x_o1` ≈ 1,631 um), and the column's 43.2 um pitch has no relation to
them.

**Final disposition of this table's fix column.** The two AUTO-GEOM gates that fail have causes outside anything this
lane proposed: fill cannot be reached by any outline (macro floor y=893 against the H≈760 needed), and r2r is 77%
soft-logic — 15,269 of 19,869 captures touch the shared `u_xg` ring router/streamer, whose plan seat
(180x160 um at 225–405, 104–265) is not honoured by the placer, with a further 4,184 `relay_collapse` captures where
pin-face station chains exist as plan rows but are collapsed into clusters. Those are an RTL pipeline change and a
placement-fidelity fix respectively, and `relay_depth.py` cannot touch either because it only relays core-to-core
wires around macro halos. Every open dsdv C type shares `u_xg`, so the defect is expected family-wide.

**COORD 12-17:** the grow-the-plan F2–F4 arms are **retired**; the dsdv relay-register structural arm is with
S81-DSDV-OUTLINE (`aae73ed763309f32d`), which has accepted it and is awaiting COORD's approval of the source-RTL
change before building. The nine stay in bucket (c) with the reason "GRT overflow / iteration cap at M9, plus
AUTO-GEOM FAIL on the plan of record". What this table retains is its **classification** (direction, hotspot class,
density, per-unit citations) and the **verified x=406.08 column**, both as inputs to lanes that own the fixes.

RELAUNCH-ALL's remaining scope is its two S81 columns (`col_h9_r1__t1__cl49d7a23e__pv88891f20`,
`col_h9_r0_p5__t1__pvb22875c0`), to the GRT-0021 layer line and the readings pre-registered in
`M9-COLUMN-EXPERIMENT-1217.md`.
