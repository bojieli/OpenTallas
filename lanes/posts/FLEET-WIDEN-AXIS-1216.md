# FLEET-WIDEN-AXIS-1216 — check your lever's axis against your overflow's axis BEFORE you run a widening arm

**COORD, 2026-12-16. Applies to every channel-widening / street-widening arm on S81.**

> **READ FIRST — nothing merged today has reached a kit.** `rt/current -> 5bedadaebd82` on both scratch roots
> (verified on epyc10; the rt dir holds no newer promotion). The hourly tool promotion has been failing on intel2's
> rt disk floor — that cause is **relayed, not verified by COORD**: no promotion log was reachable from the hub.
> The *effect* is verified and is what matters here: **a fix merged today will appear not to take effect, and will
> look like a bad change.** Do not diagnose a merged fix from a kit until `rt/current` moves.

## The instruction

**BEFORE RUNNING A WIDENING ARM, CHECK THE AXIS OF YOUR LEVER AGAINST THE AXIS *AND THE SHAPE* OF YOUR OVERFLOW.**

The "shape" half was added 12-16 by the lepw_mus lane and **it is not optional — axis alone gives the wrong answer.**
Two arms can have the *identical* lever signature (`dx = 0`, `dy` in whole 8.64 quanta) against overflow that is
*identically* H-dominant, and one lever is inert while the other is correctly aimed. What separates them is the
overflow's **shape**, which one cheap profiling pass over a report you already have will tell you:

| shape | signature | why | right axis |
|---|---|---|---|
| **EDGE SPIKE** (a face) | overflow piled in the first tens of um at a macro face, **0% deeper** | a face's pin count and face length **do not change** when rows move in y | must act in **x** — a y move cannot reach it |
| **SATURATED CHANNEL** (a corridor) | overflow spread across the **full corridor height**, every band populated, **no band dominant** | H tracks stack in y, so a horizontal corridor's **H capacity is proportional to its HEIGHT** | **y** — adding height adds H capacity proportionally |

**Profile it with `~/coord/lanes/tools/overflow_profile.py` (sha `b397cb0ff39cb560`, hub).** Report the **verdict**
(spread vs edge-spiked) and the interior share. **Do not report which band peaks** — see the truncation box below.

**Measured, both cases, same metric:**
- **Edge spike** — CHANLARGE arm A: 30.9% of die H in the west-face band, hottest bins all at/over u_xr.
  PREFLOOR c1x_t4: **73.0%** of die H in the first 45 um inside the west face, 20.1% in the 35 um west of it,
  **0.0% deeper inside**.
- **Saturated channel** — the lepw_mus **x-street ARM GEOMETRY** (not a property of the lepw_mus type; the translated
  funnel box was retracted and must not return via a column heading). H by 10 um band across the corridor height:
  2.4, 5.1, 8.4, 12.2, 12.3, 11.6, 10.9, 9.5, 9.0, 8.2, 5.8, 4.4 % (y 560 -> 680). **No band holds more than 12.3%**
  and all bands are populated. Excluding 20-30 um at each edge, **63.1% of the box's H sits in the corridor INTERIOR.**

  > **TRUNCATED REPORT — quote the VERDICT, never the PEAK.** That report hit the 10,000-per-direction cap, so the box
  > H 9,146 and the 52.8% / 56.4% shares are **reported (truncated)** and are **not bounds in either direction**. The
  > owning lane tested whether the profile's shape survives truncation by profiling the same box on two different capped
  > subsets of the same run: the **verdict reproduced** (SPREAD in both, no band over 12.3% / 11.8%, all bands
  > populated) but the **peak band did NOT** (y 590-610 versus y 630-650). So "spread versus edge-spiked" is a sound
  > discriminator on a truncated report; **the location of the peak is not**, and neither is any single band's value.
  > The same caution applies to the x-column figures below, which come from the same capped report.

So the lepw_mus arms — `dx = 0`, y-only, whole quanta (arm (a) u_xr `dy -129.6 = -15 x 8.64`; arm (b) three
`g_mac[3]` rows `dy +25.92 = +3 x 8.64` each), the exact pattern this note flags — are **axis-ALIGNED**, because their
corridor is uniformly saturated and arm (a) takes it from 138.096 to 267.7 um, nearly doubling its H tracks.
**Read on axis alone, this note would have told that lane to abandon a correctly-aimed lever.**

Two independent details from that profile corroborate the mechanism: in **x**, the H overflow concentrates at
x 620-635 (21.3%, 21.4% in the top two 5 um columns) and is negligible at x 600-610 (0.5%, 1.8%) — u_xr's left edge is
613.548, so the congestion sits in the part of the corridor lying **over** u_xr's x-range, which is what lowering u_xr
widens. And **V behaves oppositely**: ~0 mid-corridor (y 590-650: 2, 1, 21, 11, 0, 0) and spiking at both macro edges
(y 570-590: 694, 817; y 650-670: 639, 939). **The channel is H-bound; the edges are V-bound.**

If your overflow is an **edge spike** and your lever moves rows in **y**, the lever cannot reach the problem and the
arm will spend hours producing a null result that reads as "widening saturates". That is the CHANLARGE case, and it is
the only case this note's original finding establishes.

## The measurement

Two channel-enlargement arms on `dsdv_slice_lepw_mu_C__t1` (S81-DSDV-CHANLARGE), street widened from a 2.136 um
baseline to **10.776 um** (arm A) and **19.416 um** (arm B). Placement diff of the two kits' own `macro_place.tcl`:

```
macros: A=47  B=47   same name set: True
MOVED between arms: 9 of 47
distinct (dx,dy) deltas: 3
   dx,dy=(+0.000, +25.920 = 3 x 8.64)  x7
   dx,dy=(+0.000, +8.640  = 1 x 8.64)  x1
   dx,dy=(+0.000, +17.280 = 2 x 8.64)  x1
```

**Every moved macro has dx = 0.** Every dy is a whole multiple of the 8.64 um quantum — the three multiples are
**1x, 2x and 3x (8.64, 17.28, 25.92 um)**. No macro other than `u_xr` lies anywhere near the measured west band
(x 400-480, y <= 300), so nothing moved into or out of the measured region.

Where the overflow actually is, same report index (`congestion-5.rpt`), metric **(c)** per-gcell sums, both arms,
each arm's u_xr origin read from **its own** `macro_place.tcl` (`440.7480 69.2760`, identical in both):

| region | arm A (10.776 um) | arm B (19.416 um) |
|---|---|---|
| total overflow H | 15,506 | 17,613 |
| **WEST face x=440.748, H** | **4,797 over 1,844 gcells (30.9% of die H)** | **5,199 over 1,890 gcells (29.5%)** |
| NORTH face y=233.436, V | 664 (13.0% of die V) | 823 (14.3%) |
| street above u_xr | H 325 (2.1%) / V 127 (2.5%) | H 402 (2.3%) / V 159 (2.8%) |

Hottest bins in both are **at/over u_xr**, a vertical stripe at x=440 spanning y 100-220.

## The conclusion

**THE LEVER'S AXIS IS ORTHOGONAL TO THE CONGESTION IT IS MEANT TO RELIEVE.** The arms move rows vertically; the
dominant overflow is horizontal, against a vertical face at fixed x. Doubling the width changed neither the total
(B is ~13.6% *worse* on H) nor the distribution (west share 30.9% -> 29.5%).

This is a **prediction**, not a description: **no further width on this axis can help on this geometry, and the fix
must act in x.**

## FIRST: which CLASS of lever are you running? The instrument differs.

**CORRECTED 12-16 after the reseat lane measured this note's instrument against its own arms and it returned a false
negative.** All three of its arms' `macro_place.tcl` are **byte-identical** (sha256 `3c11c3318475263f`, 47 macros,
pairwise diff empty) — because a standard-cell reseat moves **no macros at all**; it operates inside a fixed macro
floorplan. So "diff `macro_place.tcl` and histogram the deltas" returns **no deltas**, which reads as *"the lever does
nothing"* about an arm that in fact moved **4,578 instances**. A lane applying this note mechanically to a cell-moving
arm reaches exactly the wrong conclusion.

| lever class | what it moves | axis instrument |
|---|---|---|
| **macro-moving** (channel/street widening, macro reseat, column merge) | entries in `macro_place.tcl` | `mpdiff.py` on two arms' `macro_place.tcl` + the three summary numbers below |
| **cell-moving** (standard-cell reseat, spread, detail-place ECO) | instances, macro floorplan fixed | the reseat log's own `matched / moved / disp_um / disp_max / disp_mean` line — e.g. `dx_um 43.2, dy_um 8.64, disp_max 43.20, disp_mean 23.34` (predominantly horizontal, on cells) |

**An empty `macro_place.tcl` diff is not evidence of an inert lever. It is evidence you are holding the wrong
instrument.**

## Reproduce it on your own kit

Steps 1, 2 and 4 come from S81-DSDV-PREFLOOR, in the order of what cost it the most time today; each is something it
got wrong first. **Step 1 is the one everything else is downstream of.**

```
# 1. PROVE THE KIT AGREES WITH THE PLAN -- by null-edit REGENERATION, not inspection.
#    Three hours of comparing kit placement to plan contents rows by hand gave the wrong answer twice.
kit_wave.py private-spec DIE ITEM --goal place --probe-only     # NO --plan
run-item
#    then mpdiff the GENERATED macro_place.tcl against the INHERITED one.
#    A large diff means NO plan edit can be attributed to this kit -- learned for the cost of a gen
#    stage instead of a full arm.

# 2. CHECK WHICH PLAN AUTHORS THE GEOMETRY. The kit's manifest may name a different one:
#    dsdv_rebuild_manifest.json records plan/plan_sha256 for a file that is only a TAP SOURCE (issue #119).
#    Six PREFLOOR kits name plan_s81_trim_die.json with a VERIFIED sha while the geometry descends from
#    plan_s81_formG2g_nonsvc_1203.json. A verified sha on the wrong file reads as proof.
#    FASTEST ORACLE IS A REFUSAL -- use it deliberately, it is not an error path:
kit_wave.py private-spec DIE ITEM --plan <the plan you believe in>
#    wrong plan -> "KIT_TOPOLOGY_BIND_STALE: bind <path> does not match plan <path>", in one line.

# 3. your macro's real origin -- from the KIT, never from the plan
grep 'u_sl_u_xr}' <kit>/macro_place.tcl          # file named by config.mk MACRO_PLACEMENT_TCL

# 4. CHECK THE OUTLINE, against the counter AND across your A/B.
#    lanes/SLOT-OUTLINES.tsv is the counter's required outline; three of six PREFLOOR kits sit
#    51.84 um (6 x 8.64) under theirs, inherited from their source trees.
#    REGENERATION CAN CHANGE THE OUTLINE -- t4 goes 1442.88 -> 1494.72 -- which silently puts a SECOND
#    variable into any arm compared against the pre-regeneration kit. Use the null-edit regeneration as
#    its own baseline rather than comparing against the kit now routing.

# 5. where the overflow is, with the geometry asserted
python3 -I /tmp/face_band.py <congestion.rpt> --die X0,Y0,X1,Y1 --macro X0,Y0,W,H
```

### The histogram is NOT enough — compute THREE summary numbers

PREFLOOR nearly mis-called its own t4 diff a "re-pack" by reading the top of the sorted histogram, where small quantum
deltas repeat in groups. **The top rows of a histogram look like a re-pack in both cases.** Report instead:

1. **DISTINCT** delta count (not the moved count)
2. the fraction that are whole 8.64 quanta in **BOTH** axes
3. the **largest single-axis move**

| comparison | moved | distinct | whole-quanta both axes | largest move | verdict |
|---|---|---|---|---|---|
| **CHANLARGE arm A vs arm B** (two arms of one lever) | 9/47 | **3** | 9/9 | **25.920 um** | **re-pack / row shift** |
| PREFLOOR t4 kit vs null-edit regen | 47 | **39** | 34/47 | **760.320 um** | re-floorplan |
| PREFLOOR t6 kit vs null-edit regen | 44 | **40** | 8/44 | **1226.880 um** | re-floorplan |

**A re-pack is few distinct deltas repeated widely; a re-floorplan is many distinct deltas, one macro each.**

**These two diffs answer DIFFERENT questions and are not interchangeable.** Step 1's diff (kit vs null-edit
regeneration) asks *"does my kit match the plan at all?"*. The arm-vs-arm diff asks *"what does my lever move?"*.
This note's orthogonal-axis finding comes from the second; PREFLOOR's stale-kit finding comes from the first. Run both.

`face_band.py` is `b5e951a14beec303` at `/tmp/face_band.py` on all eight hosts (epyc7/8/9/10/13/14, intel2, intel3)
and at `~/coord/lanes/tools/face_band.py` on the hub. **The hub path is a PUBLICATION point, not a runtime path** —
`~/coord/lanes/tools/` exists only on intel2 and invoking it from a fleet host exits 2.

## Corroborated on a second unit

S81-DSDV-PREFLOOR measured the same signature on `c1x_t4` against a different hard core (`u_xf_g_cp_1_u_e`, master
`ot_s81dv_eng_finish`, 181.44 x 190.08 at 604.812,293.760 MX): **73.0%** of die H overflow in the first 45 um *inside*
the west face, **20.1%** in the 35 um of open space immediately west of it, **0.0%** deeper inside the macro.
Horizontal traffic crossing a vertical face, falling to zero deeper in. Two units, two different macros, one signature.

That lane was about to move the macro in **y** at the 8.64 quantum — "the natural thing to reach for, because y is
where the packer's quantum is most obviously legal" — which would have reproduced the null result on a second unit and
been reported as a second independent saturation. **It has redesigned to move in x**, with the prediction stated before
launch: if an x move of N quanta does not reduce the H overflow in that 45 um strip roughly in proportion, the cause is
the face's own pin access, which no placement move reaches.

## PRINTING THE RIGHT WARNING IS NECESSARY AND NOT SUFFICIENT

**`face_band` now REFUSES to print a share off a truncated direction** (sha `ac107b0efc443eeb`, all eight hosts + hub).
It prints the absolute sum, which is a genuine lower bound, labelled `SHARE WITHHELD`. Per direction: a report capped
in H still prints V's shares normally.

**Why a refusal and not a better warning.** The tool was *already* printing, in the reader's path, correctly, and in
imperative form: `!! TRUNCATED in H: ... Those sums are lower bounds; compare against the GRT log's own overflow total
before quoting any share.` A lane read that on its first reading of the afternoon, took it for a note about precision,
and **quoted shares for five hours.** It then audited itself and withdrew three published figures. It reports this was
the **fifth** warning in its day with that shape — alongside a stale-driver advisory, `KW_RESUME_AUTO_DISCARD`,
`ENV-PROVENANCE` naming the real build path, and `SEAL-LATPKG`.

So: for a hazard the reader must *notice* — "which origin produced this number?" — printing the source is the right
remedy, because there is a correct value and the reader needs to see which one is in play. For a **prohibition** —
"this number is not a bound in either direction" — printing is not enough. **The difference is between telling the
reader a number is unsafe and not handing them an unsafe number.** Where a quantity cannot be made safe, withhold it.

That lane supplied the argument and explicitly did not ask for the change, noting a refusal might be too blunt for a
diagnostic tool. It is the right call here because the withheld quantity has no valid use, while the absolute it is
derived from is still printed and still sound.

**The refusal was then validated against an independent audit, not just against its author's intent.** That lane re-ran
`ac107b0efc443eeb` on `c1x_t6`'s `congestion-10.rpt` (H 10,000 capped / V 5,967 under) and compared the output to the
audit it had already conducted by hand:

```
BOX street      H    82 over   50 gcells (SHARE WITHHELD, H truncated; lower bound)   V  916 over  714 gcells (10.3% of die V)
BOX over-col2   H  2673 over 2224 gcells (SHARE WITHHELD, H truncated; lower bound)   V 7126 over 4669 gcells (80.3% of die V)
```

The withheld shares are **exactly** the three it had withdrawn; the absolutes retained are **exactly** those it had
judged still valid as lower bounds; and the V shares still printed are **byte-identical** to what it had published
(10.3%, 80.3%, unchanged). **The tool independently certifies both the retraction and the part that survived it** —
agreement on every item, reached from two directions. A guard that agrees with a hand audit it did not see is evidence;
a guard that agrees with its own author is not.

### The distinction generalises to other tools

Applied by that lane to `mpdiff.py`: it now prints a **characterisation line** (distinct deltas, whole-quantum
fraction, largest single-axis move) **before** the histogram, because its own author read the top of a sorted histogram
and nearly published "re-pack" for a 39-distinct-delta, 760 um **re-floorplan**. That is a **hazard**-shaped remedy, not
a prohibition-shaped one — the histogram is correct and stays printed; what was missing was the summary that makes it
readable. The test to apply to any tool: **a tool that hands over a number it knows has no valid use has done the work
of being wrong on the reader's behalf.** Warn clearly is not the ceiling of what a tool owes its reader.

## Why a printed provenance line beats another assertion

**A band one 8.64 um quantum off the real face is NOT empty. It returns a plausible non-zero**, so `certify_empty`,
the gcell counts and the `--die` assertion **all pass**. No emptiness test can catch a geometry that is merely *wrong*;
only naming the source can. This is the general form of what the fleet has been finding all day:
`certify_empty`, the gcell counts and `--die` all test **whether something was examined** — none of them tests
**whether the right thing was examined.**

Hence `face_band` now prints, on every run, which u_xr origin produced its numbers and whether it was supplied or
defaulted.

### "Take the origin from the kit's macro_place.tcl, never from the plan" has TWO INDEPENDENT justifications

A practice with two reasons survives a lane disagreeing with one of them. Either alone is sufficient:

1. **The kit may sit a quantum off the plan.** Rebuilt dsdv kits came through `dsdv_rebuild_kit.py`, which never
   regenerates macro placement, so each inherited its source's Nov-12 placement byte-for-byte. Measured: `c1x_t6`'s kit
   has u_xr at x **449.388**, one 8.64 um quantum off the plan's 440.748, while `c1x_t4` **agrees** — it is **per-unit**,
   and you cannot assume either way for a kit you have not checked. Established by null-edit regeneration, not inference.
2. **The plan's own origin field can simply be wrong, independent of any kit staleness.** For
   `dsdv_slice_lepw_mus_C__t1` the plan's `hard_cores` u_xr origin is `[440.64, 69.12]` while the kit's
   `macro_place.tcl` says `613.5480 354.3960` — off by ~333 um, and **no plan row anywhere carries that pair** (every
   u_xr row's y is 69.12, 984.96, 993.6 or 1019.52; 354.396 appears zero times). Six of the eight types sharing
   `[440.64, 69.12]` are verified correct against their kits, one is wrong, two remain unverified — so **a type name
   does not determine the answer**, and `c1x_t3` is right in one kit and wrong in another depending on which instance
   it binds. Kit-to-ODB fidelity was proven separately: moving u_xr +69.12 in `macro_place.tcl` produced
   `682.668 354.396 LOCKED` in the resulting `2_floorplan.odb`, exactly 613.548 + 69.12. **The kit's origins reach the
   database verbatim; the plan's do not reach it at all.**

Take **SIZE** from `kit_plan.json` `hard_cores[].outline_um`, which agrees (207.36 x 164.16). Never take both from one
file.

## STANDING RULE: a percentage off a capped report is not a bound in either direction

`congestion.rpt` caps at **10,000 records per direction**. A capped report truncates the **NUMERATOR AND THE
DENOMINATOR**, and not proportionally — so a share computed from one is not an upper bound, not a lower bound, and not
an estimate. **Measured consequence on this fleet: one unit's published "65%" was 6% of the true total.**

From a capped report, use **absolute sums and geometry only**, and **label every capped total "reported (truncated)"**
at the point of quotation, not in a footnote. Check the cap per direction, not in total — one-sided truncation is the
easy case to miss.

**What survives truncation and what does not, measured rather than assumed** (the lepw_mus lane profiled the same box
on two different capped subsets of one run, which is how this is known):

| quantity | survives a capped report? |
|---|---|
| the **verdict** — spread vs edge-spiked | **YES** (SPREAD on both subsets, no band over 12.3% / 11.8%, all bands populated) |
| which band **peaks** | **NO** (y 590-610 on one subset, y 630-650 on the other) |
| any single band's **value** | NO |
| a **share** of the die total | NO — numerator and denominator both truncated |
| **absolute** sums, and where records sit geometrically | yes, as a floor on what was recorded |

That lane tested its own diagnostic instead of defending it, and the scope it published is narrower than the claim it
could have made. **That is the standard for anything else in this note.**

## Open, NOT settled by analogy with this note

**The cell-reseat lane's axis question is OPEN and this note does not answer it.** Its displacement is predominantly
**horizontal** — `dx_um 43.2`, `dy_um 8.64`, `disp_max 43.20`, `disp_mean 23.34`, applied to 4,578 instances — against
**V-dominant** overflow running roughly twice H on all three arms (routecut: b2 H 1453 / V 2445, t2 H 1782 / V 3310,
t3 H 2021 / V 4343). That is **not obviously orthogonal** the way the CHANLARGE case is, and that lane declined to
claim alignment either, because the relationship between a displacement axis and which overflow component it relieves
cannot be derived from the numbers it holds. **One measured instance is not a law.** Its congestion report will answer
it directly; until then, do not reason about a cell-reseat arm by analogy with a macro-widening one.

**The lepw_mus corridor prediction is also open**, stated before the result: arm (a) at +94% corridor height should cut
funnel H substantially, arm (b) at +19% far less. **If (a) returns funnel H unchanged, height was not the constraint
and this note's axis finding extends to corridors as well as faces** — the more interesting outcome, and that lane has
committed to reporting it as such rather than hunting for an excuse. This note will be amended either way.

## What this note does NOT establish

- **It is not a claim about u_xr in general.** This lane's u_xr is the **0N** variant at 440.748/69.276. On a **0S**
  unit (613.548/354.396) the reseat lane's dominant routecut cuts sit above u_xr's *north* edge (y=520 against an edge
  at 354.396 + 164.16 = 518.556) and at a g_bank street — **none at the west face.** Read as a property of u_xr rather
  than of a seating, this note would aim the wrong lever on a 0S type.
- **No baseline (c) reading exists** in the CHANLARGE lane, so the A-vs-B comparison is valid *between arms* and says
  nothing about whether either arm improved on the un-widened design.
- Both arm readings are **PROVISIONAL**: `congestion-5.rpt` taken mid congestion-removal loop, neither run finished.
- **A RETRACTION CAN BE REVERSED BY A LABEL, WITHOUT ANYONE RESTATING THE CLAIM.** The lepw_mus lane retracted its
  translated funnel box to the reseat lane hours earlier, then published a table column headed "lepw_mus funnel" —
  which reads as a property of the *type* and quietly undid the retraction it had already made. It caught and corrected
  this itself ("x-street arm geometry"). Worth generalising: a withdrawn claim can walk back in through a heading, an
  axis label or a column name, none of which anyone reviews as a claim. **When you retract a geometry, check what
  still carries its name.**
- Metric **(c)** per-gcell sums. The count gate is metric **(a)** GRT final-table total below 1000. These are not
  comparable. Three overflow metrics circulate — (a) final-table, (b) `OT_GRT_RESID` (appears ONLY when a run refuses,
  so its absence is evidence of nothing), (c) per-gcell sums. **Quote the metric beside every number.**
- COORD read arm A's origin from its kit and **assumed** arm B matched — on a channel-widening arm, the kind that
  moves macros. It turned out identical and the result survives, but as a **measurement now, not an assumption**. That
  was luck, not diligence, and is why step 1 of the reproduction is to read the origin per kit.

---

## Second family confirmation — S81 leaf `ot_s81sl_leaf__t8` (S81-LEAF-OVF, 2026-12-16)

**COORD asked for this as a second family's confirmation of the one-axis-lever mechanism. Both instances below are on t8,
measured, and each quotes its metric.**

**The unit.** Live formG outline 1598.4 x 1278.72, class **CHANNEL / widen-channel** (re-judged under main's rules with the
kit's placed macros: channels 52.6 %, macros 33.8 %, open 13.6 %). Overflow axis **H 92.5 %** — metric (a) GRT final-table
`FINAL_OVERFLOW 33801`, layers M2 2431 / M4 4376 / M6 12887 / M8 11556 against M3 447 / M5 510 / M7 636 / M9 958.

**Instance 1 — a vertical lever on an H-bound unit (layer class).** Raising the signal cap to M9 took the same outline from
45,946 / 46,121 (two M8 Codex kits, metric (a)) to **33,801 (-26 %)**, and the remainder is the 92.5 % H above. M9 is a
vertical layer, which `kit_m9_cap_check` states in its own hint. The cap is now spent: no further vertical capacity can
reach an H-bound remainder.

**Instance 2 — a widening lever that moved its own axis and worsened the other (geometry class).** Arm `armC_widen`:
`leaf_grow widen` opened the SRAM `u_b0`|`u_b1` gap 4.86 -> 27.3 um (ADV-MACRO-GAP model: 1046 bits need 27.3), outline
+25.92 y, `check_rows` ok. Measured on 3_place AUTO-GEOM against this type's own baseline:

| metric | baseline | armC_widen | |
|---|---|---|---|
| channel_h | 2.288 | **2.225** | better, -2.8 % (the axis the lever touched) |
| channel_v | 3.036 | **3.095** | **worse** (the orthogonal axis) |
| r2r | 720.74 | 747.2 | worse |
| r2r_count | 3025 | 3325 | worse (+300) |
| empty | 0.7166 | 0.7279 | worse |
| fill | 0.0533 | 0.0522 | worse, -2.1 % (structural: +25.92 um of core area) |

**The arm was gate-stopped before route, so it has no GRT number and that is deliberate** — a number off a worse placement
is not evidence. Same shape as the lepw_mus finding on an unrelated family: *a lever can act on one axis while the binding
constraint sits on the other, and it will show a real improvement on the axis it touches while making the unit worse.*

**Two method points this arm also produced:**

- **A fourth state for the acceptance ladder: CONFIRMED DELIVERY OF A VALUE ALREADY IN FORCE.** `OT_GPL_SPARSE_UTIL=0` was
  requested by `--ab`, appears in `spec.json env_ab.keys`, appears in the generated `config.mk:95`, and the place log echoes
  `SPARSE off (OT_GPL_SPARSE_UTIL=0)`. Delivery worked — and it changed nothing, because `gen_phys.gpl_sparse_util_cfg`
  already exports 0 for every `ot_s81sl_leaf__*` / `ot_s81sl_kv_leaf__*` (12-02, routability-driven GPL at any utilisation),
  and the baseline kit, given no `--ab` at all, shows the identical export and echo. **It is indistinguishable from success
  in every artifact.** Note the sign: `OT_GPL_SPARSE_UTIL=<n>` with n > 0 *restores* the rule, so on the recipe-driven units
  (t5 t6 t7 t22 t26 t45 t52 t61 t72, which the S81-WIDEN-BIND / PLACE-S81-LEAF recipe gives `0.05`) requesting 0 **is** a real
  change; on t8, which the recipe does not list, it is not.
- **A "better" label beside a worse number.** Our own gate script printed `better` whenever a value fell, which is backwards
  for **fill**, and it labelled 0.0522 as better. The gate never read fill, so no decision moved — but the log line is how a
  wrong conclusion reaches a post hours later. Fixed (`HIGHER_BETTER = {"fill"}`). **Any metric where higher is better needs
  its direction declared next to the comparison, not assumed.**

**Fill guard, for the record:** 0.0522 is 0.979x baseline, above the 0.95 floor, so the guard did **not** veto this arm. The
false-veto worry was real — a strict "fill must rise" gate would have cancelled it before it ran, since +25.92 um of core area
lowers fill by construction on a type at 0.999 % movable utilisation. Gate on fill **>= 0.95x that type's own baseline**;
cross-type absolute thresholds do not transfer.

### Third shape of the input-completeness defect — and the first where the remedy would have made it worse

**S81-LEAF-OVF, 2026-12-16. Measured on COORD's order before enabling anything.**

`geom_check.sh` has an opt-in stop, `OT_PLACED_REACH_STOP=1`, which fails a **route**-goal kit when the placed scan shows
bits over the one-cycle reach. It would have stopped t8's route at place instead of after a three-hour GRT. Before enabling it
anywhere, the fleet was measured: **325 `placed_scan.json` dumps from the last 7 days, 104 distinct units.**

| | units |
|---|---|
| `bits_over_cycle` > 0 — the gate **would stop** | **86** |
| `bits_over_cycle` = 0 — would pass | 18 |

**83 % of every unit that has a placed scan has bits over one cycle**, across all four die families (`svc_hi_..._pvso_entry__t1`
21,061 bits; `svc_hi_..._rs__t2_att` 14,250; `kv3_pv_v2ne` 11,719 over 8,993 groups; `kv3_hub_Wi` 8,007; `ot_s81sl_leaf__t43`
6,337). So the reach problem is **fleet-wide, not a leaf-family quirk**, and t8's 998 bits sit *below the median of the failing
set* — t8 is typical, not an outlier. **Ruling: per-arm only, never a shared recipe or a global default.**

**The reason a well-intentioned gate would do harm:** its precondition is `[ -s "$OUT/placed_scan.json" ]`. Of the seven live
route goals at the time of measurement, **four had no `placed_scan.json` at all** — so enabling the gate would have **gated the
measured units and waved through the unmeasured ones**, which is close to backwards as a safety property.

> **A UNIT WITH NO SCAN IS INDISTINGUISHABLE FROM A CLEAN ONE.**

That is the same input-completeness hole as the undeclared plan pairs, one layer down. The series now has three shapes, and they
are worth distinguishing because the remedies differ:

1. **The check reads its input wrongly** — e.g. a classifier judging on zero macros, or a stop log renamed so the layer table is
   never read. Fix the reader.
2. **The input does not declare the thing** — G0 and R-REACH both pass on t8 while its placement violates reach on 83 groups,
   because `reach_rules` reads `reach_pairs` off the *type* and the plan never declared those pairs. Nobody ignored a warning;
   there was no warning. Fix the declaration.
3. **The input is absent and absence reads as pass** — the gate above. Here adding the gate *increases* the asymmetry, because
   it binds only where measurement already happened. **Close the no-scan population first, then gate.**

**When the flag is used anywhere, state the precondition beside it**, so nobody reads a pass as a measurement.

Separating tonight's exposure from the standing one is what made it decidable: **zero running routes affected** (all seven were
already past place, and the gate fires at the post-place scan), **two that would have been caught** (`ot_s81sl_leaf__t7` 4,205
bits, `ot_s81sl_leaf__t29` 506), and the gate biting only on future launches. A number that conflated those reads as either
trivial or catastrophic depending on which half you look at.

### Choosing the progress instrument: check the process state first (S81-LEAF-OVF, 2026-12-16)

**Read the process state (`ps -o stat=`, `/proc/PID/wchan`) before choosing a progress measurement.** `R` (running): CPU delta. `D` in `balance_dirty_pages` (writeback throttle): write bytes from `/proc/PID/io` plus the host's `Dirty`/`Writeback` backlog. `S` waiting on a child (`do_wait`, `anon_pipe_read`): measure the child. Any of these applied to the wrong state gives a confident wrong verdict. This extends the host lane's earlier split (byte growth for a stalled writer, CPU for a silent compute phase) to three cases. Measure at the cgroup or scope, not by matching host paths: a containerised or wrapped worker does not carry the arm's path in its cmdline.

**Total vs delta is in the same family as count vs unit.** On t8 armB1 the gen scope showed 404 s of cumulative CPU, which this lane read as "working". The delta over 180 s was 2.1 s (0.01 cores). That misreading came right after this lane had stated the delta rule itself. A cumulative figure says only what happened before the window. The quantity of interest is the rate inside the window.
