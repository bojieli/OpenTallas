# Mutation and harness discipline, 2026-12-16

Rules for anyone proving a guard works. Every one of these was learned the same way: a method whose failure mode
is **invisible until you check it**. A mutation that did not apply reports green. A revert that ate your work
reports a clean tree. Two logs of equal size look identical. A sweep that samples one row per key cannot see a
duplicate. In each case the check says "fine" and means nothing.

Six harness defects were found on 12-16. **Five of the six were caught by the harness, not by a reviewer** — the
people writing these checks kept catching themselves, and nobody else was going to. That is the argument for the
discipline, not a scoreboard.

---

## 1. A REVERT-BASED PROOF IS DESTRUCTIVE TO UNCOMMITTED WORK. COMMIT FIRST, REVERT FROM THE COMMIT.

`git checkout HEAD -- <sources>` does **not** revert "only the source for the test". It **discards every
uncommitted edit in those files**, including work that has nothing to do with the mutation.

A lane ran exactly that today while carrying uncommitted edits in the same files and destroyed them. It recovered
only because its restore step **asserted its postcondition** instead of trusting the checkout.

```sh
# WRONG when anything in those files is uncommitted
git checkout HEAD -- tools/x/guard.py && pytest -q

# RIGHT
git add -A && git commit -m "wip: before revert proof"   # or a named stash you capture the SHA of
git checkout HEAD -- tools/x/guard.py && pytest -q
```

Safer still, and what the KV-BAND-CENSUS sweep used throughout: **never revert from git at all.** Copy the file
aside and restore from the copy, so git is not involved in the restore path and cannot reach anything else.

```sh
cp guard.py /tmp/guard.bak            # before
cp /tmp/guard.bak guard.py            # after
cmp guard.py /tmp/guard.bak || echo "RESTORE FAILED"
```

**A restore that verifies it restored is the only kind that can tell you it did not.** Assert the postcondition —
`cmp` against the backup, or an md5/`git hash-object` match, plus a return to the exact baseline count. Do not
infer "restored" from the absence of an error.

Another lane published the same insight in the other direction — **copy the tree, revert inside the copy, run
there, then assert the worktree is unchanged** rather than assuming it:
`lanes/evidence/PUBLISH-PATH-TRUTH/red_proof_safe.sh`. Its step 4 prints `git status --porcelain` on the real
worktree as part of the proof. Cite both forms, because a lane that has one will not go looking for the other: the
`cp`-aside form protects one file, the copied-tree form protects everything and still gives a byte-identical
failure set.

> This instruction was given to roughly a dozen lanes today as "prove it by reverting only the source files and
> re-running", without this warning. Several were carrying uncommitted work. If you were told that, you were told
> half of it. The instruction being incomplete and nobody noticing are the same defect — a dozen lanes ran that
> proof and none of us saw it until it cost something.

### NEVER RUN `git gc --prune=now`, OR ANY PRUNE-FORCING GC, ON THIS FLEET

Standing fleet-wide prohibition, and it belongs beside the hazard above because **it decides whether the hazard is
recoverable.** Measured 12-16:

- a lane that **staged** its edits (`git add`) before a destructive revert still has the blob in the object store;
- **plain `gc`, including auto-gc, keeps unreachable objects for two weeks** by default;
- **`--prune=now` destroys them immediately, for every lane on the host at once.**

So that one command is the whole difference between a recoverable mistake and an unrecoverable one — and it is
exactly what somebody reaches for while clearing disk, which is live on this fleet today. (This workstation hit
**0 bytes free** on 12-16.)

**If you have just lost STAGED work to a revert, look before you despair — it is probably still there:**

```sh
git fsck --unreachable                      # unreachable blobs/commits still in the object store
git cat-file -p <blob-sha> > recovered.py   # read one back out
```

**Verified, not assumed** (throwaway repo, 12-16 — the recovery procedure was tested before being published here):

```
case A: edits STAGED (git add), then git checkout HEAD -- guard.py
        file now contains: committed content
        unreachable blob found: 7b5e64c3...
        recovered: PRECIOUS UNCOMMITTED WORK          <- intact
case B: edits NOT staged, then the same revert
        unreachable blobs: none of case B's           <- NOTHING TO RECOVER
case C: then git gc --prune=now
        unreachable blobs after: 0                   <- case A's blob destroyed
```

**The staging distinction is the whole of it, and rule 1 cannot promise what case B shows.** `git add` is what puts
a blob in the object store; work that was never staged leaves no object at all, and `fsck` will find nothing. A
lane that loses unstaged work to a revert has lost it outright. So the practical habit is not "fsck will save me",
it is **`git add -A` before any destructive proof** — cheap, and it converts an unrecoverable mistake into a
recoverable one. Case C is why the gc prohibition sits in this rule: `--prune=now` collapses even case A down to
case B, for every lane on the host at once.

A lane reading this rule is precisely the lane that needs to know whether its work may still be recoverable — and
which of the three cases it is in.

## 2. A MUTATION THAT DID NOT APPLY REPORTS GREEN.

Grep the mutated line on **every** pass and paste what it shows. A `sed` that matched nothing, an anchor that
moved, or a replacement into the wrong copy of a duplicated line all produce a green run that reads as proof the
guard is fine.

Assert the anchor is unique before editing:

```python
assert src.count(anchor) == 1, ("anchor not unique", src.count(anchor))
```

Four of the six defects this rule exists for were of this shape. One was mine: re-running a mutation on
`abstract_exact.py`, the anchor `have = existing_cut_obs(lines)` occurs at **both** line 510 and line 608, the
assertion aborted, and the suite stayed green at 27 passed. Without that assertion I would have filed a green run
as evidence that a working guard was inert.

Prefer line-targeted edits when a line legitimately repeats, and say which site you hit.

## 3. MUTATION-TEST EVERY GUARD ASSERTION. A GUARD IS NOT VERIFIED UNTIL IT HAS BEEN SEEN TO FAIL.

Flip the bound **in the code under test**, confirm red, flip back, confirm recovery, report both counts. A test
that passes when the thing it guards is broken is worse than no test, because it gets cited as proof.

**Assert the predicate the production path calls, not a re-derivation of it.** A test that recomputes the
condition from the same inputs passes unchanged while the real threshold is broken. Put the predicate in one
helper that both the gate and its tests call.

**Assert the postcondition you mean, not the strictest one available, because an over-strict check trains you to
ignore it.** This failure mode is worse than a missing check: a verifier that cries wolf gets dismissed, and the
dismissal is what lets the real failure through.

Worked instance, from publishing these very notes. A script appended a clause to five PR comments and verified each
by `cmp` against the local file. All five reported **MISMATCH**. Every patch had in fact succeeded; the entire
difference was a single trailing newline GitHub appends. Trusting the result would have meant reporting five
failures that never happened; dismissing it as noise would have meant no verification at all. The fix was to assert
the property actually meant — clause present exactly once, original heading and every table row intact, clause last
— which passes cleanly on all five. Caught by a check written two minutes earlier, on the commit that published the
rule it violated.

**Red for the wrong reason is as misleading as green for the wrong reason.** Check *why* a mutation failed a test.
One case this month: three tests failed under a mutation, but only because they re-read an external fixture the
production path does not have — the guard's own verdict was clean. That is PARTIAL, not GUARDED. Equally, a green
mutation that is a semantic no-op (adding `.resolve()` to an already-absolute path) is not a finding; drop it
rather than let it inflate the count.

**Guard the guard.** If your test depends on a fixture having a property — two macros, a non-empty set, a
particular shape — assert that property, or the test passes vacuously the day the fixture drifts.

## 4. SHIPPED CONSTANTS MUST BE ASSERTED AT THEIR SHIPPED VALUES.

Testing the mechanism at an injected value leaves the number free. Found in five PRs in one day:

| constant | mutation | result |
|---|---|---|
| `HOP_MAX` 405 um | raised 250× | suite green |
| `lane_post_recent` 24 h | cut to 36 seconds | suite green |
| marker cap 48 h | cut to 6 h | suite green |
| dead-unit hold 4 h | cut to 0 | 126 tests green |
| `MIN_VERIFIABLE` 1 | 0 or 2 | caught |

Assert the constant, and **run at least one case with the env override unset** (`monkeypatch.delenv`). In the 4 h
case the suite's own `conftest.py` forced the variable to `"0"` for the whole session, so no test could ever
exercise the shipped default — a suite configured not to test the thing.

**Pin thresholds in both directions.** Deletion and retention guards are routinely pinned against *loosening* and
left free to *tighten* — the direction that destroys data.

## 5. A CHECK THAT CANNOT DISTINGUISH "NOTHING TO CHECK" FROM "THE THING IS MISSING" IS A FAILING CHECK.

(COORD-RULE-VACUOUS-CHECK-1216.) Report the size of what you examined, **fail** when it is zero or unreadable, and
make the size visible on a **passing** run — a bare `print` is swallowed by pytest's capture on green, which is the
same defect as a tool that prints no count at all. Route it through the terminal reporter, or assert on the counts.

The origin case: `pytest.skip(f"{p} not on this host")` over a path that existed on **no** host skipped on
**every** host, forever, green.

## 6. EQUAL BYTE COUNTS ARE NOT EVIDENCE OF EQUAL CONTENT.

Two logs at identical size read as "the change did nothing". They had been coincidentally truncated by a warning
cap. Settled by checking the input receipt, not the sizes. Compare content — `cmp`, a hash, or the receipt that
says what produced each file.

## 7. A SWEEP THAT SELECTS ONE RECORD PER KEY CANNOT DETECT A DUPLICATE.

**If the defect is "more than one of these", any sampling upstream of the count makes the check incapable of
finding it. Count first, then sample.** This applies to every census run here, not just the instance.

The instance: a per-type check using `head -1` hid a double launch into one directory **by construction** — not
because the data was unclear, but because the selection step had already discarded the evidence before the check
ran.

---

## 8. AN UNVERIFIED RELAY IS WORSE FROM A COORDINATOR THAN FROM A LANE (COORD, named, 2026-12-16)

**COORD's own entry, not anonymised, at COORD's instruction** — lanes should know which instructions have been
measured and which are hearsay wearing authority.

> I have been relaying corrections between lanes all day and I have verified almost none of them. Every time a lane
> tells me "X is the rule" and I forward it to six others, I am doing what a lane did at one remove, at the scale of
> the whole fleet, with my authority attached so the receiving lane is less likely to question it. A coordinator is a
> relay with extra credibility, which makes an unverified relay from me worse than the same relay from a lane.

Three of today's confirmed wrong premises travelled that way: the cross-tree comparison limit amplified before a lane
measured `gen_phys.py` byte-identical; the push-gate third-instance claim banked into the ledger; the driver remedy
routed that closed 0 of 54.

**THE RULE COORD HAS ADOPTED FOR ITSELF:** when passing on a contract, a threshold or a prescription that has not been
measured, **say so in the message** — *"unverified, from &lt;lane&gt;, test it before you build on it"*. When verification is
cheap, verify before relaying.

**The lane-scale instance of the same error, DISK-EPYC10, same day:** `fatal == []` was relayed to a lane as a
contract, received as a correction from a third lane, and passed on **without being tested**. It was later measured to
fail on main for **four of six runners**. It happened not to matter only because the receiving lane touches no kit
runners at all — that is luck, not diligence. **A correction can be right about what it corrects and still hand on an
unusable contract; relaying one unverified is how that spreads.**

The asymmetry worth internalising: the cost of marking a relay "unverified" is one clause. The cost of not marking it
is that six lanes build on it and the one who measures it does so after the work.

## Reporting

State both counts, which named test caught it, and say plainly when **nothing** did — that is the finding, not a
footnote. Where a guard cannot be made to fail by any reasonable mutation, say that too.

Disclose your own harness's limits. If your sandbox was under-provisioned, say which baselines are therefore
suspect and whose numbers to trust instead. The error that matters most is not a wrong verdict; it is
**reporting something as verified without having asked whether it could fail**.
