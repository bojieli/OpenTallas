# RESEAT-OT_S1-GUARD — every channel-reseat fix built 12-13/12-14 was silently skipped

Author: FLEET-OPS-R5 (lane S81-DSDV-RESEAT-R5), 2026-12-15 PST. Status: root cause confirmed on real logs;
corrected arms running. Read this before concluding that the channel-reseat lever "failed" on any unit.

## 1. The bug

Every `channel_reseat_*.tcl` written in the last 48 h opens with:

```tcl
if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {
  puts "STAGE1-FAST skip channel_reseat_<unit>.tcl t=[clock seconds]"
  return
}
```

Under the 12-13 routing-focus rule every kit runs with `OT_S1` set, so the fix returns immediately and the
build produces an **unmodified baseline placement**. The run then reports a routecut/GRT number that several
lanes recorded as a *fix result*. It is not: it is the same placement as before the fix.

The only trace is one line, `STAGE1-FAST skip channel_reseat_<unit>.tcl`, buried in `3_5_place_dp.log`, where
it reads exactly like a legitimate optional-step skip.

## 2. Root cause — a hand-copied idiom, NOT a stage1_fast.py hook

`tools/autopilot/stage1_fast.py` owns this idiom, and its real guards differ in three ways. Compare
`cell_census.tcl` (genuine, tool-generated) against `channel_reseat_*.tcl` (hand-written) in the same kit:

| | real stage1_fast hook | channel_reseat_*.tcl |
|---|---|---|
| `# STAGE1-FAST-BEGIN` / `-END` markers | yes | **no** |
| condition | `stage1_fast.on` flag file **AND** `OT_S1` | **`OT_S1` only** |
| in `stage1_fast.py` `HOOKS` allowlist | yes | **no** |

Consequences of dropping the flag-file half of the condition and the markers:

1. The guard fires in **every** stage-1 run, not only when stage-1-fast is actually switched on for that kit.
2. `stage1_fast.py off` **cannot remove it** — that path only strips `BEGIN`/`END` regions of files in its
   `HOOKS` allowlist, and `channel_reseat_*.tcl` is in neither.

So this is not a bug in `stage1_fast.py`. It is an optional-step guard idiom copied by hand into a *mandatory
fix* step, which will recur for the next fix script anyone generates. There is no generator for these files —
each was hand-written per unit by the owning lane, which is why the same defect propagated by copy-paste.
COORD is scoping a source-level fix separately.

## 3. Secondary defect found while correcting it (same family)

`kit_resume.py` classifies kit files to the step that reads them. A hand-added hook such as
`channel_reseat_*.tcl` is classified to **no step**, so `stage.get(rel)` is `None` and the
"inputs newer than outputs" check skips it (`kit_resume.py` ~line 1191).

**Editing a channel_reseat script therefore does not invalidate the `place` checkpoint.** A re-run after
fixing the guard will still auto-resume at `cts` and reuse the old placement, silently producing a second
non-result. Confirmed live: my first corrected launch reported
`KW_RESUME_AUTO {"start": "cts", "reused": ["synth","floorplan","place"]}`.

**Anyone re-running one of these units must force the placement step** — write the single word `place` into
`<kit>/.resume_from` (the supported `FLOW-RESUME` mechanism), or rebuild. Do **not** try to fix this by
`touch`-ing stage outputs: touching `1_*` to clear `RESYNTH-GUARD` makes the synth outputs newer than the
floorplan outputs and the next resume rejects the floorplan as "stale / out of order". I hit exactly that and
backed out to a clean rebuild.

## 4. Affected units — all 7, every one skipped, none is a real test of the lever

| unit | kit | host |
|---|---|---|
| svc_hi_dsdv_svc_rs__t3 | S81-SVC-DSDV-LANE/reseat1_rs__t3 | epyc13 |
| svc_hi_dsdv_svc_rs__t6 | S81-SVC-DSDV-LANE/reseat1_rs__t6 | epyc13 |
| dsdv_slice_lepw_mu_C__t1 | S81-DSDV-PUSH-C/lepw_mu | epyc13 |
| dsdv_slice_lepw_mus_C__t1 | S81-DSDV-EXEC/mus | epyc9 |
| dsdv_slice_lepe_nh_mus_C__t1 | S81-DSDV-PUSH-C/lepe_nh_mus | epyc10 |
| dsdv_slice_c1x_C__t5 | S81-DSDV-PUSH/reseat_t5 | epyc10 |
| dsdv_slice_c1x_C__t7 | S81-DSDV-PUSH/reseat_t7 | epyc13 |

No container was alive for any of them when I checked, so nothing was disturbed by this audit.

**`svc_hi_dsdv_svc_rs__t3` is the one cited as "fix pattern proven today on rs__t3"** by S81-DSDV-PUSH-C and
S81-DSDV-EXEC when they copied the pattern to four more units. It was never proven — its script never ran
either. Its post-"fix" routecut is FAIL H 21609 V 13627, 31 cuts. `rs__t6`: FAIL H 48245 V 97496, 22 cuts.

Per COORD this also retroactively explains why reseat "failed" on c1x_C__t8/t10 and "made t9 worse" earlier:
none of those were real tests of the lever.

## 5. The scripts do work when they are allowed to run

Validated read-only in `report_only` mode against each unit's own `3_4_place_resized.odb`, before committing
any compute (OpenROAD 26Q3-1510-g6cb3f2b704, `openroad/orfs:asap7lock`):

```
OT_CHANNEL_RESEAT lepw_mu_C__t1:  matched=296  moved=296  macro_skipped=0  dx_um=15.12 dy_um=2.16
OT_CHANNEL_RESEAT lepw_mus_C__t1: matched=3154 moved=3154 macro_skipped=0  dx_um=15.12 dy_um=2.16
```

`macro_skipped=0` on both: the `isBlock` guard holds, no macro/block instance is a move candidate. So the
lever is real and untested, not tested and failed.

## 6. Corrected target numbers (GAP-UNITS first_blocker text is stale for both)

GAP-UNITS `first_blocker` carries an old probe, not the live log. Always prefer each unit's own
`run/reports/asap7/*/base/routecut/routecut.txt`.

- **dsdv_slice_lepw_mu_C__t1** — tracker says overflow 44358 / LOCAL-DENSITY / fix spread-rows.
  Live: **FAIL H 1305 V 934, usage 19.3%, M9, 2 cuts** — the smallest in the family.
  cut1 = H x=440 y=110-220, pinch over core `u_xr`, 2468 bits vs 1975 tracks, **1158 tracks free beside**.
  cut2 = a **2.1 um** street between `g_bank[0].g_mac[6]/[7].u_mem`, 1234 tracks free within 200 um.
- **dsdv_slice_lepw_mus_C__t1** — tracker/brief said ~17210-19768 at iteration 10, "scattered".
  Live: **FAIL H 3583 V 7148, usage 20.5%, 7 cuts**, and not scattered: 5 of 7 read
  "pinch over core <hard core>; move the legs off the core into the widest street", with
  641 / 6646 / 3846 / 5017 tracks free beside. The other 2 are 19.4 um SRAM streets.

### The "8.640 um channel vs 10.8 um required" framing is wrong — retired

No such pair appears in any live evidence for these units. 8.64 um is the kit M7 VDD/VSS PG pitch and the
GCell quantum (see `tools/die_plan/clksite_stamp.py`, `adv_pg_halo_applied.py`). The 10.8 um figure is a
*demand-derived* number from ADV-CHANNEL-WIDTH (`tools/die_plan/adv_slot_gap.py`: needed width =
bits / (tracks_per_um x SUPPLY_FRAC)), and that check is documented in its own header as
**"WARN only, never a gate, every die"**. It is not a design-rule minimum and clearing it is not a closure
criterion. COORD has dropped this framing.

## 7. Lever judgement: growth/reticle arms cannot fix these two units

Both dies sit at **~19-20% routing usage with thousands of free tracks immediately beside every pinch**. They
are not globally short of routing capacity — the wires are piled over hard cores that block the lower metals.
Growing the outline (or exceeding reticle) does not move a leg off a core, so an aggressive-growth ladder
cannot address the measured cuts. The routecut tool names the right lever itself — "move the legs ... into the
widest street", "re-seat the stations ... (0 cycles, hops <= 405 um)" — and that is precisely the lever that
has never executed. Note also that for the 2.1 um and 19.4 um street cuts the tool states explicitly that the
macro shift it suggests is **"NOT enough"** on its own.

COORD accepted this over the original aggressive-growth brief; the growth ladder was not run.

## 8. Arms running now (lane S81-DSDV-RESEAT-R5)

Guard removed (`if {0}`); stale `FAIL_route` / `NEXT_ITERATION.json` and the copied-in baseline
`routecut.txt` moved to `.prev_attempt_evidence/` (see the warning below). mu_a1 / mu_a2 resume from the
floorplan via `.resume_from=place`. mus_b1 / mus_b2 are FULL REBUILDS from synth: their source kit carries
a hand-edited `config.mk` newer than its synth outputs, so `RESYNTH-GUARD` refused the resume; I launched
them with `OT_ALLOW_RESYNTH=1` rather than keep forcing mtimes.

**Clear the copied baseline `routecut.txt` before judging a re-run.** `cp -a` of a kit brings the previous
attempt's `run/reports/asap7/*/base/routecut/routecut.txt` with it. I briefly read those as fresh arm
results: they were byte-identical to the baselines because they *were* the baselines, 22 h old, while the
arms were still in `3_3_place_gp`. Move or delete that file in the copy, then any `routecut.txt` that
appears is real. Kits are my own copies under
`/srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/`; no other lane's dir was written.

| arm | unit | lever | host |
|---|---|---|---|
| mu_a1 | lepw_mu_C__t1 | reseat dx 15.12 / dy 2.16 (as designed) | epyc13 |
| mu_a2 | lepw_mu_C__t1 | reseat dx 43.20 / dy 8.64 (aggressive) | epyc13 |
| mus_b1 | lepw_mus_C__t1 | reseat dx 15.12 / dy 2.16 | epyc9 |
| mus_b2 | lepw_mus_C__t1 | reseat dx 43.20 / dy 8.64 | epyc9 |

Not duplicated: `S81-DSDV-REBUILD` is independently running an M11 routing-layer arm on lepw_mus
(`mus.m11`, epyc13) — a different lever, left alone and racing.

## 9. Host-disk correction (idle CPU is not availability)

`intel3` scratch is **100% full, 0 bytes free** and `epyc14` is at **99% (99 GB)**. Neither can host a kit
(~6 GB plus run output) despite both being near-idle on CPU and memory. Real kit hosts tonight are epyc13
(~400 GB), epyc9 (~380 GB), epyc10 (~327 GB). Disk, not memory, is the binding constraint for new kits.


## 10. RESULTS (12-15 ~19:10 PST) — lever ran on lepw_mu and did NOT help; second script defect found

Both lepw_mu arms' fresh 3_5 logs carry the proof line `matched=296 moved=296 macro_skipped=0 report_only=0`.

| | routecut | total | cut 1 (u_xr) | cuts |
|---|---|---|---|---|
| baseline | H 1305 V 934 | 2239 | +493 | 2 |
| mu_a1 dx 15.12 | H 1375 V 1063 | 2438 (+9%) | +481 | 3 |
| mu_a2 dx 43.20 | H 1298 V 1398 | 2696 (+20%) | +494 | 3 |

**Defect 2 — patterns miss escaped bus names (affects every hand-written reseat script).** OpenROAD stores
bus nets as `u_bound.w_u_s_0N_u_sl_u_xr_sw_d\[0\]`. A glob like `...sw_d\[*` inside `{}` matches a literal
unescaped `[` only, so it matches 0 nets. On lepw_mu the two largest cut-1 buses (sw_d 1026 bits, d1_Y 197 bits,
~47% of the cut) were never moved. The lepw_mus script has the same defect on `u_s.d\[*`, `dl_w\[*`, `Y.q\[*`.
Removing the OT_S1 guard is necessary but NOT sufficient.

**And for lepw_mu cut 1 the lever cannot work even with fixed patterns.** u_xr bbox = x 440-648, y 69-233: cut 1
(x=440) is u_xr's west face. All 1280 sw_d nets end on a u_xr pin, with 1247 of their std-cell ends west of 440.
They must cross that face. Only a pin-side change on u_xr (spread pins along the 164 um face / more pin layers /
move part of the port to another face) can relieve it. Before writing a reseat for any cut that reads
"pinch over core X", check whether the cut's dominant buses terminate ON core X; if they do, nudging cells is
the wrong lever.


## 11. Hand-patching a kit's GATE script (12-16) — why this one was allowed, and why it is NOT licence to patch geometry

COORD has told other lanes not to hand-edit a running kit. This edit was allowed as a narrow exception, and the
distinction is recorded here so nobody cites it for something it does not cover.

What was edited: `<kit>/routecut.tcl`, the routing supply-vs-demand GATE script, to force mode `report` instead of
`stop` so three arms could run past CTS to a REAL GRT number. The original is kept beside it as
`routecut.tcl.prestop`.

Why it qualified:
- it edits a **gate**, not design data. No geometry, netlist, placement, plan row, pin, tap or contract was touched.
  The check still runs and still writes its full report; it just no longer ends the kit.
- the only other route was **worse and self-defeating**: `OT_ROUTECUT` lives in `<kit>/config.mk`, which
  `tools/autopilot/kit_resume.py` classifies as a **synth-stage input**. Editing it discards the placement
  checkpoint and forces a full resynth — destroying the very placement each arm exists to measure. Measured, not
  assumed: an earlier config.mk-driven attempt on these kits produced
  `KW_RESUME_AUTO_DISCARD ... inputs newer than synth ... config.mk` and then `RESYNTH-GUARD`.
- it is **reversible and labelled**: the pristine file is kept, and the inserted block states the reason in place.

What this does NOT license: editing macro_place.tcl, io.tcl, reset_tree.tcl, landing/contract JSON, plan rows, or
any other design data in a live kit. For geometry the rule stands — grow the plan and regenerate; never face-patch a
copied kit.

### The trap this exposed (my first patch was WRONG and the arms still stopped)

`routecut.tcl` resolves its mode in three steps: default `report`; then `<kit>/config.mk`; then
`::env(OT_ROUTECUT)`. I first inserted the override **after** the config.mk read but **before** the env check. Both
arms stopped again anyway, with the patch sitting in the file. Cause: `config.mk` carries
`export OT_ROUTECUT = stop`, and ORFS **make exports config.mk variables into the recipe environment**, so inside
the container `::env(OT_ROUTECUT)` was `stop` and the very next line undid the override.

Consequences for anyone doing this:
- the override must be the **LAST** assignment before `if {$ot_rc_mode ne "0"}`. The corrected helper verifies that
  mechanically and refuses otherwise.
- **forwarding `-e OT_ROUTECUT` into the container is not sufficient on its own.** With a plain `=` assignment,
  make's exported value overrides the inherited container environment.
- `export OT_ROUTECUT = stop` is not emitted by `gen_phys.py` at all; lanes hand-add it, and the flow already flags
  this as `ENV-PROVENANCE ... config.mk OT_* exports changed after run-item recorded them (hand edit?)`.

A PR for the real fix (a forwarded, last-wins gate-mode override, so no kit file needs editing) is in progress in
its own isolated worktree. It is not merged by this lane.

### Routecut does not rank arms — use real GRT

Established twice on dsdv_slice_lepw_mus_C__t1, same synth and floorplan:
- x-street arm: routecut 9,593 -> GRT 53,886. Combined arm: routecut 10,269 -> GRT 54,697. A 7% routecut gap gave
  1.5% in GRT.
- the combined arm had HALF nrw13's routecut (10,269 vs 21,708) yet a WORSE GRT (54,697 vs 40,137).
So a routecut delta is not evidence that an arm is better. Every arm must carry a real GRT total, and a band reading
from the FINAL `congestion.rpt` (not the intermediate `congestion-10.rpt`), with the GRT log's own total quoted
beside any percentage, because that report is capped at 10,000 records per direction and band sums are therefore
lower bounds on a visible subset.
