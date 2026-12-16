# GUARD-DISAGREEMENT (2026-12-16, lane S81-DSDV-PREFLOOR, at COORD's instruction) -- seven instances of one defect shape found in one day

## The shape, in one sentence

**A GUARD, A RECORD OR A STRIPPER DISAGREEING WITH ITS COUNTERPART ABOUT ONE DEFINITION, AND THE DISAGREEMENT SURFACING
AS SOMEBODY ELSE'S FAULT.**

Not six bugs that happen to be near each other: six instances of the same structural error.  In each one, two pieces of
machinery that must agree on a single definition -- what stale state *is*, what counts as an open, what a kit's plan of
origin *is*, how a shell guard is spelled -- disagree, and the system reports the disagreement as a failure of whatever
was passing through it.  The cost is not the bug, it is the attribution: a correct kit is marked bad, a bad kit is marked
good, a lane spends a day chasing its own supposed mistake, or a merged PR silently covers the case it was written for.

## The six

**1. Stale-state stripper vs checker (issue #98, found by this lane).**
`rt/current/tools/die_plan/dsdv_rebuild_kit.py` L36-37 `STALE_TOP`, L39 `STALE_DIRS = {"lec"}`, L50-52 `is_stale_top`.
`STALE_TOP` matches `lec_async.runs`, but `is_stale_top` only applies it when `len(rel.parts) == 1`, so the *directory
entry* matches while every *file inside it* does not (`parts[0]` not in `STALE_DIRS`).  The children are copied, the
directory is recreated, and `check()` -- which tests the top-level name without caring whether it is a file or a tree --
then fails the kit.  Same list, different objects: the checker applies it to a name, the stripper to a name *that is a
file*.  MEASURED: `c1x_t4.m11b` and `c1x_t6.m11b` both came out `DSDV_REBUILD FAIL` with `stale_state:
["lec_async.runs"]` and every other field passing (pad hooks 154/274, clock pins 28/61, 0 without hook); `rm -rf` on that
one path flipped both to PASS with nothing else changed.  FIX: drop the depth clause -- `STALE_TOP.match(rel.parts[0]) is
not None or rel.parts[0] in STALE_DIRS` -- so the stripper's definition equals the checker's.

**2. A detected open exits 0 (issue #95).**
`tools/die_plan/odb_short_scan.py:1008` defines `--fail-exit` as opt-in; `:1079` returns non-zero only `if a.fail_exit
and (...)`.  Nothing in production passes it, so a scan that *finds* a macro-pin open still exits 0 and every caller that
reads the exit status concludes the scan was clean.  The detector and its callers disagree about whether "found a defect"
means "fail".

**3. A detector disarmed by the repair it verifies (issue #96).**
`macro_pin_landing` (consumed at `tools/die_plan/signoff.py:3004`, `open_on_suspect`) reports 0 suspects on units that
are confirmed open -- 0 opens in 969 records.  The verifier and the repair disagree about which units are suspect, so the
check reports a clean result for a population it never examined.  BLOCKS the CFG7 relaunch.

**4. Ground truth committed, the rule that uses it opt-in (issue #97).**
`clock_pin_reconcile` is read as an optional plan key at `tools/die_plan/gen_phys.py:9340` (schema
`tools/die_plan/schema.py:1030`) and is OFF on the affected S81 plans, while its ground truth is committed and exact.
The data and the rule that consumes it disagree about whether the rule is in force.

**5. A predicate that would have refused every real kit (PR #86, this lane's own).**
The first version of `driver_reason` in `tools/die_plan/dsdv_rebuild_kit.py` matched the stage-1 hold-gate guard with a
regex permitting an optional backslash before each quote but NOT before the dollar, while `gen_phys.RUN_KIT` spells that
guard with both escaped because it sits inside `bash -lc "..."`.  CI was green because the test fixture used the one
spelling nothing generates.  Run against the real template: marker present, `hold_gate.tcl` present, guard no match,
verdict REFUSE, exit 2, no kit built.  The guard in the driver was correct; only the checker's idea of its spelling was
wrong.  Caught by the cfg7 lane before merge.  FIXED by judging stage-1 awareness on the `OT_S1` token -- the same test
`tools/autopilot/stage1_resume.py:208` uses -- and by asserting `driver_reason(gen_phys.RUN_KIT)` and
`driver_reason(gen_phys.RUN_DIE)` are both None, i.e. testing against the real emitted templates.  RULE THAT CAME OUT OF
IT: **TEST THE CONTRACT, NOT A SNAPSHOT.**

**6. One kit, two plans of origin (found by this lane today, no issue yet).**
In `S81-SVC-DSDV-LANE/t9row/dsdv_slice_c1x_C__t9`: `dsdv_rebuild_manifest.json` names
`plan_s81_trim_die.json` (sha256 6688cc8d2f389186891b381b8a0ab3967f3fc54cefa733a57a5f1de589cb6287) while
`kit_env_provenance.json` in the SAME kit names `plan_s81_formG2g_nonsvc_1203.json`.  Both are true -- one is the rebuild
*input*, the other the source *lineage* -- but neither file says which question it answers, so "which plan is this kit
from?" has two defensible answers depending on which record you open.  A lane sizing a geometry change off the wrong one
would grow the wrong file.  FIX: not to pick one, but to make each file SAY which question it answers -- e.g. rename the
keys to `rebuild_input_plan` and `source_lineage_plan`, or add an explicit `answers:` field to each record.  Picking one
would destroy information that is genuinely different.

## What the six have in common, and what to do about it

In every case the two sides were individually defensible and the mismatch lived in the *space between them*, which no
single file owns and no single test covers.  Four consequences worth adopting:

1. **Test the contract, not a snapshot.**  Assert that the producer's output satisfies the consumer's predicate --
   `check(copy_kit(src))` passes, `driver_reason(real_template)` is None -- never that a hand-written fixture matches a
   regex.  Every instance above would have been caught by one such assertion, and instance 5 was PASSING CI without one.
2. **A guard that can be off is off.**  `--fail-exit`, an opt-in plan key, a scan whose non-zero exit is conditional:
   if the production caller does not pass the flag, the guard does not exist.  Default to failing closed and make the
   *waiver* explicit, named and logged.
3. **A record must say which question it answers.**  Two true records of "the plan" are worse than one, unless each is
   labelled.  Where two records of the same fact exist, label both rather than deleting either.
4. **When a check fails, suspect the check.**  Five of these six surfaced first as somebody else's fault -- a kit marked
   bad, a unit marked clean, a lane's own restart blamed.  The attribution is the symptom; a check that disagrees with
   its counterpart will always name the wrong culprit.

## Provenance of this note

Instances 1, 5 (fix) and 6 measured by S81-DSDV-PREFLOOR on 2026-12-16; instance 5 (defect) found by the cfg7 lane
before merge; instances 2, 3 and 4 are issues #95, #96 and #97 as filed by their own lanes, with file:line verified
against the tree here but their measurements taken as reported.  Fix ledger row: DIE-FIX-LEDGER.tsv, item
"[struct] guard/record/stripper disagreement class (6 instances 12-16)".

---

**7. Two components, one threshold, two values -- and the disagreement sits on a CANCEL path (found by lane S1-RESID-CEILING on 2026-12-16, at COORD's instruction; FILED, NOT TAKEN).**

`tools/autopilot/noprog_watchdog.py:466` reads `GRT_RESID_MAX = 500`, and its own comment states the contract it means to
keep: *"= grt183_make.sh OT_GRT_RESID_MAX: this much residual overflow continues to detail route (FLOW-GRT-RESID)"*.
**The comment is the disagreement, written down.** It mirrors the 500 DEFAULT in
`physical/common_flow/failfast_rules.py:55`, not the 999 that every stage-1 kit runner actually passes into the container
(`-e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}"`, `tools/die_plan/gen_phys.py:12010`, and
`physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh:60` once PR #104 lands).

The chain, file:line, verified against `origin/main`:
- `:469-472` `grt_resid_range(rounds)` = `rounds[-1][1] <= GRT_RESID_MAX`; its docstring says such a run *"is never a
  congestion failure (no label, no flat / stuck cancel)"*.
- `:1526` `ev = "" if grt_resid_range(rounds_) else grt_stuck(rounds_, stage_age_h)` -- this predicate is the ONLY thing
  standing between a residual run and the stuck evaluation.
- `:1536` when `ev` fires and no spare applies: `v, why, row["klass"] = GRT_STUCK, ev, "GRT-CONGESTION"`.
- `:1263` `BAD_VERDICTS = (..., GRT_STUCK, ...)` with the comment *"GRT_LABEL is deliberately NOT here: it never cancels;
  GRT-STUCK does (FLOW-FLEET-R1)"*.

**So this is not a label-only mismatch.** A stage-1 kit whose global route ends between 600 and 999 total overflow is
outside the watchdog's residual range, is therefore handed to `grt_stuck`, and -- if that fires -- takes a verdict that
the code itself documents as cancelling, at the same moment `grt183_make.sh` is legitimately continuing that same run to
repair and detailed route. Two components, one threshold, two values, and the one that cancels is the stale one.

Honest bounds on the exposure, because the entry should not be read as worse than it is: `grt_stuck` (`:858`) needs
`GRT_STUCK_ROUNDS` = 3 rounds without improvement **and** `GRT_STUCK_MIN_STAGE_H` = 6.0 h in the stage, and three spares
can still rescue the run (`grt_early` before `GRT_DECIDE_ROUND`, `grt_repair_progress`, and `grt_stuck_spare` at `:924`).
And I did NOT find a run actually cancelled in that band -- the exposure is stated from the code, not from a victim.
That is precisely why it is filed rather than fixed.

**NOT TAKEN, and not in PR #104, deliberately:** changing the constant changes *cancellation* behaviour for every lane's
running jobs, which has no business riding in a PR about a residual ceiling. Whoever takes it should decide which of the
two definitions the watchdog wants -- plausibly neither constant, but a read of `failfast_rules.config_values()` against
the kit's own `config.mk`, so that the watchdog and the flow cannot drift apart a third time.

## Refinement to consequence 1, from PR #104 (S1-RESID-CEILING, 2026-12-16)

**"Test the contract, not a snapshot" is necessary and NOT sufficient: a contract test can be masked by the very fix it
guards.** PR #104 added a test that calls the real predicate on every runner template a generator can emit -- exactly
what consequence 1 and instance 5 prescribe -- and asserts the `-e OT_GRT_RESID_MAX` value it *emits*. Mutation-testing
it by reverting `run_kit_kv.sh` to the superseded `${S1:+5000}` showed that test **PASSING** (first harness run: `M1`
75 passed / 2 failed, the new contract test green), because the same PR's second change repairs a stale knob inside
`stage1_runner()` before the emitted text is ever read. The source was broken, the contract test was green, and the only
thing that disagreed was a pre-existing fixed-point assertion,
`test_committed_kv_core_runner_has_the_switch_and_post_is_stage2` (`R.stage1_runner(t) == (t, [], [])`).

The generalisation that fixes it: **a template reaches a kit by more than one path, so assert every path, not the one
your tool happens to own.** `run_kit_kv.sh` is copied into a kit *verbatim* by the core-kit generator -- which is how 62
byte-identical copies of the 5,000 ceiling reached the fleet -- and it is *also* passed through `stage1_runner()` on a
retrofit or resume. Only the second path was covered, and it was the path the repair sat on. The test now asserts both
`as written` (the checked-in bytes) and `as emitted by stage1_runner`; re-run after strengthening, `M1` is 74 passed /
3 failed with the contract test red.

Operational rule: **mutation-test a check you add in the same commit as a fix, because the fix is the most likely thing
to hide it.** Had the first mutation table been reported, #104 would have merged carrying an assertion that passed while
the thing it guarded was broken -- the same failure as instance 5, one level up, in work written specifically to avoid
instance 5.

## Provenance of instance 7 and the refinement

Instance 7 and the consequence-1 refinement added by lane S1-RESID-CEILING on 2026-12-16. Every file:line above verified
against `origin/main` in this session (`noprog_watchdog.py:466`, `:469-472`, `:858`, `:924`, `:1263`, `:1526`, `:1536`;
`failfast_rules.py:55`; `gen_phys.py:12010`; `run_kit_kv.sh:60`). The M1 mutation numbers are EXTRACTED from the two
harness runs, both retained at `/home/ubuntu/.claude/jobs/7fb75b18/tmp/mut/`. No measured cancellation victim was found
for instance 7 and none is claimed. The heading count above was changed from six to seven by this lane; no other text of
instances 1-6 was altered.

## THE DESIGN REQUIREMENT THIS CLASS PRODUCES (COORD, 2026-12-16: adopted for every new gate)

**A GUARD THAT REFUSES WITH BOTH ARTEFACTS NAMED IS WORTH TEN THAT REFUSE WITH A CODE.**

A gate exists to compare two things.  When it refuses, it must say WHICH TWO and WHAT EACH WAS -- both paths, both
hashes, both values.  Every instance in this note is a guard that compared two things and then reported the mismatch
without naming them, or named the wrong one, and in each case the cost was not the defect but the hours spent looking
in the place the message pointed at.

Today's tally, measured, four against two:

REFUSED WITHOUT NAMING, OR NAMED THE WRONG HALF
  #95  odb_short_scan.py:1008/:1079 -- finds an open and EXITS 0 unless --fail-exit, which nothing in production
       passes.  Names nothing because it does not refuse at all: the caller reads a clean exit.
  #96  signoff.py:3004 macro_pin_landing open_on_suspect -- reports 0 suspects on units confirmed open, so it names a
       population it never examined.  "0 opens in 969 records" and "I looked at the wrong 969 records" render alike.
  #98  dsdv_rebuild_kit check() -- "stale_state": ["lec_async.runs"] blames the KIT for a name its own stripper left
       behind, naming the symptom and not the two definitions that disagree (STALE_TOP matches it; is_stale_top's
       len(parts)==1 clause means its children do not).
  #86  the first driver_reason predicate -- "DSDV_REBUILD REFUSE driver <path> md5 <md5>: stale, missing <marker>"
       names the DRIVER, which was correct, when the wrong thing was the checker's idea of how a shell guard is spelled.
       It named one artefact confidently and it was the innocent one.  Worst of the four, because it reads as proof.

NAMED BOTH THINGS THEY COMPARED
  kit_wave private-spec -- `plan /srv/.../plan_s81_trim_die.json unreadable on epyc7 for the provisional child-view
       rule (FileNotFoundError)`: names the file AND the host, fixed in one step.
  KIT_TOPOLOGY_BIND_STALE -- `bind /srv/.../source_s81_formG2g_nonsvc_1203_postbind_1203103800/_postbind/out does not
       match plan /srv/.../plan_s81_trim_die.json`.  THIS IS THE STRONGEST CASE FOR THE RULE: it said in one line what
       three hours of reading the plan's contents rows had not -- that the plan in hand was never this kit's geometry
       authority at all.  Two paths, one verb, and a day's wrong assumption ended.

So the requirement for anything new: print the two artefacts and their values at the point of refusal, not a code and
not a verdict.  A gate that cannot name both things it compared has not established that it compared them.

## INSTANCES 8 AND 9 (added after another lane took 7; both found by this lane's work with other lanes)

**8. A kit's plan path that resolves only on the host where it was BUILT (this lane, measured).**
`dsdv_slice_lepe_nh_mus_C__t1`'s `dsdv_rebuild_manifest.json` names the S81-DSDV-EXEC plandir path, which exists on
epyc14 where the kit was built, not on epyc8 where the kit now runs -- this lane moved it at 12:4x on 12-16 when epyc14
fell to 152 GB.  The field does not say whether `plan` means "where the plan was when I was built" or "where my plan
is", so after a host move the record reads as a broken reference when it is in fact a correct historical one.  Resolved
by hashing the named path ON epyc14: sha256 6688cc8d..., 293,313,007 bytes, matching the kit's own plan_sha256.  Same
fix as instance 6 and issue #119: label what the field means.  It also sharpens issue #105 -- once a path stops resolving, the
recorded SIZE is the only thing a later reader can still check against.

**9. A pad scan that renders "clean" and "I checked nothing" identically (S81-OVFSTOP-10, with their numbers).**
`odb_short_scan.py:452` gates the pad set on the environment -- `S.die_pads = die_pads_of(block) if
os.environ.get("OT_DIE_PADS") == "1" else None` -- and `:1042-43` substitutes an all-zero dict when `pads` is falsy, so
`pg_hits = 0` with `OT_DIE_PADS` unset is byte-for-byte what a genuinely clean scan prints.  THIS IS THE ONLY INSTANCE
OF THE NINE THAT CAN MANUFACTURE A PASS on a count-integrity check rather than merely misattribute a failure, which
makes it the most dangerous of the set even though it is the least dramatic.
ACCEPT ONLY ON THE TRIPLE: `pg_pads > 0` AND `shapes_checked > 0` AND `pg_hits == 0`.  Calibration from the counted
database, whose scan is non-vacuous: 93,342 PG sites / 93 tap pads / 47,967 M8 shapes checked -> 394 PG + 23 tap hits,
`truncated: false`, 137,103,432 shapes, 132,131/132,219 nets wired.  A post-rebuild record should carry pad and shape
counts of that order, not zeros.
This is the same shape as `certify_empty` in face_band.py, which refuses to print a zero it cannot stand behind: "no
congestion here" and "I looked nowhere" must not render identically.  Two tools, two lanes, one rule -- which is the
argument for making it a general requirement rather than a per-tool fix: **a zero must carry the size of what was
examined**, or it is not a measurement.

**10. A measurement of the WRONG THING passes every test of whether it measured SOMETHING (S81-DSDV-CHANLARGE + this lane, 12-16).**
face_band.py's default macro geometry is the S81 PLAN OF RECORD's u_xr at x 440.748.  A rebuilt dsdv kit inherits Nov-12
placement and has u_xr at x 449.388 -- one 8.64 um quantum away (measured on c1x_t6 by null-edit regeneration; c1x_t4
agrees with the plan, so it is per-unit).  Point the tool at such a kit and the band it reads is one quantum off the face
it means to measure.
WHY NOTHING CATCHES IT, in that lane's words, which generalise past their tool: **a band one quantum off the real face is
not empty.  It returns a plausible non-zero, so certify_empty, the gcell counts and the --die assertion all pass.  No
emptiness test can catch a geometry that is merely WRONG -- only naming the source can.**
That is a DISTINCT failure mode from instances 1-9.  Those are guards that disagree with their counterpart about a
definition.  This is a guard whose definition is right and whose INPUT is wrong, and every validity check it owns asks
"did I examine something?" rather than "did I examine the right thing".  A zero carrying the size of what was examined
(instance 9's rule) does not help: the sample size is healthy and the sample is of the wrong place.
THE REMEDY IS THE ONLY ONE AVAILABLE: name the source of every assumed input in the output, on every run, including the
runs where the assumption is correct -- those are the runs that teach people to trust the default.  Shipped as
`u_xr geometry: TOOL DEFAULT ... -- this is the S81 PLAN OF RECORD, NOT necessarily this kit` / `... SUPPLIED ... (caller
asserts this came from the kit's own macro_place.tcl)`, face_band b5e951a14beec303.
COROLLARY FOR EVERY MEASUREMENT TOOL ON THIS FLEET: a default that encodes geometry, a path, a threshold or a plan is a
silent assumption about the thing being measured.  Print which one was used and where it came from, or the tool cannot
distinguish a measurement from a coincidence.

**11. `ls $(find ...)` -- a waiter that reports a FALSE TERMINAL STATE when it finds nothing (this lane, 12-16, in a tool
written minutes after preaching the rule).**
Written to wait for the t4 null-edit regeneration to reach GRT, exiting on EITHER the output appearing OR the driver
vanishing -- the two-terminal-state design the CHANLARGE lane had just demonstrated, because a watcher that only greps
for success is silent through a crash.  The success test was:

    G=$(ssh HOST "ls \$(find DIR -name '5_1_grt.log' -o -name 'congestion*.rpt' | head -1)")
    if [ -n "$G" ]; then echo "DONE_GRT"; exit 0; fi

WHEN find MATCHES NOTHING the command substitution is empty, so the remote command collapses to a BARE `ls`, which lists
the remote HOME DIRECTORY and returns non-empty.  `$G` is then a directory listing, `[ -n "$G" ]` is true, and the
waiter announces DONE_GRT.  It did: it fired ONE MINUTE after being armed, on a run that was in its lint stage, and its
"evidence" was a listing of unrelated files (`wl1-base.log`, `wpf-gate`, `x`).  Had I not read the output, I would have
gone looking for a funnel signature in a kit that did not exist yet and reported its absence as a finding.
WHY IT BELONGS IN THIS NOTE: "nothing found" and "found it" RENDER IDENTICALLY, which is instance 9's rule (a zero must
carry the size of what was examined) arriving in a control-flow test instead of a measurement -- and instance 10's
(a measurement of the wrong thing passes every test of whether it measured something), since the listing was a real,
non-empty, truthful answer to a question nobody asked.
FIX: never `ls $(find ...)`.  Ask find for the path itself and test that string -- `find DIR \( -name A -o -name B \)
-print -quit` -- parenthesising the `-o` so the terms bind to the path, and letting an empty result be empty.  Verified
by running the corrected form against the live directory: no output, rc 1, which is the right answer for "not there
yet".
THE UNCOMFORTABLE PART: I wrote this while telling another lane that a watcher must distinguish its terminal states, and
the bug is that mine could not distinguish ITS OWN SUCCESS from nothing at all.  Knowing the class does not exempt the
tool you write next.

## THE MOST SEDUCTIVE MEMBER OF THE CLASS: A REAL NUMBER THAT ANSWERS A DIFFERENT QUESTION (added 2026-12-16 15:31 UTC)

Four instances from one day, put together because the pattern is more useful than any of them alone.  In each, a tool
returned a CORRECT, CHECKABLE, NON-EMPTY value, and the value answered a question nobody had asked.  None of them is a
bug.  Every one of them was about to be quoted as evidence.

1. **A verified sha256 for the wrong plan** (issue #119).  Six kits' manifests record `plan` and `plan_sha256` for
   plan_s81_trim_die.json -- verified, unchanged since 12-08, and SEALED FLEET-WIDE on the strength of that record.
   It is the TAP source.  The geometry descends from plan_s81_formG2g_nonsvc_1203.json, which no manifest names.
   A VERIFIED SHA ON THE WRONG FILE READS AS PROOF.
2. **A version floor that would have read as a disk floor.**  Hunting the rt promotion stall, `kit_wave.json`'s
   `min_rt` is `"6d2e187f0d65"`; the disk floor is `OT_RT_MIN_FREE_GB`.  Two different floors, one word.  I caught
   it ONLY because the value was obviously a sha rather than a number -- had it been an integer I would have reported it
   as the threshold, with a real setting quoted as evidence.
3. **A bare `ls` answering truthfully about the home directory** (instance 11).  `ls $(find ...)` collapses to `ls`
   when find matches nothing, returns a non-empty listing, and a waiter reported DONE_GRT citing `wl1-base.log` and
   `wpf-gate` as evidence of a GRT log.
4. **A utilisation figure that is not the fill measure** (12-16, the costliest).  Checking whether this lane's units
   were in t15's under-fill class, the flow log says `Design area 601433 um^2 34% utilization` -- reassuring against
   t15's fill of 0.019, and I was ONE STEP from reporting "not in the under-fill class".  auto_geom's actual fill for
   that unit is **0.0468**, and the placement FAILS.  Utilisation and fill are different measures; the log's number was
   true and irrelevant.

WHAT MAKES THIS FAMILY DIFFERENT FROM INSTANCES 1-9: there is no disagreement to detect.  The producer is right, the
consumer is right, the value is right, and the only wrong thing is the QUESTION the reader believes it answers.  No
emptiness check, no truncation check, no sha verification and no cross-tool comparison catches it, because every one of
those confirms the value rather than its referent.
THE ONLY DEFENCES THAT WORK, all cheap:
- Name the quantity's DEFINITION at the point of quotation, not its value alone ("fill, as auto_geom measures it"
  rather than "34% utilisation").
- When a number supports the story you are telling, check its definition BEFORE quoting it -- the convenient direction
  is where this family hides.  A quantity that agrees with the expectation gets checked less than one that contradicts
  it (S81-OVFSTOP-10's distillation, from a zero overflow on an 88.8%-empty die).
- Prefer the tool that OWNS the question over the log that happens to print a nearby number.  Running auto_geom took
  two minutes and overturned a conclusion I had built from a proxy.
