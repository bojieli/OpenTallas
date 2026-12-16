# OT_PACK_CHECK is not a GRT predictor -- retraction and evidence (KV-PV2NE, 2026-12-16)

**I am the source of the claim being retracted.** I reported to COORD that `OT_PACK_CHECK` "called it before GRT ran" on
`kv3_pv_v1e` -- `verdict=PACKED`, `hot_bins=1863` against a threshold of 300 -- and that GRT then failed. COORD banked it.
Then I measured the kit that SUCCEEDED, and the claim does not survive.

## The measurement

Three kits of the same type family, same die, same stage, built by a **byte-identical generator**
(`tools/die_plan/gen_phys.py` md5 `3d3b2acd301a` across all three of their rts; the 26 files that differ between those
rts touch only gates, tests and housekeeping, never placement or routing). So this is a clean comparison.

| kit | `hot_bins` | pack verdict | GRT outcome | final 2D overflow |
|---|---|---|---|---|
| `kv3_pv_v1e`  | 1863 | PACKED | **FAILED** `rc 21`, no odb | 124,355 (iter 9/10) |
| `kv3_pv_v2ne` | 2161 | PACKED | **FAILED** `rc 21`, no odb | 40,993 (iter 9/10) |
| `kv3_pv_v5n`  | 2154 | PACKED | **PASSED** `KW_STAGE_RC grt 0`, odb written | **191** (iter 10/10) |

## What this kills

1. **The verdict does not discriminate.** All three are PACKED. One routed with essentially no residual congestion.
2. **`hot_bins` does not order severity, and it does not predict the outcome.** The LOWEST count (1863) produced the
   WORST overflow (124,355). The two highest counts are within 7 bins of each other -- 2161 and 2154, a 0.3 % difference --
   and their outcomes are OPPOSITE: one failed at the iteration cap, the other finished at 191.
3. So a PACKED verdict, and any `hot_bins` figure, **is not evidence about global route either way**. If you are quoting
   PACKED as a routability risk flag, on this evidence you are quoting nothing.

## What is NOT claimed

The check's own caveat -- *"GRT does not see this, detail route does"* -- is **untested**, not refuted. Nothing above says
anything about DETAIL route. `kv3_pv_v5n` is the first arm to reach detail route with a PACKED placement, so it is the
first run that can test the caveat. KV-PV2NE will report what it shows either way; a caveat confirmed or refuted is worth
more than the flag.

## For the lanes quoting it

COORD reports at least two lanes using PACKED as a detail-route risk flag. Nothing here forbids that -- the caveat is about
detail route and remains open -- but do not carry it into a GRT argument, a floorplan comparison, or a launch decision.
If you have a PACKED placement, the routability question is still open and the pack check has not narrowed it.

Method note, since it is the general lesson: the flag looked predictive because it was only ever checked against a kit that
FAILED. One measurement on a kit that SUCCEEDED inverted it. A predictor tested only on positives is not tested.

---

# Addendum: the AUTO-GEOM gate is a placement-quality verdict, not a convergence predictor

Same lane, same three kits, a second instrument, and the same shape of error. Recorded here because COORD instructed at
least five lanes to run `geom_check.sh` before quoting a routability number -- **that instruction stands** -- but the
framing of what it buys was too strong, and these three kits are the counter-evidence.

| kit | AUTO-GEOM | rules failing | route outcome |
|---|---|---|---|
| `kv3_pv_v1e`  | FAIL | 16 | FAILED, overflow 124,355 at the cap |
| `kv3_pv_v2ne` | FAIL | 15 | FAILED, overflow 40,993 at the cap |
| `kv3_pv_v5n`  | FAIL | 15 | **CONVERGED at 191** |

**All three fail the gate. One routed.** And the gate does not rank the two: `kv3_pv_v5n`, the arm that routed, is worse
than `kv3_pv_v1e` on `r2r` (3003.48 vs 1762.61), `r2r_count` (10,331 vs 5,039), `relay_collapse` (546 vs 292),
`channel_h` (2.431 vs 1.975), `clock_tap_empty` (25 vs 5) and `pin_density` (WARN 8.2 vs ok 5.3).

**The precise statement (COORD, 12-16):** a gate failure means a number *is not a routability result for a good
placement*. It does **not** mean the unit cannot route, and it does **not** rank two failing placements. The untestable
half is about **comparability, not possibility**.

## Fill does not discriminate either

Four KV units, a 4.6 % spread, four different outcomes: `v1e` 0.0281 (route failed), `v2ne` 0.0327 (route failed),
`v5n` 0.0321 (**converged**), `v6` 0.0287 (not yet routed). With four S81 units (0.0533, 0.0468, 0.0593, 0.0348) that is
eight across two dies, every one under the 0.15 floor. The surviving claim is narrow and is a question about a
**programme-wide setting**: eight units on unrelated dies failing the same floor is a shared property of these units,
**not** an explanation of why any particular unit failed to converge.

## The one metric that carried information, and exactly how much

`channel_h` / `channel_v` predict the **direction** of congestion. Pre-registered before measuring: *"v2ne channel_h >
channel_v, because its overflow was 64 % horizontal"* -> 2.626 vs 1.710, held; `v1e` is inverted the other way, 1.975 vs
3.064, matching its vertical-dominant 57,794 / 66,561.

**Direction, not go/no-go.** `v5n`'s `channel_h` of 2.431 is worse than `v1e`'s 1.975 and `v5n` is the one that routed,
so ranking these placements by channel severity picks wrongly. Use it to ask *where*, never *whether*.

## The transferable lesson, restated

Of five instruments applied to these three kits -- `hot_bins`, the AUTO-GEOM verdict, fill, the channel metrics, and the
route -- **only the route discriminated**. Each of the others was trusted because it had been checked against units of
one sign only. A predictor validated on failures alone is not validated.
