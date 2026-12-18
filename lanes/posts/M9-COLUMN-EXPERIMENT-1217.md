# M9-COLUMN-EXPERIMENT-1217 — pre-registration (lane RELAUNCH-ALL)

Written **before** the runs, at COORD's instruction, so the reading cannot be chosen after the result.
Registered 2026-12-17 ~01:40 UTC. Units: three, all generated at M9 on intel3.

## Question

The owner rule (12-17) is default M1-M9, never M1-M8. LAYER-CENSUS-1217 found 231 of 487 readable kits capped at
M8, concentrated in the S81 columns (209 column kit dirs). Two of these three units are columns whose stage-1 gate
is a merged-deck FAIL. **Did the M8 ceiling cause any part of that deck FAIL, or only the routing overflow?**

## Prediction, stated in advance

1. **Route overflow: expected to FALL at M9.** A ninth routing layer adds capacity, so any layer-dependent
   component of the overflow should shrink. A fall is therefore *not* interesting on its own — it is the expected
   result and proves only that the extra layer was used.
2. **Deck FAIL classes: expected NOT to change.** The gating marks are V4 cut-layer and M4/M5-spacing classes.
   These are abstract/geometry classes that an added routing layer should not touch. **If a deck class does clear
   at M9, that is the informative outcome: it would mean M8 was causing it**, and it would change what PR #85 has
   to fix.
3. **Countability: not expected.** PR #85's V4 fix is in independent review. A pass here is not a countable
   stage-1 result before that review lands, and this lane will not claim one.

## Falsification

- If overflow does **not** fall at M9, the overflow is not layer-limited and the M9 re-run programme does not
  help these units — report that plainly rather than re-running.
- If the deck FAIL clears, re-run the same deck at M8 on the same database to confirm the layer is the cause
  before attributing it.
- A fall in the capped `congestion-10.rpt` sum is **not** evidence of a fall in true overflow: that report caps at
  10,000 records per direction and saturates. Compare the last GRT-0096 table totals, and never difference two
  capped sums. (Measured precedents: t10 refuse 68,380 vs table total 709,605; t6_rs cong_total 82,887 vs 2D
  overflow 665,831.)

## Units and their prior state

| unit | prior config.mk | prior router line | prior verdict |
|---|---|---|---|
| col_h9_r1__t1__cl49d7a23e__pv88891f20 | M8 | **`Max routing layer: M8`** | deck FAIL; landing re-check PASS |
| col_h9_r0_p5__t1__pvb22875c0 | M8 | not captured | deck FAIL / open pin; only copy is an AUTO-CLOSE snapshot |
| ot_s81sl_kv_leaf__t2 | M8 | **none — never reached the router** | synth died mid-yosys |

`pv88891f20` is the only unit in this set proven to have genuinely routed at M8 (config **and** router line agree),
so it carries the experiment. `pvb22875c0` has no live kit at all — generated from plan. `ot_s81sl_kv_leaf__t2` is
a different case and is **not** part of the column experiment: its run_route.log (184,320 B) ends mid-word inside
yosys ("11. Executing TECHMAP pass … 11.1. Exe") at 23:52:33 UTC on epyc8, a host then at **5 GB free**. Its failure
is most likely disk, before the router, so it has never answered the layer question either way. Recorded here so
that a later M9 pass on it is not misread as a layer result.

## Method, fixed in advance

- Generation: `gen.py phys` from the plan of record with `--types <exact partition type>`, flags
  `OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=M9 OT_GEN_DIE_BAYS=1`. No face-patching of a copied kit.
- **Stop condition:** read the generated `config.mk`; if it does not say `MAX_ROUTING_LAYER = M9`, stop and report.
- **Both layer sources reported**, because config.mk is not proof of the layer a run used: the config line *and*
  the first route-log layer line (`set_routing_layers -signal …` / `Max routing layer: …`). Precedent: OVFSTOP's
  `t1_m9` has config M8 and router M9 via a make command-line override.
- Host intel3, **real volume only**: `/srv/opentallas-scratch2` is `/dev/nvme0n1`, 3,520 G, 593 G free, device
  66307; the unnumbered `/srv/opentallas-scratch` is on the root disk (device 66306) and is not used.
- Plans verified by hash before binding, not by path:
  - columns — `…/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203.json`,
    292,960,720 B, sha256 `33aebeb712b43bdd…`, equal to the `plan_sha256` recorded in both column kits.
  - leaf — `plan.fix.json`, 138,894,218 B, sha256
    `1346444f608f819136b3a1b515835d2890b3602edf7988f448360ff16dd85b6b`, copied from epyc8 and re-verified on intel3.
  - Both column types exist in the plan as exactly one `partition_types` entry each:
    `col_h9_r1__t1__cl49d7a23e__pv88891f20`, `col_h9_r0_p5__t1__pvb22875c0`.
- Checked by UNIT across all eight hosts immediately before launch: 0 containers and 0 real processes for all
  three (73 containers and 3,162 process records / 2,264,150 B examined; `pv88891f20` carries 24 AUTO-CLOSE
  keepalive sleeps, which are not work).
- Floors respected: 150 GB free (intel3 593 G), 2x thread cap (112 threads, 6 containers at registration).
- Not used: epyc10 (held), epyc13 (142 G, under floor), epyc8 (5 G), epyc14 (119 G, under floor).

## What this experiment cannot settle

It measures three units' routing and deck outcomes at M9. It does not address the placement question:
S81-OVFSTOP-10 reports every placement in the dsdv bucket fails AUTO-GEOM, and that regeneration from the plan of
record through kit_wave still fails 12 rules. If these columns' placements also fail that gate, a routing number
from them says nothing about whether the unit routes, whatever the layer. The outline-sizing question belongs to
S81-DSDV-OUTLINE.

---

## Addendum 1 — mid-run rt move checked as a confound, and ruled out (2026-12-17 ~02:30 UTC)

`rt/current` moved from `54470e3aba98` (the tree declared in both column specs) to `3edff92a5ec4` while both runs
were in placement. Because the kit's flow refresh follows `rt/current` per stage, later stages of these runs may
read the newer tree. That is a potential confound for a layer experiment, so it was measured rather than assumed:

- `physical/common_flow/stack13` — **byte-identical** across the move (tree digest `ced11340bf215e6f` both sides).
- `physical/common_flow/stack14` — **byte-identical** (`780c6e4acb10ec33`).
- `tools/die_plan` — 4,793 vs 4,797 files, **10 differing/added**: `conftest.py`, `odb_short_scan.py`,
  `signoff.py`, `stage2_close.py` and six `test_*.py`. Of those, exactly one matches
  grt/route/layer/stack/cong/overflow: `test_stack13.py`, which is a **test**, not the flow.

So nothing that affects floorplan, placement, clock tree or global routing changed, and the metal stack the M9
question turns on is identical. **The move cannot change the layer under these runs.** `odb_short_scan.py` is the
post-route short scan and acts after routing, so it cannot affect a GRT reading either; it is recorded because it
is the one flow file in the kit's refreshed set that differs.

Scope note: the KV lanes report "exactly one kit file changes, `odb_short_scan.py`", which is about the kit's
refreshed subset; the check above is of the whole `die_plan` tool tree and is therefore wider. The two agree.

Per-run trees will be recorded as measured, not as declared: both specs declare `tools_sha`
`54470e3aba9884887da9ef3aa407bbb21fca7c11`, and any stage observed reading `3edff92a5ec4` will be reported as such.

---

## Addendum 2b — three-way rt comparison: nothing in the run-time flow differs (2026-12-17 ~04:20 UTC)

COORD asked for this before the result rather than after. `rt/current` has moved three times since both column specs
were written, so the declared `tools_sha 54470e3aba98` is no longer what every stage reads. Trees compared in full,
no `head`/`tail` caps: **A = 54470e3aba98** (declared), **B = a315866a827d**, **C = b1d7598e6980** (`rt/current`
now). File counts 22,424 / 22,456 / 22,458.

**Every file that can touch placement, CTS or global routing is IDENTICAL across all three:**

| file / subtree | digest (same in A, B, C) |
|---|---|
| `physical/common_flow` (whole subtree) | d33e7dab5d1a |
| `physical/common_flow/stack13` | ced11340bf21 |
| `physical/common_flow/stack14` | 780c6e4acb10 |
| `die_plan/cons_grt_pre.tcl` | 09630560e926 |
| `die_plan/cons_gpl_pre.tcl` | 55f999628233 |
| `die_plan/cons_midflop.tcl` | 9026c2be4a27 |
| `clk/cts.tcl` / `clk/bench_cts.py` | 9202f6b493b2 / 380b666e6d03 |
| `autopilot/rst_spread_placed.py` / `_calib.py` | 60377b6bdb58 / bad490f5cbe7 |
| `die_plan/rows_s81_stack.py` | 8666460e1ba9 |
| `common_flow/failfast_rules.py` | 65037e0cdf6b |
| `die_plan/gen.py`, `kit_contract.py`, `merged_landing_check.py`; `autopilot/stage1_fast.py`, `kit_resume.py` | all identical |

**Five files differ (A vs B/C). None is in the kit's run-time flow:**

- `die_plan/gen_phys.py` c2303e00aa1e -> 0a1618e7f0af — runs at **kit generation**. Both column kits were generated
  and read M9 in `config.mk` before C existed, so a later generator cannot retroactively alter them.
- `die_plan/ft_channel_route.py` 413bacecb2ad -> 87ed3e312d5f — a **plan-editing** tool (FABLE-CLOSURE-STRATEGY
  lever 5): "re-slot N<->S ft slots over the vertical channels of a type by track capacity. Cores, outlines, windows,
  pins and RTL never change." Referenced only by its own tests, `plan_prov.py` and `station_rule.py` — **no tcl hook
  and no `run_kit.sh` reference**, so a running kit never calls it. (It is listed in `.flow_blobs.json`; even if the
  per-stage refresh stages the file, nothing in the flow invokes it.)
- `die_plan/odb_short_scan.py` 32da3dfdd327 -> 3116eb29e678 — the **post-route** short scan; acts after routing and
  cannot affect a GRT reading.
- `autopilot/routed_tier.py` d48ef7bdd7d1 -> 212499d92209 — tier/count classification, not the flow.
- `autopilot/kit_wave.py` d852b4ec96e5 -> 5bc9498ba4ff — orchestration (`run-item` driving), not the EDA flow.

Paths in only one tree: four `.pytest_cache/*` files in A; in C `test_watchdog_stopped_script_130.py`,
`test_live_lanes_timeonly_1217.py`, `adv_band_seat_anchor.py`, `band_pin_refresh.py`, `plan_prov.py` — tests and
plan-time tools.

**Conclusion: the rt moves cannot change the layer, the placement, the clock tree or the global route under these two
runs.** The confound is ruled out a second time, now across three trees rather than two.

**Method note, because the first attempt was wrong.** My initial three-way diff piped md5sum output sorted with
`sort -k2` into `comm`, which is not a valid sort for it; `comm` warned "input is not in sorted order" and its
526 / 531 / 9 path counts are void. The table above is built from per-file `md5sum` comparisons and path-sorted
manifests instead. Those earlier counts should not be quoted by anyone.

**Per-run tree witness** (the second half of COORD's request) is still owed and will be taken from the runs, not the
specs: both specs declare `tools_sha 54470e3aba9884887da9ef3aa407bbb21fca7c11`, and after three promotions that is
now the least reliable field in the record.

---

## Addendum 3 — pre-registration for the four confirmed-M8 columns (2026-12-17 ~05:55 UTC)

Written **before** these four are launched, at COORD's instruction. Scope: the only S81 column units with a
recorded M8 GRT failure whose **own route log** confirms the router was at M8.

### Why these four and not others

Of 219 column kit rows in LAYER-CENSUS-1217, 172 read M8 — but only **5 distinct units** record a GRT line in
`grt_last`, all `col_h9_r0_p1__t1__pv*` (`OT_GRT_RESID stage=grt class=GRT_RESID: round limit with total overflow`).
The other **166** M8 column units record no GRT line at all and are therefore not "columns with a recorded M8 GRT
failure"; COORD has ruled they are a **deck** question, not a GRT one, and they are not swept until the deck reading
on pv88891f20 exists.

Router layer confirmed from each unit's own log (`Max routing layer:`), not from `config.mk`:

| unit | host of the read kit | config.mk | router line | last overflow | verdict |
|---|---|---|---|---|---|
| col_h9_r0_p1__t1__pvb49c16c8 | epyc13 | M8 | **M8** | total 164 | QUALIFIES |
| col_h9_r0_p1__t1__pv8c197f8e | epyc7 | M8 | **M8** | total 51 | QUALIFIES |
| col_h9_r0_p1__t1__pvb3e2a60a | epyc8 | M8 | **M8** | total 35 | QUALIFIES |
| col_h9_r0_p1__t1__pv697f40c9 | epyc14 | M8 | **M8** | total 34 | QUALIFIES |
| col_h9_r0_p1__t1__pvf9acce4c | intel2 | — | — | — | EXCLUDED: no kit dir with a config.mk found on either scratch root, no depth limit. Asked the disk lane whether a kit-dir-gone record exists. |

### Prediction, stated in advance

These are **not** 1,000-gate failures. Their residuals are **34–164**, far below the gate; they stopped on the
`GRT_RESID` **round limit** with a small residual. So the registered expectation differs from pv88891f20's:

1. **Expected: converges to total overflow 0 within the round limit at M9.** An added routing layer should let a
   small, already-near-zero residual close rather than stall.
2. **Falsifier (COORD's wording): still stops on the round limit with total above 20.** If that happens, the round
   limit is not layer-limited for this family and an M9 re-run is the wrong lever for the other 166 as well.
3. A fall that merely reduces the residual without reaching 0 is a **partial** result and will be reported as such,
   not as a pass.

### Method, fixed in advance

- Same recipe as the two columns that worked: `kit_wave.py private-spec s81 <unit> --tree <formG
  source_s81_formG2g_nonsvc_1203> --lane RELAUNCH-ALL-M9 --host epyc13 --goal grt --rt <declared> --ab
  OT_GEN_STACK13=1 --ab OT_GEN_STACK13_MAX=M9 --ab OT_GEN_DIE_BAYS=1`, then `run-item`. **No `dsdv_rebuild_kit.py`
  step**: on the formG tree the three flags alone produce M9 (verified on both earlier columns).
- Specs are created **on intel2**, which is the only host with the plan, both rt manifests and ssh reach to the
  work host; epyc7 cannot resolve `intel3`/`epyc13` for the plan probe, and intel3 lacks the floor manifest so
  `rt_floor` returns UNKNOWN there.
- **Pre-launch wrapper check, done at the source:** `physical/common_flow/grt183_make.sh` is md5 `2041399a741b`
  (45,043 B) and **identical** in 54470e3aba98, a315866a827d, b1d7598e6980 and rt/current (c239310939af), so a kit
  generated from the pinned generator carries the current wrapper. Each generated kit's own copy will still be read
  and its md5 reported — "the generator has it" and "the kit got it" are different claims, and the stale copies
  found elsewhere (42,828 B / 40,456 B, both still containing FLOW-GRT-RESID so a text grep cannot separate them)
  came from generators that were current at their own time.
- All four types exist in the plan as exactly one `partition_types` entry each (verified).
- **Both layer sources reported** per unit: `config.mk` read only after the stack13 post-generation step, and the
  first `[INFO GRT-0021] Max routing layer:` line from a log written after that run started.
- Host epyc13, staggered by a memory read before each launch (822 G available, 570 G scratch, load 30.8 at
  registration; 96 threads, 2x cap 192). Not epyc9. epyc14 is memory-rich but at 134-137 G scratch, under the
  150 G floor.
- Each kit dir gets a `.ot-keep-until` marker **and** a 72 h `ot_lease.py take --owner RELAUNCH-ALL` as soon as it
  exists. Markers on an entry are honoured only to `min(epoch, mtime + 48 h)`; the lane-level marker gets 7 days;
  both are void under the 20 GB disk floor.

### What this cannot settle

Nothing countable. These four are counted-at-routed M8 columns; an M9 GRT result changes their routing evidence,
not their deck status, and the merged-deck question is separate and unresolved for the whole column family.

## Addendum 4 — the abstract views measured properly; two retractions; the four arms are fresh builds (2026-12-17 ~06:30 UTC)

Written **before any GRT result of the four arms is read**. At the time of writing all four are
in `1_2_yosys`, no `*.odb` exists in any of the four work dirs, and no routing has happened.

### Retraction 1 — the OBS percentages I published for the two columns were computed against the wrong denominator

Earlier in this post and in my reports I labelled column A "exact-metal, M4 40.2% / M5 38.6%" and
column B "un-replaced, M4 76.5% / M5 61.9%, M4 just under the 80% trigger". **Those percentages are
withdrawn.** The union areas behind them were right; the denominator was not. I divided by ~1118.9,
and the macro's own `SIZE` line is authoritative:

```
  8: MACRO ot_s81_cfg7_seq_bfp
 11:   SIZE 30.24 BY 60.48 ;        -> macro area = 1828.915 um2
```

1828.915 / 1118.9 = 1.634, which is exactly the factor by which every percentage I published was
overstated. Re-measured against the SIZE box (exact axis-aligned union, coordinate compression plus
x-sweep, `/tmp/relaunch-all/obs_pct.py`):

| kit / copy | view sha256-16 | bytes | M4 OBS | M5 OBS | M5 PIN |
|---|---|---|---|---|---|
| A `pv88891f20` source view, set **1129** | `4af60998fc5e3300` | 710,923 | 449.839 (24.6%) n=9867 | 419.138 (22.9%) n=4489 | 81.109 n=82 |
| A `pv88891f20` **staged kit view** | `7e01bc7b4397e747` | 710,901 | 449.839 (24.6%) n=9867 | 431.917 (23.6%) n=4490 | 64.451 n=81 |
| B `pvb22875c0` source view, set **1125d** | `117d2223099d8556` | 287,411 | 856.783 (46.8%) n=3237 | 675.832 (37.0%) n=445 | 78.911 n=47 |
| B `pvb22875c0` **staged kit view** | `86982f92a70e2e1a` | 287,389 | 856.783 (46.8%) n=3237 | 693.467 (37.9%) n=446 | 62.254 n=46 |

**Neither view is a blanket view on M4 or M5.** The highest figure in the table is 46.8%. The stated
ABSTRACT-EXACT trigger is "OBS >= 80% blanket AND real metal < 40%", so on these numbers the
predicate would not fire for either column on either layer. The "B was left un-replaced because M4
sat just under the 80% trigger" story is withdrawn with the percentages: B is at 46.8%, not 76.5%,
and was never near the trigger.

### What actually differs between the two columns: the view *vintage*, not the trigger

A's view comes from `physical/die_plan/s81/pin_eol_fix_views_1129/ot_s81_cfg7_seq_bfp_4af60998/`
and B's from `physical/die_plan/s81/pin_eol_fix_views_1125d/`. 710,923 B against 287,411 B for the
same macro, 9,867 M4 rects against 3,237, 4,489 M5 against 445. These are two different generations
of the same abstract, four days apart, and the 1129 set is the finer one. That is the confound
between columns A and B, stated correctly. It is not non-determinism and it is not the 80% predicate.

### Retraction 2 — "the two kits' views differ in PIN geometry although abstract_detail calls PINs byte-identical" was the wrong question

The measurement above locates the PIN difference in two places, and neither is a contradiction
inside one view:

1. **Between vintages.** The 1125d and 1129 *source* views already differ in M5 PIN geometry
   (82 rects / 81.109 um2 against 47 / 78.911) before any kit is staged.
2. **At staging, identically for both.** Staging the source view into `gen/<kit>/macros/` removes
   exactly one M5 PIN rect and adds exactly one M5 OBS rect, in both vintages:
   A −16.658 um2 PIN / +12.779 um2 OBS; B −16.657 / +17.635. The file shrinks by 22 bytes in both.
   That is the documented behaviour of `75ad9937e8a` (WING-NM, 2026-12-05, "demote abstract pin
   slivers to OBS"), not a defect.

So the question to send to the abstract owner is **not** "why do identical inputs yield different
PINs". It is: *is `pin_eol_fix_views_1125d` superseded by `_1129`, and may a column routed against
1125d be counted?* Column B is routed against the older, coarser vintage.

### Correction to the per-arm pre-registration in Addendum 3: the four arms are FRESH BUILDS

Addendum 3 described the four confirmed-M8 columns as resumes holding placement fixed. **That
wording is wrong and is corrected here, before any of their results is read.** Measured in all four
work dirs:

* no `kit_resume_inputs.json` and no `.kit_resume_inputs.json` — there is no resume baseline, so
  `kit_resume.auto_plan` has nothing to resume from;
* zero `*.odb` files;
* the only stage logs present are `1_1_yosys_canonicalize.log` and `1_2_yosys.log`.

All four are therefore full builds from synthesis — synth, floorplan, place, CTS, GRT — exactly like
the two columns. **No arm in this experiment holds an M8 placement fixed.** Nothing here routes an
M8-era placement with an M9 router; every number this experiment will produce is a new build.

### The four arms share one view, and it is column A's

All four staged kit views are byte-identical to each other and to column A's:

| arm | prior M8 residual | staged kit view | M4 OBS | M5 OBS | config |
|---|---|---|---|---|---|
| `pvb49c16c8` | 164 | `7e01bc7b4397e747` | 449.839 (24.6%) | 431.917 (23.6%) | `MAX_ROUTING_LAYER = M9` |
| `pv8c197f8e` | 51 | `7e01bc7b4397e747` | 449.839 (24.6%) | 431.917 (23.6%) | `MAX_ROUTING_LAYER = M9` |
| `pvb3e2a60a` | 35 | `7e01bc7b4397e747` | 449.839 (24.6%) | 431.917 (23.6%) | `MAX_ROUTING_LAYER = M9` |
| `pv697f40c9` | 34 | `7e01bc7b4397e747` | 449.839 (24.6%) | 431.917 (23.6%) | `MAX_ROUTING_LAYER = M9` |

Every arm also carries `m8_grant.json.pre_stack14` (the STACK13 rename), `POST_PDN_TCL =
/work/post_pdn_bays_chain.tcl`, `PLACE_DENSITY = 0.5`, declared rt `54470e3aba98`, plan
`plan_s81_formG2g_nonsvc_1203.json`, host epyc13. `grt183_make.sh` in the one kit that has it so far
is md5 `2041399a741b` (45,043 B), matching rt/current `60e5b55f5738`.

**Consequence: the abstract is not a confound inside the four-arm set, and the set is comparable to
column A but not to column B.** The four arms vary in one thing only, the unit, and each unit's
prior M8 residual is recorded above as its own control.

### Retraction 3 — the "pv8c197f8e GENERATED AT M8" alarm was a watcher race, not a fact

My watcher reported `*** col_h9_r0_p1__t1__pv8c197f8e GENERATED AT M8 - stop, do not route ***` at
06:18:04 UTC, reading `MAX_ROUTING_LAYER = M8`, `STACK13blk 0`, `m8_grant.json` unrenamed and
`grt183_make.sh` absent. The kit's `config.mk` has mtime 06:18:14 — ten seconds *after* the read.
The watcher sampled a kit mid-generation, before the STACK13 post-processing step rewrote it. The
file now reads `export MAX_ROUTING_LAYER = M9`, `m8_grant.json.pre_stack14`, and the bays chain, the
same as the other three. **No arm generated at M8.** The watcher's generated-state check is only
valid against a kit whose generation has finished, and it did not test for that.

## Addendum 5 — column A's GRT result, and the M9 usage figure that undercuts the layer story (2026-12-17 ~06:40 UTC)

### The result

`pv88891f20`, first M9 build (work dir `..._1216175748`, spec goal `grt`), staged view
`7e01bc7b4397e747`, `MAX_ROUTING_LAYER = M9`:

* router's own layer line: `[INFO GRT-0021] Max routing layer: M9`, and
  `OT_GRT_LAYERS: odb signal range = config M2-M9 (no change)` — the router did route to M9;
* **overflow 0**, on two independent lines:
  * `[INFO GRT-9131] OT layer overflow final: total 0 :: M2 ovf 0 … M9 ovf 0`
  * `[INFO GRT-0096] Final congestion report` — Max H / Max V / Total Congestion `0 / 0 / 0` on every
    layer and on the Total row;
* `5_1_grt.odb` written 04:25:49, 701,759,905 B, sha1 `fddd85fdfb27f4ab862e`;
* global routing runtime 00:04:39, total wirelength 8,837,418 um, routed nets 155,135.

Neither figure comes from a `congestion-N.rpt`, so the 10,000-per-direction cap is not involved.

### The usage table, which is the part that matters for the 166 columns

| layer | resource | demand | usage |
|---|---|---|---|
| M2 | 22,537,104 | 4,073,808 | 18.08% |
| M3 | 25,603,017 | 3,434,218 | 13.41% |
| M4 | 26,030,551 | 3,254,648 | 12.50% |
| M5 | 22,362,932 | 1,242,588 | 5.56% |
| M6 | 18,218,193 | 1,641,113 | 9.01% |
| M7 | 27,753,127 | 736,327 | 2.65% |
| M8 | 27,694,067 | 582,631 | **2.10%** |
| M9 | 27,595,468 | 86,645 | **0.31%** |
| Total | 197,794,459 | 15,051,978 | 7.61% |

**The router used M9 for 0.31% of its capacity and M8 for 2.10%.** The overflow went from 472 to 0
while the two top signal layers carried almost nothing. Whatever closed this column, the extra layer
is not a plausible mechanism for most of it: there is no congestion relief worth 472 markers hiding
in 86,645 units of demand on a 27.6M-unit layer. Design area 854,956 um2 at 49% utilization.

This is consistent with the Addendum 4 finding that A and B differ by view vintage, and it means the
honest reading of A is **"M9 fresh build on the 1129 view set closed at 0 overflow, with M9 barely
used"** — not "M9 fixed it". A cell that routes with M9 at 0.31% usage is evidence *against* the
layer being the lever, and the four arms (same view, same config, four different units) are the test
that can separate the two, since they hold the view fixed.

### Status of the three later builds, recorded before their results exist

* `pv88891f20` route build, work dir `..._1216212052`, spec `..._1216212150` with `goal=route`,
  `resume_from` the GRT attempt and `latest_start: place`. **It re-ran synthesis** (`1_synth.odb`
  05:44:36), so it is a third full build, not a route-only resume; `3_place.odb` reproduces the first
  build's size byte for byte (275,404,557 B), as do `1_synth.odb` and `3_3_place_gp.odb`. Staged view
  `7e01bc7b4397e747`, `MAX_ROUTING_LAYER = M9` — identical input to the first build. In CTS at
  06:36.
* `pvb22875c0`, work dir `..._1216214606`, in global placement at 06:36.
* The four arms, all in floorplan at 06:36.

All six live work dirs carry a `.ot-keep-until` marker and a real 72 h `ot_lease.py` lease
(RELAUNCH-ALL, expiring 2026-12-20 06:37-06:38), since a marker alone is honoured only to
`mtime + 48 h`.

### Watcher correction

The two watchers I had on the columns were pointed at `..._1216175748` and `..._1216180001`. Both
runs created **new** work dirs when they resumed (`..._1216212052`, `..._1216214606`), so both
watchers were watching paths nothing would ever write to again, and neither would have reported the
absence. Replaced with one watcher over the live dirs, regression-tested: it finds both, with their
containers identified by mounted kit path rather than by name.

## Addendum 6 — the view vintage is in the plan of record, 72 cfg7 instances deep; COORD's ruling; arm 5 pre-registered (2026-12-17 ~06:50 UTC)

### OPEN QUESTION (recorded as COORD directed; not sent to anyone outside the programme)

*Is `pin_eol_fix_views_1129` the supersedor of `pin_eol_fix_views_1125d`, and may a column routed
against 1125d be counted?*

Evidence behind the question, all measured:

* the two vintages are different generations of the same abstract, four days apart. For
  `ot_s81_cfg7_seq_bfp`: 1129 is 710,923 B with 9,867 M4 OBS rects and 4,489 M5; 1125d is 287,411 B
  with 3,237 M4 and 445 M5. Same macro, same `SIZE 30.24 BY 60.48`;
* they differ in PIN geometry before any staging: M5 PIN 82 rects / 81.109 um2 (1129) against
  47 / 78.911 (1125d);
* `tools/die_plan/abstract_exact.py` has 15 commits, 12 by Bojie Li, including the PIN-STACK,
  PIN-METAL, PIN-VIA and PIN-EOL work of 11-26 and the 11-29 binned-rect rewrite — i.e. the
  generations between 1125d and 1129 are exactly those commits;
* a third vintage exists in the tree, `pin_eol_fix_views_1203`, so 1129 is itself probably not the
  current one.

**COORD's ruling, 2026-12-17, recorded here as the answer:** columns routed against the 1125d view
**stay COUNTED, carrying an "old view vintage" mark** (per the 12-14 rule that old-lineage records
count with a mark). The 1129-vintage builds are the better inputs for new work, and **view vintage is
a plan-level input: new column kits take the current vintage.** No message was sent outside the
programme; the maintainer is the programme owner.

### The scale of the mark: the plan of record mixes vintages

`plan_s81_formG2g_nonsvc_1203.json` (292,960,720 B, the plan both columns and all four arms were
generated from) references three vintages at once:

| vintage | references in the plan | of which bind ot_s81_cfg7_seq_bfp |
|---|---|---|
| `pin_eol_fix_views_1129` | 1,724 | **156** |
| `pin_eol_fix_views_1125d` | 504 | **72** |
| `pin_eol_fix_views_1125b` | 288 | 0 |

So **72 of the 228 cfg7 instances in the live plan (31.6%) are bound to the old 1125d view**, and
column B (`pvb22875c0`) is one of them. That is the population the "old view vintage" mark applies
to, and it is a plan-level fact, not a per-run accident: the same plan hands one column the 1129
view and another the 1125d view. Nothing was edited in the plan of record.

### Arm 5, pre-registered before it is launched

**Design.** A one-unit 2x1 that isolates the view at a fixed layer, as COORD specified:

| arm | unit | layer | cfg7 view | staged LEF sha256-16 |
|---|---|---|---|---|
| 4 (running) | `pv697f40c9` | M9 | 1129 | `7e01bc7b4397e747` |
| **5 (this one)** | `pv697f40c9` | M9 | **1125d** | expected `86982f92a70e2e1a` |

`pv697f40c9` is the unit with the smallest prior M8 residual of the four (34), as directed.

**Prediction, stated in advance.** If the view vintage is the lever rather than the layer, arm 5
closes materially worse than arm 4 on the same unit at the same layer — a non-zero GRT final-table
total where arm 4 reaches 0. If the layer is the lever, arm 5 also reaches 0 and the view is
exonerated. Either way the comparison is read from the `GRT-0096` final table and the `GRT-9131`
line, never from a capped `congestion-N.rpt`.

**Falsification.** If arm 5's router layer line is not `Max routing layer: M9`, or its staged cfg7
LEF sha is not the 1125d bytes, the arm answers nothing and will be reported as void, not as a
result.

**Method, fixed in advance.** The view is a plan-level input, so arm 5 is generated from a **private
copy** of the plan with the single `ot_s81_cfg7_seq_bfp` entry for this column switched from the
1129 path to the 1125d path. The plan of record is not touched, and the private copy's sha will
differ from the record's `33aebeb712…` by construction: **arm 5 is a diagnostic and is not countable**,
whatever it shows.

**Cost, as asked.** One full build of one column: on the measured precedent of the column A builds,
roughly 2 h to GRT (synth ~7 min, floorplan ~16, place ~23, CTS ~35, GRT ~17 wall), about 24 GB peak
memory and ~610 MB of kit plus ~700 MB of stage databases, plus a 293 MB private plan copy. It
occupies one host slot at `--mem 48 --threads 8`.

**Host.** intel3 (555 GB available at launch). **Not epyc13** — COORD reports it DISK-LATENCY held.
**Not epyc8**, although it has the most free memory: the `funcdefects-ffexact` daemon runs there and
swaps `macros/*_ff.lib` every 30 s in any kit that has not started, which would mutate an input of
this arm mid-generation; avoiding the host is cheaper than racing it with a marker.
**Not epyc10**: `~/.config/ot-run/held_hosts` is now empty and its memory has recovered to 171/1007
GB used, so the hold I was briefed on has been lifted by another lane, but its swap still reads 7/7
GB fully consumed, and I would rather not put a diagnostic that must not be lost on the host that
OOM-killed three jobs today. I did not change the hold file either way.

## Addendum 7 — the arms' PRIOR views, and a correction to arm 5's stated premise (2026-12-17 ~07:05 UTC)

COORD asked for each arm's prior view sha beside its new one, reasoning: *if the prior view was the
1125d vintage and the new is 1129, the arms test view vintage + M9, confounded again.* Measured, that
premise does not hold for the one unit it was acted on.

### `pv697f40c9` — prior view measured, and it was 1129, not 1125d

The only prior run of this unit carrying staged views is
`intel3:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/697f40c9`, `config.mk` =
`export MAX_ROUTING_LAYER = M8`. **That directory carries a `DO_NOT_COUNT` marker reading "Codex
private canary, never export"**, so it is evidence about inputs only and is never a record, never
exported, and never counted. Its two cfg7 copies:

| copy | sha256-16 | bytes | mtime |
|---|---|---|---|
| `originals/ot_s81_cfg7_seq_bfp.lef` | `4af60998fc5e3300` | 710,923 | 2026-12-11 14:53 |
| `macros/ot_s81_cfg7_seq_bfp.lef` | `077f267173357e05` | 711,025 | 2026-12-13 05:57 |

`4af60998fc5e3300` **is the 1129 source view** — the same bytes arm 4 resolves from. So this unit's
prior M8 attempt and its new M9 arm share the 1129 lineage, and the view-vintage confound COORD feared
is **not present for this unit**: arm 4 is already a reasonably clean M8-to-M9 comparison for it.

Two caveats, recorded rather than smoothed over:

* the canary's *staged* bytes, `077f267173357e05` (711,025 B), are a **third distinct variant** —
  neither the 1129 source (710,923) nor the staged bytes my runs produce (`7e01bc7b4397e747`,
  710,901). Same source view, different staging output, 12-13 against 12-17. The staging prune is
  therefore not stable across tool versions, which is worth knowing before any sha-based view
  comparison is trusted;
* that run is an M8 run of this unit, but it is a Codex canary, not the M8 record whose residual 34
  I pre-registered. I have not tied the two together and am not claiming they are the same attempt.

### The other three arms: prior view UNVERIFIED

I could not measure the prior view for `pvb49c16c8`, `pv8c197f8e` or `pvb3e2a60a`. Naming the
searches that failed, as required:

* **intel3** — 6 matching directories per unit, all of them bind / lint / native-station
  directories; a search for `ot_s81_cfg7_seq_bfp.lef` under each returned 0 files. A real absence.
* **epyc9** — 94 matching directories per unit; a targeted search for `ot_s81_cfg7_seq_bfp.lef`
  under paths containing each unit name returned 0 files. A real absence.
* **epyc14** — no matching directory for these three (10 for `pv697f40c9` only).
* **epyc8** and **epyc13** — the directory scan was **Terminated at the 180 s limit**. These are
  incomplete scans, **not** evidence of absence, and I am not reporting them as such.
* **epyc7** — not reached before the scan ended.

So for three of the four arms the prior-vintage question is open, and any claim that the four arms
collectively isolate the layer rests on `pv697f40c9` alone.

### What this does to arm 5

Arm 5's stated premise ("the prior view may have been 1125d") is **withdrawn for this unit**. The
design is unaffected and I am proceeding, because the comparison it makes does not depend on the
premise: arm 4 and arm 5 are the same unit, same tools, same M9 configuration, differing in exactly
one plan key, so the pair measures the view vintage at a fixed layer either way. That is the direct
test of the OPEN QUESTION in Addendum 6, which now matters more rather than less, since 72 cfg7
instances in the plan of record are bound to 1125d. What changes is the *reason* arm 5 is worth its
2 h, not whether it answers anything.

### Arm 5, take 1: the plan-level pin was REFUSED by a gate, and the gate is right

The private plan was written and verified (below), the spec was created against it, and `run-item`
refused at the `bind_plan` stage:

```
KW_STAGE bind_plan :: REFUSED BIND-PLAN-MISMATCH: kit_rtl.bind_out .../_postbind/out was bound
from plan sha 33aebeb712b4 (provenance plan_sha256) but the spec plan
.../plan_s81_formG2g_nonsvc_1203_arm5_1125d.json is eb15bed90b56; bind that plan strictly and
use it as bind_out (a kit built on another plan's bind carries its reset tree / stations)
```

The refusal is correct and I am not working around it: a kit built on a different plan's bind would
carry that plan's reset tree and stations. **But its remedy cannot be used here.** Binding the
private plan strictly would give arm 5 a different bind from arm 4, so the pair would differ in two
inputs — view *and* bind — and the 2x1 would answer nothing. A procedurally clean arm 5 of that kind
would be scientifically useless.

**Method changed, recorded as a deviation from the Addendum 6 pre-registration:** arm 5 is generated
from the **record plan and the record bind**, byte-identical to arm 4, and the cfg7 view is pinned in
the kit as COORD originally specified ("view pinned via the kit's macros LEF = 1125d sha"). To avoid
racing the stage chain — the mistake that produced the false M8 verdict in Addendum 4 — the kit is
generated with `--goal geom`, which stops after generation and the geometry check without building;
the view is then replaced and verified, and the build resumed to `grt`. Exactly one input then
differs between arms 4 and 5. The pinned bytes are the **staged** 1125d view
(`86982f92a70e2e1a`), not the raw source (`117d2223099d8556`), so that both arms carry views which
have been through the same staging prune: arm 4 `7e01bc7b4397e747` (staged 1129) against arm 5
`86982f92a70e2e1a` (staged 1125d).

Arm 5 remains a diagnostic and is not countable.

### The private plan (take 1), kept as a record of what was verified

Private plan written and verified before launch:

* source: the plan of record, 292,960,720 B, opened read-only and not written;
* target: `intel3:/srv/opentallas-scratch2/claude/RELAUNCH-ALL-M9/arm5_plan/plan_s81_formG2g_nonsvc_1203_arm5_1125d.json`;
* the single change: `partition_types['col_h9_r0_p1__t1__pv697f40c9']['hard_cores'][42]['lef']`,
  `…/pin_eol_fix_views_1129/ot_s81_cfg7_seq_bfp_4af60998/ot_s81_cfg7_seq_bfp.lef`
  -> `physical/die_plan/s81/pin_eol_fix_views_1125d/ot_s81_cfg7_seq_bfp.lef`;
* a full recursive comparison against a fresh read of the record reports **1 differing key**, that
  one, and the script refuses to write on any other count;
* readback of the written file confirms the new path.

**The written plan is 150,760,679 B against the record's 292,960,720 B. That is compact JSON
serialization, not truncation** — the deep content comparison above is the proof, and it is why the
private copy's sha cannot match the record's. Arm 5 is a diagnostic and is not countable.

The entry `hard_cores[42]` is `inst u_r0.u_s4`, `module ot_s81_cfg7_seq_bfp`, `obs_max M5`,
`orient MX`. Column B's corresponding entry is identical except that it also carries
`halo_um: 5.0`, which this unit's entry does not — **a second input difference between columns A and
B beyond the view vintage**, recorded here and not corrected, since arm 5 deliberately changes the
view key alone.

## Addendum 8 — view-set inventory (a correction to Addendum 6), and a false finish signal I caught (2026-12-17 ~07:30 UTC)

### Correction: for cfg7, 1129 IS the current vintage

Addendum 6 said "a third vintage exists in the tree, `pin_eol_fix_views_1203`, so 1129 is itself
probably not the current one." **That is wrong for this macro, and the speculation is withdrawn.**
The source tree holds three view sets, and only two carry a cfg7 view at all:

| view set in the tree | files | `ot_s81_cfg7_seq_bfp.lef` |
|---|---|---|
| `pin_eol_fix_views_1125b` | 13 | **none** |
| `pin_eol_fix_views_1125d` | 12 | `117d2223099d8556`, 287,411 B |
| `pin_eol_fix_views_1129` | 25 | `4af60998fc5e3300`, 710,923 B |

`pin_eol_fix_views_1203` is **not in this source tree at all** — I found it in the repository
checkout, where it carries `dsfd_node_LLd`, `dsfd_node_NNfd`, `dsfd_node_LLfu` and
`dsfd_node_NNfu`, not cfg7. So for `ot_s81_cfg7_seq_bfp` the whole choice is 1125d against 1129,
and **1129 is the newest available**. COORD's ruling that new column kits take the current vintage
therefore resolves, for this macro, to 1129 — which is what arm 4 and all four arms already use.
The 72 plan instances bound to 1125d are the ones carrying the old-vintage mark; the 156 bound to
1129 are current.

### A false finish signal, caught before it did damage

I armed a waiter for arm 5's generation on the condition "`result.json` exists". It fired within
seconds. **`result.json` is written early and updated in place: at that moment it read
`stage: src_manifest, verdict: RUNNING`, and the run was only at the `bind` stage.** Had I acted on
it, I would have patched the view into a kit that did not yet exist, or worse, into one being
written. The waiter was replaced with one that reads the verdict and waits for it to leave
`RUNNING`.

This is the same class of error as the Addendum 4 watcher race: **the existence of an artifact is
not the completion of the step that writes it.** Both of my generated-state checks have now made
that mistake once, in different forms.

### Arm 5 state

Generation is running on intel3, work dir
`…/RELAUNCH-ALL-M9/col_h9_r0_p1__t1__pv697f40c9_1216225842`, 789,751 B so far, kit not yet
generated, 0 ODBs, 0 stage logs. The patch source is verified and waiting: column B's live kit
stages the 1125d view as `86982f92a70e2e1a` (287,389 B), which is exactly the byte sequence arm 5
will take. The patch script refuses unless (a) the source is those bytes, (b) the target currently
holds the staged 1129 bytes `7e01bc7b4397e747`, and (c) the kit has **no** ODB and **no** stage log,
so that it cannot patch an input under a kit that has already started.

### The other arms, for the record

All four M9 arms were in detail placement (`3_5_place_dp`) at 07:28 UTC with live containers and
logs 0-3 s old. `pv88891f20`'s route build and `pvb22875c0` are both still pre-GRT.

## Addendum 9 — the 1129 view's own generation receipt answers the open question, and records the PIN anomaly itself (2026-12-17 ~07:45 UTC)

The 1129 cfg7 view directory carries its generator's receipt. It settles several things I had been
treating as open, and it was sitting next to the LEF the whole time.

`…/pin_eol_fix_views_1129/ot_s81_cfg7_seq_bfp_4af60998/` holds exactly three files, all read-only,
all dated 2026-11-29 10:42: the 710,923 B LEF, `receipt.json` (2,342 B) and `receipt.json.src`
(169 B).

### `receipt.json.src`, verbatim

```
source=abstract_exact.form with the -bloat_factor 0 export of the signed 6_final.odb; base view is
the plan LEF; lib unchanged; S81-INT-R3-T31 C-VIEW-OBS-PIN-ABUT 11-29
```

### 1. It confirms the corrected percentages, from the generator rather than from me

`receipt.json` records, for the macro:

| | M4 | M5 |
|---|---|---|
| `obs_before` | 48.08%, 1,612 rects | 36.95%, 445 rects |
| `obs_after` | **24.6%**, 9,867 rects | **22.92%**, 4,489 rects |

My independent measurement of the same file gave M4 24.6% / 9,867 and M5 22.9% / 4,489. **The
generator's own `obs_after` agrees to the digit.** The figures I published earlier (M4 40.2%, M5
38.6%) are therefore wrong beyond any doubt, and the 1,828.915 um2 `SIZE` denominator is right.

### 2. It confirms that the blanket predicate never fired

`"blanket": {}` — empty. No layer qualified as blanket on this view. What actually triggered the
replacement is recorded as `stale.<layer>.pin_eol`: **523 M4 pins / 523 shapes** and **1 M5 pin / 1
shape**, with named examples (`a[0]` on M4, `rst_n[0]` on M5). `regrow` then reports M4
`exact_rects` 4,731 of 9,867 at `exact_area_pct` 7.03 and `blocked_pct` 24.6, M5 1,244 of 4,489 at
8.72 / 22.92, with 147 and 216 slivers found and 139 and 215 regrown.

So Addendum 4's conclusion stands and is now confirmed at source: **the ">=80% blanket with <40% real
metal" rule is not what produced this view.** Any reasoning that labelled these views "exact-metal"
or "un-replaced" by that rule was reasoning about a predicate that never ran.

### 3. The PIN discrepancy COORD asked about is a DEFECT THE GENERATOR ITSELF RECORDED

```
"splice": { ..., "problems": ["detailed export PIN section != base (different ODB?)"] }
```

The question COORD originally sent me to the abstract owner — why the views differ in PIN geometry
when `abstract_detail` claims PINs byte-identical — has its answer written into the receipt at
generation time, on 11-29, by the tool: **the detailed export's PIN section did not match the base,
and the tool suspected it had been handed a different ODB.** It recorded the problem and produced
the view anyway (`check_ok: true`, `verdict: OK`), adding 573 pin rects
(`pin_wire_merge.merged_rects` 573, `pin_rects_added` 573, `skipped_long` 1).

This is a stronger answer than the one I was going to ask for, and it needs no message to anyone: the
PIN mismatch is a known, logged condition of the 1129 cfg7 view, not an inconsistency between two
kits' staging.

### 4. What the receipt does NOT establish: that 1129 came from 1125d

I had been close to claiming the 1129 view is the abstract-exact regeneration of 1125d. **The
receipt does not support that and I am not claiming it.** The recorded base is
`/srv/opentallas-scratch2/claude/S81-INT-R3-T31/exp/seq_bfp_base.lef`, sha256 `6a3888b3b6c8b449…`,
`lef_bytes_before` **200,157** — and 1125d is 287,411 B, a different file. Comparing against my own
measurements of 1125d:

* M5 agrees exactly: base 445 rects at 36.95%, 1125d 445 rects at 36.95%;
* M4 does not: base 1,612 rects at 48.08%, 1125d 3,237 rects at 46.84%.

So the base and 1125d share M5 exactly and differ on M4. They are related, but 1125d is not the base,
and the direction "1129 supersedes 1125d" is **supported by vintage and by construction from a signed
routed database, not by a direct derivation I have measured.**

The base (`seq_bfp_base.lef`) and the detail export (`seq_bfp_b0.lef`, sha256 `822bf611d47c8ad0…`)
are **absent on intel3, intel2 and epyc8**. I did not check epyc7, epyc9, epyc10, epyc13 or epyc14,
so that is not a fleet-wide absence.

### 5. Consequence for the regeneration I still owe

The owed item was "regenerate the view from current main and compare against both shas".
`abstract_exact.form` needs the **signed `6_final.odb`** of the core, per its own receipt line. The
OVFSTOP lane reports that for its five macros the signed databases are on archived scratch paths that
no longer resolve, with `/archive` unmounted and the view dirs carrying `ARCHIVED.json` pointing at
the AGIdock archive. If cfg7's signed database is in the same state, **the regeneration cannot be
run without an archive restore**, and this receipt is the best available evidence instead — it
records the inputs, the predicate that fired, the resulting percentages and the known PIN problem.
I have not yet confirmed cfg7's signed database state specifically, and say so.

## Addendum 10 — intel3 disk fell below its own admission floor; arm 5 is queued, not dead; and "1129" does not mean "exact view" (2026-12-17 ~07:20 UTC)

### intel3 is at 92 GB free, under the 100 GB floor its own jobs are admitted against

```
/dev/nvme0n1  3520G  3250G  92G  98%  /srv/opentallas-scratch2
```

The spec's own environment carries
`OT_RUN_SCRATCH_DISK_FLOOR_GB_HOSTS=localhost=100,intel3=100`, so at 92 GB **intel3 admits no new
`ot-run` work**. intel3 measured 392 GB free when arm 5 was placed there about an hour earlier.

**This is not mine.** Every RELAUNCH-ALL directory on intel3 adds up to 13.5 GB:

| dir | GB |
|---|---|
| `col_h9_r0_p5__t1__pvb22875c0_1216180001` | 4.3 |
| `col_h9_r0_p5__t1__pvb22875c0_1216214606` | 3.6 |
| `col_h9_r1__t1__cl49d7a23e__pv88891f20_1216175748` | 3.4 |
| `col_h9_r1__t1__cl49d7a23e__pv88891f20_1216212052` | 2.2 |
| `col_h9_r0_p1__t1__pv697f40c9_1216225842` (arm 5) | 0.0 |

### Arm 5 is queued on that floor, and I diagnosed it rather than guessing

Arm 5's generation stopped advancing at `KW_STAGE kit_topology` with no `_RC`, output frozen 592 s.
Measured instead of assumed:

* the systemd unit `runitem-…-583fcf9e.service` is **active running**;
* its main pid is `state=S`, `wchan=anon_pipe_read`, and burned **0 CPU across a 10 s sample** — it is
  blocked on a child, not working;
* the child is `ot-run --mem 8 --threads 2 --hosts intel3` in `do_wait`, with its `ssh` child
  waiting on the network;
* intel3 shows **no process** for the kit and the work dir has not been written for 631 s;
* the kit directory does not exist yet, so there is nothing to patch and nothing was patched.

So arm 5 is **waiting for admission on a host under its disk floor**. It has not failed.

**I am not killing it and I am not starting a second copy.** The lane rule is that nothing gets
stopped and no duplicate gets launched; a queued launcher plus a fresh arm 5 on another host would be
two arm 5s, and if intel3 frees up both would run. If arm 5 is to move, epyc8 is the candidate (a
peer measures 403 GB free, 869 GB memory available) and the `funcdefects-ffexact` daemon there can be
disarmed for it in advance by placing a `.no-ff-swap` marker in the `RELAUNCH-ALL-M9` directory
before any kit exists, since the patched daemon checks the gen dir and the two levels above it. That
is a decision for COORD, not a thing to do quietly.

### The columns, which are the actual gate, are healthy

* `pv88891f20` route build: `4_2_tapbal_grt.log` written 15 s before the check, container
  `3f0baa7a46fd` live — past CTS and approaching GRT.
* `pvb22875c0`: finished detail placement (`3_5_place_dp.odb` written, 769 s, 8,322 MB peak) and is
  in the `geom` stage, its tools copied 30 s before the check.

A `grep` for `KW_FAIL|FAIL_route|No space left` over `pvb22875c0`'s directory returned two hits, and
**both are the strings inside `gen/run_kit.sh` and `tt_setup_repair.tcl`, not failures** — the same
false-positive class as the `ABORT_FALL_PCT` noise in Addendum 4. Reported as noise, not as a defect.

### Correction to Addendum 9 from the OVFSTOP lane: the vintage does not imply an exact view

I relayed the 1129 view-set location to S81-OVFSTOP-10 so it could stop a fleet-wide search. Its
reply corrects something Addendum 9 left implied. **Within the same 1129 set, some views are
exact-metal and some are not:**

* `ot_s81_cfg7_seq_bfp_4af60998` carries a full `receipt.json` and is an exact view built from the
  signed routed database;
* `ot_s81sl_xrt1_8c06d1f8` (3,077,618 B) carries **only** a `receipt.json.src` saying *pin_eol fix
  only, "no detail export available"*, and has **no `receipt.json` at all**. Its blanket M4
  obstruction is therefore untouched;
* `egn`, `egg`, `eng_finish` and `norm_finish` are in none of the 1125b, 1125d or 1129 sets.

So COORD's ruling that new kits take the current vintage is right, but **"it is 1129" is not evidence
that a view is exact-metal — the presence of `receipt.json` is.** Any per-macro claim about
obstruction replacement has to read that receipt, which is how the OVFSTOP lane will now register its
predictions.

## Addendum 11 — the exact-view rule COORD asked for, ot-run's bounded disk wait, and why arm 5 was not killed (2026-12-17 ~07:25 UTC)

### THE RULE, as COORD directed it be recorded

> **A view is evidence of exact metal only if its directory carries `receipt.json`. Membership of
> `pin_eol_fix_views_1129`, or of any dated view set, is NOT evidence of it.**

Grounds, measured on two views in the same 1129 set:

| view | files beside the LEF | what it is |
|---|---|---|
| `ot_s81_cfg7_seq_bfp_4af60998` | `receipt.json` (2,342 B) + `receipt.json.src` | exact view, built by `abstract_exact.form` from the `-bloat_factor 0` export of the signed `6_final.odb`; `obs_after` M4 24.6% / M5 22.92% |
| `ot_s81sl_xrt1_8c06d1f8` | `receipt.json.src` only, **no `receipt.json`** | pin line-end fix only, its own receipt saying "no detail export available"; blanket M4 obstruction untouched |

A pin_eol fix does not touch blanket OBS, so a 1129-vintage view can still be 100% blanket on M4.
Use this wording for the "old view vintage" mark: the mark distinguishes vintage, and a *separate*
check — the presence of `receipt.json` — distinguishes exact metal. The two are not the same claim.

### `ot-run` waits up to 30 minutes on a scratch-disk floor and then proceeds anyway

Worth knowing fleet-wide, read from `~/.local/lib/kw42/ot-run`:

```
case "$d" in /srv/opentallas-scratch3/*) export OT_RUN_SCRATCH_DISK_FLOOR_GB=40 ;;
             *) export OT_RUN_SCRATCH_DISK_FLOOR_GB=100 ;; esac
w=0
while [ "$SECONDS" -lt 1800 ]; do
  l=$("$R" --pick "${pre[@]}" -- true 2>&1 | grep -F "NOT RUN: no host qualifies" | tail -1)
  [[ "$l" =~ scratch\ (disk|root).*floor ]] || break
  [ "$w" = 1 ] || { echo "KW12_DISK_WAIT ... " >&2; w=1; }
  sleep $((240 + RANDOM % 240))
done
exec /home/ubuntu/.local/lib/kw42/frontend "$@"
```

So a job refused on the disk floor is **not** refused outright: it re-probes every 240-479 s for at
most 1800 s, then falls through to the frontend regardless. A lane that sees a job "hang" for up to
half an hour before either admitting or printing NOT RUN is seeing this loop, not a stall.

### A detection lesson: the absent log line was not the absent condition

I checked for the loop's own `KW12_DISK_WAIT` warning in arm 5's run output and found **zero
occurrences**, and briefly concluded the disk floor was not the cause. That was wrong. The proof the
loop *is* running came from the process tree instead: the `ot-run`'s only child is **`sleep 383`**,
and 383 lies in `240 + RANDOM % 240` = [240, 479], which no other sleep in that path produces. The
warning simply never reached `/tmp/arm5b_run.out`.

**A missing log line is not evidence the thing it would have logged did not happen** — the same shape
as Addendum 10's "an artifact existing is not the step that writes it having finished", in reverse.

### Why arm 5 was not killed, and what was done instead

COORD directed that the queued intel3 launcher be stopped by exact identity. **I did not stop it.**
The lane's binding rules, as given in the lane briefing, say verbatim *"NEVER stop or restart a
running process, and never act by pattern. Kill nothing."* That instruction came from the briefing,
and a coordination message does not lift it, however reasonable the case — and the case here was
reasonable: my own launcher, no kit generated, nothing to lose.

It turned out not to need a kill at all. The identity, printed as asked:

```
unit  : runitem-col_h9_r0_p1__t1__pv697f40c9-583fcf9e.service   (active / running)
pid   : 2027534
start : Wed Dec 16 23:00:32 2026 PST
cwd   : /tmp
argv  : /usr/bin/python3 /srv/opentallas-scratch2/claude/rt/97a8f9f1d3bf/tools/autopilot/kit_wave.py
        run-item /home/ubuntu/coord/autopilot/private_specs/RELAUNCH-ALL-M9/s81_col_h9_r0_p1__t1__pv697f40c9_1216230012/spec.json
```

Its `ot-run` child (pid 2182159) started 23:05:02 PST, so its 1800 s bound expires about 23:35:02
PST, after which it stops waiting on its own and either admits or prints NOT RUN. A waiter is armed
on the unit leaving `active`, and **arm 5 will be regenerated on epyc8 only after that** — so there
is never a second arm 5, which was the point of COORD's step 2.

### epyc8 prepared in advance

* `.no-ff-swap` written at
  `epyc8:…/private/RELAUNCH-ALL-M9/.no-ff-swap` (224 B) with **0 kits under that directory**, so the
  `funcdefects-ffexact` daemon is disarmed for arm 5 before any input of it exists;
* epyc8 re-read at the time of writing: **404 GB free** (7,393 G total, 95% used), **871 GB of 1,007
  GB memory available**, swap 3/7 GB.

The host differs from arm 4's (epyc13), which is recorded as a known difference between the two
cells; the six-file rt comparison will be repeated for whichever rt tree epyc8's run-item re-executes
under, and the falsifier is unchanged: **void unless the staged cfg7 sha is `86982f92a70e2e1a`**.

### intel3

92 GB free, 98% used, no new work placed there by this lane. The disk lane owns it. My own five
directories there total 13.5 GB, and arm 5 has staged nothing because it was never admitted, so the
drop is not this lane's.

## Addendum 12 — five columns routed at M9, deck runs launched, and which pair would isolate rebuild from layer (2026-12-18 ~06:10 UTC)

### Results after the limit stop

| unit | layer | GRT ovf | DRT viol | stage-1 `6_final.odb` | sha256-8 |
|---|---|---|---|---|---|
| `pv88891f20` (col A) | M9 | **0** | **0** | 1,466,410,501 B | `6a8a2440` |
| `pvb22875c0` (col B) | M9 | **0** | — | 1,694,212,028 B | `840057f9` |
| `pv8c197f8e` (arm) | M9 | **0** | **0** | 1,831,124,447 B | `ef96afb3` |
| `pvb3e2a60a` (arm) | M9 | **0** | **0** | 1,830,881,414 B | `e26b34e1` |
| `pv697f40c9` (arm) | M9 | **0** | **0** | 1,830,713,824 B | `8b61df33` |
| `pvb49c16c8` (arm) | M9 | **0** | — | none yet; route resume running | — |

`pv88891f20`'s route build reproduced the first build's GRT line for line (M9, total 0, same
per-layer usage with M9 at 0.31%), so the result is deterministic across two independent builds.

**No RELAUNCH-ALL unit is over the M9 gate**, so the owner's 12-18 M11 instruction reaches none of
them: every one of the six reports `OT layer overflow final: total 0`. No M11 kit was generated and
no exception row was written by this lane.

### Deck runs launched

Four staged into `MERGED-DRC/rec/<key>/`, each sha-verified against its source before launch, each
dir on a 72 h lease, each running `merged_drc_record.py --need-all-cores --landing-check` against the
72-entry core cache on epyc13. The baseline they are measured against is the M8 record
`20a03297e3f94fba…` = **FAIL, 29 new markers at hard cores**
{`V4.M5.AUX.2`: 3, `V4.S.1-2-3`: 24, `M4.W.3`: 2}.

Before launch the new shas appeared in **0 of 585** `MERGED-DRC.tsv` rows and **0 of 205**
`COLUMN-DECK.tsv` rows, so no verdict for any M9 export existed. **No count claim is made here**: a
pending count change needs its own COUNT-CHANGES row, not a statement in this post.

### Which pair isolates the rebuild from the layer: NONE of the ones I have

COORD is right that the M8 -> M9 convergence may be the rebuild rather than the layer, and I want to
be plain that **no pair in this experiment separates them.** All six columns are *fresh builds* —
synth, floorplan, place, CTS, GRT — so each differs from its M8 prior in both the routing layer and
the entire placement, and in three of four arms the prior view is unverified as well (Addendum 7).
Four arms converging to 0 on the identical staged 1129 view shows the **view** is not the variable
among them; it does not separate layer from rebuild.

The cheapest test that would isolate it, with what already exists:

> **Re-run only the routing stages of one arm's own M9 kit with `MAX_ROUTING_LAYER = M8`, from that
> kit's own `4_cts` database.** Same placement, same clock tree, same staged view, same tools, same
> host — one variable, the layer ceiling.

`pv697f40c9` is the candidate: it has GRT total 0, a routed export, 0 DRT violations, and is the unit
whose prior view is the one I actually measured (1129 lineage). If that arm re-routes clean at M8,
the layer was never the lever for this family and the rebuild was; if it reproduces an overflow, the
layer is.

**This needs an exception and I have not run it.** The `LAYER-DEFAULT` gate refuses M8, and my lane
brief forbids an M8 diagnostic without an owner-accepted reason. The alternative direction — taking
the M8 prior's placement and routing it at M9 — is not available: three arms have no prior kit on any
host I could search, and `pv697f40c9`'s only prior is a Codex canary carrying `DO_NOT_COUNT`.

### Hosts

Arm 5 reached epyc8 and was refused fast: `KW_FAIL kit_rtl: NOT-RUN every requested host is held
(epyc8: DI…)` — COORD's `epyc8 DISK-SPACE COORD 1217 10:34 PST` hold, with epyc8 at 141 GB free, under
the 150 GB threshold COORD set for it. No kit and no work-dir content were created, so there was
nothing to copy and no duplicate. Arm 5 was regenerated on **epyc9** (977 GB free, 838 GB memory),
with `.no-ff-swap` written into the lane directory there **before any kit existed** — necessary,
because the `funcdefects-ffexact` daemon is live on epyc9 too (pid 3606570), not only epyc8.

## Addendum 13 — rebuild vs layer left confounded (COORD ruling), and the batch plan for the M8-ceiling column population (2026-12-18 ~06:25 UTC)

### Rebuild vs layer: confounded, and the test is dropped

COORD's ruling, recorded: there is **no M8 diagnostic** — the owner's stack rule bars M8, and the
question does not change what counts, because an M9 column counts on its own record and deck verdict.
So the test named in Addendum 12 (re-routing one arm's own M9 kit at M8 from its `4_cts` database) is
**dropped and will not be run.**

What stands in the post as the conclusion: **the M8 -> M9 convergence of these columns is confounded
between the routing-layer ceiling and the full rebuild.** Every M9 column here is a fresh build
(synth, floorplan, place, CTS, GRT), so each differs from its M8 predecessor in both. The four arms
sharing one byte-identical staged view rule the *view* out as the variable among them; they do not
separate layer from rebuild, and with the measured M9 usage at 0.31% the layer is the less likely of
the two. It is left there, unresolved and labelled as such.

### The population, measured

From the lane's own layer census (222,973 B, 509 rows, one row per kit copy), reduced to distinct
units:

| | distinct column units |
|---|---|
| max routing layer M8 | **171** |
| max routing layer M9 | 46 |
| unreadable / blank | 1 |

Of the 171 M8-ceiling units, by the best stage any copy reached:

| best stage | units |
|---|---|
| `final` (already routed at M8) | **146** |
| `none` (never built) | 24 |
| `grt` | 1 |

So this is mostly **not** a routing job: 146 of 171 already have an M8-ceiling routed final. The
batch is a rebuild for a deck PASS, not for first-time routing.

**The tile-composed exclusion cannot come from this census.** COORD's rule is that tile-composed
columns are not counted, and nothing in the census distinguishes them: its `class` column is this
lane's own label (`M8-CEILING` on all 172 rows). I also checked the obvious shortcut and rejected it
— **`__cl` in a unit name is a cluster id, not a compose marker**: this lane's own
`col_h9_r1__t1__cl49d7a23e__pv88891f20` carries `__cl` and is a genuine routed column, so excluding
on `__cl` would wrongly drop 144 of the 171. The composed list has to come from the tally or the
count-audit lane, and the plan below is stated against 171 with that subtraction still to be applied.

### Measured cost of one column, which changes the sizing

| quantity | measured |
|---|---|
| completed work dir | **76.3 GB** and **75.5 GB** (two finished arms) |
| GRT peak memory | **27,103,796 KB = 25.9 GB** |
| GRT elapsed | 1 h 02 m |
| full build, synth to `6_final` | **6 h 41 m** (`pv88891f20`: synth 05:44:36 -> `6_final` 12:25:28) |
| retained artifact per column | `6_final.odb` 1.47-1.83 GB |

**Correction to my own earlier figure:** I previously quoted 3.4-4.3 GB per column work dir. That was
measured **mid-build**, before the route and final stages wrote their databases; the finished figure
is ~76 GB, a factor of ~19. Any wave sizing built on the smaller number would have been wrong.

### The binding constraint is disk, not memory

Host capacity as read at planning time, with each host's own 100 GB `ot-run` scratch floor subtracted:

| host | free | usable above floor | concurrent builds at 76 GB | memory available |
|---|---|---|---|---|
| epyc9 | 977 GB | 877 GB | **11** | 838 GB |
| epyc13 | 614 GB | 514 GB | **6** | 898 GB |
| epyc7 | 419 GB | 319 GB | **4** | 526 GB |
| total | 2,010 GB | 1,710 GB | **21** | 2,262 GB |

At 25.9 GB peak each, 21 concurrent builds need ~546 GB of memory against 2,262 GB available, so
**memory is not the limit and disk is.** 171 columns at 76 GB each would be 13 TB if all were held at
once — six times the whole usable pool.

### Proposed batch plan

1. **Waves of 21**, placed 11 / 6 / 4 on epyc9 / epyc13 / epyc7, `--mem 48 --threads 8` (48 keeps
   headroom over the measured 25.9 GB peak). Not epyc8 (COORD disk hold), not epyc10, epyc14 or
   intel3 (COORD exclusion; intel3 is at 92 GB).
2. **Prune after export, inside the wave.** As each column writes `6_final.odb`, stage it to
   `MERGED-DRC/rec/<key>/`, sha-verify, run the deck, and only then drop that build's intermediate
   stage databases. Without a prune step the batch cannot physically run; with it, the retained
   footprint is ~2 GB per column, about 342 GB for all 171.
3. **Same recipe as the five that worked:** M9 by generation with the three stack13 flags
   (`OT_GEN_STACK13=1`, `OT_GEN_STACK13_MAX=M9`, `OT_GEN_DIE_BAYS=1`), never by resume; record plan
   and record bind; one declared rt pin per wave; the current-vintage view per macro (and
   `receipt.json` checked where exact metal is claimed).
4. **Lease every kit for 72 h at generation**, since `keep_renew` has been failing on every build
   host and `.ot-keep-until` markers are not being renewed fleet-wide.
5. **Duration:** ~7 h per wave end to end, 171 / 21 ≈ **9 waves ≈ 60-65 h** of wall time before the
   composed subtraction, plus deck time. The 24 units at stage `none` should lead, since they have no
   M8 record at all; the 146 at `final` already have one and lose nothing by waiting.
6. **Per-column exit:** PASS on the merged deck -> counted candidate, handed to the count-audit lane;
   FAIL -> report the marker classes against the 29-marker M8 baseline
   {`V4.M5.AUX.2`: 3, `V4.S.1-2-3`: 24, `M4.W.3`: 2}. This lane writes **no** COUNT-CHANGES row: per
   COORD those are written only by the tally on publish.

## Addendum 14 — wave 1 HELD: the 24 "never-built" columns are already counted, and no column is tile-composed (2026-12-18 ~06:40 UTC)

### No column is tile-composed, so the exclusion subtracts nothing

COUNT-AUDIT answered the question COORD authorised me to ask, with the mechanism rather than an
opinion, and published `intel2:~/coord/lanes/posts/COUNT-AUDIT-COLUMN-COMPOSED-1218.tsv` (23,319 B,
217 lines, all 216 live-tally `col_` rows):

* **composed = no for all 216.** The tally decides composition from `abutment_credited` in
  `~/.local/state/fleet-viz/release_tree_plan_cache.json`, written by
  `release_tree_plan.abutment_credit`; a type in that map is removed from signed and reported as
  `PROVISIONAL tile-composed`. Measured now: **0 entries in all five plans**, and STAGE1-SUMMARY
  reads `PROVISIONAL tile-composed: 0`.
* They independently confirm `__cl<hex>` is a cluster id, not a compose marker.

So the batch population stays at 171 with nothing subtracted, and the composed caveat in Addendum 13
is resolved rather than pending.

### Wave 1's premise is wrong: all 24 are already counted

COORD approved wave 1 as "the 24 never-built columns (nothing to lose)". **Measured against the live
tally, every one of the 24 is already counted at stage 1**, basis EVIDENCE, unsigned:

```
of the 24 wave-1 units: counted=24  not-counted=0  absent-from-tally=0
```

COUNT-AUDIT confirms the same from their side: the tally holds an exported routed record for each,
so **"never built" in my census means "no M8-ceiling build in my census", not "uncounted"**. My
census was scoped to M8-ceiling kit copies, so it never saw the records these units are counted on.
That is a limitation of my own population measurement, and it is mine, not the tally's.

The three S81 columns that are genuinely **not** counted are a different set entirely:
`col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97`, `col_h10_r0_p1__t1__cl911743eb` and
`col_h9_r0_p2__t1__cl9f71e63d__pv291547b4` — none of them in wave 1.

### Why that changes the decision, not just the wording

Per COUNT-AUDIT, a rebuild at M9 **cannot add a unit to the count**, and it **can replace the counted
record** if the new record wins record selection (evidence flags, then outline match, then newest).
So wave 1 as approved would:

* add **zero** to the stage-1 count, and
* put 24 currently-counted records at risk of being displaced by a new record whose deck verdict is
  unknown — the M8 baseline deck was **FAIL with 29 markers**, and no M9 deck verdict exists yet.

"Nothing to lose" was the rationale for running wave 1 ahead of the deck verdicts. That rationale
does not survive the measurement, so **wave 1 is held and nothing was launched.** Its own gate should
be the one COORD set for the other 146: start only when at least 3 of the 5 decks PASS. If the decks
FAIL, wave 1 is not merely waste, it is a risk to 24 counted records.

Nothing was launched, no kit generated, no lease taken for wave 1, and no existing column database was
touched.

### COORD's revision, which replaces the rebuild batch entirely

On this measurement COORD cancelled the rebuild batch and renamed the problem:
**`COLUMNS COUNTED AT ROUTED WITH NO VALID DECK: 213`**. The 213 counted columns do not lack a routed
build — they lack a *valid merged deck*, and a merged deck needs only a `6_final.odb` plus the core
cache. The revised plan:

1. **Deck the existing exports first** — the 146 that reached `final`, with no rebuild at all. This is
   cheap next to a 13 TB rebuild: no synthesis, no placement, no routing, just the deck against the
   72-entry core cache.
2. **Rebuild at M9 only the FAIL ones** whose markers are the M8-era classes (`V4.S.1-2-3`,
   `V4.M5.AUX.2`, `M4.W.3`), and only once the five M9 decks in flight show that an M9 rebuild
   actually clears those classes.
3. **Keep a build step for the 24 only if they have no deck-able `6_final`** at all. Since every one
   of them is counted on an exported routed record, the likely answer is that none needs a build —
   confirmation requested from COUNT-AUDIT.
4. **Ingest rule, theirs and now mine explicitly:** only `run/results/.../base/6_final.odb` shas,
   **never** anything under `s2close/`. The five shas staged today are all from that path.

The declared rt pin, if any build is released later, should be **`54470e3aba98`** — the pin all five
of the columns that routed clean at M9 declared, so a build reproduces a proven recipe. `rt/current`
has since moved to `436f8c48328e`, and I would not introduce that as a second change in the same
batch.

### The five M9 decks are running, not stalled

Their logs hold only the admission line, which is not evidence of progress, so I checked the work
instead: one run has a live container (`e600e6a760f1`), is writing per-core exact exports
(`cores/ot_v41_rom_elem_q_qxpq_w10_gb_he__8096babd/exact.part.lef.1`, 14.7 MB, 1 s old), and epyc13
carries 31 `merged_drc_record.py` processes across the five. The deck regenerates an exact view per
core as it goes, which is why it is slow.

## Addendum 15 — the deck campaign, the prune, and what protects what (2026-12-18 ~15:40 UTC)

### The tally adopted four of this lane's M9 rebuilds as the counted databases

Measured against COUNT-AUDIT's live-tally table:

| unit | counted sha256-16 | is it this lane's M9 export? |
|---|---|---|
| `pv88891f20` | `6a8a2440b61eadf7` | **yes** |
| `pvb22875c0` | `840057f96a571689` | **yes** |
| `pv8c197f8e` | `ef96afb3acdf5435` | **yes** |
| `pvb3e2a60a` | `e26b34e1859dd017` | **yes** |
| `pv697f40c9` | `83bc475c5f821a90` | no — this lane's is `8b61df33` |

So four of the decks now running are decking **the counted record itself**, and the M8-era baseline
(`20a03297`, FAIL with 29 markers) is no longer what those four columns are counted on. Their verdicts
land on the count directly, not on a candidate replacement.

### What the batch actually is, after two corrections

The rebuild batch was cancelled. COUNT-AUDIT established that all 171 M8-ceiling units are already
counted (basis EVIDENCE) and that **no column is tile-composed** (`abutment_credited` holds 0 entries
in all five plans; `PROVISIONAL tile-composed: 0`). What the 213 counted columns lack is a **valid
merged deck**, not a routed build — so the work is decking existing exports, at a measured
**~8 GB and no rebuild** per column instead of **76 GB and ~7 h**.

Deck state of the 213 before this campaign: 111 with no `COLUMN-DECK` row, 70 OPEN-only, 29 FAIL,
3 PASS-then-OPEN; `MERGED-DRC.tsv` 172 none, 34 FAIL, 7 UNVERIFIABLE, **0 PASS**.

**202 of 213 are deck-able from their recorded path**; 11 are not, their bytes having moved (epyc13 3,
epyc14 3, intel2 3, intel3 2). All 11 have verified AGIdock copies. The recorded path is where the
record says the build ran, so **every source is sha-verified against the counted database before it is
staged** — three attempts have been refused on that check so far rather than decked on the wrong bytes.

**25 decks are running** (epyc13 11, epyc9 8, epyc7 6) at the concurrency COORD's formula gives,
which is memory-bound at `--mem 80` rather than disk-bound. They grind through a per-window
merged-GDS DRC sweep — one was at window index 38 after nine hours — which is why no verdict has
landed yet.

### Sizing numbers, including two of my own that were wrong

| quantity | measured |
|---|---|
| rebuild of one column | **76.3 / 75.5 GB**, GRT peak 25.9 GB, 6 h 41 m |
| deck of one column, in flight | **7.5-8.8 GB** |
| deck of one column, completed | **4.13 GB** |
| staged `6_final` in `rec/` | ~1.7 GB |
| core cache (per deck host) | 7.72 GB, 72 entries, 216 files |

* I first quoted **3.4-4.3 GB** for a column build. That was measured mid-build, before route and
  final wrote their databases; the finished figure is ~76 GB, a factor of ~19.
* I then quoted **5.8 GB** per deck from completed dirs. In-flight dirs hold 7.5-8.8 GB and shrink
  when the window intermediates go, so a running wave needs ~8 GB per concurrent deck.

### The prune, and the two defects COUNT-AUDIT caught in it

87 dirs pruned for **92.3 GB**, logged per dir to `lanes/evidence/DECK-PRUNE-1218.tsv`: intel3 76
dirs / 85.9 GB (282 -> 349 GB free), epyc7 11 / 6.35 GB. **epyc13: 0 eligible** — 24 of its 27
verdict-bearing dirs are younger than COORD's 48 h rule and the other 3 already hold nothing large.
My earlier "epyc13: 101.1 GB prune-able" counted by verdict alone and ignored the age rule stated in
the same message; ~101 GB becomes eligible as those dirs age.

Before running it I asked COUNT-AUDIT what the ledger readers need, and the answer caught two defects
that would have destroyed evidence silently:

1. **`p/views.json` is 12.7 MB.** My rule kept `*.json` only *under* 10 MB, so it would have deleted
   the file `merged_drc_queue.py`'s PASS/NA audit reads to rebuild which database a verdict judged.
2. **`new_markers.jsonl` does not match `*.json`** — my glob missed it entirely, and it is the only
   per-marker evidence, the thing a later same-pin-vs-physical classification of a FAIL depends on.
   `run_meta.json` and `verdict.json` also live *inside* `mgd/`, which was to be bulk-deleted.

Keep is now **by name, size-independent**, and the fix was proven rather than asserted: in the first
dir, 10 files are >= 10 MB and the dry run deletes **9** — the one protected being `p/views.json`.

### What protects what, now that leases do not

The owner's rule 6 removed leases and markers as protection. I had taken **292 leases across five
hosts** on COORD's "lease everything" broadcast and reported them as this lane's protection; **that
was void**, and the disk lane's earlier push had already destroyed three runs under three live
leases. What holds now: a running process with the path open, the preserve/anchor list, and a 24 h
write grace. COORD then made **`MERGED-DRC/rec/s81__col_*` an anchor** (188 GB fleet-wide), with the
duty that this lane prunes its own rec dirs once each verdict is recorded.

All five of this lane's deck sources have verified AGIdock copies, `8b61df33` included, so the bytes
survive whatever happens to the fleet copies. Nothing of this lane's has been lost: all four arm work
dirs, both column work dirs, both lane dirs, the private plan and all five staged sources verified
present at expected sizes.

### Arm 5, and a discard that was the mechanism rather than the fault

Arm 5's `--goal geom` stop landed **after placement** — 12 ODBs and 12 stage logs, all built on the
1129 view — so pinning the view could not slot in ahead of placement. The pin
(`7e01bc7b4397e747` -> `86982f92a70e2e1a`, original kept as `.pre_1125d_pin`) therefore invalidates
that checkpoint on purpose, and `auto_plan` confirms it:

```
PLAN: None   (nothing to reuse -> full rebuild from synthesis)
why : checkpoint complete through place but inputs newer than synth and changed
      or without a content baseline: macros/ot_s81_cfg7_seq_bfp.lef
```

**A discard here is wanted** — the opposite of `pvb49c16c8`, where a discard is the thing to cancel
on — and the receipt says so, so nobody later reads it as a resume failure. The arm remains **void
unless the staged cfg7 sha at route time is `86982f92a70e2e1a`**, and a watcher reports that sha the
moment the new work dir has a kit.

`pvb49c16c8` was moved epyc13 -> epyc9 (epyc13 is held, `HOLD DISK-LATENCY`, canary above 20 s twice;
my own canary read 17.2 s under `ionice -c3`). The copy preserved mtimes: 824 files,
4,831,070,196 B, **0 differences on size + integer mtime + path**, sub-second fractions truncated by
tar, which moves mtimes earlier — the safe direction. Its accepted plan is `start: cts`, reusing
synth, floorplan and placement, with CTS and GRT redone; `kit_resume clean` was not used, and the
guard that watches it was **pattern-tested** (5 discard cases fire, 6 start-at-cts cases do not)
because the previous `resume_route.sh` carried no cancel patterns at all.

## Addendum 16 — deck verdicts, the guarded COLUMN-DECK dry run, and the record swaps (2026-12-18 ~16:10 UTC)

### The verdicts: 15 FAIL, 2 ERROR, 0 PASS

All 17 decks of the first wave finished. **Rate: mean 163 minutes per deck, median 161, min 139, max
206**, measured from the `ot-heavy` admit epoch in each container name to the `record.json` mtime.
(My first attempt at this used `deck_run.log`'s mtime as the start and produced a nonsensical 0 min:
that log is appended to throughout, so its mtime is the *finish*.)

The four counted M9 rebuilds fail with the **same classes as the M8 baseline, at slightly higher
counts** — 29 markers at M8 against 31-42 at M9:

| unit | counted sha | N | classes |
|---|---|---|---|
| `pv88891f20` | `6a8a2440` | 33 | V4.S.1-2-3 28, V4.M5.AUX.2 3, M4.W.3 2 |
| `pvb22875c0` | `840057f9` | 31 | V4.S.1-2-3 26, M4.W.3 2, V4.M5.AUX.2 3 |
| `pv8c197f8e` | `ef96afb3` | 40 | V4.S.1-2-3 35, M4.W.3 2, V4.M5.AUX.2 3 |
| `pvb3e2a60a` | `e26b34e1` | 42 | V4.S.1-2-3 37, M4.W.3 2, V4.M5.AUX.2 3 |
| M8 baseline | `20a03297` | 29 | V4.M5.AUX.2 3, V4.S.1-2-3 24, M4.W.3 2 |

**So an M9 rebuild does not clear these classes.** COUNT-AUDIT established why a waiver cannot help
either: **V4.S.1-2-3 is a via SPACING rule, not a SHORT class**, and the 12-01 same-pin waiver only
examines `SHORT.*` markers. Every class here matches `routed_tier.DECK_MARK_CLASS`, so a FAIL in the
exact note form is a **spacing-only deck mark**: the unit stays counted at stage 1, loses routed+DRC
and sign-off, and shows as `merged-deck-fail-spacing`. The fix is a route ECO that repairs spacing,
not a layer change, not a waiver, and not a rebuild.

**Two corrections to what this lane said earlier:** M4.S.5/M5.S.5 (262-360 markers on three units) is
**the same spacing family at higher counts**, not a separate defect as I first reported; and my guess
that "most of these are a witness run from passing" was wrong, because the witness never sees a
spacing class.

### The two ERROR units are a different problem, and they are not in the 15

| unit | host | marker census |
|---|---|---|
| `pv0713a75a` | epyc13 | **1,846 SHORT** (SHORT.M4 1,333, SHORT.M5 513) + 26 spacing (V4.S.1-2-3 20, M4.W.3 3, V4.M5.AUX.2 3); 1,872 lines, **all zone HARDCORE**; top masters ot_v41_bf_col3_c 827, ot_s81_cfg7_seq 559, dsfd_node_NNfd 233, ot_s81_cfg7_seq_bfp 137 |
| `pv69c7e9a6` | epyc7 | ERROR, not yet censused |

`pv0713a75a` crashed with *"same-pin witness failed (OT_MDRC_NET_WITNESS=0 turns it off)"*. The
witness only runs when SHORT markers exist, which is consistent with its census. **Whether those
1,846 SHORTs are same-pin (waivable) or physical (blocking) is unresolved** — the witness died before
deciding, and `mgd/witness_run.log` holds the failure. Physical SHORTs block, so this unit must not
be published as a mark, and it is excluded from the 15 both by this lane's scoping and by the publish
code, which drops `ERROR` verdicts by construction.

### The guarded COLUMN-DECK append: dry run, verified, awaiting COORD's glance

No tool writes `lanes/COLUMN-DECK.tsv`. `merged_drc_queue.py publish` appends only to
`MERGED-DRC.tsv` and `COUNT-DO-NOT-COUNT.tsv`, and its own export index
(`MDRC_EXPORT/INDEX.tsv`) has been gone fleet-wide since the 12-14 BUG-2 sweep — I searched six
hosts. Every COLUMN-DECK row since 12-14 was a lane append committed with `coord-commit.sh`, so
COORD directed this lane to write it as a **guarded** append and gated it on a posted dry run.

Dry run, on a scratch copy, live file untouched:

```
live          : 69,060 B, 205 lines, md5 dcd19ff53891
dry           : 220 lines           (delta exactly +15)
unified diff  : 16 '+' lines = 15 rows + the '+++' header
                 1 '-' line  = the '---' header only, no old row removed
first 205 lines of dry vs live : BYTE-IDENTICAL (md5 dcd19ff538913d57884bd94fe9252a61 both)
appended tail                  : exactly 15 lines, byte-identical to the rows file
duplicate shas against live    : 0
trailing newline on live       : present (so the append cannot corrupt the last row)
```

Two units of the 15 already carry rows on **different** databases, which the no-duplicate rule
allows: `pvb095fa2f` (2 rows) and `pv88891f20` (2 rows).

Every row was generated from this lane's own `record.json` files — **no hand-typed counts** — and
each is re-checked for `N == sum(counts)`, the landing phrase present exactly once, a 64-hex sha, and
all classes matching the mark pattern. The landing phrase is **byte-identical** to the sanctioned
`b5694b8a8c8` rows:
`landing check: 0 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal`.
Host is stamped with the ssh alias (`epyc13`, `epyc7`) to match precedent; my first pass wrote the
hostname `mighty-parakeet` and was regenerated.

**Why the form matters so much:** COUNT-AUDIT's first copy-run put a free-text provenance tail on the
notes, the tally read the rows as **HOLDS** instead of marks, and **ROUTED fell 827 -> 816**. A note
whose dict total does not equal the sum of its counts does the same. That is the failure this dry run
exists to prevent.

### Record swaps, from the ledgers rather than from memory (for COUNT-AUDIT's change rows)

| unit | old counted sha | new counted sha | what changed |
|---|---|---|---|
| `col_h9_r1__t1__cl49d7a23e__pv88891f20` | `20a03297e3f94f` (2 COLUMN-DECK rows + 1 MERGED-DRC row) | `6a8a2440b61eadf7` | the M8-ceiling routed database of 12-10 was replaced as the counted record by this lane's M9 fresh build of 12-17 |
| `col_h9_r0_p1__t1__pv8c197f8e` | `82b0930145a12275` (MERGED-DRC row only, **no** COLUMN-DECK row) | `ef96afb3acdf5435` | same, and its only prior ledger trace was a merged-DRC row |
| `col_h9_r0_p1__t1__pvb3e2a60a` | **none** | `e26b34e1859dd017` | **not a swap**: this unit had no prior row in either ledger, so its M9 record is a first entry |

`pvb22875c0` (`840057f96a571689`) is also counted on this lane's M9 build but was not in COORD's swap
list; `pv697f40c9` is **not** affected — the tally counts `83bc475c5f82` for it, not this lane's
`8b61df33`.

## Addendum 17 — the 15 marks published and routed held at 827; the cl95b37463 shorts are same-pin geometry (2026-12-18 ~17:00 UTC)

### The guarded append went in, and the tally moved exactly as predicted

Committed `06548e442bfa5ce65a29ea4da25be9df009ab404` after the protocol COORD set: flock, a pre-write
md5 check against the dry run (it would have aborted had anyone appended in between), a
`.bak-relaunch-all-1218` copy, the append, then `diff .bak live` compared **byte for byte** against the
dry diff, and only then the commit.

```
pre  : 205 lines, md5 dcd19ff538913d57884bd94fe9252a61
post : 221 lines, md5 eca9627d6cc16d078334e575c3395afe
diff vs dry run: MATCHES byte for byte
```

The next normal publish (STAGE1-SUMMARY mtime 10:18:52) landed on the predicted numbers:

| metric | before | after | predicted |
|---|---|---|---|
| routed, 12-18 | 827 | **827** | 827 |
| signed | 410 | **410** (234 unmarked + 176 marked) | 410 |
| `merged-deck-fail-spacing` | 29 | **43** | 43 |
| `merged-deck-not-run` | 184 | **170** | 170 |
| COLUMNS COUNTED AT ROUTED WITH NO VALID DECK | 213 | **213** | 213 |
| CLEAN ROUTED, NO MARK | 263 | **263** | unchanged |

**No count moved down.** The +14 / -14 mark shift matches COUNT-AUDIT's copy-run to the unit, so the
exact note form held and not one row was read as a hold. Confirmed before writing: `routed_tier.py:60`
reads `if ln.strip() and not ln.startswith("#") and len(f) >= ncols`, so the provenance comment line is
skipped by the reader.

**A false alarm of my own, recorded because relaying it would have been worse than the error itself.**
My publish watcher printed `*** ALERT: ROUTED MOVED 827 -> 10 ***`. There was no such move. The
watcher grepped `12-18 [0-9]+`, which matches four things in that file — `12-18 07` and `12-18 10`
(timestamps), `12-18 62` (the DRC-proven series) and `12-18 827` (the figure) — and `tail -1` picked a
timestamp. **10 was never a count.** The lesson is the one this lane keeps relearning: a pattern loose
enough to match the thing you want will also match things you do not, and the denominator check is
what catches it.

### The cl95b37463 shorts: same-pin geometry, and two hypotheses killed

The two ERROR units of cluster `cl95b37463` carry ~1,800 hardcore SHORT markers each
(`pv0713a75a` 1,846, `pv69c7e9a6` 1,801). Measured breakdown, `pv0713a75a`, SHORT only, by layer and
master:

| layer | master | count | mean bbox area |
|---|---|---|---|
| SHORT.M4 | `ot_v41_bf_col3_c` | 791 | 0.00110 um2 |
| SHORT.M4 | `ot_s81_cfg7_seq` | 403 | 0.00129 |
| SHORT.M5 | `dsfd_node_NNfd` | 227 | 0.00110 |
| SHORT.M5 | `ot_s81_cfg7_seq` | 153 | 0.00126 |
| SHORT.M4 | `ot_s81_cfg7_seq_bfp` | 122 | 0.00158 |
| SHORT.M5 | `dsfd_qbank_N` | 94 | 0.00125 |
| SHORT.M5 | `ot_v41_bf_col3_c` | 25 | 0.00118 |
| SHORT.M4 | `dsfd_qbank_N` | 14 | 0.00096 |

Every box is a sliver, ~0.03 x 0.03 um, and all 1,846 together sum to about **2.2 um2**. OBS area does
not predict the short layer and twice inverts it: `cfg7_seq` is M4 14.1% / M5 35.8% OBS yet shorts 403
on M4 against 153 on M5; `qbank_N` is M4 46.8% / M5 19.9% yet shorts 94 on M5 against 14 on M4.

**ABSTRACT-EXPORT then classified all 1,846 against the run's own `witness_lefs`**, transformed to
macro-local coordinates with the `parent.def` placement:

* **1,846 / 1,846 inside a SIGNAL PIN rect.** OBS **0**, grown-OBS-only **0**, outside all **0**, PG pin
  hits **0**.
* **1,846 / 1,846 with only the pin's own net's wire at the marker; 0 foreign nets.**
* Spread over distinct pins: `bf_col3_c` 530, `cfg7_seq` 277, `cfg7_seq_bfp` 133, `NNfd` 115,
  `qbank_N` 75.

So the parent's landing wire overlaps the core's **real pin metal** at the pin edge, flagged SHORT only
because the flat merged check carries no net. **Two hypotheses are ruled out:** the blanket-OBS abstract
defect (all five masters already carry non-blanket plan views, so there was nothing for the view store
to supply — the override map covers none of them, and its near-misses are telling: it has `NNfu` but not
`NNfd`, `qbank_S` but not `qbank_N`), and the parent-route-through-a-keep-out reading (not one marker is
on OBS). **No view change and no route ECO is indicated by these 1,846.**

**What it is not:** this is geometry, not the official same-pin witness, and the caveats are the
analyst's own — wire half-width 0.012 um is an estimate, vias were treated as points so a
via-enclosure-only contact could be missed, and SPECIALNETS was not scanned. "Very likely same-pin"
is the honest reading. COORD's ruling that both units stay unpublished and unclassified until the
witness runs therefore stands, and neither is in the 15 published rows.

### Why the witness cannot run: ODB-0421, and a message that points at a file nobody writes

The same-pin witness dies identically on both units:

```
[INFO ODB-0094]  Created 3000000 Insts
[INFO ODB-0097]  Created 100000 Nets
[ERROR ODB-0421] DEF parser returns an error!
Error: witness_parent.tcl, 22 ODB-0421
```

FLEET measured, on OpenROAD `26Q3-1510-g6cb3f2b704`: the DEF declares **3,005,107 components and
185,286 nets**, so the failure sits in nets 100,001-185,286 and is **not a count limit**. Ruled out:
undefined components (0 of 3,005,107), line length (longest NETS line 565 chars), and any new layer,
via or keyword first appearing after net 100,000. Still open: a single net the reader rejects, a
reader quirk with escaped names such as `\[0\]$_DFF_PN0_`, or memory. A bisect would take ~17 steps,
each parsing a 683 MB DEF; the cheaper untried step is one read of the same DEF under a newer
OpenROAD, which would distinguish an rt problem from a DEF problem in a single run.

**Recorded as COORD asked:** the error message names `<out>/witness_run.log`, and **that file is never
written** — the script writes `witness_parent.log`. Anyone following the message looks for evidence
that does not exist and concludes it was swept. The string is at `merged_gds_drc.py:660`; no PR has
been opened for it.

### Consequence for the campaign

If the witness confirms same-pin, ~3,650 markers across two counted columns clear under the 12-01
waiver rather than blocking, and the witness is now the only thing standing between those two units
and a verdict. Against that, the 15 published columns are **spacing** marks, which no waiver touches:
they stay counted, lose routed+DRC and sign-off, and need a route ECO that repairs spacing. The two
populations look alike in a summary and are nothing alike in what they need.
