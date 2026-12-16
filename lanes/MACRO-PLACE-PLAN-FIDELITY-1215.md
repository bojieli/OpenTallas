# MACRO-PLACE PLAN FIDELITY: does macro_place.tcl collapse plan y-origins? (answer: no) + what is actually broken

Lane PLACE-COLLAPSE-1215, written 2026-12-15 late / 2026-12-16 UTC. Read-only investigation: nothing was launched,
no kit, plan or tool was modified. Evidence paths below are all on live hosts and were read, not inferred.

## 0. One-paragraph answer

`macro_place.tcl` does **not** collapse distinct plan y-origins. On every plan-of-record kit checked, each
`place_macro -exact` site equals the plan's `origin_um + track_offset_um` to 0.1 nm. The original kv3_pv_v4ne /
kv3_pv_v3e observation came from two stale 2160-wide hand-built kits compared against the 1080-wide plan of record,
as COORD's own correction said. What IS real, measured and fleet-wide: **95% of kits that place macros by instance
name have a persisted preflight receipt saying `KIT_PREFLIGHT PASS` while all four macro-geometry checks were
SKIPPED** (1742 of 1829 receipts; 98% among kits touched in the last 14 days), and a second class of 7.6% of
plan-carrying kits (106 of 1388) whose `kit_plan.json` is stale relative to an in-place re-placement, so every
kit-vs-plan comparison on them -- including the one COORD made tonight -- is wrong by construction.
Also: `macro_channels` could never have caught a *north-face* channel — it has no N/S core-edge rule at all.

## 1. Q1 — no collapse on plan-of-record kits (CLOSED)

### 1.1 The generator cannot collapse y
`tools/die_plan/gen_phys.py` `write_type_kit` builds the site list from `type_macros()` (plan `hard_cores[]` /
`contents[]` `origin_um` + `track_offset_um`, line ~5929) and emits, at line ~9304:

    place_macro -macro_name {<inst_db>} -location {x y} -orientation <o> -exact

Between the plan origin and that line there are exactly three movers, all bounded and all leaving a receipt:

| mover | bound | axis | receipt |
|---|---|---|---|
| `macro_grid_snap.snap_all` (KW-FIX-44) | `SNAP_MAX_UM = 4.32` | x and y | `macro_grid_snap.json` |
| `pinband_macros` / `pinband_site.site` (PINBAND-1, default on) | `MAX_DY = 4.32` | **y only** | `pinband_sites.json` |
| `macro_move_table` (`OT_MACRO_MOVES`, opt-in env) | outline-bounded, overlap-checked | x and y | `macro_moves.json` |

Nothing else rewrites a site. Post-gen rewriters were checked too: `kit_relay_orient.py` changes orientation only,
`ft_band_kit.py` shifts all macros in x by one delta, `leaf_refloor.py` moves cores only from an explicit solution
file it is handed. So a 73-91 um y move to a common value has no code path in the generator.

### 1.2 Measured on the live KV wave kits
Live wave event `KV-A5t9-g6v6r3-c2100m-refloor-1204`, plan of record
`epyc10:/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_REFLOOR-KV.json`.

Kit `epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DENSITY-FAM/kv3_pv_v4n_1215002344/gen/kv3_pv_v4n`
(`DIE_AREA = 0 0 1080 1520.64`, matches the plan outline):

| core | plan `origin_um` + offset | emitted site |
|---|---|---|
| cl_i_vport_E_N_vo    | 777.60 1442.88 + 0.012 | 777.6120 **1442.8920** |
| cl_i_vport_E_N_vo_d1 | 786.24 1028.16 + 0.012 | 786.2520 **1028.1720** |
| cl_i_vport_E_N_vo_d3 | 406.08  259.20 + 0.012 | 406.0920 **259.2120** |
| cl_i_vport_W_N_vo_d2 | 630.72  267.84 + 0.012 | 630.7320 **267.8520** |
| cl_i_vport_W_N_vo_d3 | 959.04  241.92 + 0.012 | 959.0520 **241.9320** |

Five distinct y, honoured exactly. Across the whole fleet, **all 7 `kv3_pv*` kits that carry their own plan show
0 unexplained deviations and 0 y-collapse**; their only unmatched `place_macro` names are the `u_pdram_*`
pad-delay RAMs, which `kit_dly_ram` adds and which are not plan entries at all.

### 1.3 The tight north strip is a PLAN property, and is probably legitimate
On the current plan of record, `kv3_pv_v4n`'s `cl_i_vport_E_N_vo` sits at y 1442.88 with height 55.728 → top
1498.608, outline height 1520.64 → **22.03 um to the north face**. So a narrow north strip really does exist on a
current kit — but it is exactly what the plan asks for. `1520.64 - 1442.88 = 77.76 <= FACE_STRIP (120.0)`, i.e. this
core is inside the strip `tools/die_plan/leaf_refloor.py` describes as "landing bands, reset taps ... follow the
face". The face-anchoring context in the brief therefore applies directly to this core. If the strip is a congestion
problem, the lever is a **plan event** (move or shrink the band, or grow the die), never a change to macro_place.tcl.

## 2. Q3 (highest value) — the geometry preflights are silently skipped on almost every kit

### 2.1 Mechanism, verified in code
`tools/die_plan/kit_contract.py`:
- `macro_boxes()` needs plan contents to resolve the masters of `place_macro -macro_name` sites; without a plan it
  returns `MACRO_PLAN_UNAVAILABLE` (line 1031).
- `run_all()` (line 1841) turns that into **`verdict = "SKIP"` with `errors` cleared** for the four
  `MACRO_GEOMETRY_CHECKS` = `macro_channels`, `clock_entry_clear`, `macro_pin_grid`, `reserved_macro_pin_access`.

`tools/die_plan/kit_preflight.py` `check()` (line ~846) puts every non-`TOOL_FAIL_CHECKS` row in
`contract_advisory`, so the kit's overall `verdict` stays `PASS`. Only `published_place_ready.claim_private`
(line 205) ever reads the `macro_geometry` verdict.

`signoff_chain.continue_kit` has a fallback (P-PREFLIGHT-NOPLAN-RC3): it passes `--plan <kit>/kit_plan.json` when
that file exists. `kit_wave` writes it at gen (`kit_wave.py:14685`, only `if plan and not core`). A kit without it
gets the SKIP.

### 2.2 Measured (read-only sweep of every kit dir on the live fleet)
Kit dir = a directory holding both `config.mk` and `macro_place.tcl`, under `/srv/opentallas-scratch{,2}` on the six live hosts (epyc7/8/9/10/13 + intel2).
"placeM" = kits whose `macro_place.tcl` uses the `place_macro -macro_name` (by-instance) form, i.e. the form that
needs plan contents.

| host | kit dirs | placeM | of those: no `kit_plan.json` | with plan | frame mismatch |
|---|---|---|---|---|---|
| epyc7  |   928 |  513 |  242 | 271 | 17 |
| epyc8  |  4414 | 1465 | 1263 | 202 |  0 |
| epyc9  |   806 |  422 |  116 | 306 |  8 |
| epyc10 |  2954 | 1138 |  836 | 302 |  6 |
| epyc13 |  1430 |  480 |  264 | 216 | 11 |
| intel2 |  1079 |  423 |  300 | 123 |  0 |
| **TOTAL** | **11611** | **4441** | **3021 (68%)** | **1420** | **42** |

Persisted `preflight.json` receipts of those placeM kits (all 6 hosts):

| host | receipts | macro_geometry SKIP | PASS | FINDINGS | also `verdict: PASS` while SKIP |
|---|---|---|---|---|---|
| epyc7  | 391 | 348 | 7 | 5 | 348 |
| epyc8  | 313 | 302 | 2 | 4 | 300 |
| epyc9  | 343 | 338 | 2 | 1 | 337 |
| epyc10 | 368 | 351 | 5 | 6 | 351 |
| epyc13 | 259 | 254 | 3 | 2 | 252 |
| intel2 | 155 | 149 | 2 | 1 | 149 |
| **TOTAL** | **1829** | **1742 (95%)** | **21** | **19** | **1737** |

Every SKIP reason is the same string:
`place_macro by instance name: no plan contents (pass --plan or --plan-dir) to resolve macro masters`.

So the two dead kits were not unlucky: a skipped macro-geometry block is the **normal** state of a kit on this fleet.
Only 21 of 1829 kits (1.1%) have ever actually run `macro_channels` to a PASS.

This is not an artifact of counting dead lane dirs. Cutting to kits whose `macro_place.tcl` was touched in the last
14 days:

| host | placeM | touched <=14 d | of those: no plan | geometry SKIP / recent kits with a receipt |
|---|---|---|---|---|
| epyc7  |  513 | 427 | 156 | 348 / 360 |
| epyc8  | 1465 | 326 | 124 | 288 / 294 |
| epyc9  |  422 | 365 |  59 | 338 / 341 |
| epyc10 | 1138 | 846 | 544 | 350 / 360 |
| epyc13 |  480 | 303 |  87 | 254 / 259 |
| intel2 |  423 | 303 | 181 | 145 / 148 |
| **TOTAL** | **4441** | **2570** | **1151** | **1723 / 1762 (98%)** |

Among recently touched kits the rate is *higher*, not lower: 98%.

Note one counter-example found while counting: a kit on intel2 did record a real finding —
`macro_channels FAIL: macro column 0 x[34.668,838.092]: E vertical channel 8.640 um < 10.8` — and, being advisory,
it did not block anything.

### 2.3 Correction to the brief: macro_channels would NOT have caught a north-face channel
`kit_contract.macro_channels` (line 1133) clusters macros into **x-overlap columns** and judges:
- the W/E channel of each column against its neighbour column and, at the ends, against `core[0]` / `core[2]` —
  i.e. **x direction only**;
- inside one column, the interior y gaps, and only errors when the **largest** interior gap is < `MIN_CHANNEL_UM`.

There is no rule comparing the top/bottom macro edge of a column against `core[1]` / `core[3]`. A macro jammed
against the north core edge is not a finding at any distance, and `MIN_CHANNEL_UM = 10.8` is in any case below the
26.34 um that was reported. So on both counts the check would have stayed silent. This does not reduce the value of
fixing 2.1/2.2 — `macro_pin_grid` and `clock_entry_clear` are real DRT-0073/DRT-0418 predictors — but the specific
"macro_channels would have caught it in minutes" premise does not hold.

## 3. The second real class: `kit_plan.json` goes stale under in-place re-placement

Across all 1388 plan-carrying kits analysed on the 6 hosts, **106 (7.6%)** have `place_macro` sites that the plan
they carry cannot explain (beyond the 4.32+4.32 um generator envelope and the three receipts), and **84 (6%)** show
a literal y-collapse relative to that plan: two or more macros at one y whose plan y differ.

| host | analysed | unexplained off-plan | y-collapse | frame mismatch |
|---|---|---|---|---|
| epyc7  | 271 | 26 | 18 | 17 |
| epyc8  | 201 |  2 |  2 |  0 |
| epyc9  | 306 | 14 | 14 |  8 |
| epyc10 | 272 | 15 |  9 |  6 |
| epyc13 | 215 | 39 | 32 | 11 |
| intel2 | 123 | 10 |  9 |  0 |
| **TOTAL** | **1388** | **106** | **84** | **42** |

Proof of mechanism, `epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-REBUILD/mus.m11/gen/dsdv_slice_lepw_mus_C__t1`:

    kit_plan.json    2026-12-06 23:30   (292 MB, the plan copied at gen)
    macro_place.tcl  2026-12-09 05:05   (rewritten three days later)

All 47 macros moved, by up to 959.04 um, all on the 4.32 um lattice, with `macro_moves.json`, `macro_grid_snap.json`
and `pinband_sites.json` all empty. The kit was re-placed in place; the plan copy was not refreshed and nothing
noticed. `kit_env_provenance.json` is present on all 90 — these are **not** hand-built kits.

Affected families (kits, all 6 hosts): `dsdv_slice_lepw_mus_C__t1` 23, `dsdv_slice_c1x_C__t9` 12,
`svc_hi_dsdv_svc_rs__t3{,_rs}` 13, `hd_lep0N` 8, `svc_hi_dsdv_svc_rs__t4_att` 7, `svc_hi_dsdv_svc_rs__t6{,_rs}` 10,
`svc_hi_dsdv_svc_pvso_entry__t1{,_rs}` 8, `svc_hi_dsdv_svc_rs__t2{,_att}` 7, `dsdv_slice_iq_C__t1` 4,
`kv3_hg_v1p2` 4, `svc_lo_dsdv_svc_rs__t4` 3, `svc_hi_dsdv_svc_rs__t5_att` 2, `ot_s81sl_leaf__t74` 2,
`dsdv_slice_lepe_mu_C__t1` 1, `kv3_hub_Wi` 1, `kv3_hub_Ei` 1.
**No `kv3_pv*` type appears in the off-plan list or the collapse list on any host.** The affected set is the S81
DSDV / SVC re-placement lanes (`mus*`, `*_rs`, reseat/respot), HEAD `hd_lep0N`, and three KV hub/hg types.

Important nuance, so this is not over-read: for at least the `mus` family the re-placement is *deliberate* and the
lane already knows it — `~/coord/lanes/S81-DSDV-MUS-XSTREET-1216.md` says in as many words "Sizes come from
kit_plan.json hard_cores/contents outline_um", i.e. it uses the plan only as a size table. And SRAM banks sharing a
y in `dsdv_slice_lepw_mus_C__t1` is a regular array, which is correct design. The defect is not the move; it is that
**the kit keeps claiming a plan that no longer describes it**, and no tool or receipt says so. That is precisely the
trap COORD hit tonight, and it will recur on any of these 90 kits.

Related: 42 kits (3%) have `DIE_AREA` disagreeing with their own plan's `partition_types[type].outline_um` — e.g.
`epyc10:/srv/opentallas-scratch2/claude/CODEX3-HGROOM/room10x/kv3_hg_v1p2` at 3836.16 x 5132.16 against a plan
outline of 1278.72 x 1520.64, and several S81 `svc_*_rs` kits widened 388.8 -> 486 / 777.6. Nothing in
`kit_contract` or `kit_preflight` ever compares those two numbers.

## 4. Verdict and recommendation — documented, NOT fixed tonight

Per the brief's point 5 this is filed as an evidenced defect report, not a change. No PR is opened, deliberately:

- There is nothing to fix in `macro_place.tcl` / `gen_phys` (section 1).
- The two real gaps both sit in shared placement-check logic whose verdicts fan out fleet-wide, and one of them
  (`macro_geometry != PASS`) is a hard `raise` in `published_place_ready.claim_private`. Turning the SKIP into a
  block, or adding an N/S channel rule, changes the verdict of ~1100 kits at once and crosses the owner's standing
  ruling that only `TOOL_FAIL_CHECKS` block a kit. That is an owner/COORD decision, not a lane's, and not a 02:00 change.

Scoped fixes proposed for daytime review, smallest first:

1. **`kit_plan.json` staleness flag (lowest risk, highest value for tonight's class).** A report-only
   `kit_contract` row: `macro_place.tcl` mtime > `kit_plan.json` mtime, or any emitted site outside
   plan-origin ± (4.32 + 4.32) um not covered by `macro_moves.json` / `macro_grid_snap.json` / `pinband_sites.json`.
   Purely additive, cannot block (not in `TOOL_FAIL_CHECKS`, not in `MACRO_GEOMETRY_CHECKS`, so it does not touch
   the `published_place_ready` gate). Would have told COORD in one line tonight that the two kits were stale.
2. **Frame check.** Same row: `DIE_AREA` extent vs `partition_types[type].outline_um`. 42 kits would light up.
3. **N/S core-edge channel rule in `macro_channels`.** Correct but it changes `macro_geometry` to FINDINGS on an
   unmeasured number of kits and therefore gates `claim_private`. Needs an impact count first and a COORD ruling.
4. **Make the SKIP visible where it matters.** `kit_wave` already notes a failed `kit_plan.json` copy; the 3021
   plan-less kits never had one written at all (private/lane gens that do not pass `--plan-dir`). Making lane gen
   paths copy the plan they used is the structural fix; blocking on the SKIP is the policy question.

Latent, unmeasured, mentioned for completeness: `kit_contract.island_macro_clear` calls `macro_boxes(kd)` with no
plan argument, so on any by-instance kit it can never resolve masters even when a plan IS supplied (`run_all` only
forwards the plan to `MACRO_GEOMETRY_CHECKS` and `pins_canonical`). On the 155 intel2 receipts it was `NA` (no
island reservations), so impact is unknown; it is a one-line fix whenever someone measures it.

## 5. How to reproduce

Three read-only scripts, in this lane's worktree under `.s81-scratch/` (not committed to a branch):
`kitframe_sweep.py` (walk kit dirs: frame vs plan, plan presence, shared-y groups),
`kitframe_v2.py` (per-site plan comparison with the `bound_macro_paths.json` overlay and the three move receipts),
`kitframe_pass3.py` / `kitframe_pass4.py` (persisted `preflight.json` verdicts per check).
Run as `python3 -I <script>` with kit dirs on stdin (pass3/pass4/v2) or roots in argv (sweep). Raw per-host JSON is
in `/tmp/kfsweep/` on localhost.
