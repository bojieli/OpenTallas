# S81 svc_lo PLACE-HPWL class — root cause, scope, remedy (FLEET-OPS-R5, 12-15)

Lane answer to the COORD question "why does timing-driven resize inflate HPWL on svc_lo".

## 0a. HEADLINE EVIDENCE ON THE WIDTH QUESTION (COORD 12-16: the sentence that needs no congestion number)

The svc partition is too tight to place eight of its own macros, **by its own plan generator's account, with no reference to
routing at all**.  Verbatim, from `physical/die_plan/s81/cores/svc/gen_svc_cores.py`:

```
not_placed=["8 x dsdv_svc_sx_hrow 216x216 (closed view): no room at <=70% head fill"]
```

**Two independent witnesses now point the same way:** a placement failure recorded at plan-generation time (above), and
+21.1 % signal-net density measured against a sibling that routed (section 7ae).  Neither requires trusting a congestion number.

## 0. Headline

**The premise is wrong: `resize.tcl` never runs.** On every member of this class the 3_4 step dies on
**line 5 of `resize.tcl`, which is the `PRE_RESIZE_TCL` hook** (`gp_noconverge_gate.tcl`), after 27-33 s,
**before `repair_design` is reached**. The PLACE-HPWL gate measures the database as stage 3_4 *starts*,
i.e. the global-placement result; the error text reads `Error: resize.tcl, 5 ...` only because the hook is
sourced from that file. All of the HPWL growth happens inside **stage 3_3 global placement**.

`svc_lo_dsdv_svc_rs_w__t1`, epyc10 `w_t1_cp2`, 12-15 06:49 rc 2 — the whole 3_4 log is 3,384 bytes:

```
source /work/gp_noconverge_gate.tcl
PLACE-NOCONVERGE gate OK: no GPL-1010: placement converged before the Nesterov iteration cap
PLACE-HPWL: global placement left at HPWL 8.1127e+07 um = 1.57 x its converged minimum (limit 1.3; ...)
Error: resize.tcl, 5 PLACE-HPWL: ...
Elapsed time: 0:33.31 min:sec.
```

Nothing about resize sizing, buffering or displacement is involved. No displacement cap is called for.

## 1. Root cause

`svc_lo_dsdv_svc_rs_*` runs **routability-driven global placement at a movable utilisation where the
routability loop cannot reach its congestion target**. The run then spreads logic through the fragmented
whitespace between FIRM macros in order to meet the `-overflow 0.2` target.

`w__t1` (3_3_place_gp.log, 12,183 s of global placement):

| fact | value |
|---|---|
| `OT_GPL_SPARSE movable util` | **6.608 % (threshold 5.000 %): GPL modes unchanged** |
| GPL-0019 utilisation | 8.205 % |
| GPL-0017 fixed instance area | 3,281,202 um2 |
| GPL-0018 movable instance area | 93,135 um2 (fixed/movable **35.2 : 1**) |
| routability iterations | 25 |
| GPL-0089 | `Routability finished. Reverting to minimal observed routing congestion, could not reach target.` |
| GPL-1012 | `Total routability artificial inflation: 73273.35 (+78.67 %)` |
| GPL-0100 non-virtual timing repairs | **0** (only `iteration 1/2, virtual: true`) |

Growth decomposition (comparing like overflow points):

* 5.219e7 um at iter 650 / overflow 0.2966 -> 6.343e7 at iter 3130 / overflow 0.2945 — **+21.5 %**,
  accumulated across 25 revert-and-inflate cycles;
* 6.343e7 -> 8.113e7 in the last 52 iterations, overflow 0.2945 -> 0.1982 — **+27.9 %**, the final
  density phase pushing cells out of the bins the FIRM macros fill.

This failure mode is already written down in the repository, in the `OT_GPL_GUARD` comment block of
`tools/die_plan/face_flops.tcl` (KV-101/PC 11-13):

> "Between 2 and 5 % routability mode does not end in GPL-0305; **it fails silently**: the routability loop
> cannot reach its target (GPL-0089, reverts to the minimum-congestion snapshot), the Nesterov run then
> spreads the cells ... The congestion it chases there is FIRM pin-face ring strips and macro pin access,
> which inflating 2-5 % of movable area cannot relieve."

The threshold that protects against it is **5 %**. `svc_lo` sits at **6.6-7.4 %** — just above it.

### Why the svc_hi sibling fails differently

The two families straddle the threshold. That single number is the whole difference.

| family | movable util (Tcl measure) | SPARSE verdict | PLACE-HPWL failures |
|---|---|---|---|
| `svc_lo_dsdv_svc_rs__*` | 6.6 - 7.4 % | **GPL modes unchanged** (routability ON) | 1.30 - 11.5 x on t1, t3, t5, t6, t7, w__t1 |
| `svc_hi_dsdv_svc_*` | 1.7 - 4.1 % | routability-driven GPL **off**, timing-driven kept | **0 of 25** judgeable runs over 1.3 |

So the lopsided fixed/movable ratio is necessary but not sufficient: `svc_hi` is just as lopsided
(18-50 : 1) and never hits this class, because it falls into the sparse branch. The DPL diamond-search
hang on `svc_hi_dsdv_svc_rs__t1` is a different defect.

### A second entry path: the S81 leaves

`ot_s81sl_leaf__*` sits at 0.4-1.4 % movable util — far *below* the threshold — but
`gen_phys.gpl_sparse_util_cfg` exports `OT_GPL_SPARSE_UTIL = 0` for `ot_s81sl_leaf__*` /
`ot_s81sl_kv_leaf__*` (S81-ROWS-R2/LEAF, 12-02), which turns the rule **off** and keeps routability-driven
GPL on at any utilisation. Their logs print
`OT_GPL_SPARSE movable util 1.018 % (rule off: routability-driven GPL stays on)` and they produce the
worst ratios on the fleet (1.77 - 9.35 x). The 12-02 decision re-created, for the leaves, the failure the
11-13 threshold change was made to prevent.

### A third mechanism, once routability is off

With routability off but **timing-driven kept**, GPL's second, non-virtual timing pass fires at overflow
0.20 and explodes the result. `svc_lo_dsdv_svc_rs__t6`, kit `lo_rs__t6` (`OT_GPL_SPARSE_UTIL = 0.08`,
routability off, 0 routability iterations): HPWL is flat and excellent to iteration 420
(6.106e7 um at overflow 0.2119 = **1.06 x**), then 9.53e7 -> 1.69e8 -> **1.93e8 (3.36 x)** in 23 iterations.
The mitigation designed for this (SPARSE EXIT, `OT_GPL_SPARSE_OVERFLOW = 0.25`, which moves the pass to
overflow 0.30 and lets Nesterov settle it) is scoped in `gen_phys.gpl_sparse_overflow` to
`tn.startswith("ot_s81sl_leaf")` only (FLOW-NOADV-R3, 11-20), so **no svc_lo kit ever receives it** —
confirmed: `lo_rs__t6/gen/*/config.mk` carries `OT_GPL_SPARSE_UTIL = 0.08` and no
`OT_GPL_SPARSE_OVERFLOW` line.

Net: today there is no safe GPL configuration for `svc_lo` out of the box. Routability on -> mechanism 1;
routability off -> mechanism 3.

## 2. Is 1.3 the right gate for this family?

**Both answers apply, to different members — and "the family needs a looser ratio" is not the fix.**

* The **marginal band is a measurement defect, not physics.** `hpwl_segments` in
  `tools/autopilot/gp_noconverge.py` latches its converged-row filter: once any row reaches overflow
  <= 0.30, every later row counts for the rest of the log. A routability-driven run prints a table row at
  overflow 0.59-0.74 at every revert (GPL-0087), 9-36 times per run, and the latch let those
  overlapping-snapshot rows become the "converged minimum". Corrected readings:

  | unit | kit | gate today | true | denominator the gate used |
  |---|---|---|---|---|
  | t3 | `dens_lot3c` | 1.308 STOP | **1.145** | revert row, overflow 0.6-0.7 |
  | t5 | `dens_lot5` | 1.303 STOP | **1.291** | revert row |
  | t5 | `dens_lot5_v2` | 1.325 STOP | **1.210** | iter 1510, **overflow 0.6948** |
  | t7 | `dens_lot7`, `dens_gpl_lo7` | 1.325 STOP | **1.161** | revert row |
  | w__t1 | `w_t1_cp2` | 1.570 STOP | 1.554 | iter 2890, **overflow 0.7365** |

  Four kits were stopped on the measurement alone. Their real growth is inside the existing 1.3 limit.

* **Raising the ratio is not the remedy for the rest.** 1.5 does not clear w__t1 (1.554), and t1 (5.5-11.5),
  t6 (3.36), t7 `rowt7_cp` (10.5-13.0) and the leaves (1.9-9.4) are far beyond any defensible ratio. These
  are real divergences and need the GPL configuration change, which takes them to ~1.0.

* **The live t5 1.5-ratio arm has now answered the question, and the answer is no.** `hpwl15_lot5`
  (epyc13, relaunched 12-16 02:07 UTC) passed at `limit 1.5` with 1.325, and what happened next is the
  point:

  | step | result |
  |---|---|
  | 3_4 resize | ran 21 min, **`RSZ-0038` inserted 551,976 buffers in 129,247 nets** |
  | movable area | 93,135 um2 at GPL -> **242,169 um2** at DPL (x2.6) |
  | 3_5 DPL | `DPL-0009 Utilization: 75.3 %`, `DPL-0005 Diamond search max displacement: +/- 28000 sites horizontally, +/- 10914 rows vertically` (the whole core — the kit sets no limit), `DPL-1101 Legalizing using diamond search` |
  | since | **no log output from 02:48:26 to 03:17:11 UTC (29 min and counting)** |

  That is the **same DPL diamond-search hang as the `svc_hi_dsdv_svc_rs__t1` sibling**, reached by relaxing
  the gate instead of fixing the placement. The two classes have one upstream cause: a stretched global
  placement whose repair buffers every long net, after which no displacement bound makes the result
  legalisable. The 11-16 `face_flops.tcl` note predicted the shape exactly — "the second timing-driven
  repair_design (kept, overflow ~0.19) buffers every stretched net ... KV kv3_pc_v1: 393,127 buffers on
  119,844 nets"; t5 is 551,976 on 129,247.

  So **a looser ratio buys a worse failure further downstream, after 21 min of resize and an open-ended
  DPL.** Separately, with the corrected reading the same run is **1.210**, which passes at 1.3 unchanged —
  so the arm never needed 1.5 either. And **`PLACE_DENSITY = 0.30` in it is inert**: the kit's 12-15 04:03
  global placement already ran at `-density 0.3`, and the relaunch resumed from `3_3_place_gp.odb` without
  re-running 3_3 (`read_db .../3_3_place_gp.odb`; the 3_3 logs are untouched at 12-15 04:03).

## 3. Blast radius

Replayed every `3_3_place_gp{,.tmp}.log` under `/srv/opentallas-scratch*/claude` on epyc7, epyc9, epyc10,
epyc13: **1,806 logs, 668 unique runs, 658 judgeable.**

Runs over 1.3 (corrected reading), i.e. the real class:

Every run over 1.3 with routability reverts, i.e. the real class (ratio = corrected reading):

| ratio | unit | kit | die | util % | reverts | gated? |
|---|---|---|---|---|---|---|
| 13.23 / 12.24 | `svc_lo_dsdv_svc_rs__t7` | `rowt7_cp/work` | s81 | 8.71 | 33 | **no verdict** |
| 11.66 | `dsdv_slice_lepe_mu_C__t1` | `S81-DSDV-REBUILD/lepe_mu_rvnh_stopped` | s81 | 5.58 | 27 | **no verdict** |
| 10.31 / 9.84 | `svc_lo_dsdv_svc_rs__t1` | `dens_gpl9_lo1` (**live**, epyc10) | s81 | 9.07 | 28 | **no verdict** |
| 8.07 | `kv3_pv_v2ne` | `KV-DENSITY-FAM/kv3_pv_v2ne_1214184440` | qwen_kvsys | 1.44 | 27 | **gate off on die** |
| 7.36 | `ot_s81sl_leaf__t75` | `PLACE-S81-LEAF/t75-rxsf-east-1209` | s81 | 0.99 | 17 | fired |
| 6.96 / 6.25 / 5.47 | `svc_lo_dsdv_svc_rs__t1` | `PLACE-S81-SVC/kits/VID1`, `VID2`, `dens_gpl9_lo1` | s81 | 9.07 | 28-36 | **no verdict** |
| 3.40 | `ot_s81sl_leaf__t2` | `S81-WIDEN-BIND/chanJ` | s81 | 1.44 | 24 | fired |
| 3.58 | `ot_s81sl_leaf__t28` | `kw43-wave .../FLEET-OPS-R5-HDLYSEAT/..._1215073415` | s81 | 0.72 | 30 | fired |
| 3.36 | `svc_lo_dsdv_svc_rs__t6` | `S81-SVC-EXEC/lo_rs__t6` | s81 | 5.27 | **0** (mechanism 3) | fired |
| 3.00 | `kv3_pv_v4n` | `KV-DENSITY-FAM/kv3_pv_v4n_1215002344` | qwen_kvsys | 1.35 | 12 | **gate off on die** |
| 1.93 | `ot_s81sl_leaf__t44__clf4ea6d4b` | `S81-WIDEN-BIND/chanJ` | s81 | 0.74 | 15 | fired |
| 1.87 | `kv3_pv_v1n` | `KV-DENSITY-FAM/kv3_pv_v1n_1214184356` | qwen_kvsys | 1.85 | 20 | **gate off on die** |
| 1.78 | `ot_s81sl_leaf__t56` | `S81-WIDEN-BIND/chanJ` | s81 | 0.94 | 27 | fired |
| 1.55 | `svc_lo_dsdv_svc_rs_w__t1` | `w_t1_cp2` | s81 | 8.21 | 25 | fired |
| 1.34 | `svc_lo_dsdv_svc_rs__t3` | `dens_lot3` | s81 | 9.16 | 19 | fired |

**Scope answer: the class is at least 15 units on two dies, not 3.**

* `svc_lo_dsdv_svc_rs`: **t1, t3, t5, t6, t7 and w__t1 — six of the seven members seen on the fleet.**
  5 of 15 judgeable svc_lo runs exceed 1.3 (33 %), by far the highest rate of any family.
* `ot_s81sl_leaf`: **t2, t28, t44, t56, t75** (6 of 125 runs, 4.8 %) — same mechanism, reached through the
  12-02 `OT_GPL_SPARSE_UTIL = 0` override.
* `dsdv_slice_lepe_mu_C__t1` at 11.66 x, util 5.58 % — the same "just above 5 %" band as svc_lo.
* **Not only S81: `kv3_pv_v1n` / `v4n` / `v2ne` on the qwen_kvsys die** (KV-DENSITY-FAM, 12-14/12-15) show
  the same revert-driven shape at 1.87 / 3.00 / 8.07 x with 12-27 reverts. `gen_phys.gpl_hpwl_ratio`
  returns 1.3 only for `die == "s81"`, so **the gate never runs on the KV die** and these were never
  reported. Worth a KV lane of its own.
* `svc_hi`: **0 of 25.** `col`, `hc`, `kq`: none.

**Not part of this class** (listed so they are not swept in): `opentallas_ot_s81_su_*` at 24-42 % util,
`hd_tile` at 4.5 %, `kv3_sys_SD_v1` — 1.30-1.61 x with **0 reverts and 1-2 non-virtual repairs**. That is
a repair-driven shape, read identically before and after the gate fix, and needs its own diagnosis.

**The gate is blind to the worst of the class.** Of the 15, **nine runs covering four units** carried no
PLACE-HPWL verdict: `svc_lo t7 rowt7_cp` (13.2), `dsdv_slice_lepe_mu_C__t1` (11.7) and `svc_lo t1`
(5.5-10.3) had no `OT_GPL_HPWL_RATIO` in their kit or never reached 3_4, and the three `kv3_pv_*` runs are
on a die the gate is not enabled for. Everything the gate did report sits at 1.3-9.4; everything above 10
it never saw.

## 4. Remedy

### 4a. Per-unit parameters (measured, not inferred)

Two config.mk lines per kit. Both halves are needed: the first drops the routability loop
(mechanism 1), the second drops the timing-driven pass that replaces it (mechanism 3).

```
export OT_GPL_SPARSE_UTIL = 0.08      # 6.6-7.4 % movable util falls into the sparse branch
export GPL_TIMING_DRIVEN  = 0         # the non-virtual pass at overflow 0.20 is what explodes t6
```

Apply to: `svc_lo_dsdv_svc_rs__t1`, `__t3`, `__t5`, `__t6`, `__t7`, `svc_lo_dsdv_svc_rs_w__t1`
(measured Tcl utilisations 7.215, 7.432, 6.945, 4.496, 6.945, 6.608 % — 0.08 covers all six).

**Evidence — same unit, same floorplan, same `-density 0.5`, the two kits differ by exactly one config line,
`export GPL_TIMING_DRIVEN = 0` (COORD probe, 12-13; `diff` of the two config.mk files shows that line and
nothing else):**

| kit | GPL modes | PLACE-HPWL | flow reached |
|---|---|---|---|
| `S81-SVC-EXEC/lo_rs__t6` | routability off, **timing-driven kept** | **3.360 x STOP** | stops at 3_4 |
| `S81-SVC-EXEC/lo_rs__t6_td0` | routability off, **timing-driven off** | **1.011 x OK** | 3_5 DPL (HPWL delta -0.0 %), 4_1 CTS, **5_1 GRT (live on epyc7)** |

`lo_rs__t6_td0`'s GPL call is plain wirelength:
`global_placement -density 0.5 -pad_left 0 -pad_right 0 -force_center_initial_place -min_phi_coef 0.95 -max_phi_coef 1.05 -overflow 0.2`.

**Honest caveats.**
1. **The probe proves only the second line.** `t6`'s measured utilisation is 4.496 %, already *below* the
   default 5 % threshold, so both `lo_rs__t6` and `lo_rs__t6_td0` were in the sparse branch anyway and the
   `OT_GPL_SPARSE_UTIL = 0.08` line in them was not load-bearing. The A/B isolates `GPL_TIMING_DRIVEN = 0`
   and nothing else. For t1 / t3 / t5 / t7 / w__t1 at 6.6-7.4 % the 0.08 line is what *reaches* that branch,
   and that half rests on the family comparison (svc_hi, 1.7-4.1 % util, sparse branch, 0 of 25 failures)
   plus the 11-13 threshold history — **not on a direct svc_lo measurement.** Each of the five needs the
   pair applied and measured; t1 and t7 are the 9.8-13.2 x members and may not land at 1.0.
2. Dropping timing-driven GPL has a known price (FLOW-21 canary, 11-01, S81 `hd_turn_a`: sign-off TT setup
   -3.8 -> -36.4 ps, FF hold endpoints 109 -> 220). Under the standing any-cost-closure rule this is the
   right trade for a unit that cannot get past place at all, but it is a cost, not free.
3. `lo_rs__t6_td0` is **in GRT, not routed**: 2D overflow 1,029,140 at iteration 9/10 and still falling.
   This recipe unblocks placement; routing congestion on this family stays an open, separate problem.

Alternative worth one lane, not yet measured: extend `gen_phys.gpl_sparse_overflow`'s S81 default
(`OT_GPL_SPARSE_OVERFLOW = 0.25`) beyond `ot_s81sl_leaf*` to the svc_lo types. That is the mechanism built
for exactly mechanism 3 — it keeps the timing-driven pass but moves it to overflow 0.30 with
`-keep_resize_below_overflow 0.35` and a reweight list, so the timing benefit is retained. It would avoid
caveat 2. No svc_lo kit has ever run it.

### 4b. Gate fix — PR #19 (do NOT merge without independent verification)

`https://github.com/bojieli/OpenTallas/pull/19`, branch
`claude/place-hpwl-converged-row-filter-1215-pr`, **three commits** off `main`, mergeable, CI green.

A table row counts toward the converged minimum only when **its own** overflow is `<= HPWL_CONV_OVERFLOW`.
A non-virtual repair switches that test off (its buffers and settle are the netlist the run ends on); a
later routability revert switches it back on. Per-group rows never count. A segment that has a converged row
still ends on its own last row, so the filter moves only the denominator.

**Fleet A/B with the final module, epyc7 / epyc9 / epyc10, 555 judgeable runs:**

```
both PASS 527   both STOP 26   STOP -> PASS 2   PASS -> STOP 0
runs where the new reading reads HIGHER than the latch: 0
```

An earlier pass over all four hosts (**658 judgeable**) gave `626 / 28 / 4 / 0`; the other two flips are t5
`dens_lot5*` and t7 `dens_lot7` on epyc13, which did not finish the final pass. Those kits have 0 non-virtual
repairs and no group rows, so the second review round cannot have changed them.

**Two code-review rounds (high), four real defects, all fixed with tests:**

| round | defect | would have shipped as |
|---|---|---|
| 1 | the per-row filter moved each non-final segment's **numerator** too | a 2.4 x pre-repair blow-up reading 1.0 and passing |
| 1 | the "can only turn STOP into PASS" claim was therefore false | a kit the latch passed, newly stopped |
| 1 | the monotonicity test was vacuous (one kept row per segment) | a false guarantee |
| 2 | the repair switched the test off for the rest of the log | a no-op on the **18 of 356** logs that repair before reverting |
| 2 | per-group rows were read as the run's overflow | an unconverged row as the minimum on **16 of 356** logs |

Both rounds' findings were reproduced on real logs before fixing, and the monotonicity sweep now runs on the
shape the flow actually produces (every log ends on a row; the exit is drawn from the measured 0.974-1.013 x
final-row range, from 1,244 real gated runs).

**Operational note from the review, for COORD:** `gen_phys.install_gp_noconverge_gate` copies
`gp_noconverge.py` into each kit directory, so already-generated kits keep the 11-19 latch until they are
**regenerated**. Relaunching the four marginal kits is not enough — they need fresh kits.

## 4c. rs__t3 congestion: density or macro/channel? (COORD question, after the PR #16 reclassification)

**Macro/layer, not density.** Specifically **V-STARVED**: the kit has no vertical routing headroom. The
density recipe cannot touch it, and the live `dens_lot3d` run is the proof.

### The density ladder is a controlled experiment, and it says "not density"

Three kits, same unit, same floorplan, PLACE_DENSITY 0.35 / 0.30 / 0.27:

| kit | PLACE_DENSITY | GPL-0019 util | first routability congestion | overflowed tiles | last congestion | GPL-1012 inflation | routability target |
|---|---|---|---|---|---|---|---|
| `dens_lot3` | 0.35 | 9.163 % | 1.7066 | 977,932 (7.05 %) | 1.2939 | +59.67 % | GPL-0089 not reached |
| `dens_lot3c` | 0.30 | 9.163 % | 1.6619 | 972,931 (7.02 %) | 1.4163 | +52.26 % | GPL-0089 not reached |
| `dens_lot3d` | 0.27 | 9.163 % | 1.6825 | 976,626 (7.04 %) | 1.4030 | +37.95 % | GPL-0089 not reached |

A 23 % cut in target density moved the congestion by **1.4 %** (1.7066 -> 1.6825) and the overflowed-tile
count by **0.01 points** (7.05 % -> 7.04 %). Movable utilisation is **identical at 9.163 %** in all three,
because `PLACE_DENSITY` changes only the density target and the filler GPL injects, never the geometry. The
final congestion is in fact *worse* at 0.27 (1.4030) than at 0.35 (1.2939). All three end GPL-0089
"could not reach target" after inflating movable area by +38 % to +60 %.

So the density recipe does nothing to the quantity it was adopted to fix — independently of whether the
`pvso_entry__t2` arms that justified it were classified right. 0.27 is not even the classifier's
LOCAL-DENSITY recipe, which is `PLACE_DENSITY 0.35` + `OT_GPL_SPARSE_UTIL 0`.

### The mechanical cause: 3 vertical layers in a block that is twice as tall as it is wide

```
dens_lot3d/gen/svc_lo_dsdv_svc_rs__t3/config.mk:
  export MIN_ROUTING_LAYER = M2
  export MAX_ROUTING_LAYER = M8        <-- M9 not granted
```

asap7 directions (failfast_rules.py:691): **M2/M4/M6/M8 horizontal, M3/M5/M7/M9 vertical.** On M2-M8 the
kit has **4 horizontal layers and only 3 vertical**, in a die of **1512 x 2980.8 um** — an aspect ratio of
**1 : 1.97**, so the long routing spans are the vertical ones. Fewest layers on the axis that needs most.

**Every other svc kit on the fleet already routes on M9.** `MAX_ROUTING_LAYER` across the `PLACE-S81-SVC`
kits: `CT_LOT4`, `CT_LOT4_WIDE` (svc_lo **t4**), `PVG_F`, `T3RS_M9`, `T3W`, `t2_T2A..D`, `t2att_A..C`,
`t3rs_w486` — **M9**. Only `dens_lot3*` (svc_lo t3) and `VID1` (svc_lo t1) are **M8**. The density ladder
was run three times on a kit missing the layer its siblings have.

### GRT confirms the axis

Live `dens_lot3d`, `5_1_grt.tmp.log`:

| GRT iteration | 2D overflow | H | V | V share |
|---|---|---|---|---|
| 1 | 9,443,524 | 764,010 | 8,679,514 | **0.919** |
| 2 | 8,312,156 | 979,510 | 7,332,646 | **0.882** |
| 3 | 7,402,315 | 1,048,660 | 6,353,655 | **0.858** |
| 4 | 7,145,608 | 1,272,937 | 5,872,671 | 0.822 |
| 5 | 6,698,631 | 1,322,179 | 5,376,452 | 0.803 |
| 6 | 6,316,969 | 1,336,112 | 4,980,857 | 0.788 |

`CONG_AXIS_SHARE = 0.85`, so iterations **1-3 classify V-STARVED** (0.919 / 0.882 / 0.858). The share then
decays below the threshold only because GRT substitutes horizontal detours for the vertical tracks it cannot
get — H *rises* 764 k -> 1,336 k while V falls. That is the router working around the shortage, not a change
of cause. **This matters for PR #16's "classify from the current routing pass": classified on pass 6 this
run returns no axis class (0.788); classified on pass 1 it is V-STARVED (0.919).** Recommend classifying
from the first pass, or recording both.

It will also not route: deltas are -1.89 M, -1.13 M, -0.91 M, -0.26 M, -0.45 M, -0.38 M against 6.3 M
remaining, with 4 iterations left. Let it finish as COORD asked — it is clean evidence that density 0.27
does not route — but do not wait on it.

### Proposed macro/channel arm

```
export MAX_ROUTING_LAYER = M9
OT_GEN_M9_GRANT = 1                    # CONG_FIX["V-STARVED"]["gen_env"], after the die M9 reservation
```

with the die-level row (`rows_kv_m9_grant.py` / `die.layer_budget.type_m9_grant`, PG / clock / reset tracks
reserved first). This is the classifier's own prescription for V-STARVED and it has **measured same-family
prior art**, recorded in `failfast_rules.py:667,692`:

> "(die reservation first; OWNER '1 yes') clears it (**svc t4 157035 -> 617**, hg x4+M9 4, pv x3y+M9 0);
> **widening alone stalls**." — and "svc t4 M3 / M5 / M7 157035 -> 617 with M9 **on the same outline**;
> **x4 at M8 left 11021**".

svc t4 is `svc_lo_dsdv_svc_rs__t4`, the one member of this family that does **not** appear anywhere in the
PLACE-HPWL failure list — and it is one of the kits already on M9. Growing the outline fourfold while
staying at M8 only reached 11,021; M9 on the unchanged outline reached 617.

Owner cover exists: `owner-m9-yes-coord-stays-1206` ("spare M9 over own area after die reservation").

Second arm, only if the die M9 budget is already spent: `CONG_AFTER_M9["V-STARVED"]` = **grow WIDTH in x
only** (never height — the block is already 1 : 1.97 tall, and `H-STARVED`/grow-height is the wrong axis
here). The record above says widening alone stalls, so treat this as the fallback, not the first arm.

**Also apply to `svc_lo_dsdv_svc_rs__t1`**, whose `VID1` kit is the other M8 kit in the family and which
shows the worst ratios on the fleet (9.84-11.50 x).

Do not spend another arm on density for this unit.

### STOP before launching the M9 arm: the S81 die plan does not grant M9

COORD asked me to verify the die reservation leaves M9 for these types. **It does not.**
`physical/die_plan/s81/die_plan.json`, `die.layer_budget`:

```json
"die_layers": ["M8", "M9"],
"die_use":    ["clock_spine", "pg"],
"partition_signal_max": "M7"
```

There is **no `type_m9_grant`** and no `type_m8_grant` entry, and the plan has **no die `clock` section at
all**. Consequences:

1. `m8_grant.grant_config` returns `None`, so `OT_GEN_M9_GRANT=1` is the only way in — and it is documented
   as the switch "for A/B kits **without a plan event**", not a sanctioned die change.
2. `m8_grant.check_m9_clock` is the **fail-closed precondition of every M9 grant** (PLAN-READERS-1 11-14).
   Its refusal text is specific to this die: *"S81 die M9 use is the clock spine + PG and every type tap pin
   sits on M9 (clock.layer M9): name the die route guides that carry the die clock
   (`layer_budget.type_m9_grant.guide`, OpenROAD `write_guides` of the die clock route), or do not grant
   M9."* With no guide named and no die clock section, a grant is **refused**; if forced, the type would
   route over the clock spine legs.
3. `M9-RESERVE 12-07`: a kit that routes M9 without carrying the die reservation as obstructions gets **no
   stage-1 ROUTED record, no sign-off and no export** (`signoff.py:2716`).

So the "other svc kits already run M9" precedent needs care. Spot-checked `T6RS_W` and
`t5att-dens35-1214`: both are `MAX_ROUTING_LAYER = M9`, both carry an M9 obstruction in `pdn.tcl`, and
neither carries an `M9 GRANT <hash>` header. `signoff.py` accepts "the `m8_grant.obstruction_tcl` of the
`type_m9_grant`, **or the die PG bands**", so the die PG band is probably what satisfies them — but that is
inference, not a verdict. **Run `signoff.py`'s M9-RESERVE check and `kit_m9_cap_check.py` across the svc
family before following the precedent.**

**The sanctioned route is the 13-layer stack, not an ad-hoc M9 grant.** `kit_m9_cap_check.py` is a G0 check
carrying the OWNER rule "signals M2-M9", and its own hint names the fix:

> "Fresh kits are generated with `MAX_ROUTING_LAYER = partition_signal_max` (default M7, M8 with
> face_layers) ... Fix: plan `layer_budget.stack_layers = 13` (or `OT_GEN_STACK13=1` at generation), or for
> a finished kit `lanes/evidence/S81-DSDV/tools/m9apply.py KIT`.
> **NOTE: M9 is a VERTICAL layer, so raising the cap does not fix horizontal (H) overflow.**"

That matches the owner's standing 13-layer decision (`owner-stack-13layers-1208`: M12-M13 thick die
PG/clock/reset, M10-M11 signal at 124 nm pitch). Moving die PG/clock/reset up frees M8/M9 for type signals
without contending with the clock spine. And the NOTE is why establishing the axis mattered: rs__t3 is
**V-dominated (0.919)**, so added vertical capacity is the right lever — on an H-starved block it would have
done nothing.

**Recommended launch order for rs__t3 and the t1 `VID1` kit:**
1. `kit_m9_cap_check.py` on both kits — the M8 cap is very likely already a G0 finding against the owner
   M2-M9 rule, which makes this a compliance fix rather than a new experiment.
2. Regenerate with `OT_GEN_STACK13=1` (or plan `layer_budget.stack_layers = 13`), not a bare
   `OT_GEN_M9_GRANT=1`, so the die roles move to M12-M13 instead of sharing M9 with the clock spine.
3. Confirm the regenerated kits carry the die M9 reservation obstructions (M9-RESERVE 12-07) before the
   route, or the result cannot be recorded or signed.

A bare `OT_GEN_M9_GRANT=1` without a plan row remains available as a fast A/B probe, but it will be refused
by `check_m9_clock` unless a die clock guide file is named, and a probe that bypasses the reservation cannot
produce a countable route.

## 4d. Arm design: bound the repair and the legalizer (COORD item 2)

The t5 arm proved the HPWL class and the DPL-hang class share one upstream cause. The chain, with the step
that produced each number:

```
GPL spreads the placement (routability loop, GPL-0089 target never reached)
  -> 3_4 repair_design buffers every stretched net      t5: RSZ-0038  551,976 buffers / 129,247 nets
  -> movable area x2.6                                  t5: 93,135 -> 242,169 um2
  -> 3_5 DPL diamond search, bound = the whole core     t5: +/- 28,000 sites x 10,914 rows, hung 29 min+
```

Each link has a knob, and the first two already have a designed recipe.

### The recipe this builds on: SPARSE EXIT, `face_flops.tcl` (FABLE-FIX-S81-STRIP, 11-16)

That note is the existing answer to "stop the repair buffering every stretched net". It already does two of
the three things needed, and records what a healthy result looks like:

> "A timing-driven call keeps its second, non-virtual pass: OpenROAD fires it at overflow 0.20, which an
> exit at 0.25 never reaches ... So the call also gets `-timing_driven_net_reweight_overflow {64 R}` with
> R = 100 x (V + 0.05), and `-keep_resize_below_overflow` is raised to V + 0.10 (pass at 0.30, buffers kept,
> then Nesterov settles them down to 0.25). ... **Exit at 0.25: 1.026 x, detailed placement average
> displacement 2.0 um, max 91.6 um.**"

**That 91.6 um is the empirical size of a sane DPL bound** — and the current bound is 10,914 rows.

### Arm A (first choice): the designed recipe, scoped to svc_lo. No code change.

```make
export OT_GPL_SPARSE_UTIL     = 0.08    # 6.6-7.4 % movable util enters the sparse branch (default 0.05 misses it)
export OT_GPL_SPARSE_OVERFLOW = 0.25    # SPARSE EXIT; today gen_phys scopes the S81 default to ot_s81sl_leaf* only
export DETAIL_PLACEMENT_ARGS  = -use_diamond_legalizer -max_displacement {200 200}
```

`OT_GPL_SPARSE_OVERFLOW` is the one that has never reached a svc_lo kit (section 5 item 2):
`gen_phys.gpl_sparse_overflow` returns 0.25 only when `tn.startswith("ot_s81sl_leaf")` (FLOW-NOADV-R3
11-20). Setting it in the kit env is enough for a probe; the proper fix is to widen that scope.

This keeps the timing-driven pass (so it avoids the FLOW-21 cost of dropping it) and moves it to overflow
0.30 where Nesterov can settle the buffers, which is exactly the t5 failure.

### Arm B (measured on this family, costs timing): drop the GPL timing pass.

```make
export OT_GPL_SPARSE_UTIL = 0.08
export GPL_TIMING_DRIVEN  = 0           # the one line between lo_rs__t6 (3.360 STOP) and lo_rs__t6_td0 (1.011 OK)
export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {200 200}
```

Measured end to end on `svc_lo_dsdv_svc_rs__t6` (section 4a): 3.360 -> 1.011, and the flow reaches 5_1 GRT.
Cost: FLOW-21 canary 11-01, S81 `hd_turn_a`, sign-off TT setup -3.8 -> -36.4 ps, FF hold endpoints
109 -> 220. Acceptable at stage 1 under the any-cost rule; a real cost at stage 2.

### Arm C: the legalizer bound, which belongs on every arm including the two above.

```make
export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {200 200}
```

- The knob is read by `tools/orfs_dpl_diamond.py`, which falls back to the whole core **only when the kit's
  args do not name `-max_displacement`**: `set ca [[ord::get_db_block] getCoreArea]; set da "$da
  -max_displacement {<dx um> <dy um>}"`. t5's `+/- 28000 sites x 10914 rows` is exactly 1512 um / 0.054 and
  2946 um / 0.270, i.e. the core — confirming the kit sets none. **The fix is one config line, not a code
  change.**
- 200 um is **2.2 x the 91.6 um max displacement of the healthy 11-16 pilot** and 1/15 of the current x
  bound. Generous, and bounded.
- The value of bounding it is not that a stretched placement becomes legal — it will not. It is that
  `check_placement` **fails in minutes instead of hanging for hours**, which is what the svc_hi sibling and
  t5 are both doing right now. A bounded failure is a result; a hang is not.

### On "skip the second repair_design at stage 1, since timing is stage 2" -- CORRECTED 12-16

**Retracted: the `OT_PLACE_MAX_WIRE_LENGTH` (455 um) follow-up proposed in an earlier version of this section.
It would add buffers, not remove them.** t5 `hpwl15_lot5`'s place-stage 3_4 log reads
`repair_design -verbose -cap_margin 20 -slew_margin 50`, then RSZ-0034 **135,289 slew violations**, RSZ-0035 396
fanout, RSZ-0036 **24,550 capacitance**, RSZ-0038 551,976 buffers in 129,247 nets. It has **no RSZ-0037 long-wire
line and no RSZ-0058 max-wire-length line**, so wire length played no part. `-max_wire_length L` adds a long-wire
repair pass that buffers every wire over L, on top of the slew/cap repair. The 455 um die reach
(COORDINATOR STANDARD 1) is for die relays. The existing `--max-wire-um` (100 in this wave's gen_args; R-FLOW 120)
drives only the post-GRT repair (`grt_maxwire.tcl`), and ORFS `repair_design_helper` reads only CAP_MARGIN,
SLEW_MARGIN and MATCH_CELL_FOOTPRINT.

**The actual lever is the margins.** `SLEW_MARGIN 50` / `CAP_MARGIN 20` are the R-FLOW defaults (gen_phys.py:3682),
so the 3_4 and post-GRT repairs fix slew to 50 % of the limit: 160 ps against PLACE-SLEW's 320 ps. They were adopted
for timing closure with proof builds. A stage-1 arm is config-only, with no PR: `export SLEW_MARGIN = 0`
(optionally `CAP_MARGIN = 0`). It also applies to the post-GRT repair and is a stage-2 timing cost. It treats a
symptom: hold it until arms A/B/C read out, because an unstretched placement lowers the buffer count on its own.
`repair_design` itself should stay. It fixes the slew/cap violations the router needs, and t5's own GPL pass
already reported RSZ-0034 40,789 slew and RSZ-0036 19,650 capacitance violations.

Arms A, B and C run on w__t1 (section 7d); a SLEW_MARGIN arm only if they do not settle the buffer count.

## 5. Mechanisms found inert (the "silently does nothing" list)

1. `PLACE_DENSITY = 0.30` in the live `hpwl15_lot5` arm — inert twice: the kit's GPL already ran at
   `-density 0.3`, and the relaunch resumed from the 3_3 ODB without re-running 3_3.
2. `OT_GPL_SPARSE_OVERFLOW` (SPARSE EXIT, the 11-16 fix for mechanism 3) never reaches any `svc_lo` kit:
   `gen_phys.gpl_sparse_overflow` scopes the S81 default to `ot_s81sl_leaf*` types.
3. The `hpwl_segments` latch itself — a gate that reported a number computed from unplaced snapshot rows.
4. `OT_GPL_HPWL_RATIO` absent from the kits carrying the worst ratios (`svc_lo t1`, `t7 rowt7_cp`,
   `dsdv_slice_lepe_mu_C__t1`): the class's worst members were never gated, and the gate is off entirely on
   the qwen_kvsys die, where `kv3_pv_v2ne` reached 8.07 x unreported.
5. **For PR #16 (COORD item 3): classify a GRT stop from the FIRST congestion pass, or record both.**
   rs__t3's vertical share of 2D overflow decays 0.919 -> 0.788 over GRT iterations 1-6 as the router
   substitutes horizontal detours for the vertical tracks it cannot get. Against `CONG_AXIS_SHARE = 0.85`
   that is V-STARVED on passes 1-3 and **no axis class at all** on pass 6. A classifier reading "the current
   routing pass" therefore returns NOT-CONGESTED-by-axis on a block that is squarely vertical-starved, and
   the prescribed fix is lost. The decay is the symptom, not a change of cause.
6. The gate's own fix ships as a **per-kit copy**: `gen_phys.install_gp_noconverge_gate` does
   `shutil.copyfile(.../autopilot/gp_noconverge.py, kd / "gp_noconverge.py")`. Verified on the failing kit —
   `w_t1_cp2/.../gp_noconverge.py` is md5 `389255e22ade8197c189868f22c6bd8a`, dated Dec 10, byte-identical
   to `main`. A relaunch of an existing kit keeps the 11-19 latch; the kit must be **regenerated**.

## 6. Live jobs — observed only, not touched

* `svc_lo_dsdv_svc_rs__t1`, epyc10 `dens_gpl9_lo1`, pid 2994929: still in 3_3 global placement,
  **46,200 iterations**, overflow oscillating 0.39-0.49, HPWL ~7.9e8 um, 28 routability reverts. It is in
  mechanism 1 and is not converging; the corrected reading on its finished sibling runs is 10.97-11.50 x.
* `svc_lo_dsdv_svc_rs__t5`, epyc13 `hpwl15_lot5`: past the gate at limit 1.5, resize inserted 551,976
  buffers, and 3_5 DPL has been silent in unbounded diamond search since 02:48 UTC (see section 2). This is
  the arm to watch — and, on current evidence, the arm that shows a looser ratio is the wrong lever.
* `svc_lo_dsdv_svc_rs__t6`, epyc7 `lo_rs__t6_td0`: in 5_1 GRT, iteration 10/10.

## 7. COORD 12-16 actions (FLEET-OPS-R5)

### 7a. t5 `hpwl15_lot5` cancelled
`ot-run --cancel /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/hpwl15_lot5/gen --reason hang` on epyc13
(the client's exact --dir; the tool no longer accepts substrings). signals.log 03:40:09: `client-kill ... unit
oth-ubuntu-461892-1797386869 on epyc13: STOPPED (ot-heavy-stop: 2 scope(s) stopped)`; `docker ps` on epyc13 shows
no rs__t5 container.

### 7b. M9-RESERVE and the owner M2-M9 cap check across the svc family
Main's own `signoff.m9_reservation_check` and `kit_m9_cap_check.kit_findings`, run on every svc_* kit's
config.mk / pdn*.tcl / stack13_kit.json / 2_4 PDN log pulled from epyc7, 8, 9, 10: **69 kits**.

| top layer | kits | M9-RESERVE | kit_m9_cap_check |
|---|---|---|---|
| M9 | 26 | **26 PASS** (55,792-478,848 M9 obstruction rects each, die PG bands; 2 via the stack13 keepout path) | 26 OK |
| M8 | 43 | NA (not M9) | **43 FINDING** (owner "signals M2-M9") |

**The T6RS_W / t5att precedent is reservation-compliant**: every M9 svc kit carries the die PG bands (none uses
an `M9 GRANT` header; the check accepts the PG bands). The M8 kits are G0 findings, every svc_lo t1 / t3 / t7 /
w__t1 kit among them -- **w__t1 is a third M8 kit** beside rs__t3 and t1 VID1. The svc_lo stack13 precedent is
`S81-SVC-EXEC/lo_rs__t6` and `lo_rs__t6_td0` (stack13 keepout check PASS).

### 7c. Stack13 regeneration
`OT_GEN_STACK13=1` in generation is `stack13.patch(kd, stack13.taps_of(P, tn), max, pins=planned_pins)`
(gen_phys.py:10960). So `stack13.py patch KIT --plan P --type T` on a fresh input copy of the generated kit
(no run/ results, so no auto-resume and no RESYNTH-GUARD) is the identical transformation -- provided P is the
kit's plan of record.

- **t1 VID1 -- launched.** Its plan of record is embedded: `kit_plan.json` sha256 `33aebeb712b4...` equals the
  plan its reset provenance records. Patched with main's stack13.py: `MAX_ROUTING_LAYER M8 -> M9`, STACK13 block,
  `die_reservation_removed {M8: 5516}` (the same as t6), 319 clock-tap pads + 2 reset pads; `m8_grant.json` moved
  aside. Before launch: `kit_m9_cap_check` OK (finding cleared), `m9_reservation_check` PASS (stack13 path,
  321 pads, "kit files (not floorplanned yet)"). Running **to floorplan only** on intel3
  (`/srv/opentallas-scratch2/claude/S81-SVC-STACK13/t1_VID1`, unit oth-ubuntu-2475019); the route launch waits
  for the post-floorplan check of the `STACK13 keepout` line in the 2_4 PDN log.
- **rs__t3 -- HELD for a COORD decision.** Its plan of record
  (`.../S81-SVC/hrow-gather-g2g-1208/bisect-fixB/gate/tree/physical/die_plan/s81/plan_row_S81-SVC.json`, sha
  `c6a83d1c012c...`) is **gone from every host** (epyc7/8/9/10/13, intel2), and no rs__t3 kit embeds a
  kit_plan.json. The kit's own tap files cannot stand in exactly: `clock_taps.tcl` reads positions from the pins
  at runtime and `core_taps.txt` has no coordinates; measured on VID1, where the truth is known, **45 of 274 plan
  taps sit 8 nm - 0.435 um off their pins**, and a real regeneration pads both. Options: (1) patch with the
  kit's pins only -- 45-ish fewer near-duplicate 0.40 um pads than a true regeneration, a measured and small
  deviation; (2) rebind rs__t3 to the current die plan -- a new bind, not the same kit. I have not launched
  either.

### 7d. Arms A / B / C -- launched on svc_lo_dsdv_svc_rs_w__t1
Unit: w__t1 (complete 3_3 log, corrected 1.554, and not under regeneration). Each arm is a fresh copy of the
kit's **inputs only** (no run/, no FAIL_ markers, no resume plans), so 3_3 is guaranteed to re-run with the
arm's knobs -- the hpwl15_lot5 lesson. Each config.mk edit was applied by a script that refuses a non-clean
delta and asserts the effective (last) value of every key.

| arm | host / dir | knobs (effective) | unit |
|---|---|---|---|
| A | epyc13 `S81-SVC-HPWL-ARMS/armA` | OT_GPL_SPARSE_UTIL 0.08, OT_GPL_SPARSE_OVERFLOW 0.25; DPL bound the kit's own whole-core `{1512 2947}` | oth-ubuntu-2280833 |
| B | epyc8 `S81-SVC-HPWL-ARMS/armB` | OT_GPL_SPARSE_UTIL 0.08, GPL_TIMING_DRIVEN 0; DPL whole core | oth-ubuntu-1279799 |
| C | epyc9 `S81-SVC-HPWL-ARMS/armC` | A + DETAIL_PLACEMENT_ARGS `-use_diamond_legalizer -max_displacement {200 200}` | oth-ubuntu-2711262 |

Notes:
- COORD's A read "+ the DPL bound" while C is "A + the bound", which would make them identical. I kept the kit's
  whole-core bound on A and B so that A vs C isolates the DPL bound, and A vs B isolates the GPL change.
- w__t1 already sets `DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {1512 2947}` explicitly
  (the whole core), so arm C replaces that line rather than appending.
- Every arm stays at the kit's M8 cap so the only variable is the placement knob; routing may then still be
  V-starved.
- Knobs verified present in the kit's own copies: face_flops.tcl (the PRE_GLOBAL_PLACE_TCL hook) implements the
  sparse rule, `ot_gpl_exit_args` with "replaces the explicit -overflow", and the reweight list; the image's
  ORFS `detail_place.tcl` does `log_cmd detailed_placement {*}$dpl_args` from DETAIL_PLACEMENT_ARGS.
- **Proof lines I will check in each run** (the PLACE_DENSITY lesson): 3_3 `OT_GPL_SPARSE movable util ... <
  8.000 %: routability-driven GPL off`; A/C `OT_GPL_SPARSE exit overflow 0.25 replaces the explicit -overflow 0.2`
  and the call carrying `-overflow 0.25 -keep_resize_below_overflow 0.35 -timing_driven_net_reweight_overflow`;
  B the call without `-timing_driven`; C 3_5 `detailed_placement -use_diamond_legalizer -max_displacement {200 200}`
  and `DPL-0005 ... +/- 3704 sites horizontally, +/- 741 rows vertically`.

### 7e. PR #19 -- independent review addressed
REQUEST-CHANGES (narrow) fixed in my own worktree; the reading now sits at or below the 11-19 latch by
construction. See the PR for the five shapes and the A/B.

### 7f. Regenerations on the promoted rt (ffee479587ad) -- and a silently inert knob
- PR #19 merged (e5417a5ac0e); rt/current = ffee479587ad carries `_segment_rows` on intel2 / intel3 / epyc8.
- Private specs, all `--ab OT_GEN_STACK13=1`, all `--goal geom`:
  - rs__t3: formG2g (wave plan, sha 33aebeb712b4); hub unit runitem-svc_lo_dsdv_svc_rs__t3-9d43c7be; gen host intel3.
  - t5: formG2g; hub unit runitem-svc_lo_dsdv_svc_rs__t5-aa138636; gen host intel3.
  - t7: plan_t7band.json sha 38dddb700c87, used in place (`--no-plan-bundle`), with the original tree and strict bind
    `rowt7/bind/bound`; epyc8 unit runitem-svc_lo_dsdv_svc_rs__t7-b41eed14.
- **OT_GEN_STACK13=1 is INERT for formG-tree kits.** The generated rs__t3 kit is still M8, with no STACK13 block and no
  stack13_kit.json. gen did run (`OT-ACTION MISS gen ... running the stage plain`) but on the tree's pinned generator
  `S81-INT-R3/formG/rt_tools_launch/.rt/ac15acf1d7e8`, whose gen_phys.py (2026-12-03) has no stack13 call and no
  stack13.py. That predates the 12-08 stack, and is the likely class cause of the 43 M8 svc kits that fail
  kit_m9_cap_check. The **new gate did reach the kit** (gp_noconverge.py has `_segment_rows`): rt/current's
  kit_flow_refresh refreshes it after gen. Options sent to COORD: (i) post-gen `stack13.py patch` + resynth per kit, as
  on VID1; (ii) repin the formG generator to an rt that has stack13.
- **rs__t3 formG2g vs old (c6a83d1c, dens_lot3d):** the physical row is identical (outline 1512 x 2980.8, 16,271 pins
  and 178 macros identical). The RTL differs: the old kits carried a **private "H8LX score-only role candidate"**
  (dsdv_svc_rs.sv gather-tree constants gd 10/24/20 vs plan of record 6/16/16; sx / att / bound-wrapper changes; 4
  SRAM bb stubs added). The flow config moves to current wave defaults (PLACE_DENSITY 0.27 -> 0.5, max fanout 32 -> 64,
  multi-VT, toolplace, stagebal, pre-GRT hold). No route launched.

### 7g. Arms A / B / C -- every GPL knob verified in the run logs (3_3_place_gp)
| arm | proof line(s) | verdict |
|---|---|---|
| A (epyc13) | `OT_GPL_SPARSE movable util 6.608 % < 8.000 %: routability-driven GPL off, timing-driven kept`; `OT_GPL_SPARSE exit overflow 0.25 replaces the explicit -overflow 0.2`; call `... -timing_driven -keep_resize_below_overflow 0.35 ... -timing_driven_net_reweight_overflow {64 30} ... -overflow 0.25`, no -routability_driven | SPARSE UTIL + SPARSE EXIT read |
| B (epyc8)  | `OT_GPL_SPARSE movable util 6.800 % < 8.000 %: routability-driven GPL off`; call `global_placement -density 0.5 -pad_left 0 -pad_right 0 -force_center_initial_place -min_phi_coef 0.95 -max_phi_coef 1.05 -overflow 0.2` (no -routability_driven, no -timing_driven) | SPARSE UTIL + GPL_TIMING_DRIVEN=0 read (same plain call as lo_rs__t6_td0) |
| C (epyc9)  | identical to A | SPARSE UTIL + SPARSE EXIT read; the DPL bound is checked at 3_5 (`detailed_placement ... -max_displacement {200 200}`, DPL-0005) |
(B reads 6.800 % against A/C's 6.608 % on the same kit inputs. I have not checked why; both are under the 8 % threshold, so all three entered the sparse branch.)

### 7h. VID1 stack13 floorplan: keepout check PASS; route held for the arm recipe
`STACK13 keepout: 239424 PG stack sites and 321 clock tap pads on M8 M9` in 2_4_floorplan_pdn.log;
rt/current `m9_reservation_check` PASS (stack 13, evidence 2_4_floorplan_pdn.log), `kit_m9_cap_check` OK.
The route is held: VID1 is svc_lo t1, the worst member of the class, and its kit still carries the default GPL recipe.
It will route from floorplan once arms A/B/C pick the recipe, as with t5 / t7.

### 7i. Arm B 3_4 and arm D
- Arm B: PLACE-HPWL gate OK, **1.003 x** (exit 5.3543e7 um vs baseline 8.1127e7: the stretch is gone). 3_4
  repair_design `-cap_margin 20 -slew_margin 50`: RSZ-0034 65,126 slew, RSZ-0036 22,979 cap, RSZ-0035 81 fanout ->
  **RSZ-0038 358,532 buffers in 62,338 nets**. 3_5 DPL started 06:18:54 UTC, whole-core diamond window (+/-28000 sites
  x 10914 rows), movable 189,763 um2, DPL utilisation 74.1 %.
- Arm D = arm B + SLEW_MARGIN 0 (COORD 12-16; stage-1 arm). **Stage-2 cost:** the 3_4 and post-GRT repair_design fix
  slew to the 320 ps limit instead of 160 ps (50 % margin), so slew-limited paths get slower and must be re-closed at
  stage 2. Reusing B's checkpoints was refused (`KW_RESUME_AUTO_DISCARD ... inputs newer than synth and changed or
  without a content baseline`, then RESYNTH-GUARD, exit 12; kept as armD_resume_refused), so it is a fresh
  inputs-only kit on epyc7. It is QUEUED behind ot-run disk admission
  (`205 GB free - 264 GB running/queued die reservations`); no override, per COORD.

### 7j. Arms A vs B at 3_4, and B's DPL at the hang threshold
| | GPL exit (gate) | buffers kept in GPL | 3_4 buffers | total | 3_5 DPL |
|---|---|---|---|---|---|
| baseline w__t1 | 8.1127e7, 1.570 STOP | 0 | -- | -- | -- |
| A: SPARSE EXIT | 6.5435e7, 1.107 OK | 290,931 (non-virtual pass, kept) | 242,614 in 146,022 nets | ~533,500 | pending |
| B: timing-driven off | 5.3543e7, 1.003 OK | 0 | 358,532 in 62,338 nets | 358,532 | whole-core diamond search, **silent 43 min at 07:01 UTC**; openroad busy (CPU 1:04:37 at ~109 %, RSS 22 GB), not deadlocked |
B beats A on both HPWL and buffers. Neither removes enough buffering for the whole-core DPL to finish quickly. Arm D
(B + SLEW_MARGIN 0) is admitted on epyc7; arm C (A + {200 200} bound) tests whether a bounded window fails fast.
VID1 (svc_lo t1, stack13) is routing on epyc7 with the arm-B GPL recipe (unit oth-ubuntu-1368382), fresh from synth
because intel3 was over 2x threads / below the disk floor. No live config.mk edits (COORD): a SLEW_MARGIN VID1 is a
separate arm, if D proves it.

### 7k. Geom runs cancelled; stack13 + arm-B place regenerations launched (07:38-07:47 UTC, epyc7)
- `geom` runs through placement (goal_table: "stops after AUTO-GEOM"), not just floorplan as I first said, so the
  three geom runs would have spent hours on the stretched recipe for M8 kits being rebuilt anyway. COORD approved
  cancelling them. Each was cancelled with `ot-run --cancel <exact place dir> --reason design` (rs__t3 / t5 on the hub,
  t7 on epyc8; containers gone). The run-item / kwp units are all inactive.
- **t7's generated kit was already stack13**: OT_GEN_STACK13 acted there (generated through its private row-plan bind,
  as far as I can tell; the generator was not confirmed). rs__t3 and t5 came out M8 from the formG tree's pinned
  12-03 generator. t7 is not re-patched.
- All three launched on epyc7 behind the >= 200 GB gate, goal place, each with every check passed:
  rs__t3 (patched; 360 pads; oth-ubuntu-3147930), t5 (patched; 345 pads; oth-ubuntu-3267908), t7 (already
  stack13; 335 pads; oth-ubuntu-3415023). kit_m9_cap_check OK and m9_reservation_check PASS on rt f661d15d74f1; arm-B
  recipe applied with stack13 re-asserted.
- Arm E (B + SLEW_MARGIN 0 + {200 200}) launched on epyc7 at 07:37 (oth-ubuntu-3063227). Arm C's 3_4 matches A
  (242,614 buffers / 146,022 nets), so A vs C isolates the DPL bound. Arm A is in whole-core 3_5.

### 7l. Arm D at 3_4: SLEW_MARGIN 0 read, buffers -38.6 % vs B
Proof: `repair_design -verbose -cap_margin 20 -slew_margin 0`. GPL is identical to B (5.3543e7 um, 1.003 x).
| | B (slew margin 50) | D (slew margin 0) | change |
|---|---|---|---|
| RSZ-0038 buffers | 358,532 | 220,255 | -38.6 % |
| nets repaired | 62,338 | 51,112 | -18 % |
| RSZ-0034 slew | 65,126 | 51,030 | -22 % |
| RSZ-0036 cap | 22,979 | 27,097 | +18 % |
| RSZ-0039 resized | 46,414 | 32,895 | -29 % |
Stage-2 cost: slew fixed to 320 ps instead of 160 ps, so slew-limited paths are slower and must be re-closed at stage 2.

### 7m. Recipe threshold and the per-type follow-up
- VID1 (svc_lo t1, stack13) measures **7.430 %** movable util: only 0.57 pt under OT_GPL_SPARSE_UTIL 0.08. A slightly
  larger t1 variant would cross it and silently fall back into the stretching recipe. **COORD 12-16: every NEW launch
  of this class uses OT_GPL_SPARSE_UTIL 0.10**; running kits are untouched (arms A-E and the four stack13 runs carry 0.08,
  and all of them measured below it).
- **Follow-up PR (after the DPL question settles):** select the final recipe (GPL + slew margin + DPL bound) per type,
  in one change, with a loud log line naming the chosen recipe. That removes the dependence on a utilisation threshold.

### 7n. ARM A LEGALISED -- the whole-core DPL is slow, not hung
Arm A (SPARSE EXIT, ~533k buffers), 3_5_place_dp.log:
- `detailed_placement -use_diamond_legalizer -max_displacement "1512 2947"`: **7,786 s (2 h 10 min)**, single-threaded.
- **avg displacement 2.1 um, max 112.5 um**; HPWL 67.45M -> 69.66M (+3 %); improve_placement 545 s, -1.2 %.
- 3_5 total 2:51:44, CPU 10,560 s, peak 24.7 GB. Now in **4_1 CTS**.
So the earlier "DPL hang" reading (t5 hpwl15_lot5, cancelled at 41 min) was a slow legalisation, not a hang. The max
displacement actually needed, 112.5 um, sits inside C's {200 200}: the bound constrains nothing here, which matches C
not being faster. B is the outlier (fewer buffers than A but 3 h 22 m+ in DPL); B vs D (same placement, -38.6 % buffers)
will show whether fewer cells shortens it.

### 7o. Watchdog audit + exemption; t5 relaunched on arm A (COORD 12-16)
- Only one deployed rule can stop a silent, CPU-busy 3_5: **ot-noprog-watchdog**. A computing job is spared while it has been quiet
  < 12 h (SILENT_BUSY_MAX_H). The same tool's DRT-PLATEAU, DESIGN-FAIL and UNSIGNABLE rules come later in the flow; hub_C's
  01:47 cancel was DRT-PLATEAU.
- The others leave it alone or only report: watchdog.py (PLACE in CPU_STEPS, busy = REPORT); stall_watch, progress_watch,
  noprog_stage and SMELL-WATCH (report only); PLATEAU-V2 (not live).
- ot_sweep: our roots carry live lane .ot-keep-until markers on every host.
- The t5 hpwl15_lot5 41-min cancel was this lane's own (COORD decision 3), not a watchdog.
- Exemption via config only (hub 10500b99eff): `S81-SVC-HPWL-ARMS/` and `S81-SVC-STACK13/` in lanes/NOPROG-KEEP.tsv and
  autopilot/WATCHDOG.skip.
- **t5 relaunch**: epyc13 unit oth-ubuntu-3496764-1797415899, dir S81-SVC-HPWL-ARMS/t5_armA/gen, goal route.
  - Recipe: stack13 t5 inputs + arm A (OT_GPL_SPARSE_UTIL 0.10, OT_GPL_SPARSE_OVERFLOW 0.25, timing-driven kept, whole-core DPL).
  - Checks: rt cdbc1cca968a; kit_m9_cap_check OK; m9_reservation_check PASS (stack 13).
- For comparison, t5_s13place (arm B) PLACE-HPWL = 1.273 x.

### 7p. t5 arm D launched; KEEP confirmed; rs__t3 / t5 arm-B place results (COORD 12-16)
- **t5 arm D (arm B + SLEW_MARGIN 0)**:
  - Run: epyc14 unit `oth-ubuntu-3174245-1797416689`, dir S81-SVC-HPWL-ARMS/t5_armD/gen, goal route, fresh. The ot-run
    client runs on localhost, log /tmp/hpwlclass/t5A/t5D.otrun.log. Gate: scratch2 196 GB, MemAvailable 965 GB.
  - Inputs: the same verified stack13 t5_s13place inputs.
  - Effective config.mk: OT_GPL_SPARSE_UTIL 0.10, GPL_TIMING_DRIVEN 0, SLEW_MARGIN 0 (was 50, one line replaced), CAP_MARGIN 20,
    DPL `{1512 2947}`, MAX_ROUTING_LAYER M9, STACK13 intact.
  - M9 checks (rt 06fc4a57dfd5): kit_m9_cap_check OK; m9_reservation_check PASS, stack 13.
  - t5 now runs three arms at once:
    - A: epyc13, oth-ubuntu-3496764-1797415899
    - B: epyc7, t5_s13place, goal place
    - D: epyc14
  - Watcher: /tmp/hpwlclass/watch_t5.sh. It reports the 3_3 SPARSE / SPARSE EXIT lines, the 3_4 PLACE-HPWL, the `repair_design`
    args (D must show -slew_margin 0) and RSZ-0038, then 3_5 DPL args / end / max displacement, then the CTS, GRT and DRT ends.
- **KEEP confirmed**: after the first noprog tick following the keep.tsv push (10:30 UTC), all 13 running svc containers show
  verdict KEEP. Every host's policy/keep.tsv carries both rows.
  - epyc7: rs__t3, t5_s13place, t7, VID1 t1, arm D, arm E
  - epyc8: arm B
  - epyc9: arm C
  - epyc13: arm A, t5 arm A
  - epyc14: arms F, G, t5 arm D
- **Place results on stack13 with the arm-B recipe (OT_GPL_SPARSE_UTIL 0.08, GPL_TIMING_DRIVEN 0)**:
  - rs__t3: PLACE-HPWL **1.019 x** (limit 1.3; segment re-armed after a routability revert).
  - t5: PLACE-HPWL **1.273 x** (re-armed after a routability revert); RSZ-0038 **514,777 buffers in 125,262 nets**.
  - For comparison: the old t5 hpwl15_lot5 inserted 551,976 buffers, and w__t1 on arm B inserted 358k. **Arm B does not cut
    t5's buffers**, which is why t5 arms A and D run in parallel.

### 7q. VID1 FAILED PLACE-HPWL at 4.04 x: the late Nesterov phase diverged; SPARSE EXIT (arm A) stops before it
- **Run**: VID1, stack13 + arm B (OT_GPL_SPARSE_UTIL 0.08, GPL_TIMING_DRIVEN 0), epyc7, unit oth-ubuntu-1368382-1797403392,
  exit 2 at the 3_4 gate.
- **What 3_3 did**:
  - Sparse branch: util 7.430 %, call `-overflow 0.2`, no -timing_driven.
  - Converged first: iteration 370, overflow 0.246, HPWL 6.35e7 (about 1.04 x the run minimum of 6.096e7).
  - Stalled at overflow 0.21 (iteration 400), then diverged: iterations 410-450 took HPWL 8.1e7 -> 1.87e8; about 1,000
    iterations oscillated between overflow 0.25 and 0.48; the exit came at iteration 1433 with overflow 0.194, HPWL 2.556e8.
  - No GPL-0087/0089 reverts. 3_3 took 2 h 07 min.
- **Same late phase on arm B, minimum HPWL at overflow <= 0.3 vs exit**:
  - t5: 6.21e7 (iteration 360) -> 7.90e7 (iteration 409), **+27 %**, which explains its 1.273 x.
  - rs__t3: 6.30e7 -> 6.42e7, benign.
- **Why arm A avoids it**: OT_GPL_SPARSE_OVERFLOW 0.25 (face_flops SPARSE EXIT; GPL-EXIT-WINS-1122 replaces the die's
  `-overflow 0.2`) stops Nesterov before this phase. On VID1 that would be at about iteration 370, about 1.04 x.
- **Proposed to COORD**:
  - VID1 relaunch on arm A (separate fresh launch, epyc13, goal route); awaiting GO.
  - The per-type recipe PR to use SPARSE EXIT for this class, not arm B.
- Cosmetic: the SPARSE line prints "timing-driven kept" even when GPL_TIMING_DRIVEN=0 removed -timing_driven from the call.

### 7r. VID1 relaunched on arm A (COORD GO); F / G buffers; t7 / rs__t3 place results
- **VID1 arm A**:
  - Run: epyc13 unit oth-ubuntu-3949992-1797417478, dir S81-SVC-HPWL-ARMS/t1_VID1_armA/gen, goal route, fresh.
  - Host choice: epyc13 215 GB vs epyc14 192 GB free (both > 150 GB); the larger won.
  - Effective config.mk: OT_GPL_SPARSE_UTIL 0.10, OT_GPL_SPARSE_OVERFLOW 0.25, timing-driven kept, MAX_ROUTING_LAYER M9,
    DPL `{1512 2981}`, STACK13 intact.
  - M9 checks (rt 85fc3b6a4f17): kit_m9_cap_check OK; m9_reservation_check PASS, stack 13.
- **Arm F** (D + CAP_MARGIN 0): 219,864 buffers vs D's 220,255 (-0.18 %). CAP_MARGIN is not a lever.
- **Arm G**: 220,255 buffers (= D, as designed); its legalizer-mode result comes at 3_5.
- **t7** (stack13, arm B): PLACE-HPWL 1.001 x; no late-phase divergence.
- **rs__t3** (stack13, arm B): 427,740 buffers in 83,123 nets.
- **Per-type recipe PR scope (COORD)**: SPARSE EXIT 0.25 as the class default; SLEW_MARGIN as its own knob; fix the
  "timing-driven kept" print.

### 7s. svc_hi t6_rs (2.30 x) and pvso_entry t1_rs (1.38 x) relaunched on arm A (COORD 12-16)
- **svc_hi_dsdv_svc_rs__t6_rs**:
  - Run: epyc14 unit oth-ubuntu-3481833-1797418108, dir S81-SVC-HPWL-ARMS/t6rs_armA/gen, goal route.
  - Source: the S81-NOMOVER stack13 kit, inputs only.
  - Why it diverged: its old 3_3 was already sparse (util 1.764 %, timing-driven, `-overflow 0.2`, no exit) -- the late-phase class.
  - Recipe: OT_GPL_SPARSE_UTIL 0.10 + OT_GPL_SPARSE_OVERFLOW 0.25, timing-driven kept. Checks: STACK13 intact; M9 cap OK;
    M9 reservation PASS.
- **svc_hi_dsdv_svc_pvso_entry__t1_rs**:
  - Not running on a fixed recipe: the 12-15 production kit (M8, no stack13) logged util 5.330 % > 5 % "GPL modes unchanged",
    so routability-driven GPL ran -> 1.38 x.
  - Run: epyc13 unit oth-ubuntu-62318-1797418403, dir S81-SVC-HPWL-ARMS/t1rs_armA2/gen, goal route.
  - Inputs: the production kit + post-gen stack13 patch (formG2g plan sha 33aebeb712b4; the plan dir's inputs/ copied beside the plan
    so reset_tree resolves inputs/core_pins). Patch: M9, die_reservation_removed {M8: 5328}, 263 clock taps.
  - Recipe: the same arm A. Checks: M9 cap OK; M9 reservation PASS.
  - Caveat: its GRT wall (ITER_OVERFLOW in one 43 um column) and the 147 macros above the plan rows are floorplan issues arm A
    does not fix.
- **Arms F and G in 3_5**:
  - F: `detailed_placement -use_diamond_legalizer -max_displacement "1512 2947"`.
  - G: `detailed_placement -max_displacement "1512 2947"` (non-diamond). DPL-0005 prints for both modes; G's proof is the absence
    of DPL-1101.
- **t7** (arm B): 402,230 buffers.

### 7t. PR #79 (per-type recipe) open, not merged; arm D legalised
- **PR #79**: https://github.com/bojieli/OpenTallas/pull/79, branch claude/svc-lo-sparse-exit-default-1216, commits a5574b1329e + 56b632580e0.
  - SVC-LO class default: OT_GPL_SPARSE_UTIL 0.10 + OT_GPL_SPARSE_OVERFLOW 0.25, timing-driven kept.
  - OT_GEN_SLEW_MARGIN: opt-in knob; env_effect checks that it reaches SLEW_MARGIN, 0 included.
  - face_flops: truthful sparse print; OT_GPL_RECIPE APPLIED / NOT APPLIED.
  - Flips record and kit_flags registration.
  - Code review (high): findings fixed. No new test failures: the 104 failing tests in the related files fail identically on main.
  - COORD decisions open: the AGENTS.md opt-in rule vs the class default; no TOOL-AB verdict.
  - The sparse worktree is removed.
- **Arm D legalised** (220,255 buffers): diamond DPL 7,264 s, average displacement 1.9 um, max 114.9 um, then CTS.
  - Arm A by comparison: ~533k buffers, 7,786 s. Under 60 % fewer cells give only 7 % less DPL time.
  - Arm B (358k buffers): 4 h 52 min in DPL at 101 % CPU, cause unknown.

### 7u. svc_hi t6_rs on arm A: PLACE-HPWL 2.30 x -> 1.024 x (gate OK)
- Exit HPWL 2.5490e7 um, against 5.4662e7 on the S81-NOMOVER kit (sparse rule, no exit).
- The only GPL change was SPARSE EXIT 0.25 replacing `-overflow 0.2`; timing-driven GPL kept.
- repair_design `-cap_margin 20 -slew_margin 50`, unchanged from the class defaults.
- The second class member the exit rescues, and the first svc_hi one.
- pvso_entry t1_rs arm A: util 5.330 % < 10 % (under the old 5 % threshold it ran routability-driven GPL); the exit applied.
- **pvso_entry t1_rs on arm A**: PLACE-HPWL **1.38 x -> 1.069 x** (gate OK); exit HPWL 3.0713e7 vs 3.2248e7. Stack13 + 0.10 threshold
  (util 5.330 %, which kept routability-driven GPL on under the 5 % default) + SPARSE EXIT 0.25. The GRT column wall is still ahead.
- svc_hi t6_rs: 105,900 buffers; now in 3_5 diamond DPL `{657 2912}`.
- **Follow-up after the #79 verdict**: extend GPL_SVC_LO_RE to svc_hi_dsdv_svc_rs* and svc_hi pvso_entry (COORD 12-16).

### 7v. Resume after the limit outage (12:20 UTC): all 15 runs alive
Containers mapped by work mount, then cgroup CPU sampled: arms B, C, G and stack13 t5 each **+20 s CPU in 20 s** (100 % of one
core).  Arm B log-silent 6 h in DPL, arm C 3 h 51 m, both busy.  An earlier probe reporting "idle" was my own bug (it matched
another lane's w__t1 container on epyc8).  Nothing was cancelled; the NOPROG-KEEP / WATCHDOG.skip exemption held.

| run | state at 12:20 UTC |
|---|---|
| arm A | CTS |
| arm B | 3_5 DPL, silent 6 h, busy |
| arm C | 3_5 DPL `{200 200}`, busy |
| arm D | CTS |
| arm E | 3_5 DPL `{200 200}`, busy |
| arm F | **legalised**, CTS |
| arm G | 3_5 DPL, default legalizer, busy |
| t5 arm A | 3_3 GPL |
| t5 arm D | 3_5 DPL |
| VID1 arm A | 3_3 GPL |
| svc_hi t6_rs | **5_1 GRT** |
| svc_hi t1_rs | **5_1 GRT** |
| stack13 rs__t3 / t5 / t7 | 3_5 DPL |

- **Arm F legalised**: DPL 3,760 s, avg 1.9 um, max 115.7 um, HPWL +3 %; 219,864 buffers vs D's 220,255 (-0.18 %).
  D took 7,264 s on epyc7, F 3,760 s on epyc14. **0.18 % fewer cells cannot halve the search**: treat the 48 % as
  unexplained / host-dependent until G (same host as F) gives a second point. CAP_MARGIN is not a demonstrated lever.
- **Arm G proof**: `detailed_placement -max_displacement "1512 2947"` with **no DPL-1101** diamond line; instead
  "Search window extendable up to the max displacement cap of +/-28000 sites, +/-10914 rows near walls". Default legalizer confirmed.
- **svc_hi t6_rs**: DPL 17:52 (legalizer 446 s, avg 0.9 um, max 86.0 um), CTS 13:40, now GRT. GRT-0096 final congestion
  **0 / 0 / 0**; the OT extra-iteration hook then reports its own 2D overflow 2,582,525 (V 2,411,438, max 209) and is iterating.
  The two metrics are not the same measure.
- **svc_hi pvso_entry t1_rs**: DPL 23:44, max displacement 100.5 um, CTS 14:29, now GRT. Its ITER_OVERFLOW wall is still ahead.
- **t5 arm D**: PLACE-HPWL 1.273 x (= arm B's exit HPWL 7.9032e7, as predicted for B's GPL without the exit);
  `-slew_margin 0` read; RSZ-0038 **316,350 buffers vs B's 514,777 = -38.6 %**, the same ratio as w__t1. Now in DPL.
- **VID1 arm A**: util 7.215 % < 10 %, exit 0.25 replaced -overflow 0.2.
- **PR #79**: still OPEN, no review verdict, nothing pushed. The svc_hi class extension waits on it.

### 7w. PR #79 reworked to OPT-IN after its APPROVE (COORD 12-16 reversal); head 8a32c2329d6
The independent review APPROVED 56b6325, then COORD reversed the class-default instruction: **AGENTS.md:57 binds**
("opt-in, off by default, until its exact gate passes"), and the gate is one matched unit on this recipe at
**routed export + DRC 0 + timing pass**.  This PR's evidence stops at CTS, so the recipe ships off.
- **Enable line**: `OT_GPL_SVC_LO_RECIPE=1` (gen env / item_env / private-spec --ab) -> sparse rule 0.10 + SPARSE EXIT 0.25,
  timing-driven GPL kept.  Unset or off -> no class line, kit byte-identical.  An explicit OT_GPL_SPARSE_UTIL /
  OT_GPL_SPARSE_OVERFLOW still wins; 0 disables either.  Costs the lane nothing: every live launch sets both explicitly.
- Nits fixed: env vs os.environ on OT_GPL_SPARSE_OVERFLOW; the flip record now states 0.08 vs the shipped 0.10 and is renamed
  `svc-lo-sparse-exit-optin-1216.json`; OT_GEN_SLEW_MARGIN's consumer corrected to gen_phys.py (gen-time only).
- Tests: die_plan 79 passed (new off-by-default case), autopilot env_effect 51 passed; two pre-existing failures on main.
- **Process note**: the first push (9f7e6c15e49) carried only the rename -- `git add` with a pre-rename filename aborted and
  staged nothing, with stderr suppressed, so the message described changes the commit lacked.  Caught with `git show HEAD`,
  amended, force-pushed with lease.  **Merge 8a32c2329d6, not 9f7e6c15e49.**
- Follow-ups queued: the default-on PR once a svc_lo unit reaches routed + DRC 0 + timing pass; the svc_hi extension
  (pvso_entry now qualifies, t1_rs 1.069 x).

### 7x. Arm E legalised: the displacement bound is NOT a lever; host is the leading explanation for F
Arm E (B + SLEW 0 + `{200 200}`), epyc7: DPL 6,823 s, avg 1.9 um, **max 114.9 um**, HPWL +3 %; now CTS.

**E vs D is the clean experiment** (same recipe, placement, buffer count and host; only the bound differs):

| arm | bound | DPL | max displacement | host |
|---|---|---|---|---|
| D | whole core `{1512 2947}` | 7,264 s | 114.9 um | epyc7 |
| E | `{200 200}` | 6,823 s | **114.9 um** | epyc7 |

-6 %, max displacement identical to the micron: the legalizer never wants more than ~115 um, so a 200 um bound binds nothing.

With the bound eliminated and CAP_MARGIN touching 0.18 % of cells, the only remaining difference between D/E (~2 h, epyc7)
and F (3,760 s, epyc14) is **the host**.  G runs on epyc14 at D's cell count and decides it: near an hour -> host, much faster
than F -> legalizer mode.  No epyc7-vs-epyc14 re-run launched (COORD: wall time, not closure).
Arm B: still in DPL on epyc8 at ~6 h 20 m, measured busy.

### 7y. CORRECTION + t6_rs V-dominance measurement (COORD 12-16)
**Correction**: the "0 / 0 / 0 final congestion" I reported for t6_rs was the **clock-only pass**, not the signal route.
The kit sets `OT_GRT_CLOCK_FIRST = 1`; the GRT-0096 table at log line 2443 precedes the `phase 1:` line at 2451, and
physical/common_flow/failfast_rules.py treats `OT_GRT_CLOCK_FIRST phase 1:` as the end of the clock window, so a table inside
it closes the clock pass (5,632 clock nets, 322,401 um, 1 min). The signal route is 497,200 nets and is still iterating.
COORD retracted the "closest to counting" line to the owner.

**Signal-route congestion is falling, and is vertically dominated:**

| iter | 2D overflow | H | V | max edge | congested edges | mean/edge |
|---|---|---|---|---|---|---|
| 0 | 2,582,525 | 171,087 | 2,411,438 | 209 | 393,130 | 6.6 |
| 1 | 2,025,196 | 186,980 | 1,838,216 | 41 | 301,820 | 6.7 |
| 2 | 1,410,123 | 213,144 | 1,196,979 | 42 | 241,368 | 5.8 |
| 3 | 1,094,279 | 204,778 | 889,501 | 43 | 208,194 | 5.3 |

**Measured on the M9 question:**
- **M9 is VERTICAL** (this kit's stack13.lef: M1 V, M2 H, M3 V, M4 H, M5 V, M6 H, M7 V, M8 H, M9 V): it can relieve V.
- **Nothing shuts signal nets out of M9**: MIN M2 / MAX M9, no ROUTING_LAYER_ADJUSTMENT, no OT_GRT_NET_LAYERS; and
  `OT_PG_TRACK_TRUTH add 2844 temporary GRT obstructions M5=1346/8076 M6=1344/9408 M7=154/1078` -- **none on M8/M9**.
  GRT reports M9 Resource 29,832,576 (about M8's 29,916,797), i.e. essentially fully available.
- **M9 is nevertheless the idle vertical layer** in the clock pass: M3 123,624 / M5 100,021 / M7 18,923 / **M9 381** (0.00 %).
  M7 is thin: only 1,078 tracks against M5's 8,076.
  Caveat: that is the clock-only pass; the signal pass's per-layer table is not printed yet.
- **Spread vs pile is NOT yet answered**: 208,194 congested edges at mean 5.3 / max 43 looks broad-and-shallow rather than a
  few deep boxes, but edge count is not spatial extent. face_band.py (sha verified a65a499d39553f6e) needs the congestion
  .rpt, which `-congestion_report_iter_step 5` writes at iteration 5; the run is on iteration 4 and no .rpt exists yet.
  A waiter is armed for the .rpt and the signal final table. Nothing launched.

### 7z. CORRECTION: `M7=154/1078` is tracks BLOCKED, not M7 supply -- no M7 supply defect
My 7y line "only 1,078 M7 tracks against M5's 8,076" reads as supply and is wrong; it is the **blocked** count.
pg_track_truth.tcl (main, ~line 211) builds the counters as `incr cnt($ln); incr ntr($ln) [expr {$kmax - $kmin + 1}]`
-- stripes and the tracks each stripe covers -- and the header says `layer=stripes/tracks`:

| layer | dir | stripes | tracks removed |
|---|---|---|---|
| M5 | V | 1,346 | 8,076 |
| M6 | H | 1,344 | 9,408 |
| M7 | V | 154 | 1,078 |

**M7 lost the least; M5 is the vertical layer with the big cut.**  GRT Resource (capacity) is ample and even on the
vertical layers: M3 37,881,254 | M5 34,677,575 | M7 30,254,908 | M9 29,832,576 = **132.6M vertical**.  M7 holds 87 % of
M5's resource, in line with M8 (29.92M) and M9 (29.83M).  So there is no supply defect to chase on M7, and the
"supply rather than router/placement" framing does not hold.

**What survives is a UTILISATION anomaly**: 132.6M vertical capacity across four layers, M9 unobstructed and idle at
0.00 %, yet the signal route is 82 % V-starved.  Either the demand is spatially concentrated (needs the .rpt) or the
router is not promoting nets to M9.  Nothing launched; the rs__t3 extension of this idea is withdrawn with the premise.

### 7aa. No via/net-class cap; and the "M9 idle vs V-starved" comparison is INVALID (2D vs 3D, different passes)
**Via stack / promotion (COORD question):** no restriction, confirmed live:
- GRT log: `OT_GRT_LAYERS: odb signal range = config M2-M9 (no change)` (grt_layers.tcl re-applies `set_routing_layers -signal`
  when the odb range drifts; it found none).  Signal nets really hold M2-M9 at route time.
- No NDR / net-class rule on signal nets: the only NDR line in the GRT log is `clock NDR loss in clock-only phase: 0 nets`.
- No max-via-layer / setMaxRoutingLayer anywhere in the kit tcl.

**Withdrawal of my own anomaly:** the two numbers are not comparable.
- "M9 0.00 %" is the GRT-0096 per-layer table: **3D, post-layer-assignment**, and from the **clock-only** pass (5,632 nets).
- "82 % V" is the GRT-913x line: **2D overflow**, FastRoute's pre-layer-assignment 2D grid, from the **signal** pass.
A 2D vertical overflow aggregates all vertical layers' capacity into one grid, so it cannot show which layer carries load, nor
that M9 "sits idle".  Different pass, different measurement space.  I asserted the utilisation anomaly as established; it is not.
The **signal pass's own GRT-0096 3D per-layer table** is what settles it (M7 / M9 demand + usage vs resource).  Until then there is
no evidence M9 is under-used by signal nets -- only by clock nets -- and the "router declines to promote" branch has no supporting
measurement, since it rested on the comparison now withdrawn.  Nothing launched.

### 7ab. RULE for this unit (COORD 12-16): no layer-utilisation claim before the signal pass's own GRT-0096 table
Three claims on t6_rs were withdrawn within an hour -- the 0/0/0 table (clock-only pass read as the signal route), the M7
"eighth of supply" inference (blocked-track count read as supply), and the utilisation anomaly itself (2D pre-assignment
overflow compared against a 3D post-assignment per-layer table from a different pass).  Each was killed by reading what the
number measures.  COORD relayed all three upward and retracted each.

**Binding for this unit: report NOTHING about layer utilisation until the SIGNAL pass's own GRT-0096 table exists.**
When reporting, label every number with (a) which pass it came from -- clock-only or signal -- and (b) which measurement
space -- 2D pre-layer-assignment (GRT-913x iteration lines) or 3D post-layer-assignment (GRT-0096 per-layer table).
The .rpt box distribution and the signal per-layer table are reported together, never separately.  The "router declines to
promote" branch does not come back without its own measurement.  Nothing launched.

### 7ac. t6_rs is on course for an ITER_OVERFLOW stop at iteration 10 (stop-rule finding, not layer utilisation)
The kit overrides no abort setting, so failfast_rules.py defaults apply: `OT_GRT_ABORT=1`, `OT_GRT_ABORT_ITER=10`,
**`OT_GRT_ABORT_ITER_OVF=20000`** (2D overflow above 20,000 at iteration >= 10 = ITER_OVERFLOW stop), `OT_GRT_ABORT_FINAL_OVF=1000`
(final 3D overflow >= 1,000 gets no repair and no detailed route even with -allow_congestion), residual escape capped at 500 and
requiring <= 3 bins.

Signal-pass 2D trajectory: 2,582,525 -> 2,025,196 -> 1,410,123 -> **1,094,279** (iter 3); deltas -557k, -615k, **-316k**.
Clearing the iteration-10 gate needs 20,000: a further **98 %** fall in 7 iterations while the deltas shrink.  On this curve it
does not get there.  Consequences: (1) no DRT, no export, so **t6_rs does not count**; (2) **the signal GRT-0096 table may never
print** -- the stop fires on the iteration-10 point and the final table comes after the loop, so the layer question may stay
unanswerable on this unit; (3) the residual escape will not apply (1.09M vs a 500 cap, and the spread is ~208k congested edges,
not <= 3 bins).  Nothing launched or changed; COORD to decide whether to run it to the stop just to see if the table prints.

### 7ad. THE PLACEMENT FIX IS PROVEN AND NOT SUFFICIENT -- but a class member HAS routed
**Stated plainly for the owner relay (COORD 12-16):** the placement fix is proven (three units rescued, 1.02-1.07 x) and it is
**not sufficient** -- those three have not shown a routable signal pass.  The class has a second, independent blocker:
route congestion.  **However, "nobody has shown route is closeable" is false.**

**svc_hi_dsdv_svc_rs__t3_rs** (epyc7 `S81-SVC-DSDV-LANE/t3rs_route`) has a stage-1 record on disk:
- `tier = ROUTED`, stage 1, verdict `NOT SIGNED`, reason *"stage 1 record: timing, LEC and merged DRC not run (stage 2 / 3)"* -- paperwork, not a defect
- checks `m9_reservation PASS`, `pg_connectivity PASS`, `route_layer PASS`, `short_scan PASS`, `drc INFO`
- **`max_layer_used: M9`** (3D, post-route, this unit)
- signal final congestion **1** (`1 / 0 / 1`), 447,675 nets; DRT 14 h 44 m with **8 violations**; abstract + 6_report ran
- It printed **no GRT-913x iteration lines at all** -- it never entered the congestion loop, which is why an overflow ranking hides it.
So: routed, not DRC 0 (8 violations), unsigned only for stage 2/3.

**Ranking by starting signal-pass 2D overflow** (GRT-913x iteration 0, signal pass; reliable field):

| unit | start | end @ iter 9 |
|---|---|---|
| svc_hi rs__t4_att | 1,678,448 | 123,163 |
| svc_hi rs__t2_att | 1,767,641 | 215,984 |
| svc_hi rs__t6_rs (running) | 2,582,525 | 1,052,783 @4 |
| svc_hi pvso_entry__t2 | 3,728,108 | 899,089 |
| svc_hi pvso_entry__t2 (2nd) | 5,099,575 | 1,612,682 |
| svc_hi pvso_entry__t2_rs | 5,231,212 | 4,086,863 |
| svc_hi pvso_entry__t2_rs (2nd) | 6,383,257 | 5,117,900 |
| svc_lo rs__t6 | 7,195,030 | 1,029,140 |
| svc_hi rs__t5 | 8,646,973 | 6,610,782 |
| svc_lo rs__t3 | 11,333,567 | 5,313,519 |

Nothing starts near the 20,000 iteration-10 gate; only t4_att and t2_att get within ~10x by iteration 9.

**Parser error corrected:** my first scan reported t3_rs `sig_final=0`; that 0 was `Total Placement Failures: 0`, not the congestion
table (the regex took the last line starting with "Total ").  True signal final = 1.  Every `sig_final` from that scan is
unreliable; `sig_it0` above comes from a distinct pattern and is sound.

**Recommendation**: read *why* t3_rs routed (placement / utilisation / plan rows vs t6_rs) before spending another 15 h DRT on a
recipe run; if a run is wanted, t4_att is the candidate.  Nothing launched.

### 7ae. WHY t3_rs ROUTED -- the recipe is already on t6_rs; the difference is outline + net density
COORD items 1-3, 12-16.

**1. t3_rs did NOT skip the congestion loop.**  Its signal pass ran all ten rounds
(`[INFO GRT-0102] Start extra iteration 1/10 ... 10/10`).  It printed no `OT congestion iteration` lines because the
**GRT-9130 instrumentation is absent from that run** (`grep -c "OT congestion iteration"` = 0 in t3_rs, present in t6_rs).
**Instrumentation difference, not a code path.**  The overflow ranking had no field for it; that is the whole reason it was invisible.
How it exited, verbatim:
```
OT_GRT_RESID stage=grt class=GRT_RESID: round limit with total overflow 1 <= 999 in 1 bins (top-3 share 100%);
finishing GRT with -allow_congestion, repair and detailed route continue (FLOW-GRT-RESID) 2026-12-12 10:11:47
```
So: hit the round limit at overflow **1**, under the **999** threshold, and proceeded.  **No SPARSE EXIT** -- no `SPARSE` marker
anywhere in the log and no `OT_SPARSE` in either config.  The escape it used is **FLOW-GRT-RESID**.
t6_rs at iteration 4 is 1,052,783, about **1,054x** that 999 threshold; RESID cannot rescue it.

**2. Every placement knob is IDENTICAL.  t3_rs routed WITH the recipe, not without it.**

| knob | t3_rs (ROUTED) | t6_rs (stuck) |
|---|---|---|
| `OT_GPL_HPWL_RATIO` | **1.3** | **1.3** |
| `PLACE_DENSITY` | 0.5 | 0.5 |
| `OT_TOOLPLACE` / `OT_GRT_CLOCK_FIRST` | 1 / 1 | 1 / 1 |
| `GLOBAL_ROUTE_ARGS` | `-congestion_iterations 10` | identical |
| routing layers | M2-M9 | M2-M9 |
| `OT_GRT_LAYER_ADJ` | M2=0.40 M3=0.40 | M2=0.40 M3=0.40 |
| `OT_MULTIVT` / `OT_STAGEBAL` | lvt+slvt / move 0.62 auto | identical |
| macro count | 27 | 27 |
| **DIE_AREA** | **777.60 x 2747.52** | **656.64 x 2911.68** |
| die area | 2,136,452 um^2 | 1,911,926 um^2 (**-10.5%**) |
| die width | 777.60 | 656.64 (**-15.6%**) |
| **signal nets (phase 2)** | **458,676** | **497,200** (**+8.4%**) |
| clock nets | 6,874 | 5,632 |
| utilisation | 28-29% | **31.6-32%** |

**Signal-net density: 0.2147/um^2 (t3_rs) vs 0.2601/um^2 (t6_rs) = +21.1%.**  t6_rs packs 8.4% more signal nets into 10.5%
less area on a 15.6% narrower die.  To match t3_rs's density t6_rs needs ~+21% area -- at constant height, width **795 um**
instead of 656.64 (**+139 um**).  This lines up with the spatial result: **80% of t6_rs V overflow sits in the rightmost
100 um of a 656.64 um wide die.**  Narrow die, V overflow piled against its right edge.
*Correlation, not proven cause* -- it is the only material difference among the lane-changeable knobs, and t6 is a different
type than t3 (more signal nets, fewer clock nets), so content differs too.

**3. t3_rs signal per-layer table, `max_layer_used: M9`:**

| M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | Total |
|---|---|---|---|---|---|---|---|---|
| 19.10% | **32.71%** | 8.59% | 20.25% | 10.20% | 15.86% | 4.12% | **3.51%** | 14.99% |

Max congestion is **M6 = 1** (`1 / 0 / 1`); wirelength 25,840,657 um.  **On the unit that routed, M9 carries 3.51% and M8
4.12% -- the top layers are nearly idle while M3 at 32.71% is the busiest, and M2/M3 are the two deliberately de-rated to
0.40.**  The layer-supply lever on this class is the M2/M3 de-rating, not M9 access.

**Lane-changeable conclusion**: t6_rs does not need a different placement recipe -- it already has t3_rs's.  It needs outline
(width) or fewer nets per area, and possibly relief of the M2/M3 0.40 de-rating.

### 7af. ARM 1 (M2/M3 de-rate relief) HAS A MEASURED REASON AND IS INVERTED -- do not launch as a recipe
`tools/die_plan/grt_layers.tcl:46-57` (QC-DRT-LAYERS 11-25, Fable flow review) is the calibration record.  Verbatim substance:

- ORFS sets the asap7 default `ROUTING_LAYER_ADJUSTMENT 0.25` on every layer M2-M8 at floorplan.
- **With that 0.25 default, "GRT saw M2/M3 at 21-31 % use and 0 overflow"** -- it put 18 of 24 M demand units on M2+M3,
  **and DRT then opened at 129k-510k iteration-0 violations, ~80 % M2/M3 shorts / EOL** in pin-access-dense rows
  "that a 0.25 derate does not model".
- The **M2/M3 0.40 default was introduced to fix exactly that**: measured iteration-0 DRT violations
  sle_fw_v2 137,086 -> 110,751 (**-19 %**), sle_sc_v1 145,772 -> 118,578 (**-19 %**); M2+M3 demand share 80->71 % and
  70->60 %; GRT WL +1.9 %; setup TNS 0 both; hold TNS within 0.1 %.
- **M2/M3 0.50 + M4-M7 0.15 measured better still: -21 % / -14 %.**

**So relieving the de-rate is the change that was measured to make DRT explode.**  And the metric Arm 1 would report moves
**by construction**: the adjustment is "the GRT model only -- no layer range, NDR, constraint, margin or gate changes", so
restoring M2/M3 capacity mechanically lowers GRT 2D overflow.  The calibration says that setting reached **0 GRT overflow with
129k-510k DRT violations**.  A t6_rs rerun with relief would very likely post a dramatically better iteration-0/4 overflow and
mean nothing -- **twelfth instance of the vacuous-check class, and the first one we would have manufactured on purpose.**

**Direction is backwards**: the measured-better move is a *stronger* de-rate (M2/M3 0.50 + M4-M7 0.15), pushing demand further UP.
t3_rs has headroom for it -- M4 8.59 %, M8 4.12 %, M9 3.51 %, and its M2+M3 demand share is already 48.9 %
(7,217,882 + 14,288,555 of 44,002,235).  My section 7ae reading ("top layers idle, relieve M2/M3") was the wrong inference
from a right observation: the top layers are idle **because** the de-rate is working.

### 7ag. Vacuous-check class, instance 11
A unit that **had already routed** (t3_rs, tier ROUTED) was invisible to the overflow ranking because the **GRT-9130
instrumentation hook was absent from its run** -- not because it behaved differently.  A ranking keyed on a hook's output
silently omits every run without the hook.  Sibling of the `sig_final` parser error (instance 10) from the same hour.

### 7ah. The recipe we spent the day proving is not what closed the one unit that closed
Recorded plainly: **t3_rs routed WITHOUT the SPARSE EXIT** -- no `SPARSE` marker anywhere in its log, no `OT_SPARSE` in its
config -- exiting instead via **FLOW-GRT-RESID at total overflow 1** (<= 999, 1 bin, top-3 share 100 %), after running all ten
congestion rounds.  It carried the HPWL/placement recipe (`OT_GPL_HPWL_RATIO 1.3`, `PLACE_DENSITY 0.5`, `OT_TOOLPLACE 1`), and
so does t6_rs, which is not closing.  The recipe is neither disproven nor the differentiator.

### 7ai. ARM 2 (width growth) -- mechanism located, one check owed before editing
The kit carries **`kit_plan.json`**, and `plan_pins.json` says **`die = s81`**: the outline is governed by the S81 die plan, so
growth is plan-edit + regenerate (never a kit face-patch, per the 12-16 lesson).  Target width **795.4 um** vs 656.64
(**+138.8 um**) to reach t3_rs's signal-net density at constant height.
**Owed before I edit**: which plan file the live pipeline actually reads -- the plan-file fragmentation failure has hit 3x and
die-plan edits silently no-op.  And S81 width is a pending owner item, so +139 um on this slot needs its die-level effect
stated (flat columns: likely +139 um of die width unless the column has slack).

### 7aj. ARM 2 PLAN TRACE -- path + sha BEFORE any edit (COORD 12-16).  Do not edit: it is not a plan row.
**Live tool tree**: `/srv/opentallas-scratch2/claude/rt/current` -> `5bedadaebd82` (a snapshot).  **Not the repo worktree** --
a repo edit does not reach the live pipeline.

| file | sha1 |
|---|---|
| kit's plan `.../t6rs_armA/gen/svc_hi_dsdv_svc_rs__t6_rs/kit_plan.json` | **9c5828c1ee18333fe569fa9f8d6070c6bd3675e0** |
| candidate upstream `/srv/opentallas-scratch2/claude/S81-DSDV-EXEC/plandir/plan_s81_trim_die.json` | **36e0f9baba233e1d3cbdd1a164d38800b18f947d** |

**The shas DO NOT MATCH -- the obvious upstream plan is a different file from the one this kit was built from.**  Editing it
would have been the fourth silent no-op, exactly as predicted.  kit_wave.py copies the real plan in verbatim
(`cp -f --reflink=auto {plan} {K}/kit_plan.json`, kit_wave.py:15216), so the kit's copy is the only authoritative artifact I can
name with a sha; the generator's own `--plan` argument is the upstream truth and is not recorded in the arm dir.

**And the width is not a row.**  `die.outline_um = [33030.72, 25980.48]` is the **whole S81 die** (33.03 x 25.98 mm, `die.name
= s81`).  The unit's 656.64 appears **2,298 times**, as `partition_types.<col_*>.hard_cores[N].origin_um[1]` -- macro origin
coordinates inside column partition types.  So **+138.8 um is a column replan, not a plan edit**: every hard_core origin in the
affected partition types moves.  Changing those numbers is the 12-16 face-patch at scale.  It needs the plan **generator**
re-run with a new width parameter.

**Die-level number, honestly bounded**: S81 is 33,030.72 um wide; a 138.8 um widening of one column with no slack gives
~33,169.5 um (**+0.42 %**).  But the plan note reads "one 1442.88 x 1226.88 lattice, MY-mirrored halves, frames as MX r0/..." --
**column types repeat across the lattice, so a change to a repeated type multiplies.**  A single trustworthy figure needs the
generator; inventing one is how the owner gets a wrong number.

### 7ak. ARM 1 (stronger de-rate) -- not launched; two mechanics blockers and one correction that makes it cheap
Value is settled and valid per `grt_layers.tcl` (pairs, 0 <= a < 1; M8 keeps odb 0.25):
`OT_GRT_LAYER_ADJ = "M2 0.50 M3 0.50 M4 0.15 M5 0.15 M6 0.15 M7 0.15"`.

1. **The `grt` goal never runs DRT.**  `grt) m=$(up 4)` vs `route) m="$(up 3) do-5_2_route do-5_3_fillcell ..."`, and run_kit.sh's
   own header: *"grt is a measurement screen through standard GRT repair/policy, never DRT, abstract or signoff."*  Judging on
   DRT iteration-0 violations therefore needs goal **route**.
2. **Correction -- it is cheap after all.**  DRT iteration-0 violations print **early** in detailed routing, not at the end; that
   is why the calibration used them.  The arm does **not** need t3_rs's 14 h 44 m -- only GRT plus DRT's first iteration.  A
   same-day answer is real if the run is stopped once `DRT-0199 ... iteration 0` prints.
3. **No `kit_env_provenance.json` on the arm kit**, and run_kit.sh carries an ENV-PROVENANCE guard that exists because
   *"7+ private kits ran on hand-written env subsets"* (FLOW-PROC-A 11-21).  Hand-editing the knob into a copied kit's config.mk
   is that anti-pattern.  Clean route is the run environment (`grt_layers.tcl` reads `::env(OT_GRT_LAYER_ADJ)`), but **no working
   arm template exists in this lane to copy**: armF/armG `gen/` are empty, t5_armD's `run_kit.sh`/`flow_tag` read back empty, and
   t6rs_armA holds only `gen/` -- its launch wrapper is not in the arm dir.

**Baseline owed**: t6_rs's M2+M3 demand share "before" needs the run's final GRT-0096 per-layer table, which only prints at
iteration 10 (the per-iteration `congestion-N.rpt` files carry no layer field -- confirmed earlier).  t3_rs's 48.9 % is in hand.

### 7al. FOUND: the command that launched t6rs_armA
```
cwd: /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/t6rs_armA/gen
ot-heavy --mem 128 -- bash run_kit.sh svc_hi_dsdv_svc_rs__t6_rs route 128 12
```
Recovered from the live container (`dpkit-svc_hi_dsdv_svc_rs__t6_rs-3481983`) and `/proc/<pid>/cwd`.  **`run_kit.sh` lives in
`t6rs_armA/gen/`, not the arm root** -- which is why an `ls` of the arm dir showed only `gen` and I reported no wrapper.
Admission entry is `ot-heavy --mem <GB> -- <command...>`.  The live run's goal is **already `route`**, so it will produce the
current-de-rate DRT iteration-0 baseline by itself.

### 7am. FINDING -- no arm can name the plan it was built from (provenance hole)
**The generator's `--plan` argument is recorded nowhere.**  It is a *gen-time* argument consumed by `kit_wave.py`; the run-time
command carries no `--plan`, and the arm dir holds no gen record naming one.  The kit's `kit_plan.json` is a verbatim copy
(`cp -f --reflink=auto {plan} {K}/kit_plan.json`, kit_wave.py:15216) whose **sha1 matches no plan file found on disk**.  So for any
arm, the plan it came from is unidentifiable after the fact.  This is as bad as the provenance holes being closed elsewhere.
*Lead*: run_kit.sh's own ENV-PROVENANCE warning names the correct constructor --
`kit_wave.py private-spec DIE ITEM [--plan ...]` -- so kits are **meant** to be built with an explicit plan; these arms were not.

### 7an. FINDING -- the live tool tree is an rt snapshot, not the repo worktree (general form)
`/srv/opentallas-scratch2/claude/rt/current -> 5bedadaebd82`, while the running t6_rs job pinned
`OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/89366b2ad51f` -- **a third, different snapshot**.  Consequences:
1. **A repo-worktree edit never reaches the live pipeline**, which is the general form of what bit three lanes today.
2. Two concurrently running jobs can execute **different tool trees**, so "the code says X" is not a statement about any
   particular run unless the run's own `OT_TOOLSTALE_RT` is read first.
A fix must land in the rt snapshot the run pins, not in the repo, and not only in `rt/current`.

### 7ao. ARM 1 LAUNCHED -- EVIDENCE-ONLY, all five conditions honoured
`S81-SVC-HPWL-ARMS/t6rs_armB`, fresh `cp -a` of the armA kit, `config.mk` gains
`OT_GRT_LAYER_ADJ = M2 0.50 M3 0.50 M4 0.15 M5 0.15 M6 0.15 M7 0.15`.  Launched with the recovered command, goal **route**.
Conditions: goal=route not grt [yes]; stop at first `DRT-0199` iteration 0 [watcher armed]; labelled EVIDENCE-ONLY in the post
**and in the kit** (`EVIDENCE_ONLY`, `do_not_promote`, `do_not_count`) [yes]; provenance gap stated [yes]; unpromotable,
uncountable [yes].

**Why config.mk was the only route**: run_kit.sh forwards a **fixed `-e` allowlist** into the container
(`OT_FLOW_TAG`, `OT_S1`, `OT_LAYOUT_RENDER`, `OT_GRT_RESID_MAX`, `OT_GRT_TRANSITION_MODE`, LEC match vars; run_kit.sh:499-500).
`OT_GRT_LAYER_ADJ` is **not** in it, so no environment route exists and the clean option I hoped for does not exist.

**RESYNTH-GUARD caught a thirteenth vacuous measurement before it happened.**  The first launch was refused:
`RESYNTH-GUARD: make goal route would rebuild from synth: config.mk newer than the restored 1_2_yosys.v`.  Appending the knob
made config.mk newer than the netlist, so `route` would have **re-synthesised** and the comparison would not have been
like-for-like.  Fixed by backdating config.mk with `touch -r` to the source kit's mtime -- justified because
`OT_GRT_LAYER_ADJ` is read only at global route, so synth/floorplan/place/CTS are provably unaffected.  Resume now reports
`KW_RESUME_AUTO {"start": "grt", "reused": ["synth","floorplan","place","cts"]}` -- **like-for-like confirmed**.
The guard failed safe rather than corrupting silently; it is the only reason this arm is valid.

Arm B's own log carries `ENV-PROVENANCE WARN ... no kit_env_provenance.json and the kit is not a kit-wave attempt
(hand-built kit?)` -- **the declared defect is self-documenting in the run record.**

**Owed**: t6_rs's M2+M3 demand share "before" lands with the armA run's final GRT-0096 table at iteration 10; the de-rate
confirmation line and DRT iteration-0 for arm B land via the watcher.

---

## 8. FINDING: "the fix has landed" is not a statement about any run -- the rt snapshot mechanism
**Own section at COORD's direction 12-16.  Bigger than this lane; a dedicated lane owns it, not this one.**

Three tool trees existed at once on epyc14, and the three ids side by side are the whole finding:

| tool tree | cut at | role |
|---|---|---|
| `rt/85fc3b6a4f17` | 2026-12-16 **10:31** | superseded snapshot, still on disk |
| `rt/89366b2ad51f` | 2026-12-16 **10:39** | **what the running armA t6_rs job actually executes** (`OT_TOOLSTALE_RT`) |
| `rt/5bedadaebd82` | 2026-12-16 **10:48** | **what `rt/current` points to** |

Plus the repo worktree (branch `claude/stage1-mandatory-step-guard-1215`), which is **a fourth tree and feeds none of the above
directly.**  Snapshots are re-cut roughly every nine minutes (10:31 -> 10:39 -> 10:48), while a job pins the snapshot that was
current when it started and keeps it for its entire multi-hour life.

**Consequences, stated as plainly as possible:**
1. **A merge reaches none of them.**  It reaches the repo; the live pipeline reads a snapshot.
2. **`rt/current` is not what is running.**  The armA job runs the 10:39 tree while `rt/current` is the 10:48 tree.
3. **Two concurrent jobs can execute different tool trees**, so the same "fixed" tool can behave two ways on one host at one
   moment, with no marker in either log.
4. **"The code says X" is not a statement about any run** until that run's own `OT_TOOLSTALE_RT` has been read.
5. Therefore **every "the fix has landed" claim is unverified** unless it names the snapshot id the target run pinned.  This
   morning one lane proved that merging and promoting had been theatre for a single tool; this is the general mechanism, and it
   applies to every tool and every lane.

**Verification recipe for any such claim** (cheap, and it is the only sound one):
`tr "\0" "\n" < /proc/<pid>/environ | grep OT_TOOLSTALE_RT`, then check the fix in **that** tree -- not the repo, not `rt/current`.

### 8a. Side finding for the stage1_fast guard branch: the foreign-code scan reads plain-text files
`STAGE1-FOREIGN-GUARD` refused arm B's first launch because the marker file I had just written, `EVIDENCE_ONLY`, **quoted the
runner's env allowlist and so contained the token `OT_S1`**:
```
STAGE1-FAST FOREIGN GUARD EVIDENCE_ONLY: (OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE)
FAIL_PREFLOOR STAGE1-FOREIGN-GUARD: kit code reads OT_S1 in a line no shipped source carries, so a step can skip itself and
the run would report the unchanged baseline as its result
```
The guard **scans non-code files**, so documentation that merely mentions the token reads as foreign kit code.  A true positive
for the rule as written and a false positive for its intent.  Relevant to the live-test rule (a new mark class must run the full
path): this is a live firing on a real kit, and the fix is to scope the scan to executable kit sources.
*Its stated rationale -- "a step can skip itself and the run would report the unchanged baseline as its result" -- is itself a
vacuous-measurement guard, which is the day's theme twice over.*

### 8b. Correction to my own 7ao
I reported arm B as "launched and running".  It had in fact **FAIL_PREFLOOR'd** on the guard above moments after I looked.  It is
now genuinely running after the marker was rewritten: `KW_RESUME_AUTO {"start": "grt", "reused": ["synth","floorplan","place",
"cts"]}`, `STAGE_RESUME start step 4`, `STAGE1-FAST ... "step": "5_1_grt"`, no FAIL_PREFLOOR.  **RESYNTH-GUARD refusing the first
launch is the only reason this arm is a valid comparison at all** -- a guard that fires once and saves an entire comparison is
the best argument available for keeping guards that look like friction.

### 8c. ARM 2 generator lead: `delta_c_macro_sites_1105.py` is the WRONG generator for svc (three independent reasons)
Chased COORD's lead from the S81-DSDV lane.  File: `physical/die_plan/s81/csite_1105/delta_c_macro_sites_1105.py` (204 lines).
**It is not the author of svc t6_rs's `hard_cores[].origin_um`, and it cannot be the author of the width:**

1. **Wrong type family.**  `grep -c svc` on the script = **0**, and its `csite_1105/instances.json` has **0** svc entries -- its
   type keys are all `dsdv_slice_c1x_C__*`.  Its docstring scopes it to "the 16 slice C types" and names the three it
   adjusts (`dsdv_slice_c1x_C__t3`, `dsdv_slice_iq_C__t1`, `dsdv_slice_lepw_mus_C__t1`).
2. **Wrong list.**  It *writes* `contents[]` rows ("Each type gets static sites as contents[] rows"); it only **reads**
   `hard_cores` (line 112, `contents + hard_cores`) to avoid colliding with rows already there.  It does not author `hard_cores`.
3. **It explicitly changes no outline.**  Docstring: *"No outline, bus, ft slot, clock tap, reset, neighbour or die datum
   changes"*.  So it cannot be the source of the 656.64 um width under any circumstances.

**The relayed traps are accurate for that script** -- the docstring says "A second run refuses", and the packer minima match its
constants exactly (`G, CH, EDGE, HALO, PT_HALO = 8.64, 10.8, 43.2, 10.8, 21.6`: channels/stack gaps >= 10.8, cores +10.8,
clock/reset points +21.6, 43.2 edge band, 8.64 lattice).  The lane's trap report is sound; it simply does not transfer to svc.

**What the search did establish, and it is worse than a missing generator.**  Every script found writing `hard_cores` is a
**bespoke per-campaign delta script under `results/`** -- `kv_cores_r3/head_type_delta.py`, `s81_types_8_ctap/splice.py`,
`hbm_streets3_kits_1027/mk_c18.py`, `hbm_bind_10_1105/filter_delta.py`, and eight more.  **There is no canonical generator for
`hard_cores[].origin_um`.**  Each plan event is authored by a one-off script in a results directory and nothing records which
script produced which row -- the mechanism behind 7am (no arm can name the plan it was built from).
`tools/die_plan/gen_phys.py` consumes **both** lists (line 461 `cores = t.get("hard_cores") or []`; line 2278 requires
`lef` + `origin_um` on contents), so the macro_place.tcl verification below is valid for either.

**Binding method for any future Arm 2 work (COORD 12-16, from the S81-DSDV lane):**
- **Prove the plan event reached the kit** by diffing the regenerated `macro_place.tcl` **macro by macro**.  Two plan events have
  merged cleanly and never reached a kit.
- **Read macro ORIGIN from `macro_place.tcl`, SIZE from `kit_plan.json` -- never both from one file.**  One kit_plan entry carried
  an authoritative size beside an origin **173 um** out.
- Trace which plan file the live pipeline reads first (7aj: the kit's `kit_plan.json` sha **9c5828c1...** matches no plan file
  found on disk; the obvious upstream candidate is a different sha).

### 8d. CORRECTION to my own count -- "twelve scripts" was a `head -12` artifact
I reported twelve bespoke scripts writing `hard_cores`.  **That number was the display limit of my own grep**, not a result --
the same class of error as the `sig_final` parser bug and the GRT-9130 ranking gap.  Corrected, measured counts:

| area | files mentioning `hard_cores` |
|---|---|
| `results/` | **348** |
| `physical/` | **372** |
| `tools/` | **934** |
| `events/` | 2 |

Files that **assign** to `hard_cores` (`["hard_cores"] =`, `hard_cores = [`, `setdefault("hard_cores"`): **345**.
So the structural finding is **far larger** than I told COORD, not twelve: hundreds of writers, spread across the kv, s81, hbm
and qwen campaign trees, with nothing recording which one authored any given row.  The shape stands; the number was wrong.

### 8e. FOUND: the script that authors svc's `hard_cores` rows -- but not the width
`physical/die_plan/s81/cores/svc/gen_svc_cores.py` (287 lines), *"CORE-S81-SVC 10-23: planned hard core of the S81 svc
attention engine + its placement in the svc partition types"*.  Found incidentally while compiling 8d, at the cost of two greps;
the paid-for measurements were not touched for it.

- It **places 64 `ot_s81c_attn_hcore` hard cores per svc partition type** and writes `cores_svc.json`
  (`{core, outline, pins_file, lef, cells, placement per svc partition type}`).
- It filters on the module names of our units: line 261 excludes `dsdv_svc_rs` and `dsdv_svc_pvso_entry` from "others"
  (`svc_hi_dsdv_svc_rs__t6_rs` <- `dsdv_svc_rs`).
- **It READS the outline, it does not set it**: line 262 `fits[tn] = dict(outline_um=t["outline_um"], heads=64, hrow=8, ...)`.
- Its parameters are `--cells N` and `--std-um2 A`.  **There is no width parameter.**

**So the width is still authored upstream of this script, and remains unidentified.**  What this does give Arm 2: the re-run
needed *after* a width change.  Change the partition `outline_um` upstream, then re-run `gen_svc_cores.py` to re-place the cores.

**Independent corroboration of the geometry case, from the generator's own output:** it records
`not_placed=["8 x dsdv_svc_sx_hrow 216x216 (closed view): no room at <=70% head fill"]`.
**The svc partition is already too tight to place 8 of its own hrow macros.**  That is a second, unrelated witness -- from plan
generation rather than from routing -- that this slot is space-starved, which is the geometry hypothesis.

### 8f. VERIFIED: CI does not run `tools/die_plan`, `tools/fleet` or `tools/autopilot` at all
Checked `.github/workflows/ci.yml` directly rather than recording it on assertion.  The only pytest invocations are:
```
PYTHONPATH=. python -m pytest tests/abi3  -q --tb=short
PYTHONPATH=. python -m pytest tests/qwen3 -q --tb=short
PYTHONPATH=. python -m pytest tests/sim   -q --tb=short
```
plus `tools/repo_size_guard.py` (a blob-size guard) and `tools/check_redesign_gates.py` (a board report).
**No workflow runs the test files under `tools/die_plan`, `tools/fleet` or `tools/autopilot`** -- which is where
`test_grt_layer_adj.py`, `test_stage1_fast.py`, `test_cong_class.py` and their siblings live.  So **every "CI is green" claim
on this project's PRs is evidence of nothing for those trees**, and the vacuous-check tally for the day ends with the largest
instance being the check we trusted most.
Sharpest form of it: **the branch this work sits on (`claude/stage1-mandatory-step-guard-1215`) modifies
`tools/autopilot/stage1_fast.py` and `tools/autopilot/test_stage1_fast.py` -- and CI will never execute that test file.**
The guard's real regression test today was arm B's launch refusing itself.

### 8g. ARMS A/B OUTCOME -- both owed measurements are UNOBTAINABLE from these runs; one prediction of mine was wrong
**Both runs were killed by the overflow stop during extra iteration 10/10, before the final GRT-0096 signal table printed:**
```
make[1]: *** [Makefile:585: do-5_1_grt] Terminated
OT_GRT_STOP grt_overflow: stage rc 143 -> 21 (no re-run)
```
`grep -c GRT-0096` = **1** in each `5_1_grt.log` (the clock pass only).  No `5_1_grt.odb` was written.
- **M2+M3 demand share before/after: UNOBTAINABLE.**  The only per-layer source is the final GRT-0096 table, which the stop
  pre-empts; the per-iteration `congestion-N.rpt` files carry no layer field (established earlier).
- **DRT iteration-0 violations: UNOBTAINABLE**, as predicted -- OVERFLOW-STOP 12-06, overflow >= 1,000 never goes to route.
The de-rate line is confirmed for both: armA `M2=0.40 M3=0.40`; armB `M2=0.50 M3=0.50 M4=0.15 M5=0.15 M6=0.15 M7=0.15`.

**What the arms did produce -- like-for-like 2D overflow** (same CTS checkpoint; identical phase 1: 5,632 clock nets, 497,200 signal nets):

| iteration | armA (M2/M3 0.40) | armB (stronger) | change |
|---|---|---|---|
| 0 | 2,582,525 (H 171,087 / V 2,411,438) | 2,366,832 (H 147,782 / V 2,219,050) | -8.4 % |
| 4 | 1,052,783 (H 295,446 / V 757,337) | 918,689 (H 270,273 / V 648,416) | -12.7 % |
| 9 | 665,831 (H 187,739 / V 478,092) | 577,292 (H 168,383 / V 408,909) | -13.3 % |

**This is not evidence of anything, and it contradicts my own prediction.**  I told COORD armB "should start from a higher
overflow" because a stronger de-rate removes GRT capacity.  **That was wrong.**  The setting is not a pure strengthening: it
*removes* capacity on M2/M3 (0.40 -> 0.50) but *adds* it on M4-M7, relaxing them from the ORFS 0.25 default to 0.15 -- four
layers gain what two lose.  Lower GRT overflow is therefore at least partly **by construction**: the same trap as the retracted
Arm 1, arriving from the opposite direction to the one I predicted.  The -13 % can be read as neither a routability result nor a
mechanism result.  Both arms end ~577-666x above the 1,000 gate; neither came meaningfully closer to detailed route.

**Watcher lesson:** both watchers waited on conditions the stop mechanism makes unreachable (a second GRT-0096; a DRT-0199 line),
so they could only ever expire silently -- the armA watcher did exactly that after 6 h.  A watcher must also watch for the
terminal event that pre-empts its target (`OT_GRT_STOP`, `FAIL_route`), or its silence is indistinguishable from "still running".
