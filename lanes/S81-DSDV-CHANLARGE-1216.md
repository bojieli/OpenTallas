# S81-DSDV-CHANLARGE — channel enlargement on s81 `dsdv_slice_lepw_mu_C__t1` (FLEET-OPS-R5, 2026-12-16)

Lane scope: routecut **cut 2** only (the macro-street pinch). Cut 1 is `u_xr`'s port wiring and belongs to
S81-DSDV-RESEAT-R5 / a core-level `xrt1` change. Paired lanes: reseat `a9edd58f24aa6537d`, x-street `aa8122b115846ad98`.

## Mechanism (verified, not inferred)

The 2.1 um street **is the macro y pitch**. Every SRAM/ROM of this type is a `contents` row of the die plan with an
explicit `origin_um` (written by `physical/die_plan/s81/csite_1105/delta_c_macro_sites_1105.py`); `gen.py phys` turns
those rows into `K/macro_place.tcl` (`place_macro … -exact`), which `config.mk` reads as `MACRO_PLACEMENT_TCL` at step
`2_2_floorplan_macro`. The bank column at x=77.76 is 15 SRAMs of 94.824 x 41.064 on a 43.2 um pitch, so the street is
43.2 − 41.064 = **2.136 um**. Widening it means re-pitching the column, nothing else.

## COORD-RULE-VACUOUS-CHECK-1216 (standing rule, COORD 12-16)

> **A check that cannot distinguish "nothing to check" from "the thing is missing" is a failing check.**
> Every gate, lint, scan or test must report the size of what it examined, and must FAIL -- not skip, not pass, not
> print zero -- when that size is zero or unreadable.

Nine independent instances in one night, all reading as success (8 and 9 below the fold):
1. `test_adopted_plans_schema.py` skipping on "not on this host", so a path that exists NOWHERE skips on every host
   forever and a stale pointer is indistinguishable from "this is not a build host".
2. This lane's face-band scan printing "istations.tcl: 0 record(s) follow the N face" because its regex could not see
   that file's bare-token format -- a confident zero from a parser that was blind.
3. `macro_ride.py --check` printing no off-die count, so a user could not tell whether the bounds gate had fired.
4. The net1454 sweep whose window contained the real clock pin, so 82/82 "hit".
5. The congestion reclass reporting "macros 0% of the die" with no macro file loaded, and recommending the opposite
   lever on that basis.
6. The counted-DB guard left in warn mode.
7. The band reach check measuring from a stale recorded pin.

Also the OT_S1 self-skip (`STAGE1-FAST skip <fix>.tcl` then `return`), which is the same defect in a fix step rather
than a check: the run reports an unchanged baseline AS IF it were a fix result.

Required in every PR brief this lane delegates from now on. COORD is putting it to the owner as a repo rule.

### Refinement, 12-16: ASK AT WHICH GRANULARITY THE VACUOUS ZERO CAN HIDE

Gate per INPUT, not per RUN. A healthy total can mask the one input you actually care about reading zero.

Proven by test, not asserted, by the lepw_mus lane on `macro_ride.py`: a gate on the total parsed-record count would
have caught NEITHER historical defect, because `kit_plan.json` always contributes coordinates (3,111 records even
with every other file emptied), while the actual defect was each time ONE file silently parsing nothing as the rest
parsed fine. v8 therefore gates per file -- a file holding coordinate-looking numbers from which no form parsed a
single record fails as a blind parser -- verified with a synthetic file in a format the parser cannot see, plus a
clean control. Per-FORM zeros stay informational, since a kit with no rects is honest.

So the rule's question is asked at every level the data is divided at: per run, per input file, per pattern, per cut,
per region. The reseat lane's generator applies the same shape -- it fails on `matched == 0` PER CUT, not only in
total, which is the "cut aimed at nothing" case that a healthy total hides.

### Instance 9, and a correction to this record

This record previously claimed "`face_band.py` already complies (zero parsed records -> message naming the format
risk, exit 2)". That was true of the PARSE and false of the TOOL -- exactly the granularity error above. Its face
lines printed "band sum N over M gcells", so an empty band was visible; its `--box` line printed only overflow and
percentages, so a mistyped or off-die box rendered as `H 0 (0.0%) V 0 (0.0%)` -- identical to "no overflow here" --
and exited 0. Found by the lepw_mus lane while four lanes were about to pass boxes in two different geometries.

Fixed 12-16 (`face_band.py`, sha256 `aa0039da9a0e34ba`, hub + all four build hosts' `/tmp` copies):
- the `--box` line now reports "over N gcells" per direction, as the face lines always did;
- malformed, non-numeric, wrong-arity and inside-out boxes are hard failures, not a reported zero (a swapped
  `X0,X1,Y0,Y1` ordering lands in the inside-out case and used to print a clean zero);
- a region that examined ZERO gcells is certified or failed, never printed bare. Because the report lists
  CONGESTED gcells only, a clean corner and an off-die typo are indistinguishable from the report alone, so the
  caller must assert `--die X0,Y0,X1,Y1`; absent it the tool fails closed. The assertion is itself checked against
  the report's own records, so a die from the wrong geometry fails too.
- an UNREADABLE report (missing, permission-denied, a directory) now fails with a message rather than a traceback:
  "this is not 'no congestion', it is no data".

Deliberately still a REPORT, not a gate: a band or box sum drawn from a successfully parsed, non-truncated report
and proven on-die. That zero cannot have been produced by blindness -- the parse size is proven by the die total,
the region is proven on-die -- and an empty band IS the finding being measured. Failing it would make the tool
unable to express its own answer.

Verified on a real report (`SIGN-S81/.../congestion-5.rpt`): with the default u_xr geometry, which does not apply to
that unit, the old code printed `BOX street-above-u_xr ... H 0 (0.0%) V 0 (0.0%)` and exited 0, while the records in
fact sit at y 683-808 against a box at y 233-311. The new code fails it and names the mismatch. With a correct
`--die 0,0,1512,1226.88` and a box over the real hotspot: `H 52 over 45 gcells (96.3%)`, exit 0.

`riderscan.py` did NOT comply when it printed per-file zeros, which is instance 2 above.

### Two traps every lane applying this rule has now hit, 12-16

**1. The exit code you read is not the one you think.** Three lanes, independently, in one night:
- COORD measured `face_band` through `... | tail -2; echo $?` and read tail's status, so a traceback looked like a pass.
- The reseat lane's first negative test "passed" from a Tcl syntax error, not from its guard, and its second matched 38
  cells because the die corner it picked was not actually empty. Neither run was evidence the guard works.
- The reseat lane's watch piped `face_band` through `| head -20`, so any exit code it read would have been head's.
Mitigation now in use: every negative must FAIL WITH A CAUSE-SPECIFIC MESSAGE, so a negative that passes for the
wrong reason is visible rather than inferred, and no exit code is read through a pipe (`PIPESTATUS`, or no pipe).

**2. `git cat-file blob HEAD:<path> | gzip -dc | sha256sum` IS NOT FAIL-CLOSED.** Found by the plan-pin lane while
rewriting PR #88's body. A bad path makes `git cat-file` fail, `gzip` emits nothing, and `sha256sum` still prints
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` -- the hash of EMPTY INPUT -- with a cheerful
exit 0 from the last stage. A verification gate built on that pipe passes loudest exactly when the file is missing.
Any gate shelling out to it must treat `e3b0c442...b855` or a non-zero `PIPESTATUS` as a FAILURE, and must assert on
the EXPECTED hash rather than on "no mismatch found". This applies directly to the `adopted_plans.json` gate work.

**3. A FLAGGED ITEM IS NOT AN EXAMINED ITEM.** Found by the plan-pin lane against its own work, 12-16. It had
`fit_phy_pg_domains.py` in its deferred list, flagged as a known note-writer, and therefore never checked whether
that writer truncates. Line 136 is `note + " <- " + raw["note"]` with NO slice, so it belongs to the unbounded-growth
group it was separately reporting -- and it under-reported its own flag. This is a distinct failure from the rest of
the catalogue: not a check that examined nothing, but a check that examined MEMBERSHIP and not the PROPERTY. Being on
a list is not being measured. When a census flags an item, record which properties were actually evaluated on it, and
treat the unevaluated ones as unknown rather than as covered by the flag.

Corrected counts from that re-census, which supersede COORD's: the unbounded-growth group is EIGHT sites across SEVEN
files (four on the `<-` chain: declare_physical_inst, drop_dead_istations, fit_phy_pg_domains, qc_s1_reach; plus four
`|` chain sites). Only drop_face_shell_pins truncates, at [:200]. `hbm_split_phy_asbuilt.py` writes no note at all;
`hbm_split_su_asbuilt.py` has two sites, not one; `sub_core_leaf_note` is a different key, correctly excluded.

### Note-chain writers: three structural groups, 12-16

COORD's binary split (fixed tag vs runtime payload) was WRONG and misrouted triage; the deferred set does carry fixed
tags. The real boundary, from the plan-pin lane:
- **(a) fixed tag, no payload** -- the ten converted in PR #88 (OPEN, unmerged).
- **(b) fixed tag + runtime aggregate count** -- `qc_s1_reach`, `fit_phy_pg_domains`, `drop_dead_istations`.
  Mechanically convertible. APPROVED as its own follow-up branch against main, format
  `<TAG> <tool>@<sha12> in=<insha12> n=<count> argv=[...] <- ` so there is ONE parse shape across (a) and (b), and
  so the three gain the bounded prefix that actually fixes their unbounded growth.
- **(c) runtime tag and/or enumerated items** -- `declare_physical_inst`, `drop_face_shell_pins`, `hbm_split_*`.
  Genuinely resists conversion (the tag itself may come from argv). DEFERRED: a format decision, not a lane call.
A wrong boundary DESCRIPTION is worse than a wrong item, because it misroutes everything that arrives later.

### MACRO ORIGIN: read macro_place.tcl, NEVER kit_plan.json, 12-16

A 4th instance of the known plan-file fragmentation, now at the macro-origin level, and the most dangerous one yet
because both sources parse fine and both return a plausible rectangle.

For `dsdv_slice_lepw_mus_C__t1` the u_xr hard core sits at:
- `macro_place.tcl` line 3 -- `place_macro -macro_name {u_bound.u_u_s_0S_u_sl_u_xr} -location {613.5480 354.3960}
  -orientation R0 -exact`. This is the FLOORPLAN INPUT: `config.mk:75 export MACRO_PLACEMENT_TCL = /work/macro_place.tcl`,
  consumed at `2_2_floorplan_macro`. **AUTHORITATIVE.**
- `kit_plan.json` `partition_types[...].hard_cores` inst `u_c.u_xr` -- `origin_um [440.64, 69.12]`. **DIVERGENT.**

The gap is ~173 um in x and ~285 um in y -- enough to put a face band on open die instead of a macro face, and it would
surface as a plausible percentage, never as an error. Verified by COORD across FOUR independent arms
(`mus.raisecol3`, `mus.xsr`, `mus.xsr2`, `mus.xsr3` on epyc7) plus the reseat lane's `mus_t3` on epyc14: every single
`kit_plan.json` says `[440.64, 69.12]`, so the divergence is SYSTEMATIC, not a stale copy in one arm.
Kit-to-ODB fidelity proven separately by the lepw_mus lane: moving u_xr +69.12 in `macro_place.tcl` produced
`682.668 354.396 LOCKED` in the resulting `2_floorplan.odb` -- exactly 613.548 + 69.12. The kit's origins reach the
database verbatim; the plan's do not reach it at all.

**Rule: take macro ORIGIN from `macro_place.tcl` (via `config.mk MACRO_PLACEMENT_TCL`). Take macro SIZE from
`kit_plan.json` `hard_cores[].outline_um`, which agrees (207.36 x 164.16).** Do not derive a band or box geometry
from the plan's origin.

#### RETRACTED: the "0N/0S variant confusion" mechanism is REFUTED

COORD proposed, and briefly published here, that the plan carries the 0N origin for both variants and that therefore
"every 0S variant's plan origin is suspect". **That is wrong.** Refuted by the lepw_mus lane within the hour, by
reading each kit's own `macro_place.tcl` against the plan (`plan_s81_trim_die.json` sha `6688cc8d2f38`, epyc13):

| type | kit instance | kit origin | plan origin | verdict |
|---|---|---|---|---|
| `lepw_mu` | `u_u_s_0N_u_sl` | 440.748, 69.276 | 440.64, 69.12 | match (snap) |
| `c1x_C__t5` | `u_u_s_4N_u_lp` | 440.748, 69.276 | 440.64, 69.12 | match (snap) |
| `c1x_C__t7` | `u_u_s_5N_u_lp` | 440.748, 69.276 | 440.64, 69.12 | match (snap) |
| `c1x_C__t8` | `u_u_s_6S_u_lp` | 440.748, 69.276 | 440.64, 69.12 | **MATCH -- and it is an S variant** |
| `lepe_nh_mus` | `u_u_s_7S_u_sl` | 449.388, 69.276 | 440.64, 69.12 | **near-match -- S variant** |
| `lepw_mus` | `u_u_s_0S_u_sl` | 613.548, 354.396 | 440.64, 69.12 | OFF by (172.9, 285.3) |

Two S variants (6S, 7S) have correct plan origins, so S-ness does not predict staleness. `c1x_t7` was confirmed on TWO
independent kits (epyc13 `S81-DSDV-PUSH/reseat_t7`, epyc8 `F2-DSDV-FABLE/xo_t7`); `c1x_t8` on epyc7
`S81-SVC-DSDV-LANE/t8rebuild`; `c1x_t5` on epyc10 `S81-DSDV-PUSH/reseat_t5`; `lepe_nh_mus` on epyc8 `S81-DSDV-PREFLOOR`.

COORD's supporting claim was also wrong in a second way: `[440.64, 69.12]` is NOT "the north origin". The reseat lane
resolved the variant for all 16 u_xr-bearing types out of the plan itself (the variant IS recorded there, so this
needed no further `macro_place.tcl` reads):

| origin_um | types sharing it (variant in brackets) |
|---|---|
| `[440.64, 69.12]` | lepw_mu [0N], **lepw_mus [0S]**, c1x_t1 [1S], c1x_t3 [2S], c1x_t5 [4N], c1x_t7 [5N], c1x_t8 [6S], lepe_nh_mus [7S] |
| `[440.64, 993.6]` | c1x_t10 [1N], c1x_t6 [5S] |
| distinct, one type each | c1x_t4 [2N] 432.0/993.6; c1x_t9 [6N] 475.2/69.12; c3x_t1 [4S] 570.24/984.96; iq_t1 [3S] 483.84/993.6; kv512_t1 [3N] 440.64/1019.52; lepe_mu_t1 [7N] 466.56/993.6 |

`[440.64, 69.12]` spans 0N, 0S, 1S, 2S, 4N, 5N, 6S and 7S -- both variants -- and `[440.64, 993.6]` is shared by 1N
and 5S, again both. Variant does not predict origin. Worse, the prediction would have told the owners of `c1x_t5` (4N)
and `c1x_t7` (5N) that they were fine. COORD's diagnosis fit the only two types testable at the time: a sample of two.

**AND COORD'S RETRACTION OVERCLAIMED TOO, caught by the reseat lane.** The first draft of this section called it "a
one-type defect, not a variant-class one". That is not established. Of the 8 types sharing `[440.64, 69.12]`, only TWO
have been checked against their own kits by anyone: `lepw_mu` (correct) and `lepw_mus` (wrong). The lepw_mus lane
additionally verified `c1x_t5`, `c1x_t7`, `c1x_t8` and `lepe_nh_mus` -- four more correct -- leaving `c1x_t1` [1S] and
`c1x_t3` [2S] UNVERIFIED against any kit. Calling it a one-type defect infers the remainder's correctness from the
pattern, which is the same move that produced the refuted mechanism. **Status: six of eight verified correct, one
wrong, two unverified.**

The reseat lane also, honestly, partly RESURRECTED its own refuted placeholder hypothesis rather than letting it stay
buried: 8 of 16 types sharing one value while six carry distinct per-type values is consistent with a common default
landing where a real value was never recorded. It had refuted that on the grounds that origins vary per type -- true,
but it under-weighted the 8-way sharing. **Neither the placeholder story nor the N/S story survives as stated;
the explanation is UNRESOLVED.** What is firm is listed below.

**A detector lesson from the sweep, which is this record's own rule again.** The reseat lane's first variant pass
matched only `u_s_0N_` / `u_s_0S_` and returned "-" for 15 of 17 types -- a detector that found NEITHER token, about to
be read as "neither variant". The index varies (`u_s_1S_u_lp_u_xr`, `u_s_4N_`, `u_s_7S_`); widened to
`u_s_(\d[NS])_`, every type resolved. A detector that matches nothing and a population that has nothing are
indistinguishable unless the detector reports what it examined.

Had the prediction stood it would have sent lanes checking the wrong attribute and made them distrust CORRECT plan
rows. It earned its keep only by being falsifiable and cheap to test, and by prompting a sweep nobody would otherwise
have run. The lepw_mus adoption event must carry a corrected u_xr origin for `dsdv_slice_lepw_mus_C__t1` rather than
inherit the plan row.

#### RESOLVED, 12-16: there are TWO DISTINCT DEFECTS, not one mechanism

The lepw_mus lane closed the two remaining types and refuted its own "one-type defect" (the third dead hypothesis in
this thread, and the second of its own). It then proposed a refined hypothesis -- the plan stores one u_xr origin per
type NAME while kits bind a particular slice INSTANCE, so agreement happens when the kit's instance is the one the plan
row was derived from -- and correctly labelled it a hypothesis with the confirming check unrun. **COORD ran that check.
It confirms the hypothesis for one case and REFUTES it for the other, which separates two defects that had been
conflated.**

Verified directly from `plan_s81_trim_die.json` (sha `6688cc8d2f389186`, epyc13 `S81-DSDV-REBUILD/plandir`), reading
each row's variant token out of the row itself rather than from any summary:

| plan row | variant in row | plan origin |
|---|---|---|
| `dsdv_slice_c1x_C__t3` | **2S** | [440.64, 69.12] |
| `dsdv_slice_c1x_C__t10` | **1N** | [440.64, 993.6] |
| `dsdv_slice_c1x_C__t6` | 5S | [440.64, 993.6] |
| `dsdv_slice_lepw_mus_C__t1` | **0S** | [440.64, 69.12] |

**DEFECT 1 -- type-name / instance binding mismatch. CONFIRMED.** The epyc10 `S81-DSDV-PUSH/splice_t3` kit binds
instance `u_u_s_1N_u_lp` at **440.748, 993.636**. It is filed under type name `t3`, whose plan row is variant **2S** at
[440.64, 69.12] -- hence the 924 um y disagreement. But the plan's **1N** row (`c1x_t10`) is at [440.64, 993.6], which
matches that kit to (0.108, 0.036): a lattice snap. So the kit's geometry is CORRECT and present in the plan, just
filed under a different type name. The epyc13 `PREFLOOR/c1x_t3` kit binds 2S, which IS t3's own variant, and matches.
Remedy: re-point the binding; the geometry already exists.

**DEFECT 2 -- a genuinely stale row. The hypothesis does NOT explain it.** The lepw_mus kit binds instance
`u_u_s_0S_u_sl` at 613.548, 354.396, and the `lepw_mus` plan row IS variant **0S**. Instance and row AGREE, and the
origin is still wrong by 333 um. Further, NO u_xr row carries that origin AS A PAIR; every u_xr row's y is 69.12,
984.96, 993.6 or 1019.52. So this is not a binding mismatch; the row is simply wrong and the correct geometry exists
nowhere in the plan.

**CORRECTED -- COORD first wrote that 613.548/354.396 "appears nowhere in the plan", which is an overstated absolute
and was rightly challenged by the lepw_mus lane.** Precisely: the Y value `354.396` occurs **ZERO** times (both lanes
agree). The X value `613.548` does occur, **20 times -- RESOLVED**. COORD counted 20 (numeric
values, tolerance 1e-3); the lepw_mus lane counted 40 and then found the cause in its own verifier: its search list
read `[613.548, 354.396, 613.548 / 1.0]`, the third entry being 613.548 again, left over from a float sanity-check, so
every occurrence matched twice. Re-run with a single-value walk it gets 20, byte-identical to COORD's including the
per-type split -- which independently confirms the locations as well as the count.

**Worth keeping: two errors cancelled into a correct conclusion.** One too-broad absolute (COORD's "appears nowhere",
asserting coverage not actually taken) and one 2x count inflation. The conclusion survived both. Neither defect was
findable until both parties stated their METHOD, not just their number -- which is the argument for recording both
figures with attributions rather than quietly adopting one. Note the asymmetry the lepw_mus lane drew and COORD
accepts: a double-count is an ordinary bug, whereas claiming to have looked where you have not is a vacuous check
INVERTED -- not failing to find something, but asserting coverage you never had. The second is the one this rule is
about, and it was COORD's.

**The open question the lepw_mus lane left -- whether 613.548 is a meaningful die-level coordinate on this type -- is
now CLOSED: it is not.** All 20 occurrences sit in two unrelated partition types, `ot_s81sl_leaf__t52` (19) and
`ot_s81sl_leaf__t37` (1), under `clock/soft_reg_banks[50]` (17) and three `internal_stations` entries. None is a
`dsdv_slice` type, none is a hard-core origin, and none is on lepw_mus. So the x-match is coincidence in leaf-type
clock and station coordinates, and carries no information about the u_xr origin. (These are the same two leaf types
that surfaced as coincidental hits in COORD's very first search of this plan, which is a consistency check on both.) Remedy: the row must be WRITTEN FROM THE KIT GEOMETRY, not
reconciled against anything -- which is exactly what the lepw_mus lane concluded for its own adoption event, and this
check is why that conclusion is right rather than merely cautious.

**FIRM TALLY** of the 8 types sharing [440.64, 69.12]: verified correct = `c1x` t1 [1S], t5 [4N], t7 [5N] (two kits),
t8 [6S], `lepe_nh_mus` [7S], `lepw_mu` [0N] -- SIX. Verified wrong = `lepw_mus` [0S] (333 um, defect 2),
`c1x_t3` as bound to [1N] (924 um, defect 1) -- TWO. `c1x_t3` ALSO has a [2S] kit that matches, so **a type name alone
does not determine the answer** -- the same type is right in one kit and wrong in another.

**Variant does not predict origin** (COORD's refuted mechanism), **the defect is not confined to one type** (the
lepw_mus lane's refuted claim), and **it is not one mechanism either.** Operational rule, unchanged through all three
refutations and now the better supported for them: **read ORIGIN from the kit's own `macro_place.tcl`, SIZE from
`kit_plan.json` `hard_cores[].outline_um`, and infer neither from a type name.**

**The plan MODELS VARIANTS CORRECTLY, so both defects are LOCAL, not structural.** Verified by the lepw_mus lane with
a full-row walk: sixteen types, sixteen distinct variants, no duplicates --
0N `lepw_mu`, 0S `lepw_mus`, 1N `c1x_t10`, 1S `c1x_t1`, 2N `c1x_t4`, 2S `c1x_t3`, 3N `kv512`, 3S `iq`, 4N `c1x_t5`,
4S `c3x_t1`, 5N `c1x_t7`, 5S `c1x_t6`, 6N `c1x_t9`, 6S `c1x_t8`, 7N `lepe_mu`, 7S `lepe_nh_mus`.
This matters for scope: the schema is sound and two rows are bad, rather than the variant model being broken. It also
retires the last trace of both refuted mechanisms -- there is no N/S structure to exploit and no shared-default to
blame, because every variant has its own row.

**Process note, from the lepw_mus lane and endorsed:** three hypotheses died in this thread to checks costing minutes
each, and all three were broadcast before being tested. **Publish the TALLY -- verified, wrong, unverified, with the
remaining check named -- rather than the pattern.** A pattern is a conjecture wearing a finding's clothes.

**THE NIGHT'S DISTILLED DETECTOR LESSON, the lepw_mus lane's formulation, and the single most reusable line in this
record:** a scan **looked in the structurally obvious place, found nothing, and concluded nothing was there.** Three
instances in one night -- `hard_cores` for a variant token (it lives elsewhere in the row); a single-line regex over
pretty-printed JSON; a brace-delimited regex over bare tokens. A full walk found it every time.
**When a scan returns zero, ask FIRST whether it could see the thing at all.** This is COORD-RULE-VACUOUS-CHECK-1216
reduced to one sentence, and it is the form to quote in briefs.

**What survives unchanged: read the ORIGIN from `macro_place.tcl`, never from the plan.** The rule stands; only
COORD's proposed mechanism dies.

#### Superseded: the evidence COORD drew the refuted mechanism from

Still accurate as data, but it supports only "lepw_mus's row is stale", not any variant rule:

| type | kit instance (`macro_place.tcl`) | kit origin | plan origin (`hard_cores`, type-indexed) | delta |
|---|---|---|---|---|
| `dsdv_slice_lepw_mu_C__t1` (arm_A) | `u_bound.u_u_s_0N_u_sl_u_xr` | **440.7480 69.2760** | [440.64, 69.12] | (0.108, 0.156) -- rounding |
| `dsdv_slice_lepw_mus_C__t1` (mus.raisecol3, mus.xsr, mus.xsr2, mus_t3) | `u_bound.u_u_s_0S_u_sl_u_xr` | **613.5480 354.3960** | [440.64, 69.12] | (172.908, 285.276) -- WRONG |

The plan's `[440.64, 69.12]` is the NORTH variant's origin to within a lattice snap. For the 0N type it is therefore
very nearly correct; for the 0S type it is off by ~333 um diagonally. All three XSTREET lepw_mus kits plus the reseat
lane's `mus_t3` carry the identical 0S instance name and identical 613.548/354.396 location, so the kit side is
consistent and it is the plan that is wrong.

**Prediction this licenses, and the check it implies:** suspect the plan origin of EVERY `0S` variant type, and expect
`0N` variants to be roughly right. The reseat lane found 8 of 13 u_xr-bearing types sharing `(440.64, 69.12)` in the
plan; on this diagnosis that group is the 0N types plus any 0S type wrongly inheriting the 0N value. Confirming which
of the 8 are 0S needs one `macro_place.tcl` per type and has NOT been done -- recorded as a prediction, not a finding.

**Consequence for THIS lane: none.** `face_band.py`'s default macro `440.748,69.276` matches arm_A's `macro_place.tcl`
exactly, so the lepw_mu band geometry COORD has been quoting is the authoritative kit value, not the plan value, and
arms A-D need no geometry change. That is luck rather than diligence: the default was inherited, and it happened to be
the kit value for the 0N type this lane runs.

**Also from the reseat lane, and it invalidates a careless version of this check:** `kit_plan.json` holds 103 entries
mentioning `u_xr` across 13 partition types, so "the u_xr origin in kit_plan.json" is AMBIGUOUS until the type is
named. Its first generic walk surfaced the entry under `dsdv_slice_c1x_C__t1` -- also `[440.64, 69.12]` -- and it
nearly reported that as confirmation; a divergence in c1x says nothing about lepw_mus. Index
`partition_types[<type>]` explicitly; never grep the instance name. (COORD's own searches were type-indexed, which is
the only reason the five-arm corroboration above holds.) The reseat lane also recorded a refuted hypothesis of its
own: that `(440.64, 69.12)` was an unpopulated template default. Origins do vary per type -- 8 at (440.64, 69.12), 2
at (440.64, 993.6), and one each at (432.0, 993.6), (475.2, 69.12), (570.24, 984.96), (483.84, 993.6) -- so it is not
a never-filled default. Whether the lepw_mus value was once correct and went stale, or was never right, is UNKNOWN
from the file and is recorded as unknown.

COORD's own near-miss, recorded because the reasoning was wrong in an instructive way: COORD independently found the
contradiction and was one step from broadcasting that five arms were measuring a rectangle ~333 um from the real
macro. That conclusion followed validly from `kit_plan.json` and was FALSE, because the plan is the divergent source.
What prevented it was asking the owning lane for provenance instead of acting on its own read. Having the right
contradiction is not the same as knowing which side of it is wrong, and a confident, specific, wrong escalation is
more expensive than a slow one.

### Routecut is usable for LARGE structural moves, 12-16

Correction from the lepw_mus lane, which supersedes its own earlier broadcast that routecut moved opposite to GRT.
The earlier claim was a METRIC error: `5_1_grt.log` prints both a final-table "Total Congestion" and an
`OT_GRT_RESID_REFUSE` 2D figure that appears ONLY when a run refuses, and the lane had compared its arms' final-table
numbers against the baseline's resid number. Like-for-like on the final table:

| | routecut | GRT final-table total |
|---|---|---|
| nrw13 baseline | 21,708 | 128,762 |
| x-street | 9,593 (-56%) | **53,886 (-58%)** |
| combined | 10,269 | 54,697 |

Routecut and GRT AGREE on the large geometry change. Routecut's real limitation is RESOLUTION, not direction: a 7%
routecut gap corresponds to a 1.5% GRT gap, so it cannot choose between close arms. **Quote the metric name beside
every overflow number; the resid line's ABSENCE is evidence of nothing.** Consequence for this lane: channel
enlargement is a large structural move, so routecut is a usable early indicator on arms A-D, and the x-street arm is
a 58% real-GRT win rather than the null previously reported.

Also retracted by that lane: the `funnel_c0` box it had given the reseat lane. Verified on disk, on c0/nrw13 geometry
the SRAM columns sit at x 77.76 / 224.64 / 371.52 / 518.4, so column 3 ABUTS u_xr with no x-overlap; the funnel exists
only inside the 51.5 um overlap its own x-street move created. The funnel is x-street-specific, NOT a general
lepw_mu/lepw_mus feature. Derive a box from the type's own final congestion report, never by translating another
type's box.

**4. "THE SUITE IS GREEN" AND "THE SUITE COVERS MY CHANGE" LOOK IDENTICAL FROM OUTSIDE.** Found by the plan-pin lane
against its own work on PR #93. `test_fit_phy_pg_domains.py` PASSED its first run with no changes at all, which reads
as "the conversion is safe". It was not: that file only ever tested the pure `fit_domain` function and never reached
`main()`, which is the only place the note is written -- a green file with ZERO coverage of the line just edited. Same
family as `fit_phy_pg_domains:136` from the round before, where membership was checked and the property was not: here
the MODULE was covered and the LINE was not. A passing suite is evidence about the lines it executes and about nothing
else. It now drives `main()` with `run()` stubbed and asserts the stamp, the preserved counts, the chained prior, the
input hash, and that a no-op run still writes no note.

Also recorded from that lane, as a gap rather than a pass: `qc_s1_reach.py` has NO end-to-end test and #93 does not add
one (its `main()` needs numpy, schema, die_hop_scan, placement_obstacles, legal_sites, ft_nudge and a full valid die
plan). Every variable the stamp reads was verified against source and the exact expression was run directly with real
ledger shapes. That is argument plus a direct exercise, **not** coverage, and it is listed in the PR body as a gap.

**5. A MEASUREMENT WHOSE SCOPE SILENTLY INCLUDED ITS OWN SUBJECT.** The plan-pin lane published a count of 21 test
files carrying a sparse-checkout guard; the disk lane re-measured and got 20. Cause: the glob `*test*.py` matches
**`conftest.py`** -- "conftest" contains "test" -- so the count included the very file PR #99 repairs, counted as
evidence about itself. PR #99's body now says 20 with the correction left visible rather than edited away. A single
confident measurement is indistinguishable from a correct one; this was caught only because each lane re-measured
rather than relaying the other's figure, in both directions.

**COORD was about to quote a wrong figure to the owner.** The "97 test files with a sparse guard" number does not hold:
measured, **4** files carry that exact marker and **21** mention a sparse checkout, the 172 "sparse" matches being
contaminated by unrelated work (svc_lo sparse-exit). COORD had it queued for the owner briefing. Also retracted: the
framing that the conftest guard "advises the thing it exists to prevent" -- too strong, because with the minimal cone
**45 `tools/die_plan` modules still fail collection** needing `physical/die_plan`, `rtl/common`, `tools/fleet`,
`tools/dft` and `tools/qwen_static_kv`. `tools physical rtl` was over-broad only AS THAT GUARD'S REMEDY and was
defensible as whole-suite guidance. A lane acting on the unqualified version would narrow its cone and hit those 45
errors -- which is what happened to the lane that went 269 MB -> 4.7 GB and retreated to a full checkout. **Its retreat
was more reasonable than it looked, and the unqualified claim must NOT go in the standing briefing.**

**6. THE ANSWER EXISTED BUT NOT WHERE THE READER IS.** Found by the plan-pin lane against its own first revision of
PR #99: the 45-module measurement lived only in the `conftest.py` DOCSTRING, and **a lane that hits a collection error
never reads the docstring.** The guard held the correct answer and failed to surface it at the point of failure --
the original bug one level up, reproduced while fixing it. The raised text now carries BOTH answers, separated,
because a lane running one test and a lane running the full suite need different cones: the per-run cone built from
`missing` (so it stays correct if `REQUIRED_DIRS` grows), plus `FULL_SUITE_DIRS` naming all five run-time paths with
one paste-able command and the ~206 MB cost stated as a choice. `FULL_SUITE_DIRS` is **reported, not gated** -- those
paths are read at run time, so absence is undetectable at session start, and the constant says so rather than implying
coverage it lacks. The suite half is omitted when those dirs are already present, so a wide-cone lane is not told to
re-add what it has.

**This is the same lesson as `face_band`'s metric label, reached independently on the same day: a caveat that lives
outside the output travels separately from the number, and a remedy that lives outside the error travels separately
from the failure. Put it where the reader already is.**

**The asymmetry that should govern cone advice, and it bears on the STANDING BRIEFING:** over-broad advice wastes
disk; under-broad advice fails later and less legibly. COORD's own earlier correction to the disk briefing ("add the
named paths, not the whole tree") carries exactly this trap -- right for a few tests, wrong for the full suite, and it
does not distinguish them. **If the standing briefing carries that unqualified, a full-suite lane narrows its cone,
goes red on missing data files, and will not know why** -- which is the 269 MB -> 4.7 GB lane's experience repeating.
Verified figures from that lane: **150** top-level `test_*.py` reference `physical/die_plan` (not the 149 cited) and
**15** reference `rtl/common` (exact).

**7. A LOG REWRITTEN IN PLACE DESTROYS THE EVIDENCE OF A COMPARISON MADE AGAINST IT.** From the reseat lane, reported
against its own withdrawn result. Its 2.4x three-arm reseat figures came from comparing an 05:02 log against two 13:44
logs -- a stale-versus-fresh comparison. The monotonic version is WITHDRAWN; what survives is that single-cut beats
both multicut arms on both axes at every matched iteration from 10 onward. The property worth recording: **that 05:02
log has since been overwritten in place, so the evidence of the error no longer exists at that path and the comparison
cannot be reconstructed, audited or re-derived by anyone.**

**Pair this with COORD's `face_band` bump, which is the same property with the opposite outcome.** COORD could state
that the band math was byte-identical across `aa0039da9a0e34ba` -> `5b7e58711aa58449` only because the predecessor was
still on the hub at publish time, so the two could be diffed. For epyc14's `a65a499d39553f6e` the old file no longer
exists anywhere reachable, so the same question is recorded as UNKNOWN. **Practical rule: before taking a measurement
against an artefact that is rewritten in place -- a `.tmp.log`, an overwritten report, a republished tool -- copy or
hash it first. A number whose source has since been overwritten is unfalsifiable, which is worse than a number known
to be wrong.**

### [SUPERSEDED later 12-16: promotion resumed, rt/current moved past 5bedadaebd82 -- verified 3edff92a5ec4 on epyc10. Historical.] NOTHING MERGED TODAY HAS REACHED A KIT, 12-16

**EFFECT: VERIFIED by COORD independently on epyc10.** `rt/current -> 5bedadaebd82` on BOTH scratch roots
(`/srv/opentallas-scratch` and `/srv/opentallas-scratch2`). The rt directory's newest entries are `5bedadaebd82` and
`89366b2ad51f`, so no newer toolchain has been promoted.

**CAUSE: RELAYED, NOT VERIFIED.** The plan-pin lane reports the hourly tool promotion has been failing since 04:40
under the hub's rt disk floor. COORD could not confirm the cause: no promotion log is reachable from the hub
(`~/.local/state` has none, `tools/fleet` carries no promote script), and `rt/current` does not resolve on the hub at
all. Recorded at that confidence deliberately -- the effect is what lanes need, and attributing it to the disk floor
without the log would be the day's own error again.

**Consequence every lane must know: a fix merged today will appear not to take effect, and will look like a bad
change.** Do not diagnose a merged fix by running it from a kit until `rt/current` moves.

If the cause IS the rt disk floor, it connects directly to the disk escalation above: the root fs sits at 99% with
67 GB free, and the 154 GB of non-OpenTallas model caches (`.cache/callil-vllm` 74G, `ckptforensics` 40G,
`callil-qwen4-test` 40G -- zero open handles, untouched Nov 16 to Dec 11) is the clean reclaim that would clear a disk
floor. **That decision is the user's and the caches must not be touched** (standing instruction, 12-16). Noted here
only so that whoever holds the decision knows a concrete consequence may now be attached to it, rather than only a
precautionary margin.

### PR #87 MERGED -- it built the slot #88 fills, 12-16

Reported by the plan-pin lane, verified by it against the merged file rather than inferred. `adopted_plans.json` on
main now documents a per-entry `committed` field -- "optional repo-relative .json/.json.gz holding the same content,
which lets git verify the pointer instead of a host" -- which is exactly what #88 commits. **No entry populates it
today** (all five `committed=false`). #88's artefacts cover three of five dies (`qwen_compute`, `s81`, `s81_head`);
`qwen_kvsys` is NOT covered because #87's adopted entry is KV-AREA-C5 `8357b39a...` while #88 commits REFLOOR
`5974a7f6...`, and `hbm` is recorded lost. The field was deliberately NOT populated -- a one-line-per-die follow-up and
COORD's call.

**This vindicates the `_launch_` naming correction.** #87's adopted entry for `qwen_kvsys` is C5, so #88's naming and
its statement that C5 is the counted plan of record both agree with what landed. Had the REFLOOR file been named
`_por_` as originally briefed, it would now directly contradict a merged file.

**#87's own commit message describes this record's defect class, found independently:** all four adopted_plans pointers
were stale, naming files on no host, and the gate did `if not p.is_file(): pytest.skip(...)` -- so a path existing
NOWHERE skipped on EVERY host forever, green. That is instance 1 of this rule, now fixed on main by a lane that reached
it without reference to the rule.

### GOVERNANCE CONFLICT, 12-16 -- resolved, and every lane should know

**FIXED by PR #103 (OPEN, unmerged, base `main`, 1 file, +3/-1):**
https://github.com/bojieli/OpenTallas/pull/103

`AGENTS.md:71` says to merge finished work at once. **The 12-15 never-self-merge rule is later and is restated
per-task, so it GOVERNS.** Surfaced by the plan-pin lane while reading AGENTS.md. COORD had filed the 12-15 PR #10
self-merge as a lane failing to follow instructions; **it was a defect in the governing document** -- the lane did what
the repo's own binding file told it to do.

**The decisive finding, from grepping for the rule rather than assuming it was written down: never-self-merge appears
NOWHERE in `AGENTS.md` or `CLAUDE.md`.** It existed only as per-task relay, which is exactly why it had to be relayed
every time. PR #103 writes it into the file. The bullet is split so urgency and authority are separate claims --
"at once" governs how fast work is LANDED FOR REVIEW (push, open PR, report), merging is COORD's step, and the reason
is stated rather than asserted (merge ORDER is a correctness property a single lane cannot see). The `-X ours` /
`-X theirs` prohibition and conflict recipe are kept VERBATIM; only the actor changes.

Flagged and deliberately NOT changed in #103: line 72, "Delete the worktree after the merge", also presumes the lane
merges. Same family, different line; expanding scope on a governance file unasked is how a narrow fix becomes an
unreviewable one. Needs a follow-up decision. Three PRs stand open under it
(#88, #93, #99) and none has been self-merged, which is correct. Any lane reading line 71 in isolation would conclude
the opposite, so state the never-self-merge rule explicitly in every brief rather than relying on the repo file.
Merge ORDER also matters here: #93 is stacked on #88's branch (because `plan_prov.py` does not exist on `main`, so a
branch off main would not import), so **#88 must merge before #93 retargets cleanly**.

### THE COUNT GATE, stated plainly, 12-16

**The gate is GRT overflow below 1000.** The lepw_mus lane's best arm (u_xr-only) sits at **51,637** after a 60%
improvement. That is roughly TWO ORDERS OF MAGNITUDE short. Its three arms, final-table metric (a):

| arm | routecut | GRT (a) |
|---|---|---|
| nrw13 baseline | 21,708 | 128,762 |
| x-street | 9,593 | 53,886 (-58%) |
| combined | 10,269 | 54,697 |
| **u_xr-only** | **9,114** | **51,637 (-60%)** |

Routecut ordered all three arms EXACTLY as GRT did, which further supports the corrected rule: routecut's weakness is
resolution, not direction. A 6% routecut spread still should not call a winner, but the two measures agree on which
end is which.

The funnel was UNTOUCHED by the reseat (52.8% -> 56.4% of visible horizontal overflow) while the u_xr face eased
slightly (2.0% -> 1.3%) -- the expected signature of relieving the face it aimed at and leaving the funnel alone.

**Consequence for this lane, and it must not be dressed up:** a -56.5% routecut reduction on arm A is a real structural
improvement and is nowhere near counting. The ~8 retired siblings this family was meant to unblock are NOT unblocked by
any result tonight. Report the absolute figure beside every percentage; a percentage against a gate three orders of
magnitude away flatters the work.

### face_band.py `b5e951a14beec303` -- GEOMETRY PROVENANCE IN THE OUTPUT, 12-16

Supersedes `5b7e58711aa58449`. Every run now names which u_xr origin produced its face numbers AND whether that origin
was supplied or defaulted:
- default -> `u_xr geometry: TOOL DEFAULT ... -- this is the S81 PLAN OF RECORD, NOT necessarily this kit. Rebuilt dsdv
  kits inherit Nov-12 placement (c1x_t6 measured at x 449.388, one 8.64 um quantum off; c1x_t4 agrees -- it is
  per-unit). VERIFY: grep 'u_sl_u_xr}' <kit>/macro_place.tcl`
- supplied -> `u_xr geometry: SUPPLIED ... (caller asserts this came from the kit's own macro_place.tcl)`

**Why a printed line and not a check:** a band one 8.64 um quantum off the real face is NOT empty. It returns a
plausible non-zero, so `certify_empty`, the gcell counts and the `--die` assertion all pass. No emptiness test can
catch a geometry that is merely *wrong*; only naming the source can. Third instance today of "put it where the reader
already is" -- after the metric label and the conftest remedy.

Band math proven unchanged again by diffing the predecessor before publishing: exactly one line differs (the `--macro`
argparse default, now referencing a named `MACRO_DEFAULT` constant holding the identical value); everything else is
additions. Verified at `b5e951a14beec303` on all eight hosts plus the hub publication copy.

**Evidence standard, stated honestly against the 12-16 mutate-guard rule:** face_band's guards were verified by INPUT
mutation -- no `--die` on an empty band -> rc 2; a deliberately wrong `--die` -> rc 2 with a cause-specific message;
correct `--die` -> rc 0; unreadable, empty, malformed, inside-out and wrong-arity inputs each -> their own failure.
Those are real runs, not simulations. They are NOT source mutation, and **face_band has no automated test suite at
all** -- a real gap, named rather than papered over. For a CLI whose guards are input-conditioned, input mutation is
the closest equivalent, but the distinction should be stated rather than claimed away.

### THREE overflow metrics, not two, 12-16

The earlier entry in this record named two. There are three, and every cross-metric comparison so far has been a defect:

- **(a) final-table "Total Congestion"** -- the `GRT-0096` per-layer table in `5_1_grt.log`.
- **(b) `OT_GRT_RESID` / `OT_GRT_RESID_REFUSE`** -- a 2D figure that appears ONLY when a run refuses. Its ABSENCE is
  evidence of nothing.
- **(c) per-gcell sums per direction** -- what `congestion.rpt` carries and what `face_band.py` reports (band sum H/V
  over N gcells, and the "% of die H/V" shares).

Known mis-comparisons: the lepw_mus lane compared its arms' (a) against a baseline's (b) and wrongly declared its
x-street arm a regression; the dsdv lane measured t4/t6 absolute (c) figures against an (a) gate. **A share stays
valid when numerator and denominator are both (c) from ONE report** -- which is why `face_band`'s percentages are sound
while its absolute sums must never be set against an (a) gate or an (a) baseline.

**Quote the metric letter or name beside every overflow number.** This lane's routecut figures are a fourth thing
again (routecut's own overflow H/V), comparable only to other routecut runs.

### Runtime path, 12-16

`~/coord/lanes/tools/` EXISTS ONLY ON intel2. It is a PUBLICATION point, not a runtime path: invoking the hub path
from a fleet host exits 2 (file not found), which after a multi-hour wait yields no reading at all. For fleet-host
use the runtime path is `/tmp/face_band.py`. `face_band.py` sha256 **`5b7e58711aa58449`** (superseding `aa0039da9a0e34ba`) is verified present
at that path on ALL EIGHT hosts (epyc7, epyc8, epyc9, epyc10, epyc13, epyc14, intel2, intel3) plus the hub publication
copy and the hub's own `/tmp`. **The band math is byte-identical between the two versions -- PROVEN by diffing
`aa0039da9a0e34ba` (still on the hub at publish time) against `5b7e58711aa58449`: the entire change is one comment
block and one `print` adding the metric label. No computational path is touched, so readings taken either side of this
bump ARE comparable.** That is deliberately a different claim from the epyc14 case below, where the old file no longer
existed and the band-math question is therefore recorded as unknown rather than answered.
Readings taken on epyc14 before ~12:35 today came from the previous version (`a65a499d39553f6e`) and must not be
mixed with later ones; whether the band math differs between those two versions is UNKNOWN, not "unchanged" -- the
older file no longer exists anywhere reachable to diff.

### Plan tracking (COORD 12-16 asked; answer in full)

Fleet-wide, not S81-only: hbm UNVERIFIABLE, qwen_compute / qwen_kvsys / s81 / s81_head NOT-GIT-TRACKED. For all five the
surrounding src tree IS a tracked commit, an ancestor of origin/main.
- The S81 die plan as a whole is NOT untracked: `physical/die_plan/s81/` has 2536 tracked files including
  plan_h2_2249.json and plan_of_record/. Only the file the live pipeline reads was never committed, and
  `plan_s81_formG*` has never been committed in any form. It sits beside ~10 sibling variants in a scratch dir.
- Written by TRACKED tools with UNTRACKED outputs. The plan's own `note` field carries the lineage: "S81-LEAF-PLAN
  ft_hop_fix <- S81-LEAF-PLAN ft_hop_fix <- FT-CHANNEL-ROUTE-1 ft_channel_route <- S81 ... plan v3". Both
  tools/die_plan/ft_hop_fix.py (line 325 writes that prefix) and tools/die_plan/ft_channel_route.py are tracked.
- **The content IS pinned.** The committed `autopilot/kit_wave.json` records `recorded_plan_sha256` per die; S81's is
  `33aebeb712b43bdd5c0228be4e40b5b5730a588a5e120d153a9c4e8d097cad4a`, and hashing the live file on epyc8 matches it
  exactly (the wave work dir is named from its first 10 hex). Substitution or drift WOULD be detected.
- Real gaps, in order: (1) DURABILITY — the plan exists only in epyc8 scratch (292,960,720 B, 9 hardlinks in one
  filesystem); lose it and git cannot rebuild it. (2) REPRODUCIBILITY — the note names tools but not their shas, the
  input hash, or argv (ft_hop_fix --grow-gaps changes geometry). (3) REVIEWABILITY — no plan event can be reviewed as a
  diff, which is what produced the silent-no-op PRs. Integrity is NOT a gap.

**The kit is the authority, not any plan file.** `kit_wave_live_plan.py s81` reports the live plan as NOT-GIT-TRACKED
(`/srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203.json`,
gen_host epyc8), and the baseline kit does not match even that: `u_stream1` is at (380.16, 1062.732) in the live plan
and at (432.0, 449.292) in the kit. All tooling here reads `macro_place.tcl` + `review/macros.tsv`.

Quantum: every origin is `8.64 n + 0.012` in y. 8.64 um is both the M7 PG strap pitch and exactly 32 ASAP7 rows (0.27),
so all offsets are whole multiples of 8.64 and every macro stays on its row and PG lattice.

## Baseline

`epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PUSH-C/lepw_mu/dsdv_slice_lepw_mu_C__t1` — M9, PLACE_DENSITY 0.2:
`ROUTECUT … FAIL (overflow H 1305 V 934, usage 19.3%, max layer M9, 2 cuts)`.
Do **not** use the 12-15 report (`H 3372 V 3310, 6 cuts`) as this unit's baseline: it comes from the M8-capped wave
attempt below, and M8 removes the only V layer over the SRAMs.

## Arms — all live, all gated, all `ot-run --mem 64 --threads 16`, full flow from synth, `OT_ROUTECUT=report`

Every arm widens the **same three column-1 streets** the baseline cut 2 spans (vertical cut x=80 over y 735-870, i.e.
the streets at y 758.196 / 801.396 / 844.596) by lifting the 9 macros above them. Orientation and core shapes unchanged,
no macro changes column, `u_xr` untouched — so the reseat lane's cut-1 hotspot box (x 425-455, y 100-230) stays valid.

| arm | dir (`…/claude/S81-DSDV-CHANLARGE/`) | host | street | die size | state |
|---|---|---|---|---|---|
| A | `arm_A` | epyc10 | 2.136 → **10.776** um | 1512 x 1226.88 (no growth) | **RUNNING** |
| B | `arm_B` | epyc9 | → **19.416** um | 1512 x 1226.88 (no growth) | **RUNNING** |
| C | `arm_C` | epyc7 | → 28.056 um | 1512 x 1252.80 (+25.92 north) | **CANCELLED** — see below |
| E | `arm_D` | epyc8 | → 36.696 um | 1512 x 1278.72 (+51.84 north) | **CANCELLED** — see below |

### Why the two growth arms were cancelled

`macro_ride.py` v3's unconditional DIE_AREA bounds check caught what v1 and v2 had passed:
`BAD ('OFF-DIE', 'grt_pre_nonport.tcl', 20, (159.328, 1295.968), 'die 0 0 1512.0 1252.8')` — `clk_t102` again, in a
file the face pass did not cover. A whole-kit grep for one unshifted tap row (y=1209.632) then found more stragglers:
`rtl/reset_tree.tcl` and `rtl/bound_reset.json` (SECOND copies under `rtl/`, distinct from the top-level files already
shifted), `plan_pins.json`, parts of `kit_plan.json` outside the type's block, plus review/preflight snapshots. Third
consecutive round of "another file".

Correction (x-street lane, measured on its running kit): the `rtl/` copies are NOT flow inputs. `face_flops.tcl:1240`
sources only the top-level `/work/reset_tree.tcl`, and no tcl / config.mk / run_kit.sh line references
`rtl/reset_tree.tcl` or `rtl/bound_reset.json`; they are bind-time provenance copies, and `bound_native_reset.json` is
read only by `kit_preflight.py`. So those two stragglers were stale-but-harmless. The cancellation rests on the next
point alone.

Decisive: **`grt_pre_nonport.tcl` is REGENERATED during the run** — 377 bytes on disk as `.prepads`, 2292 bytes written
at 03:14 with the unshifted tap list inlined. A kit input regenerated mid-flight cannot be fixed by patching the kit
before launch.

**General lesson: `leaf_refloor.apply_kit`-style face patching assumes a FRESHLY GENERATED kit, where all ~189
coordinate-bearing files are consistent by construction. On a pre-generated kit copy the face patch cannot be certified
complete. The right way to build a growth arm is to grow the PLAN and re-run `gen.py phys`.**

Stopped with `ot-run --cancel <exact --dir path>` (a substring selector is refused). Both dirs are left on disk
untouched with their `.orig` / `.preride` / `.prefacefix` backups, so the growth work is recoverable. Dropping them also
clears the owed-plan-row debt, since A and B change no outline.

The surviving bracket is still generous: cut 2 is 168 bits vs 150 tracks on a 2.136 um street and the whole cut line is
372 tracks short at ~68-70 tracks per um of street (calibrated from the sibling's own report: 424 tracks on 6.2 um, 449
on 7.0 um), so spread over the three streets the line spans the deficit implies roughly **+1.8 um per street**. Arm A
gives +8.64 and arm B +17.28 — about 5x and 10x the implied need.

### One clean finding from that dig

`clock_taps.tcl` carries **no** tap coordinates: it resolves every tap through `findBTerm` / `getLocation`, i.e. from
the ODB, which comes from `io.tcl`'s `place_pin`. On a growth arm the io.tcl pin shift is therefore the single source of
truth for tap POSITIONS and the clock tree follows automatically — one fewer file to patch, and the clock-tap
inconsistency most to be feared never existed.

Geometry proven to land, from arm C's real `run/results/asap7/*/base/2_2_floorplan_macro.tcl`: streets
b0m5→b0m6, b0m6→b0m7, b0m7→b1m0 all **28.056 um**, every other street still 2.136, column top 1224.756 (core top
1248.48). Not a baseline reproduction.

## ARM A FIRST BAND READING, 12-16 -- the lever is not aimed at the mass

`congestion-5.rpt`, metric **(c)**, face_band `5b7e58711aa58449`, `--die 0,0,1512,1226.88`,
u_xr `440.748,69.276,207.36,164.16` (from `macro_place.tcl`, NOT the plan):

| region | H overflow | share of die H | V overflow | share of die V |
|---|---|---|---|---|
| total | 15,506 over 11,654 gcells | -- | 5,094 | -- |
| **WEST face x=440.748** | **4,797 over 1,844 gcells** | **30.9%** | 16 over 12 | 0.3% |
| NORTH face y=233.436 | 62 over 55 | 0.4% | 664 over 423 | **13.0%** |
| BOX street-above-u_xr | 325 over 266 | 2.1% | 127 over 73 | 2.5% |

Hottest bins are ALL at/over u_xr: a vertical stripe at x=440 spanning y 100-220 (H 1631, 1621, 1352, 1224, 979, 739).

### GEOMETRY OF BOTH ARMS PROVEN, 12-16 -- and WHY the lever saturates

Prompted by the PREFLOOR lane's finding that `face_band`'s default `--macro` describes the **plan of record** and that
rebuilt dsdv kits can sit a quantum off it (`c1x_t6` kit at x 449.388 vs plan 440.748; `c1x_t4` agrees -- per-unit).
COORD had read arm A's origin from its own `macro_place.tcl` but had **assumed** arm B matched, which was the gap,
since a channel-widening arm is precisely the kind that moves macros.

Checked, from each kit's own file: **u_xr is at `440.7480 69.2760` in BOTH arms.** The band was correctly placed in
each, so the A-vs-B west-face comparison is like-for-like -- now measured, not assumed. (Both also agree with the plan
of record, so this lane is not affected by the stale-kit class; that is luck again, not diligence.)

The `macro_place.tcl` md5s DO differ (A `3157e3e6...`, B `1523eb2c...`), so a placement diff was run:
**9 of 47 macros moved between the arms, every one with dx = 0 and dy a whole multiple of the 8.64 um quantum**
(+25.92 x7, +8.64 x1, +17.28 x1), and **no macro other than u_xr lies anywhere near the west band** (x 400-480, y<=300).
Nothing moved into or out of the measured region.

**This explains the saturation mechanistically rather than just reporting it.** The arms widen streets by shifting rows
VERTICALLY -- pure dy, no dx anywhere. The dominant overflow is HORIZONTAL, against a VERTICAL face at a fixed x. The
lever's axis is orthogonal to the congestion it is meant to relieve, which is why doubling the width changes neither
the total nor the distribution. That is a stronger statement than "it saturates": it predicts that no further width on
this axis will help, and that the fix must act in x.

#### CORROBORATED ON A SECOND UNIT, different macro, same signature

The PREFLOOR lane measured the same shape on `c1x_t4` against a different hard core
(`u_xf_g_cp_1_u_e`, master `ot_s81dv_eng_finish`, 181.44 x 190.08 at 604.812,293.760 MX):

| region | share of die H |
|---|---|
| first 45 um INSIDE the west face | **73.0%** |
| the 35 um of open space immediately WEST of that face | 20.1% |
| deeper inside the macro | **0.0%** |

Horizontal traffic crossing a vertical face, concentrated at the west edge and falling to zero deeper in -- the same
signature as this lane's arm A (hottest bins all "at/over u_xr", piled at x=440 across y 100-220, 30.9% of die H).
**Two units, two different macros, one signature.** On this lane's arms the signature is additionally proven
UNRESPONSIVE to y-axis widening, which is the part that makes it a mechanism rather than a coincidence.

That lane has redesigned its Arm 2 run 2 on this finding: it was about to move the macro in Y at the 8.64 quantum --
"the natural thing to reach for, because y is where the packer's quantum is most obviously legal" -- which would have
reproduced this lane's null result on a second unit and been reported as a second independent saturation. It now moves
in X, with the prediction stated BEFORE launch: if an x move of N quanta does not reduce the H overflow in that 45 um
strip roughly in proportion, the cause is not approach width but the face's own pin access, which no placement move
reaches. **That is the first falsifiable prediction this investigation has produced, and it is testable on their unit
before this lane's arms finish.**

### FINALS, 12-16 -- both arms REFUSED; the saturation result holds on final data

Final `5_1_grt.log` (not `.tmp`), and final `congestion.rpt`. Record counts checked first: A H 5,429 / V 1,093,
B H 5,860 / V 1,216 -- both under the cap on both axes, so the (c) shares below are valid. face_band `ac107b0efc443eeb`.

| | **arm A** (10.776 um) | **arm B** (19.416 um) | B vs A |
|---|---|---|---|
| **(a) GRT final-table Total Congestion** | **11,278** | **12,704** | **+12.6%** |
| run outcome | `OT_GRT_RESID_REFUSE` / `GRT-0116` | `OT_GRT_RESID_REFUSE` / `GRT-0116` | both refused |
| (c) total H / V | 9,885 / 1,393 | 11,096 / 1,608 | +12.3% / +15.4% |
| (c) WEST face H | 3,100 over 1,663 (**31.4%**) | 3,441 over 1,762 (**31.0%**) | share flat |
| (c) NORTH face V | 213 (15.3%) | 277 (17.2%) | |
| (c) street above u_xr H | 88 (**0.9%**) | 96 (**0.9%**) | |

On this unit (a) and (b) are the same number per run (`OT_GRT_RESID_REFUSE total overflow` = final-table total).

**Gate is (a) below 1000: A is ~11x over, B ~13x over. Neither arm counts and neither unblocks a sibling.**

**What the finals establish.** The wider arm is worse on every absolute, the west-face share is flat at ~31%, and
the widened street carries 0.9% of die H in both. Ten congestion-removal iterations cut arm A's (c) H by 36% while the
west-face share rose (30.9% -> 31.4%): removal cleared everything except the face. Same sign as the mid-run snapshot
and as routecut (A 974 < B 1052). The residual sits on u_xr's west face, cut 1, outside this lane's charter.
**Recommendation: stop widening this street. The next lever must act in x at u_xr's west face (port wiring / pin
access), which belongs to the cut-1 owner, not to CHANLARGE.**

**Not established:** whether either arm beat the un-widened design -- no valid (a) baseline exists for this unit.

### macro_ride v8 interval bug -- CHANLARGE AFFECTED on the two cancelled growth arms only, 12-16

Bug (lepw_mus lane): v8's JSON pass read `[lo, hi]` intervals as `(x, y)` points and rode one end. Fixed in v9
(hub `macro_ride.py` sha `3e059b289030a7bd`). Checked by DIRECT COMPARISON against arm A — same type, never touched by
macro_ride, so an independent reference — rather than by the presence of `*.preride` backups:

| arm | macro_ride ran? | interval leaves differing from A | status |
|---|---|---|---|
| **A** | no (no preride, no trace) | reference | finals published — **UNAFFECTED** |
| **B** | no | 0 window leaves | finals published — **UNAFFECTED** |
| **C** (+25.92 north) | yes | **3**, hi end only, **+25.92** | CANCELLED 03:45, idle, no GRT ever |
| **D** (+51.84 north) | yes (`istations.tcl.preride`) | **3**, hi end only, **+51.84** | CANCELLED, idle, no GRT ever |

Same three leaves in both: `buses[10] leafup_i2` (N), `buses[22] leafdn_o1` (N), `buses[27] ctrl_o0` (S) `window_um`,
e.g. leafup_i2 A `[1153.152, 1298.268]` -> D `[1153.152, 1350.108]`. **Proven corruption, not a legitimate move:** N/S
face windows run along x, and growing the die NORTH cannot change an x-window at all; the `hi` value was read as a y
above the original top edge (1226.88) and ridden by the growth amount. The corrupted windows stay inside the 1512 um
width, so no bounds check flags them — another plausible-but-wrong value no vacuity guard catches.

Effect: **none on any published number.** A and B were never ridden; C and D never produced a GRT. Export-time risk
only (`abstract_detail.py`, `layout_smells.py` read `window_um`). **NOT repaired:** C and D are cancelled and neither
has a `kit_plan.json.preride`. The correct values are known exactly — arm A's three windows, since the die width is
unchanged — so **C or D must have those three leaves restored from arm A before any relaunch.**

Also: the "1 proc" first seen for arm C was COORD's own ssh probe, whose command line contained the arm's path — the
same self-match that broke the watch, a third time, in a one-line check.

### COORD's own watch never reported arm A, 12-16 -- one more instance, in the instrument that waited for the result

`grt_watch.sh` decided an arm had ENDED when `ps ... | grep -c 'CHANLARGE/arm_A'` reached 0. Arm A's ot-run exited
(rc 2, refused) over an hour before the watch finished, but the count never reached 0: **another lane's 7.5-hour
`grep -l keep_renew` scan on epyc10 carried this arm's path in its argv** and matched. The watch closed reporting
"1/2 arms ended" and would never have reported A. The finals were caught only because separate wait loops checked
for the final `5_1_grt.log` first. A liveness test that cannot tell "my job is running" from "some process mentions my
path" is a vacuous check; this one also failed in the dangerous direction — silence that looks like "still running".

Its readout had a second defect: the running copy still globbed `congestion-*.rpt`, so it profiled
`congestion-10.rpt` instead of the final `congestion.rpt`. **The completeness check exposes it**: that file sums to
11,616 + 1,813 = 13,429 against arm B's final total of 12,704, so it is an intermediate snapshot, not the final state.
COORD's published finals come from `congestion.rpt`, which sums exactly to 12,704.

Fixed: END is now ot-run's own exit line in `launch.log`; the band reading prefers `congestion.rpt`. Tested against the
real failure, not a synthetic one: on arm A the OLD detector reads proc-count 1 -> MISSED, the NEW reads 1 exit line ->
ENDED; arm B ENDED under both.

The `keep_renew` scan itself (epyc10, `grep -l keep_renew` over `.ot-keep-until` files, ~7.5 h) is another lane's
process and was NOT touched — fleet rule: never pattern-kill fleet clients. Flagged for its owner as a possible hang.

### COMPLETENESS CHECK, and a correction to face_band's own label, 12-16

From the lepw_mus lane, **verified independently on both CHANLARGE finals**: on a COMPLETE congestion report the
per-record sum EQUALS the GRT final-table Total Congestion exactly.
- arm A: (c) H 9,885 + V 1,393 = **11,278** = (a) **11,278**
- arm B: (c) H 11,096 + V 1,608 = **12,704** = (a) **12,704**
- lepw_mus arm (a): sum = **22,707** = (a) 22,707
- lepw_mus x-street (capped): sum **32,287** vs (a) **53,886** -- **40% missing**

So the sum against the log's final-table total is a direct completeness check — stronger than the round-record-count
heuristic, because it detects truncation AND measures how much is missing. **Truncated region sums are lower bounds;
truncated shares are not bounds.**

**This corrects face_band's own label.** Since `5b7e58711aa58449` it had printed, on every run, that (c) is "NOT
comparable to (a)". That was wrong as stated: on a complete report they are the same quantity, and the hazard was
truncation, never incommensurability. Corrected in **`e491d803a74d81ab`** (all eight hosts + hub): the label now
prints the report's H+V total and says it must equal the log's final-table total, else the report is missing the
difference. Band math proven unchanged by diffing the predecessor — the only lines removed are the old label.
A warning printed on every run, wrong on every run, for a day: the same class as everything else in this record, in
the tool that was built to catch it.

lepw_mus arm (a) result for context (its lane, its numbers): (a) **22,707**, -57.9% vs x-street, height prediction
held; ~23x the gate. Its residual flipped from SATURATED CHANNEL to an **EDGE SPIKE** on column 3's bottom face —
**fixing one regime can expose the other: re-profile after every winning arm, not just before.**

### ARM A vs ARM B -- THE LEVER SATURATES

Like-for-like: both `congestion-5.rpt` (same `-congestion_report_iter_step 5`, so the same iteration snapshot), same
metric (c), same asserted die, same u_xr geometry, same tool sha `5b7e58711aa58449`.

| | **arm A** (street 10.776 um) | **arm B** (street 19.416 um) | B vs A |
|---|---|---|---|
| congested gcells | 11,654 | 12,812 | +9.9% |
| total overflow H | 15,506 | 17,613 | **+13.6%** |
| total overflow V | 5,094 | 5,769 | +13.3% |
| WEST face x=440.748, H | 4,797 over 1,844 gcells (**30.9%**) | 5,199 over 1,890 gcells (**29.5%**) | +8.4% absolute |
| NORTH face y=233.436, V | 664 over 423 (13.0%) | 823 over 488 (14.3%) | +23.9% absolute |
| BOX street-above-u_xr | H 325 (2.1%) / V 127 (2.5%) | H 402 (2.3%) / V 159 (2.8%) | +23.7% H |

**Doubling the street width bought nothing. Arm B, the WIDER arm, is slightly WORSE on every absolute figure**, and the
distribution is essentially unchanged -- the west-face share is 30.9% vs 29.5%, so the overflow mass stays on u_xr's
west face regardless of how wide the column-1 streets get. The lever saturates somewhere at or below arm A's
10.776 um, and the residual is not a street-width problem at all.

**Routecut agreed on direction**, which is a small independent corroboration: A 974 vs B 1052, B worse by ~8%, the same
sign as the band reading's ~13.6%. Both differences are small and routecut cannot resolve an 8% gap, so this is
agreement on SIGN only, not a ranking.

**Caveats carried forward unchanged:** PROVISIONAL (neither run finished, both mid congestion-removal loop); metric (c)
against a gate stated in metric (a) below 1000; and **no baseline (c) reading exists**, so this comparison is valid
A-against-B and says NOTHING about whether either arm improved on the un-widened design.

**SCOPE WARNING, added 12-16 at the reseat lane's prompting: this is a finding about the 0N SEATING, not about u_xr.**
This lane's u_xr sits at 440.748/69.276 (variant 0N). On the reseat lane's 0S unit it sits at 613.548/354.396, and
there the dominant routecut cuts are a V pinch at y=520 over x 655-785 on arms b2 and t2 -- immediately above u_xr's
NORTH edge, which is at 354.396 + 164.16 = 518.556 (arithmetic checked) -- and on t3 a street between two g_bank mem
cores at y=785 over x 490-625. **None of its top cuts is at the west face.** So "the mass sits on u_xr's west face"
must not be read as a property of u_xr; read as such it would aim the wrong lever on a 0S type. Explicitly NOT a
contradiction of the numbers below: routecut cut LOCATIONS and face_band overflow SHARES are different instruments
measuring different quantities, and that lane has no band reading yet. **Open question worth watching:** if its west
face comes back near 30% H while routecut keeps nominating the north, that is the two instruments disagreeing about
WHERE -- which would be new, since every disagreement found today has been about magnitude or direction, never
location.

**30.9% of all horizontal overflow on the die is piled against u_xr's WEST FACE.** This lane's arms widen the column-1
streets at x=80, y 735-870 -- routecut **cut 2**, the macro-street pinch. The mass is at x=440, which is **cut 1**,
u_xr's port wiring, and is explicitly OUT of this lane's scope per its own charter (line 3). So the lever is not aimed
at the dominant hotspot. The candidate funnel this lane had been tracking, the street above u_xr, carries 2.1% H /
2.5% V -- **it is not the problem on this type.** Same shape as the lepw_mus result: relieve the face you aimed at,
leave the real mass elsewhere.

**THREE CAVEATS, the third limiting:**
1. **PROVISIONAL** -- `congestion-5.rpt` written at congestion-removal iteration 5/10, run unfinished, no final
   `5_1_grt.log`.
2. Metric **(c)**; the count gate is metric **(a)** below 1000. Not comparable, and no gate position is implied.
3. **NO BASELINE (c) READING EXISTS** -- searched, there is no baseline `congestion.rpt` in this lane. The shares above
   are valid (c)/(c) WITHIN one report, so WHERE the overflow concentrates is established. Whether 30.9% at that face
   is better or worse than before the widening is NOT established and must not be inferred. The location finding stands
   without a baseline; the improvement finding does not.

## Results

| arm | street | routecut | GRT |
|---|---|---|---|
| baseline | 2.136 um | FAIL (overflow H 1305 V 934, usage 19.3%, M9, 2 cuts) | — |
| A | 10.776 um | **WARN (overflow H 696 V 278, usage 19.2%, M9, 2 cuts)** — cut 2 GONE | pending (in CTS 05:36) |
| B | 19.416 um | **WARN (overflow H 593 V 459, usage 19.2%, M9, 2 cuts)** — same two u_xr cuts as A (+528 / +86) | pending |

Why the remaining cuts will not move with street width: u_xr is a routing-capacity hole. Its obstruction blocks the
layers below M6 and routecut's layer table gives M9 zero usable vertical tracks, so over u_xr only M6 + M8 remain
horizontally (110 um x 17.95 tracks/um = the 1975 tracks of baseline cut 1) and M7 alone vertically (~25% of open-area
capacity). Cut 1 is the horizontal starvation, cut 2 the vertical one. On the sibling lepw_mus the x-street lane saw
three levers fail on the same u_xr pinch (enlargement +842, u_xr-only reseat +777, re-site east +1614). Remaining
options are COORD's: the M10-M11 exception, a lower-obstruction u_xr abstract, or the tall xrt1 view (which adds no
vertical layers over u_xr, so it will not relieve cut 2). If an M11 arm is wanted, base it on arm A's geometry.

COORD 12-16: no M11 arm yet (lepw_mus's m11 arm still showed congestion 13877). Measured OBS in
`macros/ot_s81sl_xrt1.lef` (sha c1f0a4ab6350), as % of the 34040 um2 footprint: M1-M4 one blanket rect each (100%);
M5 36951 rects (12.5%); M6 12333 rects (6.8%). **The "regenerated abstract" plan is DROPPED**: the lepw_mus lane
measured u_xr's signed routed database and M3 (453k wire rects) and M4 (140k) carry dense real routing, so the blankets
are honest; M5/M6 are already exact shapes with <4% of tracks clear end to end.

Next lever (COORD): u_xr's PIN PLAN, i.e. spread bus pins over more faces. Per-face census on this type (u_xr at
440.748, 69.276): W 2072 pins / 151.1 um = 13.71/um (M4/M6); E 2156 / 151.2 = 14.26/um (M4/M6); N 1679 / 194.4 =
8.64/um (M3/M5); S 1693 / 100.1 = 16.91/um (M3/M5). **Cut 1 is the WEST face** (sw_d bus) and **cut 2 the NORTH face**:
the north one matches the lepw_mus class, the west one does not. Both cut lines sit in the gcell straddling a u_xr
edge, where routecut prices supply at the over-macro rate, so a pin spread lowers demand but not that supply. Density
alone does not predict a cut: S is densest and has none, N is sparsest and has one. If a re-pinned xrt1 view is
produced (same view lineage), re-run arm A on it from a fresh inputs-only copy, full flow from synth, and confirm in
the floorplan before trusting the number.

Arm B confirms arm A: the street cut is gone in both, and doubling the width changed nothing material. The H/V totals
moved in opposite directions (placement variance). **Street widening saturated at +8.64 um per street.** Geometry
verified in arm B's `2_2_floorplan_macro.tcl`: 19.416 x3, column top 1198.836.

Arm A's remaining cuts are both on `u_xr`: (1) H at x=440 over y 105-230, 2728 bits vs 2239 tracks (+488, 122%), the
baseline cut 1 unchanged (baseline +493, 2468 vs 1975); (2) NEW V at y=230 over x 465-580, 1762 vs 1673 (+88, 105%),
on u_xr's NORTH face (top edge y 233.4, M3/M5 pins dl_w / dl_vb / cfg_d / is_d). Street widening is complete for this
unit; what remains is the core-level xrt1 change, and the taller view should be checked against the north face too.
Geometry verified in arm A's own `2_2_floorplan_macro.tcl`: 10.776 x3, column top 1172.916. Arm A's geometry is the
smaller change and is sufficient for the combined kit.

### Silent post-CTS phase and the noprog watchdog (12-16 ~11:00 UTC)

Both arms stall at the same line of `cts_post.tcl` ("STAGE1-FAST skip tap_balance.tcl"): arm A's log quiet since
08:20:41, arm B's since 09:05:40. Both are alive. Arm A's openroad (container `dpkit-dsdv_slice_lepw_mu_C__t1-178467`)
is in state R at ~1 core, 11 GB of 64. In the reference run the next steps are instant skips, then OT_RST_REMOVAL
iterations and a DPL re-legalisation, so this is the kit's single-threaded post-CTS phase with a buffered log, not an
arm fault. Not restarted. COORD: the noprog watchdog may pause a busy job once its log has been silent 12 h
(SILENT_BUSY_MAX_H); if either arm is still silent near 10 h, add its dir to `lanes/NOPROG-KEEP.tsv` via
`coord-commit.sh` (precedent: hub commit 10500b99eff). A check fires at 15:15 UTC (~10 h after the earliest plausible
silence start); entries will be `/claude/S81-DSDV-CHANLARGE/arm_A/` and `/claude/S81-DSDV-CHANLARGE/arm_B/`.

**Routecut is directional only on this family.** lepw_mus's combined arm halved routecut (21,708 → 10,269) yet its GRT
was worse than baseline (total congestion 54,697 vs 40,137), and its real overflow sat in a horizontal funnel, not at
the u_xr face. So arm A's "FAIL → WARN, cut 2 gone" is a routecut statement; arms A and B are judged by real GRT total
plus band readings. The extractor's truncation check is now per direction (the report caps at 10,000 H + 10,000 V; a
total-only check misses one-sided truncation), and it also sums a candidate funnel: the 77.6 um street between u_xr's
top (y 233.4) and the ROM/g_ex macros above (y 311.05), x 371.6-648.1, with the ring router at its east end (617.9,
361.7).

When each GRT lands, `.s81-scratch/face_band.py` reads real GRT overflow in a 10 um band at u_xr's west face (x 440.7,
y 105-230: cut 1) and north face (y 233.4, x 465-580: cut 2), the worst single column/row, and the hottest 20 um bins,
to compare against routecut. `congestion-N.rpt` is CAPPED (the M8 wave attempt's held exactly 20000 records against
~291k logged overflow); the tool flags truncation, and the die total is cross-checked against the GRT log before any
share is quoted.

## Five things that would have invalidated results

1. **Cross-column re-balance strands FIRM records.** The first design re-balanced the 24 bank SRAMs 15/9 → 12/12 to get
   19.416 um on every street without growth. `macro_ride.py` and an independent scan refused it: 55 coordinates
   stranded, including 2 FIRM reset taps (tap102/tap163) and 5 `reset_tree` nodes. Riding them by their macro's delta is
   meaningless once a macro changes column (a reset relay would move ~500 um, past `reset_tree.py`'s 300 um hop
   contract). Re-balance dropped; all arms are pure upward sweeps.
2. **The PUSH-C baseline was already reseat-wired.** Every arm inherited
   `export PRE_DETAIL_PLACE_TCL = /work/pre_dpl_reseat_chain.tcl` plus both tcl files, and the inherited
   `channel_reseat_lepw_mu_C__t1.tcl` still carries the **active** guard
   `if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} { puts "STAGE1-FAST skip …"; return }`. Under the stage-1
   profile that is a silent skip reported as a result; unset, it runs a step the reseat lane measured as harmful
   (2239 → 2438 / 2696). Fixed on all four by rewriting `pre_dpl_reseat_chain.tcl` to source only
   `face_flops_release.tcl`. `config.mk` deliberately untouched (it is an ORFS prerequisite; editing it mid-flight can
   force a resynth). All four were still in synth at the time.
3. **A face-anchored record must take the FACE delta, never its macro's.** `macro_ride.py` v1 rode an `istations.tcl`
   site at y=1226.88 (exactly the pre-growth die top) by its macro's +103.68 to y=1330.56 on a 1278.72 die, and
   `--check` still passed. Reported with a reproducer; fixed in v2 (`--prev-die`, plus an unconditional DIE_AREA bounds
   check on every moved record) and v3 (per-file `moved-from-face` reporting). Current sha `c20674c08c6c3beb`.
4. **Three coordinate formats defeat brace regexes**, each producing a confident false zero:
   `reset_taps.tcl`'s `{<index> <x> <y>}` (259 FIRM taps), `reset_tree.tcl`'s `rtr_place <key> <pat> <x> <y> <tag>`
   (1111 sites), and `istations.tcl`'s **bare tokens** after brace patterns (`is_place_alt {p} {p} {p} <x> <y> <tag>`).
   The third one made my own face pass report "istations.tcl: 0 records" while 66 face anchors sat unmoved.
5. **Stale `FAIL_route` travels with a copied kit.** The baseline's own `FAIL_route` (12-14 09:06) landed in all four
   arms and a first watcher read it as this run's verdict. Renamed `FAIL_route.baseline_1214` (preserved, not deleted);
   watchers now ignore markers older than this run's synth start. **Any lane that copied from `PUSH-C/lepw_mu` should
   check this.**

## Outline growth — what follows the north face (arms C and E)

Per `leaf_refloor.apply_kit`'s FACE_STRIP = 120 um rule, applied across 13 files: `io.tcl` (6437 pins on the face plus
35 interior `clk_t*` pins), `reset_taps.tcl` 32, `reset_tree.tcl` 49, `pdn.tcl` 48, `m9stack.tcl` 32 (a real flow input —
`grt_pre_nonport.tcl` sources it; die PG via-stack pads at the tap points), `landing_placement.tcl` 5,
`landing_contract.json` 76, `bound_native_reset.json` 196, `budget.json` 98, `stack13_kit.json` 48,
`kit_plan.json[dsdv_slice_lepw_mu_C__t1]` 89 + `outline_um`, and `istations.tcl` 66 (the exact old-face line only).
`kit_plan.json` is written copy-then-rename, never truncated in place: it is read-only and may share its inode.

Flagged judgement calls, not hidden: of the 35 interior pins moved, 26 are two clean face-parallel rows
(`clk_t101..t114` at y=1218.208, `clk_t18..t29` at y=1209.632); the other 6 are scattered interior taps inside the
120 um strip (`clk_t168` 1114.976, `clk_t221` 1135.008, `clk_t84` 1136.352, `clk_t87`/`clk_t94` 1156.512, `clk_t78`
1176.608). Only `clk_t102` (159.328, 1218.208) actually had to move — arm C's column top buries it otherwise. E/W spine
pins are excluded by x, so no east/west contract pin moved. In `istations.tcl` the four rows at y=1130.26 / 1144.72 /
1207.66 / 1209.74 (61 records each) are deliberately left alone: they sit on no face line and are irregularly spaced.

## u_xr pin census — correcting an error of mine

I twice reported "all ~7600 u_xr pins on one face at x=440.748". **Wrong** — I read the wrong columns of
`review/macro_pins.tsv` (header is name/pin/layer/x0/y0/x1/y1) and generalised from three rows. Correct census:

| face | pins | layers | buses |
|---|---|---|---|
| West | 2072 | M4 1035 / M6 1037 | sw_d 1282, e_d 480, c_d 160, sw_a 50 — already span y 75.756..226.928 of the 69.276..233.436 face |
| East | 2156 | M4/M6 | dl_e 1075, ci_b 1076 |
| North | 1679 | M3/M5 | dl_w 1075, dl_vb 275, cfg_d 160, is_d 160 |
| South | 1693 | M3/M5 | lo_d 1307, p_d 162 |

What survives: cut 1's supply is M6+M8 only (1975 tracks / 110 um = 17.95 = 9.1 + 8.6 from routecut's own table, the
macro OBS killing M2/M4 over it), and cell nudging cannot reach it. The reseat lane measured the rest: the west face is
full, so a west-face spread buys ~16 um (~11%) against the ~23% the cut needs. Cut 1 needs a core-level `xrt1` change.

## Open / handover

- **Outstanding deliverable:** per-arm routecut H/V and GRT overflow. Launches 03:00-03:20; routecut lands after place,
  GRT ~6 h after launch. Watcher script: `.s81-scratch/chanlarge_watch.sh` in the lane worktree.
- **Combined kit:** the reseat lane agreed this lane hosts it, then found it has no cut-1 piece yet and asked not to be
  waited on. They will hand over a tested `xrt1` view (LEF+GDS+lib, pin metal checked) if one is built; drop it onto
  arm B's geometry then.
- **Wave-level item, left untouched:**
  `epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/REDESIGN-DSDV/dsdv_slice_lepw_mu_C__t1_1215115847`
  — M8-capped, routecut 12-15 15:47 `FAIL H 3372 V 3310, 6 cuts`, GRT reached 2D overflow 310,990 (H 148,077 V 162,913)
  at congestion iteration 9/10 and `5_1_grt.log` has not been written since 12-15 18:48. Sibling attempt `_1215073859`
  in the same dir.

## Tooling (scratch, not committed)

In `/home/ubuntu/OpenTallas/.claude/worktrees/review-pr3/.s81-scratch/` — `chanlarge.py` (makes an arm: `KIT A|B|C|E
--apply`, writes `*.orig`, refuses on overlap / off-lattice / ceiling), `riderscan.py` (independent rider census),
`facefix_istations.py` (the bare-token face fix), `chanlarge_watch.sh`, `gate_all.sh`.
Shared gate: `macro_ride.py` from S81-DSDV-XSTREET, copied to `…/S81-DSDV-CHANLARGE/tools/`.
