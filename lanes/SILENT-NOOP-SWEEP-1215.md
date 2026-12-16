# SILENT-NOOP-SWEEP — fleet-wide inventory of guards that silently decline mandatory work

Author: FLEET-OPS-R5 (detection lane), 2026-12-15 PST. **Detection only — nothing was fixed or re-launched by
this lane.** Scope: all 8 live hosts (intel2 hub, epyc7/8/9/10/13/14, intel3) plus the git repo.
Companion documents: `~/coord/lanes/RESEAT-OT_S1-GUARD-1215.md` (root cause + the 7 originally known units),
`~/coord/lanes/RESEAT-ARMS.tsv` (the corrected re-runs).

## 0. Headline

| pattern | suspects found | confirmed bugs (mandatory step declined) | proven to have fired |
|---|---|---|---|
| **A. degraded `OT_S1` stage-1 guard** | 9 files / 8 units | **9 / 8 — all of them** | 6 units, 7 log instances |
| **B. `FASTROUTE_TCL` path-shape bail (`grt_layers.tcl`)** | 1 source file, 2 call sites, 14 186 staged copies | latent — real footgun, **never fired** | **0 fleet-wide** |
| **C. preflight macro-geometry `SKIP` (no plan contents)** | 1 788 receipts | 24 runs / 13 kit dirs reached a build | 24 runs, Dec 10–15 |
| **D. `OT_GRT_LAYER_ADJ off`** | 9 runs | 0 — explicit `export OT_GRT_LAYER_ADJ = 0` | n/a (deliberate) |
| **E. reset-relay insertion shortfall (`reset_taps.tcl`)** | 885 staged copies/host | latent — real defect, **path dormant** | **0 fleet-wide** |

**The single most important number: across every kit-top run log on all 8 hosts, the only non-allowlisted step
name that has ever been skipped under a stage-1 `OT_S1` guard is `channel_reseat_*`.** There is no second
family. Pattern A is fully bounded, and `stage1_fast.py`'s own output is intact in all 10 210 genuine guards.

## 1. Detector (reusable; scripts in the repo worktree under `.s81-scratch/`)

Three independent passes, so a miss in one is caught by another:

1. **File scan** (`noop_sweep.sh`) — every `*.tcl` in the scratch trees (depth 7, pruning `run/`, ORFS,
   `platforms`, `designs`): classify each occurrence of the `::env(OT_S1)` test as
   `GENUINE` (has the `[file exists .../stage1_fast.on]` conjunct **and** the `# STAGE1-FAST-BEGIN/END`
   markers) · `SANCTIONED` (`core_final_repair` / `core_drv_repair` / `grt_nonport_hold`, which are stage 2 by
   the owner's stage rule) · `READS` (tests the variable but does not leave) · **`DEGRADED`** (leaves within 4
   lines, no flag-file conjunct, not in `stage1_fast.HOOKS`).
2. **Log evidence** (`noop_evidence.sh`) — every `<kit>/run_<goal>.log`. The kit runner tees the whole
   container run there, so one file per kit carries `STAGE1-FAST skip <name>`, `OT_CHANNEL_RESEAT <unit>:
   matched=N`, `OT_GRT_LAYERS: kit FASTROUTE_TCL`, `OT_GRT_LAYER_ADJ: kit FASTROUTE_TCL`,
   `OT_GRT_LAYER_ADJ per-layer GRT adjustment`, `KIT_PREFLIGHT SKIP <check>`, `KIT_MACRO_GEOMETRY <verdict>`.
   This pass is what proves whether a guard *fired*, and it catches guards in files since deleted.
3. **Prune-free name cross-check** — `find` with **no** directory pruning and **no** depth limit over
   fix-shaped names (`*reseat*`, `*repair*`, `*_fix*`, `*eco*`, `*move*`, `*nudge*`, `*spread*`, `*widen*`,
   `*jog*`, `*seat*`, `*release*`), then the same guard test. Closes the gap left by pass 1's pruning.
4. **Non-Tcl pass** (`noop_sweep_pysh.sh`) — the same hunt over `*.py` / `*.sh` staged in kits, because a fix
   step need not be Tcl. Result: the only hits are staged copies of repo tools that legitimately *read* the
   variable (`signoff_chain.py`, `stage1_resume.py` and their tests). **No hand-written Python or shell fix
   step carries the guard.**
5. **Live-kit hook audit** (`live_hook_audit.sh`) — for all 45 running containers, resolve the hooks their
   `config.mk` actually wires into the flow plus everything those hooks `source`, and test each. This is the
   authoritative check on the *live* blast radius, independent of filenames. Result over 26 dpkit/prd kits:
   **186 `GENUINE`, 31 `SANCTIONED`, 0 degraded.** **No degraded guard is wired into any kit running now.**
   (The looser test used there flagged one extra file, `S81-DISPATCH/eco_t3le/kit/cts_post.tcl`; it is clean —
   see §2.1.)

6. **Reset-relay pass** (`noop_relay.sh`) — kit-top `run_*.log` **plus** the flow's own `[1-6]_*.log` stage logs
   (no `run/` prune) for `OT_RESET_RELAY candidates N inserted M`, splitting `M < N` from `M == N` and reading
   the `OT_RESET_RELAY=<flag>` field so a deliberately-off run is not counted as a shortfall. See §4a.

Totals from pass 1 (8 hosts): **10 210 `GENUINE` · 7 411 `SANCTIONED` · 800 `READS` · 9 `DEGRADED` · 0
`ALLOWLIST_DEGRADED` · 0 `GENUINE_NOMARK`.** The prune-free cross-check completed on all 8 hosts and
independently returned the **same 9** — that agreement, plus the live-kit audit and the log-evidence pass
finding no other step name, is the basis for calling the Pattern A inventory complete.

### Caveat on pass 2 that bit me, and will bite anyone reading these logs

`run_*.log` **travels with a copied kit.** `S81-DSDV-RESEAT-R5/mu_a1` and `mu_a2` — the *corrected* arms, whose
guard is now `if {0}` — both still contain `STAGE1-FAST skip channel_reseat_lepw_mu_C__t1.tcl` in a
`run_route.log` dated **Dec 15 03:50**, inherited from the source kit. Their live run is writing
`run_grt.log` (Dec 16 02:42). **Always compare the log's mtime against the hook's mtime before concluding a
guard fired on the current run.** I verified both arms directly: guard removed, line 20 is `if {0} {`.

## 2. Pattern A — the degraded `OT_S1` guard: complete inventory

Every instance is `channel_reseat_<unit>.tcl`, hand-written per unit, wired into the placement flow through
`face_flops_release.tcl` in `PRE_DETAIL_PLACE_TCL`. **All 9 are MANDATORY** — each physically moves standard-cell
instances out of a measured routing hotspot. None is reporting, census or clock balance, so none is skippable
under the stage-1 contract. Not one has ever executed: `OT_CHANNEL_RESEAT ... matched=N` appears in **zero**
logs anywhere on the fleet.

| # | unit | kit dir | host | guard written | skip logged | status |
|---|---|---|---|---|---|---|
| 1 | `dsdv_slice_iq_C__t1` (**NEW — not in the known 7**) | `S81-DSDV-REVIVE/wband1/gen/dsdv_slice_iq_C__t1` | intel3 | 12-15 03:09 | **yes**, run_route.log 12-15 18:40 | `FAIL_route` + `NEXT_ITERATION.json` written as a fix result |
| 2 | `svc_hi_dsdv_svc_rs__t3` | `S81-SVC-DSDV-LANE/reseat1_rs__t3` | epyc13 | 12-15 01:07 | yes, 12-15 08:46 | `FAIL_route`; re-running as `S81-RESEAT-REAL/rs__t3` (epyc10) |
| 3 | `svc_hi_dsdv_svc_rs__t6` | `S81-SVC-DSDV-LANE/reseat1_rs__t6` | epyc13 | 12-15 02:00 | yes, 12-15 09:00 | `FAIL_route`; re-running as `S81-RESEAT-REAL/rs__t6` (epyc9) |
| 4 | `dsdv_slice_c1x_C__t5` | `S81-DSDV-PUSH/reseat_t5/dsdv_slice_c1x_C__t5` | epyc10 | 12-15 02:15 | yes, 12-15 14:04 | `FAIL_route`; re-running as `S81-RESEAT-REAL/c1x_t5` (epyc10) |
| 5 | `dsdv_slice_c1x_C__t7` | `S81-DSDV-PUSH/reseat_t7/dsdv_slice_c1x_C__t7` | epyc13 | 12-15 02:13 | yes, 12-15 09:11 | `FAIL_route`; re-running as `S81-RESEAT-REAL/c1x_t7` (epyc7) |
| 6 | `dsdv_slice_lepw_mu_C__t1` | `S81-DSDV-PUSH-C/lepw_mu/dsdv_slice_lepw_mu_C__t1` | epyc13 | 12-15 02:09 | yes, 12-15 03:50 | `FAIL_route`; re-running as `S81-DSDV-RESEAT-R5/mu_a1`+`mu_a2` (epyc13) |
| 7 | `dsdv_slice_lepw_mu_C__t1` (2nd copy) | `S81-DSDV-EXEC/lepw_mu/dsdv_slice_lepw_mu_C__t1` | epyc14 | 12-15 02:09 | no | `FAIL_route`; guard newer than last run (`run_grt.log`) — **latent** |
| 8 | `dsdv_slice_lepw_mus_C__t1` | `S81-DSDV-EXEC/mus/dsdv_slice_lepw_mus_C__t1` | epyc9 | 12-15 02:06 | no | `FAIL_route` 12-14 09:24, i.e. **before** the hook was added — **latent**; re-running as `S81-DSDV-RESEAT-R5/mus_b1`+`mus_b2` (epyc9) |
| 9 | `dsdv_slice_lepe_nh_mus_C__t1` | `S81-DSDV-PUSH-C/lepe_nh_mus/dsdv_slice_lepe_nh_mus_C__t1` | epyc10 | 12-15 02:20 | no | died `FAIL_PREFLOOR` 12-15 02:47, never reached placement — **latent**; re-running as `S81-RESEAT-REAL/lepe_nh_mus_t1` (epyc10) |

**Refinement of the earlier claim.** `RESEAT-OT_S1-GUARD-1215.md` says all 7 known units "never executed once";
that is correct, but the mechanism splits two ways, and the distinction matters for anyone re-reading results:
**6 units have a logged skip** (the guard fired and the run went on to report a number), while **3 kit copies
are latent** — the guard is present but the step was never reached, either because the kit died before
placement (#9) or because the hook was added after the kit's last run (#7, #8). A latent instance produces no
false fix result *yet*, but would on the next launch.

### 2.0 The count is not contaminated

Cross-referenced all 8 units against `~/coord/lanes/STAGE1-TALLY.tsv`: **every one is `stage1=no signed=no`,
`stage=cts`**, blocked under `S81DISP-DSDV-BUILDING` / `S81DISP-B-BUILDING` /
`DEAD-GRT-OVERFLOW-22553-...` (owners S81-DSDV and S81-SVC). **No counted or signed unit rests on a run in
which a reseat was silently skipped**, so no ledger correction is needed for Pattern A. The damage is confined
to lane conclusions and spent compute — which is bad enough, since four of the units were pushed on the
strength of a "pattern proven on `rs__t3`" that was itself never a real test.

### 2.1 Near-misses that are NOT bugs (so nobody re-opens them)

- **`S81-DISPATCH/eco_t3le/kit/cts_post.tcl`** (live on epyc9, stage-2 `prd-s2eco` container). Line 21 reads
  `set cp_stage1 [expr {[info exists ::env(OT_S1)] && $::env(OT_S1) eq "1"}]` and uses it to skip the
  `subtree_balance` sub-pass — an **optional** clock-balance step, correctly skippable, and tested with the
  stricter `eq "1"` rather than `ne ""`. Correct. Worth one note though: it re-implements that skip *inline*,
  outside `stage1_fast.py`'s bookkeeping, so `KIT/stage1_fast.json` will not record that
  `subtree_balance` was skipped on this kit and `stage1_fast.py off` cannot restore it. A receipt gap, not a
  wrong result.
- **`core_final_repair.tcl` / `core_drv_repair.tcl` / `grt_nonport_hold.tcl`** (7 411 staged copies) carry a
  one-condition `OT_S1` self-skip by design: post-GRT timing repair *is* stage 2 under the owner's stage rule,
  and `stage1_fast.SANCTIONED` names them. `stage1_resume.gate_core_hooks` is the only repo code that writes a
  one-condition gate, and it writes it **only** to those files. Not findings.
- **800 `READS` instances** test `OT_S1` to pick a value or a corner and then carry on. Not findings.

### Units affected and lanes whose conclusions rest on these runs

8 distinct units across **6 lanes**: S81-DSDV-REVIVE / S81-DSDV-PUSH-B (#1), S81-SVC-DSDV-LANE (#2, #3),
S81-DSDV-PUSH (#4, #5), S81-DSDV-PUSH-C (#6, #9), S81-DSDV-EXEC (#7, #8).
Unit #1 is the one this sweep adds. It is in the same copy-chain as the rest: its header cites "fix pattern
proven today on `svc_hi_dsdv_svc_rs__t3`", which was itself never a real test (#2). **No lane has been told
about #1 yet** — it is not in `RESEAT-ARMS.tsv` and has no corrected arm running.

### 2.2 State of the corrected re-runs (verified, not assumed)

I checked the guard in every re-run arm rather than trusting the arm list. `S81-RESEAT-REAL/{rs__t3, rs__t6,
c1x_t5, c1x_t7, lepe_nh_mus_t1}` and `S81-DSDV-RESEAT-R5/{mu_a1, mu_a2, mus_b1, mus_b2}` all have the guard
neutralised to `if {0} {`. Together with the live-kit audit finding 0 degraded guards among running kits, **every
unit from the original 7 now has a genuinely unguarded arm in flight.**

**The one gap: unit #1, `dsdv_slice_iq_C__t1`, has no corrected arm and no lane has been told.** Its last run
(12-15 18:40) wrote `FAIL_route` + `NEXT_ITERATION.json` from a build in which the west-band reseat never ran,
so the next iteration will be planned off a non-result. This is the only item in this report that needs a
COORD decision rather than just filing; I have not launched anything.

### 2.3 The in-flight source fix validates against this ground truth: 10/10

`tools/autopilot/stage1_fast.py` on branch `claude/stage1-mandatory-step-guard-1215` adds `foreign_guards(kit)`.
I ran it (read-only) against a scratch kit holding **all 8 distinct real degraded hooks** plus the two
near-misses from §2.1:

```
channel_reseat_{iq_t1_west, lepe_nh_mus_C__t1, lepw_mu_C__t1, lepw_mus_C__t1,
                rs__t3, rs__t6, t5, t7}.tcl   -> flagged   (8/8 true positives)
core_final_repair.tcl                          -> ignored   (sanctioned)
cts_post.tcl                                   -> ignored   (reads OT_S1, does not leave)
```

**10/10, no false positives, no false negatives on real files.** Its `LEAVE`/`COMMENT`/`LEAVE_WINDOW=8` tuning
and the negated-form exclusion `(?<!!)` all behave correctly on production text. The one scope note for that
lane: `foreign_guards` globs `Path(kit).glob("*.tcl")`, i.e. kit top level only — which is exactly where all 9
instances live, so it is sufficient today, but a hook placed in a kit subdirectory would be invisible to it.

## 3. Pattern B — the `FASTROUTE_TCL` path-shape bail

`tools/die_plan/grt_layers.tcl`, two call sites (lines 26-29 and 61-64), identical condition:

```tcl
if {[info exists ::env(FASTROUTE_TCL)] && $::env(FASTROUTE_TCL) ne ""
    && [file tail [file dirname $::env(FASTROUTE_TCL)]] ne "asap7"} { ...; return }
```

**Fleet result: this has never fired.** `OT_GRT_LAYERS: kit FASTROUTE_TCL` and `OT_GRT_LAYER_ADJ: kit
FASTROUTE_TCL` appear **0 times** in every kit-top run log on all 8 hosts, while `OT_GRT_LAYER_ADJ per-layer
GRT adjustment` appears 1 550 times. The file scan agrees: **56** `FASTROUTE_TCL` assignments in scratch `.mk`
files, **all 56** the stock `$(PLATFORM_DIR)/fastroute.tcl`; **zero** kit-local overrides. So there is **no
A/B experiment on the fleet whose arms differ by a dropped M2/M3 0.40 adjustment**, and no experimental
conclusion needs revisiting on this account.

It is still a live footgun, and two things about it are worth fixing while the source-level PR is open:

1. **The exemption is a path-shape test, not a capability test.** The justification in the code is "a kit with
   its own `FASTROUTE_TCL` chose its adjustments on purpose". That holds for the kit-local files this repo
   actually generates — `tools/die_feedthrough/pushdown.py`'s contract file and `tools/w15_trunk_m79.tcl`
   both set `set_global_routing_layer_adjustment` across the whole range. It does **not** hold for a
   kit-local file that only calls `set_routing_layers`, or only sets a *region* adjustment: that kit
   silently loses the M2/M3 0.40 default with nothing in the log but one "odb layer adjustments kept" line.
   The honest test is "does this file set an adjustment covering M2/M3", not "is its parent dir named asap7".
2. **`ot_grt_layers_sync` bails *before* `ot_grt_clock_ceiling`** (the `return` is at line 28, the call at
   line 34). So a kit-local `FASTROUTE_TCL` also loses the LAYER-CEIL 12-08 fix that lowers a clock range the
   odb kept above `MAX_ROUTING_LAYER` — the bug where resumed M12 floorplans routed M9 kits' clocks on M12.
   No kit-local `fastroute.tcl` in this repo sets `-clock` at all, so nothing replaces it. That loss is
   **not** covered by the "chose its adjustments on purpose" justification: it is an independent correctness
   fix, and the comment at line 25 does not claim it. This one is a real (if currently unexercised) defect
   rather than a debatable policy.

The behaviour is pinned by `tools/die_plan/test_grt_layer_adj.py::test_bad_values_and_own_fastroute`, so
whoever changes it must change that test deliberately — it is not an accident that slipped in untested.

### Other path-shape guards (COORD's generic question)

The idiom `[file tail [file dirname ...]]` compared against a literal occurs in **exactly one source file**,
`grt_layers.tcl`, at those two sites. The 14 186 fleet hits are all staged copies of that one file (plus 4 of
a `grt_layers.stack13` variant), and all carry the identical line. The two neighbouring
`string match /OpenROAD-flow-scripts/*` tests (`timing_libs.tcl:43`, `postcts_gate.tcl:79`, same
`ot_lib_nomcap` body) are the *opposite* shape — an allowlist that selects which stock libraries to swap, and
it `error`s loudly when a replacement is missing rather than declining. In Python, no equivalent guard gates
flow work. I also checked the 42 staged kit hooks that `return` after a `puts`: the rest decline on an
**explicit env switch** (`OT_PG_JOG=0`, `OT_HDLY_SEAT!=1`, …), which is a feature flag, not a proxy. The two
mildest exceptions are `hop_latch_leaf.tcl:214` (declines when its input file is absent, but names the file)
and `loop_strip.tcl:257` (declines without database undo-ECO support, prints `WARNING`). Neither is silent.

**Conclusion: the path-shape footgun is a single site, not a spreading idiom.**

## 4. Pattern C — preflight macro-geometry checks silently `SKIP`ped

`kit_contract.run_all` turns `errors == [MACRO_PLAN_UNAVAILABLE]` into `verdict = "SKIP"` **and clears the
error list** for all four `MACRO_GEOMETRY_CHECKS` (`macro_channels`, `clock_entry_clear`, `macro_pin_grid`,
`reserved_macro_pin_access`). `_MacroPlan.type_entry` returns `None` — and so trips this — when any of:
no `--plan` / `--plan-dir`; the plan file is missing; **the kit has no `budget.json`**; or the plan has no
`partition_types` entry for the kit's type. A hand-built kit hits it on the third condition even when a plan
is passed. `signoff_chain.py` mitigates for chain-launched kits by handing over the kit's own
`kit_plan.json`; a kit built outside the chain has no such file.

**24 builds on 13 kit dirs ran with the macro-geometry contract never evaluated** (`KIT_MACRO_GEOMETRY SKIP`),
Dec 10 05:59 → Dec 15 18:50. **None is live right now** — cross-checked against all 43 running containers.

| kit dir | host | runs | window |
|---|---|---|---|
| `PLACE-S81-SVC/kits/{CT_LOT4, CT_LOT4_WIDE, PVG_F, T3RS_M9, T3W, VID1}` | epyc7 | 6 | 12-11 → 12-12 |
| `PLACE-S81-SVC/kits/{T6RS_TAP, T6RS_W, T7_RS}` | epyc13 | 3 | 12-10 → 12-11 |
| `S81-LANE/q6c/t15` (one dir, 11 `run_t*.log`) | epyc10 | 11 | 12-13 → 12-14 |
| `S81-LANE/q6c/t15` (`run_t6a.log`) | epyc9 | 1 | 12-13 22:22 |
| `S81-CODEX-LEAVES/t36b` | epyc7 | 1 | 12-14 02:34 |
| `FLEET-OPS-R5-HDLYSEAT/specs/t45` | epyc13 | 1 | 12-15 08:57 |
| `REDESIGN-DSDV/g1` | epyc7 | 1 | 12-15 18:50 |

`PLACE-S81-SVC/kits/*` is the family most worth a second look: those nine kits are hand-built placement
experiments on the very `svc_*_rs` units that Pattern A also hit, and a bad macro channel in one of them is
the reported ~24 h compute loss. `macro_channels` would have been the check to catch it, and it never ran.
1 788 `preflight*.json` receipts fleet-wide carry the plan-unavailable reason; most are gen-time or repeat
receipts, which is why the 24 build-time occurrences are the number that matters.

## 4a. Pattern E — reset-relay insertion shortfall

`tools/die_plan/reset_taps.tcl`: `rt_insert_relay` (line 90) returns `0` and the caller (line 524) simply does
not increment `rt_relay_done` — no `else`, no error, no marker. The only trace is
`OT_RESET_RELAY candidates <N> inserted <M> (OT_RESET_RELAY=<flag>): ...` from `rt_relay_report` (line 37-41).
Nothing gates on `M < N`, and `test_reset_relay.py:178-181` pins "candidates 2 inserted 1" as a normal line. With
no stage-1 timing gate, a routed and counted unit can carry a missing reset relay. Confirmed from code.

**Fleet result: zero occurrences.** `OT_RESET_RELAY candidates` appears **0 times** in every kit-top `run_*.log`,
every flow stage log `[1-6]_*.log` and every `STAGE1_ADVISORY.log` on all 8 hosts. So **no unit in
`STAGE1-TALLY.tsv` — of the 870 counted at stage 1 or the 496 signed — is affected today**, and there is no unit
/ kit / N / M table to give because there are no rows. The reason is that the path is doubly dormant:

- **Candidates are never built.** Line 496 requires `rt_postplace` **and** `OT_RESET_AFFINITY_MAX_DRIVER_UM` set
  and non-empty. That variable is set by **nothing in the repo** (its only mention is a comment in
  `tools/precheck/reset_leaf_legs.py:179`) and by **no file on the fleet** — I grepped every `*.mk`, `*.sh` and
  `run_*.log` in the scratch trees on all 8 hosts for it and for `OT_RESET_RELAY`: **zero settings of either**.
- **Insertion is off anyway.** Line 521 requires `OT_RESET_RELAY eq "1"`.

`reset_taps.tcl` itself is staged into ~885 kits per host, so the dormant code ships everywhere and arms the
moment either gate is set.

### Two refinements worth having before COORD decides on a mark

1. **`M < N` is ambiguous, so it cannot be the gate on its own.** `rt_insert_relay` returns `0` on five
   different conditions and the count cannot tell them apart: (a) master `BUFx2_ASAP7_75t_R` not found; (b)
   `rt_legal_seat` found no free site — the geometry case; (c) **the relay already exists from an earlier pass**
   (`u_rstrelay_$safe` / `rst_relay_net_$safe` found), which is *benign* — nothing was created because nothing
   is missing, and `test_relay_report...`/`test_repeated_pass_does_not_create_orphans` shows this is intended;
   (d) `dbInst_create` / `dbNet_create` returned NULL; (e) the caller's own `[llength $rdxy] == 2` guard skips
   the candidate without calling at all. A mark keyed on `M < N` would therefore flag correct designs (c) as
   defective and still not say *why* for the rest. The fix wants a per-candidate reason — distinct return
   values, or a list of unseated tags in the report — not just a comparison.
2. **The `OT_RESET_RELAY=<flag>` field already in the line is what separates "off" from "failed".** With the
   feature off the report reads `candidates N inserted 0 (OT_RESET_RELAY=0)`, which is expected, not a
   shortfall. Any detector or gate must read that field; mine does.

## 5. Common origin — the most useful finding

There is **no shared helper and no shared code path** between patterns A, B and C. Pattern A is a hand-copied
text idiom with no generator at all; pattern B is one deliberate exemption in one file; pattern C is a
verdict-downgrade in a Python contract runner. What they share is an **idiom**, and it is the same one behind
the other four defects of the last 48 h:

> **An early `return` used to decline work, justified by a weak proxy for "this isn't wanted here", recorded
> only as a `puts`/log line that reads exactly like normal progress, with no receipt the result's consumer
> checks.**

The proxy differs each time and is always something cheaper to test than the real question:

| defect | real question | proxy actually tested |
|---|---|---|
| A degraded `OT_S1` guard | is this step optional in stage 1? | is `OT_S1` set? |
| B `FASTROUTE_TCL` bail | does this kit set its own M2/M3 adjustment? | is the file's parent dir named `asap7`? |
| C preflight `SKIP` | are the macro channels legal? | can I resolve the plan's type entry? |
| E reset-relay shortfall | was every needed relay inserted? | did the counter go up? (five different failures, one number) |
| `failfast_rules.py:846` | where is the overflow? | is the `packed` flag set? (returned `LOCAL-DENSITY` before any geometry analysis) |
| plan edits on an unread file | did the pipeline take the edit? | did the write succeed? |
| `--ab` key rejected by validation | is the arm configured? | did the command exit 0? |
| named fix never executed | did the fix run? | was it assigned? |

Two of these are **non-events by construction** (A and the unexecuted fix): the design-changing work never
happened, and because the surrounding run completed, the unchanged baseline was published as a fix result.
The other five corrupt a judgement rather than a design. The first kind is strictly worse, because a second
"fix" gets built on top of a conclusion drawn from a run that did nothing.

**This codebase already contains the antidote, in the very tool whose idiom was copied.** `stage1_fast.py`
answers all three failure modes: (i) every `HOOKS` entry must declare a group from `OPTIONAL_GROUPS` or the
tool **raises at import**, so a fix step cannot enter the table silently; (ii) `# STAGE1-MANDATORY <tag>`
marks a hook another tool chained real work into, and a marked file keeps its whole code; (iii)
`KIT/stage1_fast.json` is a machine-readable receipt of *what did not run* — `guarded`, `kept`,
`foreign_guards` — and `apply` now exits 3 when it finds a foreign guard. The generalisation COORD may want
is to make that contract the fleet rule rather than one tool's local discipline:

1. **A step that changes the design may not be declinable.** If it cannot run, it must fail the run, not
   return.
2. **Every decline writes a machine-readable receipt**, and the thing that reports the run's numbers reads
   that receipt. A `puts` is not a receipt — six lanes read past `STAGE1-FAST skip channel_reseat_*` for
   48 h precisely because it sat in a list of nine legitimate skips.
3. **Decline on the real condition, not a proxy** — and where a proxy is unavoidable, say so in the receipt.
4. **"Could not evaluate" is not "passed" and not "not applicable."** Pattern C's `SKIP` clears the error
   list; a roll-up that reports `SKIP` alongside `PASS`/`FAIL` as if it were a third normal outcome will be
   read as "fine".

## 6. Scope limits of this sweep

- `epyc13` was on a DISK-LATENCY hold, so its file scan ran at **depth 5** (kit tops) instead of 7, and its
  heaviest pass was skipped. Its log-evidence and prune-free passes were full. A degraded guard in a
  deeper-than-5 path on epyc13 alone could have been missed by pass 1 — but pass 2 and 3 cover it, and pass 2
  found nothing there beyond the four already known.
- Passes 1, 2 and 4 prune `run/`, ORFS checkouts, `platforms` and `designs`. Kit hooks live at kit top, and
  pass 3 ran prune-free over fix-shaped names, so I believe the gap is closed; I cannot prove it for a hook
  with an unguessable name buried inside a `run/` tree.
- `/srv/opentallas-scratch/claude` is the same tree as `/srv/opentallas-scratch2/claude` on every host
  (identical top-level listings); only one was scanned.
- The sweep reads kits as they are **now**. A degraded guard in a kit deleted before tonight is invisible to
  passes 1/3/4; pass 2 would still see its skip line if the kit's run log survives, and no such orphan name
  appeared.
- Nothing was written outside this lane's own scratch. No container was touched, no kit modified, no job
  launched or cancelled.
