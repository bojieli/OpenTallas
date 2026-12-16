# S1-FOREIGNGUARD-SCOPE — PR #106 pushed, NOT merged

**PR:** https://github.com/bojieli/OpenTallas/pull/106
**Branch:** `claude/s1-foreignguard-scope-1216` (cut from `origin/main`, tip `4d49da58091`)
**Files:** `tools/autopilot/stage1_fast.py`, `tools/autopilot/test_stage1_fast.py` (+225 / -23)
**Status:** pushed and reported. NOT merged, per lane rules. No running job touched, nothing stopped or restarted.

## 1. The defect

`STAGE1-FOREIGN-GUARD` refused a legitimate run at 2026-12-16 13:19 — kit
`/srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/t6rs_armB/gen/svc_hi_dsdv_svc_rs__t6_rs`,
step `5_1_grt`, lane `S81-SVC-HPWL-CLASS` (its post, section 8a).

The refused "kit code" was the lane's own `EVIDENCE_ONLY` **documentation marker**:
extensionless, kit root, mode 664, hand-written before launch. The matched line is prose
quoting the runner's `-e` forwarding list:

```
  (OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and
```

Receipt line, verbatim:

```json
{"at": "2026-12-16T13:19:10+0000", "step": "5_1_grt", "check": "refused",
 "foreign_guards": ["EVIDENCE_ONLY: (OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and"]}
```

**Verdict: TRUE POSITIVE for the rule as written, FALSE POSITIVE for its intent.**

## 2. Why it fired (confirmed read-only on the real kit, epyc14)

Not the writer condition matching the marker. `scan()`'s plain-text tier opens when **any**
reached code line in the kit writes a `.tcl/.sh/.py` at run time; that kit has several
(`s81_vpw_bank.tcl:22 set f [open /work/vpw_bank_clock.tcl w]`,
`landing_placement.tcl:1712 set out [open /work/p5_xo_inner_anchors.tcl w]`). With the tier
open, `_text_files` scanned **every plain-text file in the kit** that survived a *suffix
denylist*. `EVIDENCE_ONLY` has no suffix → scanned as live code → no shipped file of that
name → every `OT_S1` read "extra" → read as a hand-written fix script.

No kit code line mentions `EVIDENCE_ONLY` anywhere (zero hits across the kit's
`.tcl/.sh/.py/.mk/.sdc`). That is the discriminator the fix uses.

## 3. Scoping criterion — THE SCOPE RULE (stated in the source, argue with it there)

A kit file is in scope when, and only when:

1. a flow code suffix (`.tcl .sh .bash .py .mk .sdc`); or
2. `config.mk`, or a `/work/<path>` `config.mk` names (ORFS sources those whatever the suffix); or
3. first two bytes `#!`; or
4. **an execute bit set on it, and it is text** (NEW — strengthens the guard); or
5. *(generated-code tier only)* **a reached code line NAMES it**, so a writer or
   `eval [read …]` can turn its text into code. Full-line comments are not code lines.

Everything else is out of scope **whatever token it carries**: documentation, markers,
receipts, JSON records, logs, reports, netlists, LEF/DEF/libs. `TEXT_SKIP_SUFFIXES` stays as
a *second* filter (the flow names its own logs constantly), not as the scope rule.

Rule 4 is a strengthening: before this, an extensionless `chmod +x` fix script with no
shebang was out of tier-1 scope. Rule 5 is the narrowing that kills the false positive.

## 4. VACUOUS-CHECK RULE

* **Zero executable sources now REFUSES (rc 3).** On `origin/main` such a kit returned rc 0
  and launched — it could not tell "no foreign guard" from "never scanned".
* **`check` reports the size of what it examined, PER INPUT** — `file, scope, live, bytes,
  code_lines, ot_s1_reads` — on stdout and in the kit's `stage1_fast.jsonl` under `scanned`.
  `scan()`'s 2-tuple return is unchanged (`sizes` is an optional out-parameter), so
  `stage1_resume` / `kit_resume` are untouched.

## 5. Before / after of the reproduced failure

Rebuilt from the receipt's verbatim line (`/tmp/fgrepro/make_kit.py`).

**BEFORE (`origin/main`)** — identical to the live finding, character for character:

```
$ python3 -I stage1_fast.py check /tmp/fgrepro/kit
STAGE1-FAST FOREIGN GUARD EVIDENCE_ONLY: (OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and
rc=3          -> FAIL_PREFLOOR STAGE1-FOREIGN-GUARD, exit 10, kit not launched
```

**AFTER (this branch)**:

```
$ python3 -I stage1_fast.py check /tmp/fgrepro/kit
STAGE1-FAST SCANNED chain.tcl   scope=source live=1 bytes=31 code_lines=1 ot_s1_reads=0
STAGE1-FAST SCANNED config.mk   scope=source live=1 bytes=93 code_lines=2 ot_s1_reads=0
STAGE1-FAST SCANNED gen_view.py scope=source live=1 bytes=59 code_lines=1 ot_s1_reads=0
STAGE1-FAST SCANNED 3 input(s), 4 code line(s), 183 byte(s)
rc=0          -> launches
```

The same guard text moved into the `.tcl` the flow `source`s **still refuses**: exit 10 and
`FAIL_PREFLOOR` on disk, through the real `LAUNCH_CHECK`.

## 6. Test counts (revert only the source file, keep the tests)

| | result |
|---|---|
| this branch | **188 passed** |
| `origin/main` source + these tests | **16 failed, 172 passed** |

The 16 are exactly the new tests (6 behavioural + a 10-case criterion table). All 172
pre-existing tests pass on both sides. Every assertion calls the real predicate on real
emitted files — no fixture stands in for a generator, no single-spelling grep.
(`test_stage1_resume.py::test_launch_queues_the_new_client_then_stops_the_old_unit` fails in
this sandbox on `origin/main` too — sparse-checkout `ot-run` path artefact, pre-existing.)

## 7. Pushed-branch verification (not just local)

```
$ git archive origin/claude/s1-foreignguard-scope-1216 -- tools/autopilot/stage1_fast.py | tar -xO | wc -c
67480
   THE SCOPE RULE       8 hits
   def executable_source 1
   def code_names        1
   NO EXECUTABLE KIT SOURCE 1
   def test_fgs_         7 (in the pushed test file)
   byte-identical to the working tree; diff vs origin/main from pushed objects: +225 / -23
```

## 8. Reach

**A merge does NOT reach running jobs.** The live tool tree is an rt snapshot re-cut about
every nine minutes, `rt/current` is not what a running job executes, and a job pins its
snapshot via `OT_TOOLSTALE_RT` for its whole life. This fix reaches a run only when that
run's pinned snapshot carries it. Kits already holding a `FAIL_PREFLOOR
STAGE1-FOREIGN-GUARD` from a prose marker still need a relaunch on a snapshot carrying this
commit (or `OT_S1_FOREIGN_OK=1`, on the record).

---

## 9. Overlap assessment with `claude/stage1-mandatory-step-guard-1215` (COORD request, read-only)

**Verdict: #106 sits ALONGSIDE it. Neither supersedes nor conflicts. No rebase needed. Merging #106 loses nothing.**

Checked without touching that branch or that checkout:

* `git log origin/main..HEAD` in `review-pr3` is **EMPTY**. All five "stage1_fast: … review round"
  commits are **already in `origin/main`** (`a6dea6fb2cf` is an ancestor of it). Main's 1056-line
  `stage1_fast.py` already contains the mandatory-step guard work; the branch's copy is 434 lines.
* `tools/autopilot/stage1_fast.py`, `tools/autopilot/test_stage1_fast.py` and
  `tools/die_plan/clk_rebal_adapt.py` in that working tree are **byte-identical to its HEAD** —
  compared blob bytes with `cmp`, not just `git diff`. No filter applies to those paths
  (`git check-attr -a` empty; only LFS filters are configured and nothing selects them).
  **There is no uncommitted `stage1_fast.py` work at risk.**
* The `MM` in `git status` is the **index**, not the working tree: the index holds an *older*
  staged revert while the working tree sits back at HEAD, so `git diff HEAD` is correctly empty
  for those files.
* The only genuinely uncommitted work in that checkout is
  `physical/common_flow/failfast_rules.py` (+34/-7) and `tools/die_plan/test_cong_class.py` (+96).
  **#106 touches neither.**

**Separate hazard for whoever owns that shared checkout, not caused by #106:** its index holds a
400-line `stage1_fast.py` against a 434-line HEAD — an older state of the foreign-guard logic (no
`SAYS`, no wrapped-condition joining, no `_skip_body`). A bare `git commit` there would commit that
regression.

## 10. Blast radius (COORD request): read-only census, 8 hosts + local

Every `FAIL_PREFLOOR` under `/srv/opentallas-scratch{,2,3}` on intel2, intel3, epyc7, epyc8, epyc9,
epyc10, epyc13, epyc14 and this workstation, grepped for `STAGE1-FOREIGN-GUARD`; each kit's
`stage1_fast.jsonl` `foreign_guards` entry classified against the new scope rule by `stat` + first
bytes. **Nothing was written.** `check` was deliberately NOT run on live kits — it appends to their
`STAGE1_ADVISORY.log` and `stage1_fast.jsonl`.

**1,182 FAIL_PREFLOOR files examined -> 5 carry STAGE1-FOREIGN-GUARD -> exactly 1 real kit.**

| host | FAIL_PREFLOOR | with STAGE1-FOREIGN-GUARD |
|---|---|---|
| epyc8 (outgoing-giraffe) | 630 | 0 |
| epyc10 (civil-redfish) | 394 | 4 — all pytest temp kits under `.push-tmp/ot-full-suite-ygovvruy/` |
| intel2 (tolerant-swine) | 101 | 0 |
| epyc7 (loved-redfish) | 29 | 0 |
| epyc13 (mighty-parakeet) | 13 | 0 |
| epyc9 (renewed-glider) | 9 | 0 |
| intel3 (helped-puma) | 3 | 0 |
| epyc14 (exact-sole) | 3 | **1** |
| local (ubuntu) | 0 | 0 |

**The one real kit, by unit:**

```
unit  svc_hi_dsdv_svc_rs__t6_rs   host epyc14   FAIL_PREFLOOR 2026-12-16T13:19
file  EVIDENCE_ONLY               class OUT-no-suffix-not-exec   named-by-any-kit-code: NO
kit   /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/t6rs_armB/gen/svc_hi_dsdv_svc_rs__t6_rs
```

**Relaunch size: 1 unit.** And that lane has already rewritten its marker and says the original prose
is not worth a relaunch, so the practical relaunch obligation may be **zero** — confirm with
S81-SVC-HPWL-CLASS before scheduling anything.

The 4 on epyc10 are a CI suite's own temp kits, not fleet work. Usefully, the two that carry a receipt
name `channel_reseat_a.tcl`, which the classifier puts at `SOURCE-suffix`: **the suite's deliberate
foreign-guard positives are still in scope and would still be refused.** That is an independent check
that the fix did not blunt the guard.

**Independent cross-check (second read-only pass, now complete).** Counting from the other side —
kits that carry a `stage1_fast.jsonl` receipt at all, and how many of those ever recorded
`"check": "refused"` — gives **84 receipts fleet-wide, 5 ever refused**, with the same 4-CI-temp /
1-real split (epyc10 46/4, epyc7 18/0, epyc13 9/0, epyc8 6/0, epyc14 5/1, intel2 0/0, intel3 0/0,
epyc9 0/0). Two independent passes agree at 5. Excluding epyc10's CI temp tree: **38 real kits have
ever run this guard, and exactly 1 was ever refused — this false positive.**

**Scoping caveat, accepted from review:** this measures the **FIXED** class — files that already
tripped and are now out of scope. It is the bug's blast radius and the size of the relaunch. It is
**not** the size of the residual class in section 11; that class is populated by *newly authored*
documentation, and the marker that caused this was written by hand the same afternoon, so a census
over existing kits is a lower bound on forward risk rather than a measure of it.

**Because the census closed at one real kit, the regression test in #106 is built from the entire
known population of the bug.**

## 11. Known residual, confirmed in review, deliberately NOT fixed in #106

Rule 5 narrowed the population of text files the guard can fire on; it did not remove the class. The
content test is still a bare-token match (`OT_S1_TOKEN`, with `OT_S1_SET` subtracting only the setting
forms), with **no positive requirement that the occurrence look like a READ** — which is how the
marker qualified. A documentation file that *is* named by some code token, has no record/data suffix,
and mentions `OT_S1` in prose would still trip. `code_names()` is deliberately generous within a code
line, so extensionless kit files whose names collide with ordinary identifiers (`stage`, `flow_tag`,
`CELL_WAIVER`, `do_not_promote`, `do_not_count`) are in scope today, though none carries the token.

The mitigation is to require a positive read form **in the text tier only**, keeping the generous
bare-token match in tier 1 where the file is real flow code. It is not in #106 on purpose:

* a sigil/container allowlist **misses genuine bare-token reads** the current rule catches —
  `array names ::env OT_S1` and `ot_getenv OT_S1 ""` are both in the tool's calibrated spelling table;
* punctuation adjacency does not separate code from prose either — a marker spelled
  `(OT_S1, OT_FLOW_TAG, …` puts `(` immediately before the token;
* so the test must key on attachment to an env **access**, not a sigil or a neighbouring character;
* a miss here is a **false negative**: a step silently skipping itself, the dangerous direction;
* the current rule was calibrated on 1,200 real kits across four hosts. A read-form allowlist deserves
  the same calibration **in its own change**.

Recommend a follow-up lane for it, with its own calibration run.
