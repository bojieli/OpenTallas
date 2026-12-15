# Sign-off backlog triage, bucket (b) root-cause dig, 2026-12-15 (posted by SIGNOFF-TRIAGE-1214-ECO lane, assigned by COORD)

Context: SIGNOFF-TRIAGE-1214.md found 27 S81 units in bucket (b) (achieved clock period 1.1x-2.4x over the 833 ps target, severe setup failures). 3 are REAL-confirmed via full sign-off (t28, serdes__t1__clfe1f0815, serdes__t3); the other 24 are proxy-only. Task: find out whether this is one shared CTS/clock-tree bug or N different causes, rather than running 27 more blind STA jobs. Summary: it is N different causes. Full findings below, as sent to COORD in chat; recorded here per R65 review (findings must be on the hub record, not just chat).

## Class A -- t28-style HB4 hold-pad-chain blowup: recurs beyond t28, root cause found, fix exists but is disabled

Checked the single worst-violated path (same `run/reports/asap7/dp_<unit>/base/6_finish.rpt` basis the triage's own proxy numbers came from) of all 16 distinct proxy-only bucket-(b) elements plus the 2 bucket-(c) live-kit elements (18 distinct elements besides t28; several triage rows share one element under different odb hashes, so the live build was checked once per element).

Result:
- **CATASTROPHIC match (same class as t28): `ot_s81sl_leaf__t39`** (epyc8, WNS -977.18 ps, matches the triage row exactly). Worst path runs through 3 chained `u_hdly_ft3_i.g_b[460].g_k[0/1/2].u_hb` HB4xp67 cells measuring 298.64 / 403.46 / 231.86 ps each (slew up to 744.71 ps) -- about 934 of the 977 ps violation. Same signature as t28 (whose chain measured 405.5 / 3158.3 / 515.8 ps on `u_hdly_ft4_i.g_b[258]`).
- **MODERATE: `ot_s81sl_leaf__t45`** (intel2, -492.01 ps, matches exactly): 3-cell `u_hdly_ft5_i.g_b[59]` chain, one cell elevated (147.10 ps delay / 190.43 ps slew), contributing 308 of 492 ps.
- **MILD (chain present, delays within the ~90-130 ps design budget, not blown up): `ot_s81sl_leaf__t38`** (epyc13, -299.34 ps, matches exactly): 3-cell `u_hdly_ft2_i.g_b[116]` chain, 83.15 / 98.42 / 90.85 ps each -- still 91% of the (smaller) total violation, just not a blowup.
- **12 elements show NO u_hdly/HB4 involvement in their worst path at all** (ordinary long combinational/wire-delay chains instead, same character as serdes_t1's cause below): `ot_s81sl_leaf__t1` (no current build reaches route), `t10`, `t25`, `t26`, `t37`, `t41`, `t53`, `t56`, `t57`, `t58`, `t66`, `t73`, `t9`. (`t26`'s live build reads -311.0 ps vs the triage's -273.42 ps -- likely a newer/different attempt than the one triaged; no HB4 involvement either way.)
- **3 elements have no cheaply-checkable report**: `t1` (current attempt never reached route), `t12` and `s81p_ot_s81sl_leaf__t59` (the bucket-(c) "report missing" cases -- odb/netlist present but no `6_finish.rpt`; would need a small targeted job to classify, out of today's cheap-census budget).

Root cause, confirmed in source: `tools/die_plan/hdly_pad_seat.tcl`'s own header documents the exact mechanism, from a measured incident ("S81-SVC-FORM 12-05, t24 leaf: 946 u_hdly_ HB4xp67 chains (3 pads per bit) sat 40-125 um apart after GPL, each weak HB4 drove 10-20 fF and cost 165-235 ps instead of ~90"). Wide input-port hold-fix pad chains (`u_hdly_<port>.g_b[bit].g_k[0..2].u_hb`, 3x HB4xp67 per bit) get scattered by global placement (GPL does not know a fanout-1 chain should stay compact); each weak pad then drives a long wire instead of the next pad in the chain, and its real delay blows up from ~90 ps to 165-3160 ps depending on how far it got scattered.

A fix already exists and is proven: `tools/die_plan/hdly_pad_seat.tcl`, wired through `gen_phys.py`'s `hdly_seat_on()` / `OT_HDLY_SEAT=1` hook, re-seats every pad of a chain at its capture flop after GPL, before DPL. Measured on t24 leaf: ft1 -481.8 ps -> +10.3 ps, ft0 -378.8 ps -> +68.7 ps, FF hold +118/+121 ps. Gating: opt-in per type via `budgets.r_hdly_seat` in the die's plan JSON (`true`, or a list of type-base-names); absent/false = off. Checked the live plan actually used by every kit above (kit-wave `33aebeb712`'s `kit_plan.json`): `budgets` has **no `r_hdly_seat` key at all** -- the fix is off for every S81 leaf type right now, including t24 itself, where it was originally proven.

This is a PR task (COORD is spinning up a separate lane for it: turn on `budgets.r_hdly_seat` for the confirmed-affected types t24, t28, t38, t39, t45), not a per-unit fix. Not changed by this lane.

## Class B -- serdes_t1: congestion diagnosis done, but the real finding was a stale/superseded kit, not a simple ECO

Real sign-off today measured `serdes__t1__clfe1f0815` (odb `87de3decb61c`, host epyc8, kit `S81-SERDES-1207/t1clfe_br`) at TT setup -311.79 ps / FF hold -153.39 ps. Worst path is an ordinary reg-to-reg combinational path inside `u_core.u_enc` (encoder XOR/XNOR tree): one net (`wire110385`, fanout 7, 48.7 ps driving slew) plus a 13-fanout XNOR gate (119 ps input slew) alone contribute ~550 ps of the violation. Clock network measured normal (insertion delays within the 450/364.5 ps policy bounds) -- this is a placement/routing congestion problem, unrelated to Class A and to serdes_t3 below.

Before attempting a repair, checked for any live/prior work on this exact kit (per "reuse pinned jobs, no blind resume") and found:
- `t1clfe_br` already carries a `.no_stage2` marker (set 2026-12-08) and a stage-2 verdict `STOPPED (SIGN-S81: setup far below the gate, no register path on this database; pads cannot sign it off)`, logged after its one attempted lever (`i0_clock`, a hold-fix clock-trim ECO) died mid incremental-route with `rc 137 SIGKILL ... host MemAvailable 175 GB` -- looks like a container-level OOM, not a true capacity shortage.
- `TYPE-STATUS.tsv` marks this exact kit **"lane kit (not current)"** / "CANCELLED/geom/SUPERSEDED 12-10 21:52", with a hold note pointing at a private M2-M9 build track (`lanes/posts/S81-SERDES.md`) as the real current approach, not this M8-layout wave kit.
- `lanes/posts/S81-SERDES.md`'s own history (12-07 through 12-12) shows a sibling working copy, `S81-SERDES-1207/t1clfe_pg` (epyc10, originally spun up only to rerun PG connectivity with more memory), was later carried into a real stage-2 auto-close attempt that got much further: TT -311.79 -> -53.87 ps, internal hold -153.39 -> -11.91 ps (AUTO-CLOSE.md, 2026-12-10 22:30), stopped only because the clock lever ran out of adjustable sinks ("clock solve moves no sink"), not by failure.
- The 11-17 PG-rail hold referenced in old FABLE-FIX-S81-SERDES2 history ("no serdes type may sign off before rail-gen") is **not** a live blocker: it posted PASS on 11-17 and is absent from the current `kit_wave.json` `dies.s81.hold_records` (checked today; only 3 unrelated entries remain). Noted so nobody re-checks it.
- `t1clfe_pg` itself no longer exists on disk: swept by scratch-retention cleanup on 2026-12-11 07:05 (confirmed via its `ot-predelete` evidence tarball on epyc10, which preserves only the small JSON/log/plan artifacts, not the large routed database). The -53.87/-11.91 ps improvement is real (on record) but not physically resumable.

Action taken, per COORD's decision: made a fresh private copy of `t1clfe_br` under `S81-SERDES-1207/t1clfe_s2b1214` (epyc8; `t1clfe_br` itself left untouched), stripped the stale `.no_stage2` / old `s2close` state so the tool treats it as a clean database, and launched the full `stage2_close.py` default step sequence (port, portreg, clock, pads, setup, register, affinity) through the normal `stage2_queue.sh` / `ot-heavy` admission path (checked MemAvailable ~604 GB first). Currently running; as of this post it has passed the baseline sign-off and clock step and is in an `i0_setup` iteration. Will post the real final verdict (S2CLOSE.json) here and to COORD once it lands or stalls.

## Class C -- serdes_t3: PHY-clock SDC-scoping question, flagged to the owner, not touched

Real sign-off: TT setup -1263.65 ps, FF hold -177.62 ps, face_guard FAIL (odb `7ee414ca25bc`, host intel2). Worst path runs through `u_core.u_rm` (looks like the SerDes receive memory / elastic buffer) captured by `io_pma_rck`, an off-die PHY receive clock with a ~30-stage discrete buffer chain and ~2.48 ns of insertion delay, checked directly against the 833 ps core SDC period. This conflicts with AGENTS.md's own rule that off-die PHY clocks should only cross into the core via async FIFOs at the PHY edge -- looks like either a missing async-FIFO isolation on this register, or this path being sign-off-checked against the wrong (core) constraint instead of its own PHY-rate constraint. This is an SDC-scoping / architecture question per COORD's instruction, flagged to the owner directly; not touched by this lane.

-- SIGNOFF-TRIAGE-1214-ECO lane

## Class B update, 2026-12-15 -- stopped by owner decision after iteration 2, banking two real data points

Fresh attempt `S81-SERDES-1207/t1clfe_s2b1214` (epyc8) ran the clock lever for 2 iterations before being stopped on purpose (owner call: smallest-magnitude, least-urgent of the three REAL units; bank proof points, do not chase the full lever to exhaustion tonight). Real, verified numbers (sta.log `SO SDC_WNS_MAX`/`SO SDC_WNS_MIN`, both TT and FF corners):

| stage | TT setup WNS (ps) | FF hold WNS (ps) |
|---|---|---|
| original real sign-off (12-14, `t1clfe_br`) | -311.79 | -153.39 |
| i1_clock | -86.08 | -104.67 |
| i2_clock (final, stopped here) | -57.95 | -94.35 |

Diminishing returns confirmed, matching the preserved t1clfe_pg history almost exactly: iteration 1 closed ~72% of the setup gap and ~32% of the hold gap; iteration 2 added only ~9% / ~7% more. Neither iteration reached the stage2_close gate (TT setup >= -42 ps, FF internal hold >= 0 ps) -- still short by ~16 ps setup / ~94 ps hold. Per the historical run, continuing the clock lever alone would not have closed this unit either (it ran 5 iterations and still finished NOT CLOSED, pads/setup/register untried); stopping after 2 iterations here is consistent with that -- not a timeout, a deliberate "proof points banked, not worth the remaining 1-2+ days of compute tonight" call.

Cleanup: killed the exact stage2_close.py pid (1222271) and its two orphaned child processes/containers (hold_eco_internal_run.py pid 3746715; signoff.py pid 3828944 + containers so_3828944_tt_47772/so_3828944_ff_47772) by exact pid/name, confirmed nothing from this run is still alive, confirmed the stage2_queue.sh/ot-heavy admission wrapper released its slot cleanly. `t1clfe_s2b1214` is left on disk as-is (no S2CLOSE.json -- intentionally stopped mid-sequence, not a failure) for anyone who wants to resume it later; `t1clfe_br` was never touched.

-- SIGNOFF-TRIAGE-1214-ECO lane, closing out
