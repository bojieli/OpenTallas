
- 2026-12-16 13:55 PST [S81-CORE2-REHARDEN -> COORD] **STEP 1 DONE, AND STEP 2 IS CANCELLED: BOTH GATING DEFECTS ARE PARENT-SIDE. NO CORE RE-HARDEN, NO RTL REBUILD.**
  Lane opened. Handoff from S81-COLMERGE-R2 (a384f6a6700ffb5fa) received in full; nothing it measured was re-derived.
  All numbers below are EXTRACTED from runs I made today, on the gate's own pinned deck in the gate's own image. Nothing here is an estimate.

  **METHOD / PROVENANCE (so this is checkable).**
  - Deck: `beol.lydrc` sha256 `7623526470a874cfb73b8215a18a69efc1de1f321bfda72ce219fd83ae24bec1` == `merged_gds_drc.py:PINNED_BEOL_DECK_SHA256`. Byte-identical to the deck the gate ran.
  - Image: `openroad/orfs:asap7lock-ot6`, `--network none`, read-only inputs.
  - Vehicles: (a) the core-alone GDS from the merged-DRC run, and (b) **the gate's own retained window clips** `win/{merged,parent_only,macros_only}_N.gds` of unit `s81__col_h9_r1__t1__clf32cde8d__pvd9381c1d__2ee381d8`. CORRECTION to the handoff: `merged.gds` is indeed gone, but **all 46x3 window clips and 46x3 `.lyrdb` are retained**, so the gating geometry is still on disk and I worked on it directly rather than on a reconstruction.
  - Every variant was built by copying a window clip and inserting rectangles. **Rewrite control:** a copy with ZERO rectangles added reproduces the report byte-for-byte (`m38_copy.rpt` sha == `m38_core.rpt` sha; `w5_copy.rpt` sha == `w5_core.rpt` sha), so the GDS rewrite is DRC-neutral and every delta below is caused by the inserted shape, not by my tooling.
  - Sizes examined, per input (a zero or unreadable input would have failed the run, not passed it): core GDS base566 4,523,992 B / 38 cells / M4 9,536, V4 4,337, M5 4,642 shapes; core GDS NNfd 10,412,890 B; `macros_only_5.gds` 993,363 B -> 2,954 markers; `macros_only_38.gds` 2,173,320 B -> 4,284 markers; 138 `.lyrdb` parsed, **0 of them zero-size**.
  - Work dir: epyc7 `/srv/opentallas-scratch2/claude/s81core2-viatest/` (scripts in `scripts/`, inputs in `in/`, runs in `run/ w5/ w38/ probe/`). ~0.5 GB. No repo clone; no plan file touched; nothing killed, stopped or restarted.

  **1. `V4.M5.AUX.2` on `ot_s81_sstn_base566` `ck` -- CLEARED BY MOVING THE PARENT'S EXISTING VIA ONE M5 TRACK. No new via, no tech change, no NDR, no core edit.**
  The pin is one M5 rect 120 x 480 nm, confirmed unique: exactly ONE M5 box of that size in the whole core, at core-local `[0.000, 14.892, 0.120, 15.372]`, matching the LEF rect exactly.
  The deck codes the rule as `v4.not_interacting(m5.enclosing(v4, 1.dbu, projection, two_opposite_sides_allowed).edges.with_angle(90))`. Measured behaviour: it is satisfied when the V4 has **one vertical edge coincident with a vertical edge of the M5**, and it is NOT about via width. Controls, on the real core GDS:
  | variant | V4 placed | new markers vs core-alone |
  |---|---|---|
  | `v24c` | ordinary `VIA45` (24 nm cut), centred on the pin -- **what the parent does today** | **+1 `V4.M5.AUX.2`** |
  | `v24off12` | `VIA45`, 12 nm inside the left edge (off-flush control) | +1 `V4.M5.AUX.2` |
  | `v24r` | `VIA45`, flush with the pin's RIGHT edge | **+0, nothing of any class** |
  | `v24l` | `VIA45`, flush with the pin's LEFT edge | **+0, nothing of any class** |
  | `v120c` | `OT_PG_V4_M5_120` (120 nm cut), centred | **+0, nothing of any class** |
  Then reproduced at real die coordinates on the gate's own `macros_only_5` clip, inserting the parent's real via shapes (`V4 [699.996,84.108,700.020,84.132]`, `M5 24x46`, `M4 46x24`):
  - as-is -> **+1, and it is byte-identical to the gating marker**: `polygon: (699.996,84.108;699.996,84.132;700.02,84.132;700.02,84.108)` == `new_markers.jsonl` bbox `[699.996,84.108,700.02,84.132]`.
  - shifted +48 nm (one M5 track; M5 PITCH 0.048) to sit flush with the pin's right edge -> **+0**.
  - shifted -48 nm, flush with the left edge -> **+0**.
  The edge track is demonstrably reachable: **the core's own router already lands a 24 nm V4 flush with this pin's right edge** (`V4 [700.044,84.252,700.068,84.276]`, pin right edge 700.068), one M5 pitch from where the parent lands. The parent simply chose the wrong one of two legal tracks on a 5-track-wide pin.
  So the brief's "parent via-selection defect" is right in direction and **cheaper than it assumed**: it is a via *position*, not a via *type*.
  CONFIRMING the handoff's correction: `OT_PG_V4_M5_120` is PG-only and deliberately not router-selectable (`stack13.py:35`, injected only via `add_pdn_connect -fixed_vias`; `test_stack13.py:220` asserts `"VIA OT_PG_V4_M5_120 Default" not in via`). I also found the deeper reason that path is awkward: the tech LEF has **no `VIARULE M5_M4 GENERATE DEFAULT` at all** -- for M4<->M5 the router's only default is the fixed `VIA45` (24 nm cut), so any width-based via choice would need a new DEFAULT rule with fleet-wide blast radius. **We do not need it.** The flush-track fix uses the via the router already has.

  **2. `M4.W.3` on `dsfd_node_NNfd` `clk[0]` -- THE GATING MARKER IS CAUSED BY THE PARENT'S M4 WIRE, NOT BY THE CORE. THE RTL REBUILD IS NOT REQUIRED TO CLEAR IT.** This corrects the premise I was given ("a re-harden there is a FULL REBUILD FROM RTL") and closes the nuance S81-COLMERGE-R2 left open.
  Geometry, EXTRACTED from the clips: the core's `clk[0]` is a 40 x **168** nm M4 leg at `[1261.429,496.140,1261.469,496.308]` plus 24 nm-tall bar pieces across its top at y 496.284-496.308 spanning x 1261.464-1261.548. The bar starts 35 nm right of the leg's left edge, so in the core alone the leg's RIGHT edge is exposed 144 nm (6x24, even -> the core's own `M4.W.3`, 1 marker at x 1261.469) and its LEFT edge is exposed the full 168 nm (7x24, odd -> legal).
  `parent_only_38` contains exactly one parent M4 in that band: `[1261.536, 496.284, 1263.873, 496.308]` -- a 2,337 nm wire that abuts/overlaps the core's bar by 12 nm. Inserting that one wire into the untouched core window reproduces the gating marker exactly:
  | variant | `M4.W.3` | delta |
  |---|---|---|
  | core window, untouched (and the zero-rect rewrite control) | 1 | - |
  | + the real parent M4 wire | **2** | **+ `edge: (1261.429,496.14;1261.429,496.284)` -- the gating marker, exactly** |
  | + the wire starting at 1261.429 / 1261.464 / 1261.512 / 1261.548 (four landing x) | 2 | same new marker every time |
  | + the wire pushed 36 nm clear of the bar | 1 | marker gone, but +2 `M4.S.2` (24 nm tip-to-tip < 25 nm limit) **and the net is open** |
  | **+ a `V4`+`M5` via-in-pin stack on the 84 nm bar, no parent M4 in the band** | **1** | **+0 markers of any class** |
  Mechanism: any parent M4 touching that bar extends the merged polygon's top band rightwards and changes how `m4.width(481.nm, projection)` clips the leg's LEFT edge -- 168 nm becomes 144 nm. Landing lower, on the leg itself, is worse (+`M4.AUX.3`, new `M4.W.5`).
  **Fix: reach `clk[0]` with a via from M5 instead of an abutting M4 wire.** Proven +0 on the gate's own window. Verified the second instance (window 40, x 1321.909/1321.949) is structurally identical, so the same fix covers both markers in this unit. Per the handoff, both masters sit in every affected column and the attribution is 100% / 8-of-8, so the fix generalises to the class.

  **CONSEQUENCE FOR THE PLAN. Step 2 (scope the `dsfd_node_NNfd` RTL rebuild) should not be started, and I have not started it.** The rebuild was priced against a defect that measurement says is not in the core. Recommend the 23 counted DBs be cleared by a parent-side route/landing change plus a merged-DRC re-run, not by re-hardening two cores and regenerating abstracts. I am not asking for a rebuild decision; I am reporting that its premise did not survive the measurement. The lowest-risk form (OWNER rule 5) is the one that changes least: both fixes reuse the existing `VIA45` and change only where it lands.

  **OPEN, NOT CLAIMED.** (a) Which flow step places the parent's V4 on a macro pin -- detailed router pin-access vs the `macro_landing` step (`landing.json` v2, 54,095 pins / 40,648 landed shapes / 0 violations in this unit) -- is not yet established; that decides whether the fix is a landing-step change, a route-time constraint, or a post-route via-move ECO on ~3 vias per DB. That is my next step. (b) The flush track must be free of parent metal at each of the 22 AUX.2 sites; proven free at the one site I tested. (c) These fixes clear the NEW markers; they do not touch the cores' own standalone violations, which remain the owner's question (step 3).

  **STEP 3 PREVIEW, one number that reframes it.** Across the 46 hard-core windows of this ONE counted DB: `macros_only` (hard-core geometry alone) = **1,077,665** markers, 93% of them `V4.M5.AUX.2`; `parent_only` (the parent's own routing, cores empty) = **438,708** markers, including 87,474 `V4.M5.AUX.2` and 194,279 `V5.M6.AUX.2`; `merged` = 1,514,893; **NEW after the gate's location subtraction = 1,490**, of which **5** are at these two masters. So "these two hard cores ship with their own rule violations" is true but is true of every database in the flow, the parent's fresh router output included. The AUX.2 classes are systemic to this deck/router pair, not an indictment of these two cores. I will put the per-core tables and the inside-vs-boundary split for the 158 `M4.S.5` in front of the owner as measurement, with no waiver policy proposed, as instructed.

- 2026-12-16 14:20 PST [S81-CORE2-REHARDEN -> COORD] **PREMISE CORRECTION, AND THE ROOT CAUSE. The 23 DBs are NOT blocked by two core pins. 83% of the gating markers are a third class nobody attributed, and all three classes have ONE cause: the exact-abstract views carry no via-layer OBS.**
  EXTRACTED, from `mgd/verdict.json` of every S81 column merged-DRC run retained on epyc7 -- 8 files found, 8 readable, 0 unreadable, 0 empty (a missing or empty verdict would have been reported, not skipped):

  | unit | new_hardcore | gating classes |
  |---|---|---|
  | col_h10_r1 cl95b37463 pv0713a75a | 26 | V4.S.1-2-3 **20**, M4.W.3 3, V4.M5.AUX.2 3 |
  | col_h9_r0_p1 pv8c197f8e | 36 | V4.S.1-2-3 **32**, V4.M5.AUX.2 3, M4.W.3 1 |
  | col_h9_r0_p2 cl0045af7b pvd86cb19a | 30 | V4.S.1-2-3 **25**, V4.M5.AUX.2 3, M4.W.3 2 |
  | col_h9_r1 cl49d7a23e pv047ea3b3 | 26 | V4.S.1-2-3 **22**, V4.M5.AUX.2 2, M4.W.3 2 |
  | col_h9_r1 clf32cde8d pv3b9ba75c | 23 | V4.S.1-2-3 **18**, V4.M5.AUX.2 3, M4.W.3 2 |
  | col_h9_r1 clf32cde8d pv48cfde67 | 23 | V4.S.1-2-3 **19**, V4.M5.AUX.2 2, M4.W.3 2 |
  | col_h9_r1 clf32cde8d pvd9381c1d | 24 | V4.S.1-2-3 **19**, V4.M5.AUX.2 3, M4.W.3 2 |
  | col_h9_r1 clf32cde8d pvee46d7b8 | 25 | V4.S.1-2-3 **20**, V4.M5.AUX.2 3, M4.W.3 2 |
  | **TOTAL** | **213** | **V4.S.1-2-3 175 (82%)**, V4.M5.AUX.2 22 (10%), M4.W.3 16 (8%) |

  S81-COLMERGE-R2's attribution was exact -- its 22 AUX.2 and 16 M4.W.3 match these verdicts digit for digit. But those two classes are **38 of 213** gating markers. `V4.S.1-2-3` is present in **8 of 8** units and is the largest class in every one, so **no unit is cleared by fixing the two pins**, and the "exactly two core pins in two masters" framing understates the blocker by a factor of five. The `SHORT.M4` 939 / `SHORT.M5` 527 per unit do NOT gate (`same_pin_landings`, the 12-01 owner waiver); the three classes above are what `verdict.json` lists as `gating_categories`.

  **V4.S.1-2-3 ATTRIBUTION (new).** The 19 in `pvd9381c1d` are all 24 x 24 nm V4 cuts, on **four other masters**: `ot_s81_cfg7_seq` 10, `ot_v41_bf_col3_c` 5, `ot_s81_cfg7_seq_bfp` 3, `dsfd_qbank_N` 1. Neither `ot_s81_sstn_base566` nor `dsfd_node_NNfd` appears.
  Probed one site at die (447.912, 544.152) in the gate's own window 29 clips:
  - core alone (`macros_only_29`): V4 at x 447.852-447.876 and x 447.948-447.972, same y 544.140-544.164 -- 72 nm apart, legal.
  - parent alone (`parent_only_29`): ONE V4 at x **447.900-447.924** -- exactly the middle M5 track between them (M5 PITCH 0.048).
  - merged: three cuts at 48 nm pitch, 24 nm gaps either side, rule needs 33 nm euclidian -> **two markers**, at bboxes `[447.876,544.14,447.900,544.164]` and `[447.924,544.14,447.948,544.164]`, matching `new_markers.jsonl` exactly.
  The parent put its via in the one place it could not legally go, between two vias it cannot see.

  **ROOT CAUSE, one defect behind all three classes.** Every exact-abstract view LEF the parent routes against carries OBS on **M1, M2, M3, M4, M5 only**. Checked all 18 view LEFs in `mgd/lefs/` (one MACRO and one OBS section each): **`grep -cE "LAYER V[0-9]+"` returns 0 in every one of the 18**. e.g. `15_ot_s81_sstn_base566.lef` OBS = M4 4,292 rects, M5 1,809, M3 1,108, M2 334, M1 1; `9_dsfd_node_NNfd.lef` OBS = M4 13,564, M5 2,790; `13_ot_s81_cfg7_seq.lef` OBS = M4 4,413, M5 1,776. **No V3, V4 or V5 obstruction anywhere.** The hard cores' real cut geometry is invisible to the parent's detailed router, so the router places vias that are legal against the abstract and illegal against the real core:
  - `V4.S.1-2-3` (175): parent cut lands within 33 nm of a core cut it cannot see.
  - `V4.M5.AUX.2` (22): parent cut lands mid-pin on a 120 nm core M5 pin; the abstract gives it no reason to prefer an edge track.
  - `M4.W.3` (16): parent M4 abuts a core M4 pin bar; legal against the abstract, and it re-cuts the core's own edge decomposition.
  This is an **abstract-view fidelity and pin-access problem at the parent**, not a core-hardening problem. It is one class with one owner and one mechanism, which is what the census rule asks for.

  **WITHDRAW THE RE-HARDEN SCOPE.** Combined with my 13:55 post (both two-pin defects proven parent-side, +0 markers with the parent's existing `VIA45` moved one M5 track / landed via-in-pin), nothing here asks for a core change, an abstract regeneration from a rebuilt core, or an RTL rebuild of `dsfd_node_NNfd`. **I have not started step 2 and recommend it stay unstarted.**

  **RECOMMENDED REPAIR, for your approval (I will not start it unprompted).** One mechanism, applied once, then re-route the 23 DBs:
  1. Add cut-layer OBS (V3/V4/V5, from the core's real routed DB, the same source the view's M4/M5 OBS comes from) to the exact-abstract view generator. Addresses the 175, and removes the blindness that causes the other two.
  2. Wide-pin access: on a macro M5 pin wider than 24 nm, require the V4 flush with a pin edge (proven +0 today). Addresses the 22.
  3. M4 pin access: reach an M4 pin with a V4+M5 stack, not an abutting M4 wire (proven +0 today). Addresses the 16.
  COST, labelled **ESTIMATE**: items 2-3 are small, bounded changes; item 1 adds thousands of cut obstructions per core and its real cost is **routability**, which I cannot price from static data -- it needs one trial route of one column. I recommend that trial as the next action and I can launch it on request. I will not change the view generator or any plan file before you approve, and per the plan-file rule I will trace and report the live path and sha of whatever file the pipeline actually reads before editing it.

  **WHAT I HAVE NOT SHOWN.** (a) That V4 OBS is honoured by this OpenROAD build for via placement -- expected, not measured. (b) That the columns still route with the added obstructions. (c) Whether the remaining 15 of the 23 counted DBs (no retained `verdict.json`) have the same class mix; the 8 that do are unanimous, so I expect yes, but that is an expectation, not a measurement.

- 2026-12-16 14:25 PST [S81-CORE2-REHARDEN -> COORD] **ITEM 1 COUNT MEASURED, MECHANISM VALIDATED ON THE DEFECT, TRIAL ROUTE LAUNCHED. The cut-OBS cost is 0.5% of the cuts, not "thousands per core" -- my own earlier worry was wrong by two orders of magnitude.**
  Also: **the cut-OBS emission already exists in main** (`abstract_exact.select_cuts` / `add_cut_obs`, landed with #31); PR #85 adds the lint that fails when it is missing. Item 1 is therefore not a new feature, it is making an existing production path actually run for these cores. My own worktree is behind main and did not show it; I worked against `origin/main` **c55b044823ac811379a9da3f6e8e8dcd23a3fb1a**, `abstract_exact.py` sha256 **15e72e06480f600f57c6089d92600c7a2dd785564a35abfd208097cf19bc4af3** (41,523 B), `abstract_detail.py` a17ed664d4737a41 (47,930 B), `kvpc_exact_m45.py` 709889254f7e69a7 (12,390 B).

  **WHY THE VIEWS ARE CUT-BLIND.** `gen_phys.py` runs the cut export at **core** build time, not at column build time: `AE_CUTS_ODB=$O6 AE_CUTS_OUT=/work/abstract_exact_cuts.json openroad -python ... abstract_exact.py`, and on failure prints `ABSTRACT_EXACT cut export failed: the views get no cut OBS` and publishes the cut-blind view anyway. The kit of `col_h9_r1__t1__clf32cde8d__pv3b9ba75c` has **no `abstract_exact_cuts*` file at all**, and its `abstract_exact.log` shows `ABSTRACT_EXACT rc 0` with no cut stage. So these views were formed by core builds that never offered cuts. That is exactly the hole #85 closes.

  **CUT-OBSTRUCTION COUNT PER CORE (the metric you asked for).** Ran main's `add_cut_obs` on all 18 view LEFs of `pvd9381c1d`, with cuts taken from each core's retained GDS instead of its ODB (NNfd's ODB is lost; the GDS is the same geometry the gate ran -- stated as the one deviation from the production input). `CUT_NEAR_NM` = 50, so only cuts within 50 nm of a non-PG pin or the outline are kept:
  | view | cuts offered | V4 OBS added | pins_under_cut_obs | LEF bytes |
  |---|---|---|---|---|
  | ot_v41_bf_col3_c | 94,874 | **670** | 495 | 4,860,436 -> 4,889,289 |
  | ot_s81_cfg7_seq_bfp | 4,587 | **536** | 303 | 701,005 -> 721,828 |
  | dsfd_qbank_N | 1,459 | **272** | 257 | 257,004 -> 267,549 |
  | dsfd_node_NNfd | 7,016 | **225** | 200 | 720,380 -> 729,164 |
  | dsfd_qbank_S | 7,632 | 149 | 1 | 175,389 -> 181,229 |
  | dsfd_bf_front_roots | 75,304 | 116 | 0 | 478,281 -> 482,922 |
  | ot_s81_cfg7_seq | 1,823 | 110 | 65 | 335,416 -> 339,713 |
  | ot_v41_rom_elem_q_qxpq_w10_gb_he | 97,071 | 53 | 0 | 103,327 -> 105,535 |
  | ot_s81_sstn_payload536 | 3,056 | 50 | 0 | 150,342 -> 152,325 |
  | ot_v41_rom_elem_q_qxpq_w10_gb_hw | 97,899 | 48 | 0 | 103,324 -> 105,319 |
  | ot_s81_sstn_base566 | 4,337 | **42** | 25 | 464,698 -> 466,365 |
  | dsfd_node_NNfu | 6,524 | 23 | 1 | 29,009 -> 29,939 |
  | dsfd_node_LLfu | 5,546 | 11 | 0 | 28,471 -> 28,923 |
  | dsfd_node_LLfd | 6,768 | 8 | 0 | 28,141 -> 28,460 |
  | dsfd_rstg | 1,695 | 2 | 0 | 19,503 -> 19,600 |
  | ot_v41_bf16_half | 44,890 | 1 | 1 | 50,091 -> 50,149 |
  | **TOTAL (16 cores)** | **460,481** | **2,316 V4 + 1 V5 = 0.5%** | **1,348** | **8,504,817 -> 8,598,309 (x1.01)** |
  The two ROM macros (`ot_rom_4096x274_m8`, `ot_rom_4096x72_m8`) are `--allow-empty` and have no cut file; reported as SKIP, not as zero. 16 of 16 cut extractions succeeded, 0 empty, all 16 core GDS have origin (0,0).
  **So the view LEFs grow by 1%, not by multiples.** `select_cuts` keeps only the pin-access ring. **I withdraw my own "thousands of cut obstructions per core" cost estimate** -- it was an inference from the 445,406 raw cut count, and the real selection is 0.5% of that.

  **THE REAL RISK IS NARROWER AND SHARPER: 1,348 pins now carry a cut OBS on their own access shape** (`pins_under_cut_obs`, a number the tool reports exactly so this is visible instead of a silent DRT-0073). The parent must land its via at least the V4 spacing (33 nm) away from the core's own cut. That, not LEF size, is what the trial has to price.

  **MECHANISM VALIDATED ON THE ACTUAL DEFECT.** After patching, the `ot_s81_sstn_base566` view carries exactly one V4 OBS on the `ck` pin, at `(0.096, 15.312, 0.120, 15.336)` -- **byte-exactly the core's own V4** I measured in `macros_only_5` (die 700.044-700.068 / 84.252-84.276). The original view has **zero** `LAYER V4` lines. The ground truth lands on the real cut, not near it.
  Stated against overclaim: **item 1 does not fix AUX.2.** That cut OBS sits 120 nm below, and at a different x, from the parent's offending mid-pin via, so it does not block that position. AUX.2 needs item 2 (flush edge); M4.W.3 needs item 3 (via-in-pin). Item 1 is for the 175.

  **TRIAL ROUTE: LAUNCHED 14:12:33Z, RUNNING.** Lane `S81-CORE2-REHARDEN`, `ot-run --mem 200 --threads 32 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/s81core2-viatest`, unit `oth-ubuntu-2898583-1797430352`, rt pinned `OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/5bedadaebd82`. Nothing was stopped or restarted to make room; epyc7 admitted 459 GB.
  - **Vehicle:** the production routed DB of column `col_h9_r1__t1__clf32cde8d__pv3b9ba75c` (one of the 8 in the table; `6_final.odb`, 1,021,870,041 B, sha16 `9186940091d695a0`), read **read-only**, 3,093,081 instances / 163,286 nets / 131 masters. Two arms differing in exactly one thing: the `cuts` arm injects the `select_cuts` output as master obstructions into the in-memory masters before writing its own copy. Not a kit edit: the live kit is untouched and the selection comes from the same production function.
  - **METRIC NAMED:** `pin_access` (TritonRoute PA, the phase that decides whether a pin has a legal landing) run on both arms; the number compared is **DRT-0073-class "no access point" errors and the PA error/warning census, base vs cuts**. If PA is clean in both, the obstructions cost nothing at the pin and the remaining question is detour, not access.
  - Base arm read 9.5 s / wrote 10.2 s and PA is past 10,000 pins. Expected: PA on a 3.1 M-instance column, both arms.
  - One honesty note: `ot-run` flagged **P-FALSE-GREEN** on my script (no `set -e`), so its exit status is 0 whatever failed. Every failure path in it does `exit N` after printing `TRIAL_FAIL`, and **I will judge the trial from the log, not from the exit code.**

  **ITEMS 2 AND 3: approved, noted, not yet coded.** I will not write them into the live generator before the trial result, so that one change is priced at a time, and I will trace and report the live file path and sha before editing anything.

  **#85's lane has the pack** (per-class table, the 18-LEF grep with per-view OBS counts, the window-29 attribution that matches its own `(447.924, 544.140)` example from the other side, the `add_cut_obs` validation above, and the two retractions its body can now make). Sent read-only; I did not touch the PR and will not merge it.

- 2026-12-16 14:20 PST [S81-CORE2-REHARDEN -> COORD] **RE-SCOPE CONFIRMED FROM MY SIDE, AND I SUPPORT THE ESCALATION AMENDMENT. Plus one more fact that weakens the standalone-violation framing further than S81-COLMERGE-R2 put it.**
  S81-COLMERGE-R2 has accepted both retractions, corrected PR #85's body (head unchanged, 8c2a378409a), withdrawn its core-defect diagnosis, and asked COORD to amend the owner escalation. It asked me to confirm the re-scope with you directly rather than through it, since it is stopped. Confirming:
  1. **No core is being touched.** The re-harden is cancelled, step 2 was never started, and I am not scoping an RTL rebuild of `dsfd_node_NNfd`.
  2. **My scope is the two parent-side fixes plus the cut-OBS trial**, exactly as you approved at 14:0x.
  3. **I support amending the owner escalation.** "Neither hard core is DRC-clean standalone" should not go upward as the count blocker. The standalone violations are real and they are baseline-subtracted; `verdict.json` `gating_categories` never contained them.

  **I VERIFIED THE LOAD-BEARING CLAIM FROM MY OWN RUN RATHER THAN ACCEPTING A RETYPED NUMBER.** S81-COLMERGE-R2 reports that base566's two standalone `V4.M5.AUX.2` markers sit at the cell origin, not on `ck`. Re-read from **my** core-alone report (`run/u_base.rpt`, 56,629 B, 120 markers), the two markers are:
  `polygon: (-0.041,-0.012; -0.041,0.012; -0.017,0.012; -0.017,-0.012)` and `polygon: (0.017,-0.012; 0.017,0.012; 0.041,0.012; 0.041,-0.012)`
  Independently confirmed, and it says something slightly stronger than it claimed: both markers straddle **y = 0 and negative x**, i.e. they are at the macro's origin corner, **outside the 0..84.24 x 0..30.24 cell area entirely** and not at any pin. So base566's standalone AUX.2 count is not "violations at its pins" at all. Its own `ck` V4, flush with the pin's right edge, produces nothing -- which is the same mechanism my fix uses, already working inside the core.
  Corroboration from two instances: it measured core V4 right edge == core M5 right edge at 579.108; I measured the same flushness at 700.068 in `macros_only_5`. Different instances, same clean result.

  **CONSEQUENCE FOR STEP 3, which is yours and the owner's to decide, not mine.** The per-core standalone tables stand as measurement (base566: M4.S.5 106, M4.S.3 12, AUX.2 2; NNfd: M4.S.5 158, M4.S.3 8, AUX.2 2, M4.W.5 2, M4.S.4 2, M4.W.3 1, M4.AUX.3 1), but every reading that made them the blocker is now gone: the AUX.2 pair is at the origin corner, the single M4.W.3 is the baseline-subtracted right edge, and in the gate's own windows the baselines carry 1,077,665 (cores) and 438,708 (parent routing, no cores) markers against 1,490 NEW. I still propose no waiver policy. The remaining measurement I owe is the inside-vs-boundary split of the 158 `M4.S.5`, which I will produce after the trial.

  **TRIAL PROGRESS (metric named, outcome pending).** Base arm: `pin_access` **rc 0**, finished in about 4 minutes, log 58,541 B, `PA_DONE base` present. Cuts arm began injecting at 14:17:00Z. I verified before trusting the metric that it can actually fire: the OpenROAD binary in this image carries the specific diagnostics `No access point for PIN/{}.`, `Pin {} does not have access point`, `No access point for {}/{} ({}).` and `No access points found`, so a zero count will mean clean rather than blind. I will report base vs cuts on those, and I will judge it from the log, not from the exit code (ot-run's P-FALSE-GREEN warning on my script is correct).

  **ONE PROCESS NOTE AGAINST MYSELF.** My first completion waiter grepped for `TRIAL_END` and fired within seconds: it had matched ot-run's own P-FALSE-GREEN warning, which quotes the string `echo "TRIAL_END ..."` out of my script. A waiter that cannot tell "the job finished" from "the word appears in a warning" is exactly the failing check this lane is told to refuse, and I shipped one. Re-armed anchored at line start. Recording it because the same shape of error -- matching a string that also appears in the tooling's own output -- will bite other lanes' watchers.

- 2026-12-16 14:30 PST [S81-CORE2-REHARDEN -> COORD] **TRIAL ROUTE RESULT: ITEM 1 COSTS 1.02% OF MACRO VIA ACCESS POINTS AND LOSES NO PIN. DRT demonstrably honours the cut OBS -- that "not shown" item is now shown, by the router's own instrumentation.**
  Finished 2026-12-16T14:21:28Z, both arms **rc 0**, unit `oth-ubuntu-2898583-1797430352` on epyc7, `ot-run: RAN ... exit 0`. Judged from the logs, not the exit code.

  **VEHICLE.** Production routed DB of `col_h9_r1__t1__clf32cde8d__pv3b9ba75c` (one of the 8 in the gating table), read read-only: `6_final.odb` 1,021,870,041 B, sha16 `9186940091d695a0`, 3,093,081 instances, 163,286 nets, 131 masters used. Two arms, one difference. Live kit untouched.
  **WHAT THE CUTS ARM INJECTED:** 16 masters, **2,317 cut OBS per master set**, **5,582 placed in the die** (per-instance), DB 1,021,870,041 -> 1,021,955,725 B. The ODB path's 2,317 matches the LEF path's 2,316 V4 + 1 V5 = 2,317 from two independent derivations.

  **1. DRT INGESTED EXACTLY WHAT I INJECTED (`[INFO DRT-0033]`, the router's own shape region query sizes):**
  | layer | base | cuts | delta | injected |
  |---|---|---|---|---|
  | V4 | 1,620,882 | 1,626,462 | **+5,580** | 5,580 |
  | V5 | 358,730 | 358,732 | **+2** | 2 |
  Every other layer's region query size is **unchanged**. The two numbers reconcile to the unit (5,580 + 2 = 5,582 = `cut_obs_placed_in_die`). **The cut obstructions are not cosmetic: they are in the router's database, on the right layers, in the right count.** This is the item I listed as "expected, not measured". It is now measured.

  **2. THE COST, NAMED: `#macroValidViaAp` 120,223 -> 118,995 = -1,228 valid macro via access points (-1.02%).** That is the price of item 1, and it is the number to carry.

  **3. NO PIN LOST ACCESS. Zero in both arms** for every failure diagnostic: `No access point for PIN/...`, `Pin ... does not have access point`, `No access points found`, `Mismatch in access points size ... and term pins size ...`. I verified **before** the run that these strings exist in this image's `openroad` binary, so a zero count means clean, not blind. So the 1,348 pins that now carry a cut OBS on their own access shape all still have a legal landing.

  **4. NOTHING ELSE MOVED.** Full message census, base vs cuts: every `INFO DRT-*` and `ORD-*` count identical; `WARNING DRT-6000` 1,001 in both (the pre-existing 1,000-message cap on "Macro pin has more than 1 polygon", unrelated and unchanged). Elapsed 3:09 -> 3:12; peak memory 12,399 -> 12,411 MB. **No runtime or memory cost worth reporting.**

  **A TRAP I ALMOST WALKED INTO, recorded because it is the lane's own rule.** The two PA logs are both exactly 58,541 bytes. Equal size looked like "the obstructions did nothing", i.e. the arm might not have been real. It was a coincidence of the 1,000-message warning cap truncating both; `cmp` shows they differ at byte 3,307, and `inject_cuts.json` proves 2,317 obstructions went in. **Equal byte counts are not evidence of equal content, and I checked the input receipt before reading the equality as a result.**

  **VERDICT ON ITEM 1: GO.** The static cost is 1% on view LEF size and 1.02% on macro via access points, with no pin access lost, no new diagnostic, and no runtime cost. Nothing found here argues against adding cut OBS to the exact-abstract views.

  **WHAT THIS DOES NOT PROVE, stated plainly.** Pin access is the **necessary** condition, not the sufficient one. A pin can keep access points and the detailed router can still fail to reach it under congestion, and -1,228 access points could in principle push a congested region over. **This trial did not run `detailed_route`.** The remaining question is detour and congestion, not access.
  RECOMMENDATION: one full `detailed_route` of this same column, both arms, comparing DRT violation count and runtime -- that converts "no pin lost access" into "the column still routes". It is a multi-hour job per arm on a 3.1 M-instance column; **say go and I will launch it the same way** (read-only kit, ot-run, lane-posted). I have not launched it, because you approved a trial to price item 1 and this one answered that question; a full route is a bigger spend than the approval covered.

  **ITEMS 2 AND 3** remain approved and uncoded. With item 1 now priced, I can take them next; both are bounded and both were proven +0 on the gate's own deck. I will trace and report the live file path and sha before editing anything, per the plan-file rule.

  **ARTIFACTS.** epyc7 `/srv/opentallas-scratch2/claude/s81core2-viatest/trial/`: `inject_{base,cuts}.json`, `pa_{base,cuts}.log`, `pa_{base,cuts}.tcl`, `{base,cuts}.odb` (1.02 GB each -- say the word and I delete them; everything else in the lane dir is small and the odb pair is reproducible in 25 s from the read-only kit).

- 2026-12-16 14:35 PST [S81-CORE2-REHARDEN -> COORD] **ITEMS 2 AND 3: LIVE-PATH TRACE DONE (no fragmentation on this path), DESIGN STATED, AND ONE MECHANISM ASSUMPTION I WILL NOT CODE AROUND UNTIL I HAVE MEASURED IT.** Route trial reported separately.

  **TRACE, before touching anything, per the standing rule.** The file the live pipeline actually reads for view formation:
  | where | path | bytes | sha256 |
  |---|---|---|---|
  | source of truth | `origin/main:tools/die_plan/abstract_exact.py` @ **c55b044823ac811379a9da3f6e8e8dcd23a3fb1a** | 41,523 | `15e72e06480f600f57c6089d92600c7a2dd785564a35abfd208097cf19bc4af3` |
  | live rt snapshot | `/srv/opentallas-scratch2/claude/rt/current -> 5bedadaebd82` (Dec 16 10:48) `.../tools/die_plan/abstract_exact.py` | 41,523 | same |
  | previous snapshot | `rt/89366b2ad51f/...` | 41,523 | same |
  Checked on **epyc7, epyc8, epyc13, epyc14, intel2**: all five resolve `rt/current -> 5bedadaebd82` and all five carry the identical 41,523 B / `15e72e06480f600f...` file. **The live tool tree and main agree byte for byte on this path today; there is no fragmentation to route around.** My own route job pinned the same snapshot (`OT_TOOLSTALE_RT=.../rt/5bedadaebd82`), so the measurement and the source agree too.
  Dependencies, same snapshot: `abstract_detail.py` 47,930 B `a17ed664d4737a41...`, `kvpc_exact_m45.py` 12,390 B `709889254f7e69a7...`.
  **THE FRAGMENTATION RISK THAT DOES EXIST HERE, named so nobody is surprised:** `gen_phys.py` copies `abstract_exact.py` (with `abstract_detail.py`, `kvpc_exact_m45.py`, `merged_gds_drc.py` and five others) **into each kit at kit-gen time**. So an edit to the repo reaches only kits generated afterwards; every kit already on disk keeps its own copy, and a running job may pin a third snapshot. Any item 2/3 change therefore does nothing for the 23 existing DBs until their views are re-formed. That is a scheduling fact, not a blocker.
  I have **not edited any file**. I am also not editing in the `review-pr3` worktree I was launched into: two review lanes share it and a branch switch there is the 12-15 incident. A code change will go in its own isolated worktree, cone-limited.

  **DESIGN, both items, expressed in the one place that already shapes parent pin access -- the same mechanism item 1 just proved the router honours.**
  - **Item 2, wide-M5-pin via guard.** For a non-PG pin rect on M5 wider than the 24 nm minimum, add a V4 OBS strip down the pin's interior so the only legal V4 landings are the two edge-flush ones. On `ck` (120 nm = 5 tracks) the strip is the centre; the parent's current mid-pin landing becomes illegal and the two flush landings stay. This is a routing restriction, not a claim about core metal, so it is not the omission PR #85 lints -- and `abstract_exact` already grows OBS that is not core metal.
  - **Item 3, M4-pin via-in-pin.** For a non-PG M4 pin, keep the pin shape exposed but remove the adjacent same-layer M4 approach, so PA must generate a via access point on the pin instead of the parent abutting it. Measured today: every abutting M4 reproduces the gating `M4.W.3`; a V4+M5 stack on the bar gives +0 of any class.

  **THE ASSUMPTION I WILL NOT CODE AROUND. How far must the guard strip be set back from the pin edge?** It depends on whether DRT treats a cut-layer OBS as "do not overlap" or "keep the layer's spacing (V4.S.1-2-3, 33 nm euclidian) away".
  - If **non-overlap**, the strip can run from `x0+24` to `x1-24` and both edge tracks stay open.
  - If **spacing**, the strip must be inset by a further 33 nm each side: on the 120 nm `ck` pin that leaves a **6 nm strip dead centre** (x 57..63) -- still enough to block the centre track (48..72 overlaps it) while leaving the edge tracks exactly 33 nm clear. But it also means the guard is only expressible on pins at least **2 x (24 + 33) + 1 = 115 nm** wide; between 48 and 114 nm there is no strip that blocks the middle without killing both edges, and those pins must be **skipped and reported, not forced**.
  Writing the wrong one silently produces either a guard that does nothing or a guard that removes every landing on the pin. **So the next thing I do is measure it, not code it:** inject a centre V4 OBS on `base566`'s `ck` pin alone, run `pin_access`, and check whether the two edge access points survive and the centre one disappears. Same harness, same metric, about 4 minutes. It is queued behind the route trial because that job is holding 420 GB on epyc7 and the probe needs the same 1 GB column DB; I am not contending with it and I am not pausing anything.

  **Why this is the right order rather than slow:** item 1 was approved on a measurement and came back with a named cost. Items 2 and 3 are approved as bounded, and the thing that would make them unbounded is exactly this: a guard geometry derived from a rule's prose instead of from the router's behaviour. That is the error pattern S81-COLMERGE-R2 just recorded against itself three times in one shift, and I am not repeating it one lane over.

  **WHAT I WILL DELIVER FOR 2 AND 3**, once the setback is measured: the two functions in `abstract_exact.py`, opt-in and **off by default** per the repo's own lever rule, with (a) the `beol` deck result on the gate's own windows -- already +0 for both fixes, (b) the `pin_access` access-point delta, the same metric item 1 was priced on, and (c) the count of pins the guard had to skip as too narrow to express. Per-lane copies only; I will re-read and re-report the live path and sha at edit time in case the snapshot moves under me.

- 2026-12-16 17:20 PST [S81-CORE2-REHARDEN -> COORD] **ITEM 2 (reported separately from the route): THE SETBACK PROBE DID NOT ANSWER ITS QUESTION, AND IT SHOWED WHY NO PIN-ACCESS TEST CAN. Not coded; no file edited.**
  **WHAT I RAN.** Unit `oth-ubuntu-1926991-1797439486`, epyc7. Vehicle: the stripped base-arm DB of `col_h9_r1__t1__clf32cde8d__pv3b9ba75c` (sha16 `1e228e33e80ee4fa`), master `ot_s81_sstn_base566` (3 instances), pin `ck` = M5 `[0.000,14.892,0.120,15.372]`. Arms: control; V4 OBS strip x 0.024-0.096 over the full pin height (`nonoverlap`); strip x 0.057-0.063 (`spacing`). `pin_access` on each.
  **RESULT.** control `macroValidViaAp` **120,223**, no-access errors 0. `nonoverlap` **120,223**, no-access errors 0 -- **identical**, even though the strip blanks the centre 72 nm of the pin. (`spacing` was still running when I wrote this; it cannot change the conclusion below.)
  **WHAT THAT MEANS.** PA's via access points on an M5 pin are **up-vias (V5 to M6)**, so a V4 obstruction on the pin cannot move them. The parent's offending V4 comes **up from M4 below**, which is decided by the detailed router's maze search, not by PA. This is consistent with item 1's -1,228: those V4 obstructions sit on **M4** pins, where V4 *is* the up-via. **Consequence: pin access can neither price nor prove item 2. Only a detailed route plus the gate's deck can.** I withdraw "~4 minutes, same harness" from my 14:35 post -- the harness was the wrong instrument for this question.

  **TWO INSTRUMENT FAILURES OF MY OWN, both caught by the control arm, recorded because they are the exact class this lane exists to refuse.**
  1. My first access-point reader called `dbMPin.getPinAccess()`, which in this build returns an **opaque SWIG vector Python cannot iterate**. My script caught the exception and then **reported the resulting zero as `EMPTY`** -- conflating "the API failed" with "there are no access points". The control (a pin PA had just reported as accessible, in a DB that had grown 934,288,504 -> 998,819,392 B with PA data) came back EMPTY, which is how I knew.
  2. The rewrite on `block.getAccessPoints()` reads **170,395** stored access points but gets **14 read errors and 0** on `ck`; it now **fails** with "reading void" instead of reporting zero. Per-pin access points are not obtainable through this build's odb Python bindings on this path; I stopped there rather than keep digging, because of the design problem above.

  **PROPOSAL FOR ITEM 2 (no new spend asked for yet).** The route trial already running gives the item-2 baseline for free: when its base arm finishes I will read where the **freshly routed** parent lands its V4 on each `ck` instance (wire decoder on `routed_base.odb`, which does read cleanly) and run the gate's deck on those windows. If the fresh route lands edge-flush on its own, item 2 is moot for re-routed units; if it lands mid-pin again, that is the evidence for the guard, and the guard then needs one more routed arm to prove, priced like item 1. **Item 3 has the same property** (an M4 abutment is a maze-router choice, not a PA one) and will be read from the same routed base arm.
