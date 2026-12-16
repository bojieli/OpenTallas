# KV-DIE-TAPREACH (lane post)

## 2026-12-16 KV-DIE-TAPREACH takes `KV-DIE-TAP-LEG-REACH` (die_rows.tsv line 15, BLOCKERS.tsv line 4). MEASURED AND PLANNED, NOTHING LAUNCHED, NOTHING STOPPED, NOTHING DELETED.

Read-only throughout. Scripts in my own lane folder `/srv/opentallas-scratch2/claude/KV-DIE-TAPREACH/` on epyc14 and epyc10
(`tap_shape.py` sha256 a7ecc251bd6f7e3dbcb8517cbc8d2eb38b7dca7913af29c3d48ee4d086b20692, `tap_cause.py`); both assert non-zero
inputs per section and print every input size, and FAIL (exit 2) on an empty or unreadable input. No plan file was copied,
edited or staged (no plan change is proposed below, so no per-lane plan copy was needed). The cited evidence directory
`epyc14:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/kvdie/proto` was read only; it is untouched.
Repo tree measured in: worktree `review-pr3`, HEAD a6dea6fb2cfa5c6cc41ec023b0749bf9089bd508 -- NOT `rt/current` and not any
job's `OT_TOOLSTALE_RT` snapshot, so nothing here reaches a running job. The kits were built from the job-pinned snapshot
`/srv/opentallas-scratch2/claude/rt/f25a1116dc9b/tools/die_plan` (named in kit.sh), not from my tree.

### HEADLINE: the row's numbers reproduce exactly, and the fix already exists and already ran, on the same plan, 12-13.

The row cites ONE of FOUR die-clock arms built on plan f9 (sha256 70402f4b...) on 2026-12-13. Three of the four already have
ZERO tap legs over 405 um. The row cites the only arm built without the reach gate armed.

| arm | host | leaf/rep um | reach gate | tap legs > 405 | worst leg um | clock cells | levels | build |
|---|---|---|---|---|---|---|---|---|
| `proto` (the row) | epyc14 | 600 / 250 | none | **2,599** of 24,269 | **674.4** | 9,806 | 11 | 389 s, completed |
| `adaptive` | epyc14 | 600 / 205 | `--rep-actual-max 405` | **0** (66 drivers rehomed, unfixed 0) | n/a | 18,312 | 13 | FAILED the gate on ONE cell edge at 408.834 um |
| `timed_kit` | epyc10 | 600 / 205 + 464 paired pads | none | **0** | **398.0** | 19,012 | 13 | clock+grt only, no kit.json |
| `short` | epyc14 | 250 / 160 | `--rep-actual-max 405` | **0** | **376.9** | 71,040 | 14 | 350 s, verdict PASS |

All EXTRACTED. Commands and raw output below.

---

### (1) IS IT STILL TRUE, AND ON WHAT?

TRUE, and it reproduces exactly on the cited kit. My independent recount from
`epyc14:.../r8/kvdie/proto/clock/tree.json` (4,099,534 bytes, 24,269 taps / 9,806 sites / 4,063 nodes / 4,063 node_buf,
all printed and non-zero):

```
== DISTRIBUTION (um, Manhattan leaf-driver site -> tap pin) ==
n=24269 min=1.1 p25=174.9 p50=257.2 p75=338.1 p90=409.9 p95=446.0 p99=507.1 max=674.4 mean=258.3
  over  405 um:   2599  (10.71%)
```
and `tree.json` meta, verbatim: `"reach_um": 405.0, "worst_edge_um": 674.412, "edges_over": 2604,
"edge_ends_over_before": 2611, "over_edge_cells_relaxed": 0`; `leaf_um 600.0, rep_um 250.0`; `leg_spans.json`
`{"rep_um": 250.0, "legs_over_rep": 283, "worst": [{"node": 4045, "span_um": 436.0}, ...]}`. 2,599 tap legs + 6 tree edges
over 405 reconciles with the kit's own 2,604/2,611. EXTRACTED, confirmed.

**IS THERE A NEWER KV DIE KIT? NO ONE WAS FOUND, and three of the four arms above are NEWER than the cited one but still
12-13.** Named searches, with their holes:

- Scan S1, `find /srv /home/ubuntu -maxdepth 12 -type f -path "*/clock/tree.json" -mtime -4 -printf ...` (window: files
  modified since 2026-12-12), run per host:
  - **epyc14 COMPLETE**, 4 hits: s81die/.../s81q6c 12-13 04:26, **kvdie/proto 12-13 05:57**, **kvdie/short 12-13 06:05**,
    s81die/A 12-13 23:26.
  - **epyc7 COMPLETE, 0 hits. epyc9 COMPLETE, 0 hits. intel2 COMPLETE, 0 hits.**
  - **epyc13 COMPLETE**, 1 hit, HEAD not KV: `DIE-S1-OTHERS/start259/T4/kit/clock/tree.json` 12-14 11:31.
  - **intel3 COMPLETE, 0 hits** -- and NON-VACUOUS: `df` 468 G / 31 G used, `/srv` holds >= 200,000 files at maxdepth 12
    (count capped by my own `head`), 28 directories named `clock`, newest file 12-16 14:43 (MERGED-DRC). So this is 0 hits,
    not 0 files.
  - **epyc8 COMPLETE on the second attempt**, 1 hit, S81 not KV: `DIE-S81-KV/s81q6c/kit/clock/tree.json` 12-13 04:26.
    (First attempt TIMED OUT at 170 s -- reported as a hole, then re-run to completion at 1,500 s.)
  - **epyc10 COMPLETE on the second attempt**, 45 hits: **`CODEX-VISUAL-1212/r8/kvdie/timed_kit/clock/tree.json` 12-13 06:27**
    plus 44 pytest fixtures of 29-1,204 bytes under `.push-tmp/ot-full-suite-*`. (First attempt TERMINATED at 580 s -- a hole,
    then re-run to completion at 1,500 s. This is the same epyc10 hole DIE-CLKSITE reported at 300 s; it is now closed.)
- Scan S1 had a PATTERN HOLE I then closed: `*/clock/tree.json` misses a tree written to another directory name. Widened scan
  `find ... -name "tree.json" -mtime -4` on epyc14 COMPLETE found one more: `kvdie/s13/clk/tree.json` 12-13 11:23, which is a
  byte-identical COPY of the proto tree (both sha256 `f3d98207b0fae170172f57082b39e39b17b905c26545ae75f0a90e1f859f7ab6`).
  The widened pattern was NOT re-run on epyc7/8/9/10/13/intel2/intel3 -- **that is the remaining hole in this absence claim.**
- In-flight census, `ps -eo args | grep -E "die_trial|kvdie|mk_combo_kv"` on all eight hosts: **no KV die kit build is
  running anywhere.** The three matches are not KV die kits: epyc9 `chain.sh st41-kvdie ot_s81sl_leaf__t41` (an S81 leaf unit,
  misleading name), intel2 `ot-fleet-hold --lane fablekvdie` and `rearm_d.sh` (23 days old).

**So: the finding rests on a 12-13 kit marked DO_NOT_COUNT, and the "13 KV rebuilds mid-launch 12-16" in the row are BLOCK
rebuilds, not die kits -- no current KV *die* kit exists to re-measure on.** I did not re-measure on a current KV die kit
because there is none; measuring one would mean building one, which is a launch.

Two further facts about the cited kit that bear on how much weight it can carry, both EXTRACTED:
- `proto/clock/` contains only `ctree.tcl`, `ctree.v`, `leg_spans.json`, `make_tracks.tcl`, `tree.json`. There is **no
  `ctree_TT.log`, no `ctree_FF.log`, no `arr_*.txt`**: `run_clock.sh` was generated but never run. The 2,599 is **pure
  geometry from a tree that was never timed and never routed.** No slew, no insertion delay, no skew was measured on it.
- `proto/DO_NOT_COUNT` reads, verbatim: `Codex private canary, never export`.

### (2) WHERE IS 405 um FROM? -- A CONVENTION, SOURCED, AND DELIBERATELY SET BELOW THE MEASURED REACH.

Not a physical reach limit and not a timing-derived budget. Quoting the code:

`tools/die_plan/reach.py:38`
```python
OWNER_LOCAL_PLAN_UM = 405.0          # owner 10-17: plan 405 um local hops (first closure trials)
REP_UM = 450.0                       # owner 10-22/23: repeaters every <= 450 um (600 breaks the 320-ps slew limit)
MARGIN = 0.9                         # COORD 10-23 (c): hop > 90% of the layer reach is a G0C ERROR
MEASURED = {"M4": 452.5, "M5": 452.5, "M6": 452.5, "M7": 452.5, "M8": 1001.2, "M9": 1012.8}
```
and the same file's docstring: *"Owner rules that bound it (memory 10-16/10-17/10-22): plan 405 um for LOCAL partition-layer
hops (the M4-M7 row is min(measured, 405)); repeaters every <= 450 um (slew 320 ps)."*
`tools/die_safety/gen_check.py:8` carries it as `W1 hop_over ... longer than the planning reach (405 um, owner DIE FLOORPLAN
RULE 10-20 21:40)`, `REACH_UM = 405.0`. `tools/diecomp/compile.py:35` has `rep_um=450.0, reach_margin=0.9` -- i.e. 450 x 0.9 = 405.

Owner source, verbatim (memory `reach-405-repeaters-1016`, OWNER 10-17 ~00:10):
> "Keep the 405 um planning hop for the first closure trials. Measured repeated reach (H-REACH, M4/M5, TT 833) is 600-750 um;
> the worst class is rly_66_SW at 600. After the first DV die closes, re-plan at ~500 um per class from measured link slack."

METHODOLOGY 12.1e, line 266-267 on the hub: *"Reach: plan 405 um per registered hop on EVERY layer (M8/M9 included; the
measured 1001/1013 um M8/M9 figures are not used for planning). Repeaters <= 450 um. A die-top net on M8/M9 drops to a
partition repeater bay at least every 405 um."*

So 405 is sourceable and binding as a PLANNING number, on every layer, by the owner's own choice to plan under the measured
figure. Three things follow, and they matter for how this row should be priced:
1. **The measured reach is 600-750 um (owner 10-17) and the table's own M8/M9 measurement is 1001.2 / 1012.8 um.** A KV tap
   leg is built as an L on M8 then M9 (`die_trial.py:4945`: `# leaf -> tap last-mile legs (L: horizontal on M8, then
   vertical on M9)`). The worst leg, 674.4 um, is over the 405 planning number and **inside** every measured number.
2. **The physically-backed sibling limit is repeater spacing <= 450-500 um from the 320-ps slew limit**, not 405
   (memory `owner-repeater-600um-1022`, CORRECTION 10-23 00:10: *"600 um gives 340-430 ps edges, over the 320-ps slew limit
   ... The legal max is about 450-500 um, and 200-300 um is the delay optimum ... Never set a spacing without checking the
   slew limit."*). Against 450 the count is **1,125 legs, 4.64%**, not 2,599; against 500 it is **287**; against the kit's own
   600 um leaf bound it is **41**. All EXTRACTED from the same tree.
3. **405 is not what gates clock sign-off.** The binding clock gate is AGENTS.md's owner decision 5 of 10-24 -- related
   launch/capture flop-pair skew with CPPR credit <= 80 ps at TT and FF -- and memory `clock-rule-boundary-match-1017`
   (*"Absolute insertion <=300 ps and the >15k sinks per root cap are guidance, not FAILs"*). There is a standing lesson
   against exactly the move of promoting a clock geometry number to a FAIL: memory `topdown-clock-rule-overreach-1023`,
   *"I made tap insertion <=290 ps / sink cap HARD FAILs in TOPDOWN R4, contradicting the owner boundary-match clock rule;
   cost ~half a day of CP1/A0/KV churn."*

Where 405 IS a hard gate: `die_trial.py` line ~5087 raises `ValueError: OT_CLOCK_ACTUAL_REACH <n> edges over <max> um` when
`--rep-actual-max` is passed. The `proto` run did not pass it, so nothing failed and the kit completed with 2,604 over-reach
edges recorded in its own metadata. Nothing downstream reads `meta.bay_legal.edges_over`: grep over `tools/` and `physical/`
finds it written at `die_trial.py:5054` and read nowhere.

### (3) WHAT IS THE SHAPE OF THE 2,599? -- A TAIL, UNIFORMLY SPREAD, ONE GEOMETRIC CAUSE. NOT CLUSTERED.

Your reading of median 257 vs max 674 is right. 405 sits almost exactly at the 90th percentile (p90 = 409.9), so "2,599 over
405" IS "the top decile of a smooth unimodal distribution". The histogram has a single mode at 250-299 and decays:

```
   250- 299    3949  ######################################################################
   300- 349    3451  #############################################################
   350- 399    2519  ############################################
   400- 449    1680  #############################
   450- 499     838  ##############
   500- 549     163  ##
   550- 599      83  #
   600- 649      34
   650- 699       7
```

Spread, on every axis I measured:
- **146 of 175 partitions** have at least one. The 29 with none are all `phy_*` (8-10 taps each). The worst partition,
  `pv_N_0`, has 60 of 274 (21.9%); the top-25 share runs 10.5%-22.9% -- no partition is an outlier.
- **1,158 of 2,025 leaf nodes** drive at least one. Per-node counts: 537 nodes have exactly 1, 302 have 2, and the worst
  single node has 21.
- **131 of 139 occupied 2 mm x 2 mm die bins** contain at least one, over the whole 19,077 x 27,043 um die. The densest bin
  (x8-10, y24-26) is 76/327 = 23%; the quietest occupied bins are ~5%. There is no hot region, no single repeater row, no bay.
- **Shared cause, and it is geometric and uniform: the 600 um leaf box.** All 2,599 over-405 taps are INSIDE their own leaf
  node's region bbox (`over-405 taps OUTSIDE their leaf node's region bbox: 0 of 2599`), and essentially every one of those
  boxes is the same 596.2 x 422.5 um leaf-bisection box. `die_trial.py:3911` states the intended invariant: *"taps hang from
  their leaf (leaf->tap last-mile leg <= leaf_um)"* -- with `leaf_um = 600`, legs over 405 are what the chosen parameter
  produces by construction, and only **41 legs (0.17%)** break the tool's own stated 600 um invariant.
- Decomposition (`tap_cause.py`, re-measuring each leg from the node's own `req_xy` ideal H-tree point):
  ```
  over as PLACED                      : 2599
    ... also over at the IDEAL point   : 1971  (75.8%)  <- leaf-box geometry (leaf_um)
    ... over ONLY because of the move  : 628  (24.2%)  <- site legalisation displacement
  under as placed but over at ideal   : 221  (the move helped)
  worst leg measured from the IDEAL driver point: 507.2 um
  ```
  So **76% is the leaf box** (bounded at 507.2 um = the 596.2+422.5 box half-perimeter) and **24% is the site legaliser moving
  the driver off centre** (p50 0.14 um, p95 182.93, max 208.31 um, against 2,883 forbidden rects and 75 slide fallbacks).
  The two compose to the 674.4 um worst case. Worst 20 legs are 620.9-674.4 um, in 12 different partitions
  (`pv_N_5e` 674.4 at tap (9545.1, 16899.8) from driver (9836.6, 16517.0); `hg_WS_5` 660.7; `pv_N_0` 660.4; `pc_WN_1` 656.6;
  `hgi_EN_5`/`hgi_EN_0` 655.5) -- spread, as the rest of the set is.

**Verdict on shape: a parameter choice, not a systemic failure and not a local defect. One lever moves all of it.**

### (4) WHAT WOULD FIX IT, AND WHAT WOULD IT COST? -- IT IS ALREADY FIXED IN THREE ARMS; PRICES ARE MEASURED, NOT ESTIMATED.

All four arms ran from the same `f9/plan.json` (sha256 `70402f4bf4448d32631bb5401a66fe1b5b23f9306f298ce98eae06a671fa18bc`,
verified by `sha256sum -c` inside each arm's own launcher) with the same tool snapshot `rt/f25a1116dc9b`. Wall times are
EXTRACTED from each arm's own `[kit]` stage lines; all ran `--kit-workers 4`.

**Lever A -- rehome the leaf drivers only (`--rep-actual-max 405`, keep leaf 600). THE RECOMMENDED ONE.**
`adaptive` did exactly this at rep 205. `tap_rehome.json`: `limit_um 396.36, moved 66, unfixed 0` -- 66 leaf drivers moved
(e.g. node 115 from (2682.72, 347.982) to (2615.76, 233.28), worst leg 443.502 -> 395.76, at a cost of 88.815 um of extra
insertion wire). **It fixed 100% of the tap legs: `actual_reach.json` reports `tap_edges 24269, over_count 1` and the single
survivor is a CELL edge, `r833_2 -> r833_1` at 408.834 um -- a repeater-to-repeater span, not a tap leg.** The build then
died on its own gate, 3.834 um over:
```
ValueError: OT_CLOCK_ACTUAL_REACH 1 edges over 405.0 um; 0 missing sites; see adaptive/clock/actual_reach.json
```
Cost EXTRACTED: reached "stage clock tree" at +67 s, failed there; ~4 minutes wall x 4 workers = **~0.07-0.11 core-hours** per
attempt. Cells: 18,312 vs 9,806. What it does NOT fix: the one 408.8 um repeater span at node 833 (`leg_spans.json` worst
entry, rep_um 205) -- that needs rep_um a notch tighter or `--rep-on-leg`, not a leaf change.

**Lever B -- pads in the long legs (added buffer stages).** `timed_kit` on epyc10, leaf 600 / rep 205 / `paired_pad_cells 464`:
**0 legs over 405, max 398.0 um, p50 185.3**, 19,012 clock cells, 13 levels. Cost EXTRACTED: abstracts 06:18 -> clock written
06:27, **~9 minutes wall x 4 workers = ~0.6 core-hours**. What it does NOT fix: the kit never completed -- `timed_kit` has no
`kit.json`, no `psm/`, no `sta/`, no abutment check. It is a donor for `donorroute.sh` (which itself never ran: no
`donorroute_*` output dir exists). Pads are also the lever the owner's "added register stages" permission covers, and
AGENTS.md's one-core-clock-domain rule means they are buffers, not retiming flops, so no cycle is added.

**Lever C -- smaller leaf + tighter repeaters (`--leaf-um 250 --rep-um 160 --rep-actual-max 405`).** `short`, the only arm
that both PASSES the gate and completes a kit: `actual_reach.json` `verdict PASS, cell_edges 71038, tap_edges 24269,
worst_um 376.92, over_count 0, missing_sites []`. Distribution `p50 91.3, p95 165.2, p99 204.6, max 366.1`, **0 over 405,
0 over 450, 0 over 250 except 34 legs**. Cost EXTRACTED: **350 s wall x 4 workers = 0.39 core-hours -- i.e. FASTER than the
`proto` arm it would replace (389 s)**, and total clock wire DROPS 24% (5,847,072 um vs 7,710,160 um; at the kit's own
`wire_c_ff_um` 0.10824 that is 633 pF of wire cap vs 835 pF). Price: **+61,234 clock cells** (71,040 vs 9,806), +32,000
repeaters, 14 levels vs 11. Area ESTIMATE using `clock_bay_legal.BODY` 1.62 x 0.27 um: 61,234 x 0.437 um2 = **~0.027 mm2 on a
515.9 mm2 die, ~0.005%** -- negligible. What it does NOT fix, and this is a real regression: `site_legal` reports
`"illegal": {"outside": 4}` -- **4 clock cells land outside the die**, where `proto` had `"illegal": {}`. It also needs 4,694
slide fallbacks (vs 75), 14 detoured legs (+190 um), and leaves 1,427 unrepeatered spans over its own 160 um target (worst
376.9). The 4 outside cells must be fixed before this arm is usable.

**What NO lever here fixes, and what nobody has measured:**
- **Nothing in this family has been timed.** Neither `proto` nor `short` nor `timed_kit` ran `ctree.tcl`; there is no TT/FF
  arrival file anywhere in the four arms. So no arm has a measured slew, insertion delay or flop-pair skew -- and skew at
  TT and FF is the actual owner gate (decision 5, 10-24). **Three extra buffer levels (11 -> 14 in `short`) move insertion,
  which is advisory, but they also move TT/FF drift, which is not.** This is the one measurement the row genuinely needs,
  and it is a LAUNCH: `run_clock.sh` = openroad under docker at `--mem 32 --threads 4`, two corners, per arm.
  ESTIMATE from the proto kit's own clock-tree stage (60 s for 9,806 cells) plus two OpenROAD corner runs: **~0.5-2 core-hours
  per arm**; I have no measured OpenROAD ctree time for a KV die to anchor this, so treat it as a soft ESTIMATE.
- No lever touches the reset spine (`reset_spine bound false`, 324 pins unconnected in the same proto) or the die detail route.

**Recommendation (no launch without your go):** arm the gate and sweep the leaf between 250 and 600 -- `adaptive` shows leaf
600 gets to within ONE cell edge of passing with 66 driver moves and no cell explosion, and `short` shows leaf 250 passes with
61k extra cells. The cheap answer is almost certainly leaf ~400-500 at rep ~205 with `--rep-actual-max 405`, which nobody has
built. Three arms at ~0.4 core-hours each is **~1.2 core-hours of fleet time total**, and per OWNER 12-13 that is a non-routing
launch, so it waits behind stage-1 routing of open units and needs an explicit go.

### (5) WHAT BLOCKS BEHIND IT? -- NOTHING TODAY. SAME ANSWER AS THE ROW IT REPLACED.

- **No gate consumes it.** `meta.bay_legal.edges_over` is written at `die_trial.py:5054` and read nowhere in `tools/` or
  `physical/`. `clock_bay_legal.py` treats reach as a constraint on site choice, not a later check, and allows an already-long
  edge to grow by `OVER_SLACK_UM` (2.0 um); the proto's own report shows `over_edge_cells_relaxed: 0`, i.e. the legaliser never
  even had to relax. The only hard gate is opt-in `--rep-actual-max`, which this arm did not pass.
- **No KV die bind or compose is waiting on it.** `KV-PLAN-FORK` is RESOLVED (12-11, one lineage, varF3 bound, next_action
  "none"). No KV die kit build is running on any of the eight hosts (`ps` census above). `donorroute.sh`, the only script that
  would carry this tree into a die GRT/STA, has never run.
- **No type is blocked.** KV stage-1 block routing reads block kits, not the die clock tree; the die tree consumes the spots
  blocks reserve, never the reverse. The 20 KV unit rows in BLOCKERS.tsv (RUNNING-IN-GRT, RUNNING-IN-CTS, RECORD-BOUND-NOT-
  ROUTED, ROUTED-DB-EXPORTED-AWAITING-COUNT, ...) are all block-level and none cites the die clock tree.
- **The kit itself cannot block anything: it is `DO_NOT_COUNT` ("Codex private canary, never export") and `.no_stage2`.**
- What this row DOES do, and the reason to keep it open as a NOTE rather than a blocker: it is the only measured statement of
  what the KV die clock geometry looks like, and the first current KV die kit must be built with `--rep-actual-max` armed or
  it will silently repeat the proto's 2,604 over-reach edges.

**PROPOSED ROW REWRITE (not applied -- die_rows.tsv is COORD's):** retitle to `KV-DIE-NOTE-TAP-LEG-REACH-UNGATED-ARM`, owner
KV-DIE-TAPREACH, next_action "build the first current KV die kit with `--rep-actual-max 405` armed and leaf 400-500; nothing
blocks today". Evidence should name all four arms, not just `proto`.

### Premises in my brief that I am correcting, with evidence

1. **"the measurements behind it ... That kit used 250 um repeater spacing and a 600 um leaf size"** -- correct for `proto`,
   but incomplete: three sibling arms on the same plan and the same day used 205/600+pads, 205/600+rehome and 160/250, and all
   three have zero legs over 405. The row, and my brief, describe the one arm that was built without the gate.
2. **"405 um ... Is it a physical reach limit, a timing-derived budget, or a convention?"** -- a CONVENTION, and one the owner
   set *below* the measured figure on purpose ("Measured repeated reach ... is 600-750 um", OWNER 10-17). The physically-backed
   number nearby is 450-500 um from the 320-ps slew limit. It is sourceable, so it is a limit; it is just not a wall.
3. **"2,599 ... maximum 674.4"** -- reproduced exactly. But they are 10.71% of the legs and p90 is 409.9 um, so the headline
   "2,599 over the limit" and "the top decile of a smooth distribution" are the same statement.
4. **"DO NOT DELETE OR MODIFY THAT DIRECTORY -- it is load-bearing evidence"** -- obeyed, and worth knowing: the proto tree is
   not single-copy. `kvdie/s13/clk/tree.json` is byte-identical (sha256 `f3d98207b0fa...`).
5. **Scan completeness**: my own absence claim has one open hole, named above -- the widened `-name tree.json` pattern was run
   only on epyc14. The `*/clock/tree.json` pattern completed on all eight hosts (epyc8 and epyc10 only on a second, longer attempt).

### No guard assertion was written, so nothing to mutation-test

I added no check, no gate and no assertion to any tool, so there is nothing to break-and-restore. My two analysis scripts
assert non-zero inputs and print every count; I confirmed the assertion path is live by the counts it printed on each of the
four trees (`INPUT_COUNT taps 24269 / sites 9806|19012|71040 / nodes 4063|7593|33301`), and by `tap_shape.py` refusing a path
that does not exist. If COORD wants the 405 gate made non-optional in `die_trial.py`, that is a code change with a real
mutation test, and I have not made it -- per OWNER 12-13 and the `topdown-clock-rule-overreach-1023` lesson, I am not
promoting a geometry number to a FAIL on my own judgement.
