# PUBLISH-PATH-TRUTH -- 2026-12-16

## HEADLINE: NO PUBLISHED COUNT WAS EVER WRONG. The defect is real, latent, and loaded.

**(2) first, because it is the question that matters.** I looked for evidence that a tally or
publish ever ran outside intel2 and found a decisive negative, by contract and not by snapshot.

`stage1_tally.write()` opens `<coord>/lanes/.tally.lock` with mode `"w"` *before* anything else can
fail -- before `count_inputs.commit`, before the cache is read, before any row is computed. Any
entry into `write()` on any host therefore leaves a `.tally.lock` behind, even for a run that
crashed one line later.

EXTRACTED, all 9 hosts probed: `~/coord/lanes/.tally.lock` exists **only on intel2**
(0 bytes, 2026-12-16 05:18:42). Likewise `.tally.scan`, `.tally.last`, `PUBLISHED-COUNT.txt`,
`STAGE1-SUMMARY.txt`, `STAGE1-TALLY.tsv`, `COUNT-CHANGES.tsv`, `ROUTED-TIER-RATE.tsv` and the other
15 outputs: intel2 only. **`stage1_tally.write()` has never been entered on epyc7, epyc8, epyc9,
epyc10, epyc13, epyc14, intel3 or the hub/rtx-pro box with `--coord` resolving to `~/coord`.**

Live published count (EXTRACTED, read-only):
```
run 1216051843-1e63dbce written 2026-12-16 05:18; counter scan 2026-12-16 05:12
inputs: ... COUNT-DO-NOT-COUNT.tsv=fe925aaa175a ...
TOOLS (written by): release 5bedadaebd82; stage1_tally.py e5099be8384a3b27
```
`fe925aaa175a` is sha256[:12] of intel2's live **1047-row** hold list. The stale hub copy hashes
`6cec00e8d5a2`; a missing one records the literal string `absent`. Neither marker appears in the
live header, and the tool named is the release, not a patched copy. The published number was
produced against the full hold list.

One near-miss worth naming: **epyc8 `~/coord/lanes/STAGE1-TALLY.tsv`** exists (192581 B, 1080 rows,
md5 791d60c26391bdd9b5d08743ab1d6225, mtime 2026-12-10 02:39:58) and is the only file in that
directory. It is a **copy, not a publish**: its own header stamps `# 2026-12-09 18:05`, 8h41m
before its mtime; intel2's tracked `STAGE1-SERIES.tsv` line 75 is `2026-12-09 18:05` (that run
happened on intel2); and there is no `.tally.lock` beside it. Someone scp'd a tally to epyc8 for
reference. It is not a second published number -- but it is a stray OUTPUT in a default-resolved
path, which is exactly the shape the fix must close.

## (1) FULL CENSUS OF THE PUBLISH PATH -- 9 hosts x 84 paths, read-only

Host aliases (EXTRACTED): epyc7=loved-redfish epyc8=outgoing-giraffe epyc9=renewed-glider
epyc10=civil-redfish epyc13=mighty-parakeet epyc14=exact-sole intel2=tolerant-swine
intel3=helped-puma hub/rtx-pro=`ubuntu` (RTX PRO 6000, 155.103.252.95).

### How each path is resolved (EXTRACTED from source)

| What | Resolution | Host-dependent? |
|---|---|---|
| 41 count ledgers (`count_inputs.INPUTS`) | `Path(coord)/"lanes"/NAME` | YES |
| 11 publish-hash inputs (`PUBLISH_INPUTS`) | `Path(lanes)/NAME` | YES |
| `TYPE-STATUS`, `CLASS-OWNERS`, `RECORD-PICK-LEGACY`, all `tally_marks` tables | `Path(coord)/"lanes"/NAME` | YES |
| **all 18 outputs** incl. `PUBLISHED-COUNT.txt` | `Path(coord)/"lanes"/NAME` | YES |
| `--coord` | `argparse` default `Path.home()/"coord"` (usage line says `--coord ~/coord`) | YES |
| counter cache | `--cache` default `Path.home()/".local/state/fleet-viz/release_tree_plan_cache.json"` | YES |
| archive index (`routed_tier`) | `--index` default same dir | YES |
| exported records | `Path(coord)/"signed-store"/"records"/<rid[:2]>/<rid>.json.gz` | YES |
| wave alias credit | `Path(coord)/"autopilot"/kit_wave{,_state}.json` | YES |
| `count_hourly.py` | `COUNT_COORD` / `COUNT_CACHE` / `COUNT_STATE` env, **default still `~/coord`** | YES |

Not one of them is an absolute path. Every single one is `$HOME`-relative.

### What `~/coord` resolves to, per host (EXTRACTED)

| host | `~/coord` | `~/coord/lanes` | `/srv/.../hub-coord` | `rt/current` |
|---|---|---|---|---|
| intel2 | **SYMLINK -> /srv/opentallas-scratch2/claude/hub-coord** | DIR, 1830 entries | DIR (only host) | -> rt/5bedadaebd82 |
| hub/rtx-pro | **REAL DIR**, 395 entries | DIR, **1032 entries** | **MISSING** | **MISSING** |
| epyc7 | REAL DIR, 1 entry | **MISSING** | MISSING | -> 5bedadaebd82 |
| epyc8 | REAL DIR, 2 entries | DIR, 1 entry | MISSING | -> 5bedadaebd82 |
| epyc9 | REAL DIR, 2 entries | DIR, 4 entries | MISSING | -> 5bedadaebd82 |
| epyc10 | REAL DIR, 2 entries | DIR, 1 entry (handoff/) | MISSING | -> 5bedadaebd82 |
| epyc13 | REAL DIR, 1 entry | **MISSING** | MISSING | -> 5bedadaebd82 |
| epyc14 | REAL DIR, 1 entry | DIR, 1 entry (evidence/) | MISSING | -> 5bedadaebd82 |
| intel3 | **MISSING** | MISSING | MISSING | -> 5bedadaebd82 |

**`/srv/opentallas-scratch2/claude/hub-coord` is NOT a shared mount. It exists on intel2 and
nowhere else.** An absolute-path default is therefore correct only on intel2; on every other host
the right behaviour is to refuse, not to guess.

### The hold list, per host (the measured defect, re-verified)

| host | exists | rows | md5 | sha12 (what `inputs:` would print) | CFG7-CLOCK-OPEN | mtime |
|---|---|---|---|---|---|---|
| intel2 | FILE | **1047** | 311859f914f1f12fe1579d71845e4055 | fe925aaa175a | **105** | 2026-12-15 22:51 |
| hub/rtx-pro | FILE | **28** | 216a2cc28ccf902dc6c2fe72c7c8820d | **6cec00e8d5a2** | **0** | **2026-11-11 05:44** |
| epyc7/8/9/10/13/14, intel3 | **MISSING** | - | - | **`absent`** | - | - |

### Ledger coverage, per host

intel2 holds 52 of the 56 probed ledgers (4 genuinely absent there too and treated as empty:
`PWR-PRECHECK.tsv`, `S81-DRC-SWEEP-RESULTS.tsv`, `S81-SIGNED-DB-GONE-30.tsv`,
`DIE-KEEPOUT-VIOLATED.tsv` -- each a finding in its own right, see "missing is not blank" below).

The **hub/rtx-pro box holds exactly 2 of 56**, and that is the loaded gun:

| hub ledger | rows | mtime | intel2 rows |
|---|---|---|---|
| COUNT-DO-NOT-COUNT.tsv | 28 | 2026-11-11 05:44 | 1047 |
| COUNT-REVOKED.tsv | 155 | 2026-11-09 01:13 | 198 |
| *other 54* | MISSING | - | 2-2013 |

epyc7/9/10/13/14 and intel3 hold **0 of 56**. epyc8 holds 0 inputs and 1 stray output.

### Caches and record store (EXTRACTED)

| label | intel2 | hub/rtx-pro | other 7 |
|---|---|---|---|
| `release_tree_plan_cache.json` | 86341053 B, sha12 **1ebc1f12a4ee**, 2026-12-16 05:17 | **85605893 B, sha12 8cc56c0295e1, 2026-12-16 05:00** | MISSING |
| `agidock_archive_index.json` | 25325328 B, 43cdd351bc04, 05:20 | **MISSING** | MISSING |
| `signed-store/records/` | DIR, 256 shards | **DIR, 256 shards** (2026-11-12) | MISSING |
| `autopilot/kit_wave.json` | 78417 rows, 2026-12-16 01:08 | **50299 rows, 2026-11-13** | MISSING |
| `autopilot/kit_wave_state.json` | 360764 rows, 2026-12-16 05:33 | **361236 rows, 2026-11-09** | MISSING |

`1ebc1f12a4ee` is the `counter-cache=` value in the live header, so intel2's cache is the one that
published. The hub's cache is **fresh today (05:00) and a different file** -- the counter scan runs
on the hub too. That is what makes the hub, not the epycs, the dangerous host: a tally there finds a
plausible-looking 85 MB cache from this morning, a 256-shard record store, a kit_wave pair, and a
five-week-old 28-row hold list, and nothing in the tool objects.

### Size of what I examined
9 hosts x 84 probed paths = 756 probe rows (`host x label x kind x bytes x rows x md5 x sha12 x
mtime`). Source read in full: `stage1_tally.py` 863 lines, `routed_tier.py` 908, `tally_marks.py`
725, `count_inputs.py` 47, plus `count_hourly.py` path block. Forensics: 356 tracked
`STAGE1-TALLY.tsv` commits md5-scanned on intel2, `STAGE1-SERIES.tsv` 681 rows,
`COUNT-CHANGES.tsv` 1611 rows, live `PUBLISHED-COUNT.txt` 30 lines.

## Findings beyond the one I was given

**F1 -- OUTPUTS are host-dependent too, and that is the worse half.** All 18 publish outputs,
`PUBLISHED-COUNT.txt` included, resolve under `Path(coord)/"lanes"`. A stray copy run on intel2
reads the live ledgers and **overwrites the live published count**; run anywhere else it writes a
private number that looks authoritative. epyc8 already demonstrates a stray output in that path.

**F2 -- three stray tool copies live inside coord on intel2**, where `--coord` default resolves to
the live hub, so each one can publish over the live count with months-old tool code:
```
7fa8a9b2a63bf7a3 2026-12-08 13:19 coord/tools/count-unified-1206/tools/autopilot/stage1_tally.py
e2fdb9cc819b70c5 2026-12-06 22:17 coord/tools/tier-stage2-1206/tools/autopilot/stage1_tally.py
082d97c3f8b0f2a5 2026-12-14 01:20 coord/tools-patched/089f41bea057-outline1214/.../stage1_tally.py
```
plus 133 rt releases. Live release is `e5099be8384a3b27`; none of the three match it.

**F3 -- the patched-copy drift check is silently disabled on the hub.** `_patched_copy_drift`
resolves `rt/current` (env `OT_RT_CURRENT`, else `/srv/opentallas-scratch2/claude/rt/current`) and
returns `""` on `OSError`, commented "missing in a dev/test sandbox is normal, not an error".
`rt/current` is **MISSING on the hub/rtx-pro box** (present on all 8 build hosts). So on the one
host with a stale ledger and a fresh cache, the guard that would flag a stale tool cannot
distinguish "no drift" from "cannot check" -- a failing check by the lane's own rule.

**F4 -- "missing is not blank" is wired into the tool.** `tally_marks.py` docstring: *"All inputs
are optional tables under `<coord>`; a missing one marks nothing."* `input_hashes` records a missing
input as the string `absent` and publishes anyway. `held_note` swallows `OSError` on the hold list
and returns `""`. `write()` prints "alias credit skipped" on missing wave files and keeps going.
Every one of these turns an absent ledger into a silently smaller, more favourable count.

**F5 -- `routed_tier.py --rate-row` is a second publish entry point** (it calls
`stage1_tally.write(items, a.cache, a.coord, a.rate_row)`), with the same `--coord` default and the
same `~/.local/state/fleet-viz` cache/index defaults. Any fix that covers only `stage1_tally`'s
`main()` leaves this door open.

**F6 -- `count_hourly.py` already has the env convention to reuse**: `COUNT_COORD`, `COUNT_CACHE`,
`COUNT_STATE`, `COUNT_COMMIT`, `COUNT_LEDGER` -- but its defaults are `~/coord` and `$HOME/.local`
too, so it carries the same defect. The fix should adopt `COUNT_COORD` rather than invent a name.

## (3)/(4) THE FIX -- the tool IS in the repo, so this is a PR, not a hub patch

`origin/main:tools/autopilot/stage1_tally.py` hashes **e5099be8384a3b27**, byte-identical to
`rt/current/tools/autopilot/stage1_tally.py` and to the `TOOLS (written by)` line of the live
published count. The repo is the source of truth for the live tool; no in-place hub patch is needed
or wanted. Same for `routed_tier.py` (1588cb31c735239a) and `tally_marks.py` (0a5d2a7aa4e21b3d).

Shape, adopting agent a22811fbdf84e79a4's method from today's gap_audit fix plus the correction my
census forced on it (`.resolve()` cannot tell a stale real `~/coord` from the hub symlink, so
defaulting through `~/coord` is not safe on this fleet):
1. one resolver, precedence **explicit flag > `COUNT_COORD` env > absolute hub default**, with
   argparse `default=None` so an unpassed `--coord` never beats the env;
2. default the **absolute** `/srv/opentallas-scratch2/claude/hub-coord`, not `~/coord`;
3. **refuse, loudly, naming the path**, when the resolved directory is not the hub and no env
   override was given -- failing closed, on every host but intel2;
4. a plausibility floor: a `COUNT-DO-NOT-COUNT.tsv` with 28 rows where 1047 is current **stops the
   run**; a required ledger that is missing stops the run. No number is produced;
5. **outputs covered as well as inputs**, so a stray copy can neither publish privately nor
   republish over the live count;
6. `routed_tier.py --rate-row` resolved through the same helper.

Proof pattern: stray-copy sentinel (copy the tool to /tmp, plant a sentinel ledger row, show
pre-patch reads the stray and patched reads the hub, with a positive live row count, and the env
hatch still redirecting); contract-level unit tests parametrized over every input and output path;
every guard mutation-tested with red/green counts reported; and md5 of the live
`PUBLISHED-COUNT.txt` and `COUNT-DO-NOT-COUNT.tsv` captured before and after to prove nothing live
was touched.

Read-only throughout. No tally run, no ledger written, no process stopped or restarted.
PR to follow; I will not merge it.

---

## (3) THE FIX IS LANDED AS A PR -- PR #110, branch `claude/publish-path-hub-truth-1216`

https://github.com/bojieli/OpenTallas/pull/110 -- commit b84a71b63d7, 8 files, +524/-38. NOT MERGED.

### (4) answered: the tool IS in the repo, so no in-place hub patch is needed

`origin/main:tools/autopilot/stage1_tally.py` hashes `e5099be8384a3b27`, byte-identical to
`rt/current/tools/autopilot/stage1_tally.py` and to the `TOOLS (written by)` line of the live
published count. Same for `routed_tier.py` (`1588cb31c735239a`) and `tally_marks.py`
(`0a5d2a7aa4e21b3d`). The repo is the source of truth for the live tool and `rt/current` is synced
from it hourly (`rt-hourly.log`), so this is a reviewed PR and nothing else. No backup patch, no
in-place edit, no question to put to you on that point.

### What landed

New `tools/autopilot/hub_coord.py` (184 lines) -- one resolver and two fail-closed gates, used by
`stage1_tally.py`, `routed_tier.py` and `short_scan_backfill.py` (that third one writes
`lanes/SHORT-SCAN.tsv`, a count input, and had the same `--coord` default).

* **flag > `COUNT_COORD` env > the ABSOLUTE hub path**, every `--coord` argparse default now `None`.
  A flag whose default is a path silently outranks the env and nobody notices.
* **Default absolute, never `~/coord`.** This is the correction my census forced on the gap_audit fix
  landed earlier today: `.resolve()` follows intel2's symlink to the real hub but cannot tell a stale
  real directory from the hub, so a resolver defaulting through `~/coord` reports success while
  reading the stale local copy. Fed back to that lane; it is adopting the same correction.
* **Refuses, loudly, naming the path** when the resolved tree is not the hub and nothing asked for
  another. `/srv/opentallas-scratch2/claude/hub-coord` exists on intel2 and nowhere else, so refusing
  on the other eight hosts is the correct behaviour.
* **Outputs covered as well as inputs** -- all 18, `PUBLISHED-COUNT.txt` included, through
  `hub_coord.lanes()`. A stray copy can now neither publish privately nor republish over the live
  count. `routed_tier --rate-row` calls `write()` directly, so the gates sit in `write()`, not only
  in `main()`, and its catch-all `except Exception` no longer swallows a refusal as "skipped".
* **Gate A: a missing required ledger stops the run**, first run and every run after. Nine ledgers,
  all of which can only remove credit or pick a record. `PWR-PRECHECK.tsv`,
  `S81-DRC-SWEEP-RESULTS.tsv`, `S81-SIGNED-DB-GONE-30.tsv` and `DIE-KEEPOUT-VIOLATED.tsv` are
  deliberately excluded: genuinely absent on the live hub, correctly empty there.
* **Gate B: a collapsed ledger stops the run.** Row counts recorded in
  `lanes/.count-ledger-rows.json` after each successful publish; a later run refuses when a required
  ledger loses more than half its rows. 28 where 1047 is current is a 97% collapse. With no record
  there is genuinely nothing to compare and that is REPORTED, not passed over -- gate A already
  refused the dangerous case. `COUNT_LEDGER_FLOOR=0` relaxes the shrink floor for a dry run and
  nothing else: an absent ledger still refuses.

### Proof, as asked

* **Red by reverting only source**: tests + `hub_coord.py` kept, the two tool sources checked out
  from `origin/main` -> **6 failed, 25 passed**, every failure a tool-source contract test. Restored
  -> **34 passed**. Said plainly: against `origin/main` alone the suite cannot run at all (no such
  module), so the source-revert above is the meaningful red, not a bare "new file" red.
* **Every guard mutation-tested** (12 mutations, table in the PR thread). Three showed green on the
  first pass and I report that rather than hide it: M5 and M7's replacement strings did not match the
  source (one threw a `SyntaxError` into the driver), and M4 was a true equivalent mutant. All three
  were fixed -- anchors now assert before replacing, and `test_refuses_absent_tree` was tightened so
  M4 is detectable. A mutation driver whose replacement silently fails to match reports a green guard
  as green, which is the same class of bug as the thing being guarded.
* **Stray-copy sentinel at runtime**: pre-patch reads the stray ledger (`rows=1`, `sentinel=1`) and
  the env var does nothing; patched reads the hub (`rows=1047`, `cfg7_clock_open=105`, `sentinel=0`)
  and `COUNT_COORD` still redirects. Positive counts, not merely an absent sentinel.
* **261 tests pass** across all 11 suites that touch the publish path.
* **Nothing live touched**: md5 of `PUBLISHED-COUNT.txt`, `COUNT-DO-NOT-COUNT.tsv`,
  `STAGE1-TALLY.tsv`, `STAGE1-SUMMARY.txt` and `.tally.scan` on intel2 identical at 13:44:26Z (before
  any work) and 14:05:38Z (after the push). Read-only throughout; no tally run, no ledger written, no
  process stopped or restarted. Live run id unchanged by me: `1216054100-5dc80917`.

### THREE THINGS FOR YOU, COORD

1. **Gate B's first publish after this lands reports "no record yet, nothing to compare" and
   proceeds** -- it does not block. Gate A is in force immediately. If you want Gate B armed from the
   first run instead, say so and I will seed `lanes/.count-ledger-rows.json` from the current row
   counts under your approval -- I have not written it, since it lives beside the live ledgers.
2. **This makes a publish REFUSE where it previously produced a number.** That is the intent and you
   asked for it, but it changes behaviour on the live hourly path (`count_hourly.py` at :05 ->
   `routed_tier --rate-row` -> `stage1_tally.write`). Worth your read before merge. I will not merge.
3. **Three stray copies of the counting tools live inside `coord/` on intel2**, where the old
   `--coord` default resolved straight to the live hub, so any of them could republish the live count
   with months-old tool code (`count-unified-1206` 12-08, `tier-stage2-1206` 12-06,
   `tools-patched/089f41bea057-outline1214` 12-14; live release is `e5099be8384a3b27`, none match).
   This PR stops them reading a stray ledger, but it does not stop a stale TOOL from publishing.
   `_patched_copy_drift` was meant to flag that and is **silently disabled on the hub/rtx-pro box**,
   where `rt/current` does not exist and the check returns `""` for "cannot check" -- a failing check
   by the rule this lane was given. Say the word and I will open that as its own lane rather than
   widen this PR.

### One observation, not a claim

`STAGE1-SERIES.tsv` shows a systematic hourly flap between 2026-12-15 03:11 and ~10:10: the `:05`
publish reported routed 794 and the `:10` publish 760-768, alternating, with the gap growing 26 -> 34
(the live header's unscanned S81 count is 34). It stopped; today's four publishes per hour
(:05, :10, :18, :40) agree. Two publishers writing the same output hourly are serialised by the lock
but are not reconciled by it. Flagging it because it sits in this lane's territory; I have not
characterised it and it is not the defect I was given.

---

## COORD 12-16 three decisions -- all three actioned

### DECISION 1: GATE B ARMED FROM RUN 1 -- DONE, seeded from a live re-read

Seeded on intel2 at **2026-12-16 06:11:27 PST**. Your condition met exactly: the counts were taken by
a **live re-read at seed time**, not transcribed from my report, and they were taken by
`hub_coord.record_rows()` -- the same function the gate itself uses -- so the seed is consistent with
the check by construction rather than by my arithmetic. I staged `hub_coord.py` in `~/.ppt-seed` on
intel2 (outside `coord/`, so it is not a new stray copy) and verified its sha256[:16] `77849b554d6666b5`
matches the repo file byte for byte before running it.

SEEDED VALUES (EXTRACTED at seed time):

| ledger | rows | | ledger | rows |
|---|---|---|---|---|
| COUNT-DO-NOT-COUNT.tsv | **1047** | | DIE-OBLIGATION.tsv | 367 |
| COUNT-REVOKED.tsv | 198 | | RECORD-PICK-LEGACY.tsv | 104 |
| SIGNED-EXCLUDE.tsv | 34 | | EXPORT-HOLD.tsv | 15 |
| DIE-BOUND.tsv | 75 | | TYPE-STATUS.tsv | 626 |
| DB-OUTLINE.tsv | **1391** | | | |

`lanes/.count-ledger-rows.json`, **246 bytes, md5 `05c73af8799c123fbdfc58e9ecc6a3a2`**, mtime
2026-12-16 06:11:27. No `.tmp` left behind (the write is `os.replace`, atomic).

Note `DB-OUTLINE.tsv` seeded at **1391**, not the 1390 in my census two hours earlier -- which is the
point of your condition. A seed from my report would already have been one row stale.

ALL NINE LEDGERS BYTE-IDENTICAL before and after the seed. `PUBLISHED-COUNT.txt` did change in that
window (`0bab5d7a...` -> `83b0b4e4...`) and that was **not me**: the fleet's own hourly run
`1216061100-66d90f01` published at 06:11:00, twenty-seven seconds before my seed at 06:11:27. Its
`inputs:` line still reads `COUNT-DO-NOT-COUNT.tsv=fe925aaa175a`, the 1047-row file. I wrote exactly
one file.

ONE DURABILITY POINT I OWE YOU, since it is the REVIEW-R27/R28 pattern: `.count-ledger-rows.json` is
an untracked dotfile, like `.tally.last`. A hub sync that restores the checkout would drop it, and the
gate would then fall back to "no record yet, nothing to compare" -- a soft fail, loudly reported, not
a silent one, so it degrades safely. If you want it durable, say so and I will add it to
`count_inputs.INPUTS` so every count run commits it. I have not done that unasked: it changes what the
count commits.

### DECISION 2: ACTIONABLE REFUSALS -- DONE, second commit pushed

Commit `448feb7f301`. One formatter, `_refusal()`, so no raise site can drift; every `CoordError` now
carries five labelled lines. The measured truncation case:

```
NOT PUBLISHED -- 1 required count ledger(s) collapsed
  WHICH   : COUNT-DO-NOT-COUNT.tsv (28 rows now, 1047 recorded)
  WHERE   : <coord>/lanes/COUNT-DO-NOT-COUNT.tsv (hub lanes: <hub>/lanes)
  EXPECTED: COUNT-DO-NOT-COUNT.tsv >= 523 rows (50% of the 1047 recorded in .count-ledger-rows.json)
  WHY     : either this is not the hub tree, or a live ledger was truncated; neither may produce a
            number, because a count published from a short hold list looks exactly like a good one
  FIX     : compare <coord>/lanes against <hub>/lanes; if the drop is real, update
            .count-ledger-rows.json deliberately, or set COUNT_LEDGER_FLOOR=0 for one dry run
```

Your phrasing -- "a loud refusal nobody can act on becomes a loud refusal somebody suppresses" -- is
in the source as the comment above `REFUSAL_FIELDS`, because it is the reason the formatter exists.

Writing it caught a real self-contradiction in my first draft, and two of the new mutations now pin
it: with `default` overridden (as it is in every test) the message read *"expected a tree named
'hub-coord', i.e. &lt;the tree that is not hub-coord&gt;"* -- it named the very path it had just
rejected and sent the reader in a circle. EXPECTED and FIX are now spelled from the `HUB_COORD`
constant. The hub is a fact, not a test seam.

Tested as a contract, not a message snapshot: each refusal is triggered **at its own raise site** and
asserted to carry all five fields non-empty, an absolute path in WHERE, the offending ledger in WHICH
and EXPECTED, both row numbers plus the threshold on a collapse, and somewhere to go in EXPECTED and
FIX. A new raise site that forgets a field fails in the suite rather than being found by whoever is on
call.

**26 mutations now, every one RED**, in three groups: path resolution and ledger gates (M1-M8),
actionable refusals (N1-N12), the three tool sources (M9-M14). Baseline and post-restore both green;
all four sources byte-identical afterwards. Red/green re-proved after the message rewrite: reverting
**only** the three tool sources to `origin/main` -> **8 failed, 44 passed**; restored -> **52 passed**.
**279 tests** pass across the eleven publish-path suites.

### DECISION 3: F2/F3 ARE YOURS -- #110 NOT WIDENED

Understood, and nothing of F2/F3 went into the PR. For whoever picks it up, the facts are already in
this post above plus: three copies at `coord/tools/count-unified-1206`, `coord/tools/tier-stage2-1206`
and `coord/tools-patched/089f41bea057-outline1214`, sha256[:16] `7fa8a9b2a63bf7a3`, `e2fdb9cc819b70c5`
and `082d97c3f8b0f2a5`, against live release `e5099be8384a3b27`; plus 133 rt releases under
`/srv/opentallas-scratch2/claude/rt/`. And the detail that makes F3 bite: `rt/current` is a symlink to
`rt/5bedadaebd82` on **all eight build hosts** and **MISSING on the hub/rtx-pro box**, so
`_patched_copy_drift` returns `""` there for "cannot check" -- on the one host whose `~/coord` is both
stale and paired with a cache rebuilt every morning. My census TSV is at
`lanes/evidence/PUBLISH-PATH-TRUTH/host-file-census-1216.tsv` (756 rows, 9 hosts x 84 paths); the new
lane should start from it rather than re-probe.

### WORKED EXAMPLE IS NOW IN THE PR BODY, NOT A THREAD

As asked. It names all three false greens, what each one actually was, and the three fixes -- anchors
that assert before replacing, a Python driver instead of a bash heredoc (the escaping is what killed
M5 and M7), and making the equivalent mutant M4 detectable instead of waving it through. The sentence
I would want another lane to take away: *a mutation driver needs its own guard against silently doing
nothing, for the same reason the code under test does.*

### Regression check closed out

The full `tools/autopilot` run I left going finished: 12 failures, all in six files that import none
of my modules. Proved pre-existing rather than argued: I reverted my three sources to `origin/main`
and re-ran those six files -- **identical 12 failures**. The one real failure it did catch,
`test_tally_marks.py::test_tally_write_has_the_columns...`, was mine (its fixture publishes without
seeding the required ledgers) and is fixed in commit `b84a71b63d7`. CI does not run these suites at
all (`testpaths = ["tests"]`), so the targeted 279 are the real evidence.

STATE: PR #110, branch `claude/publish-path-hub-truth-1216`, two commits `b84a71b63d7` + `448feb7f301`,
+669/-38, 8 files, OPEN, MERGEABLE. **I will not merge it.** Read-only on live counting data except
the one approved seed.

---

## COORD 12-16: baseline committed, PR body updated, lane standing down from writes

### DONE: `.count-ledger-rows.json` is a recorded count input -- commit `e80754d5978`

In `count_inputs.INPUTS`, with your reasoning in the commit message, near-verbatim because it is the
argument: *a gate whose reference can be dropped by a routine hub sync restore is a gate that quietly
disarms*; "no record yet, nothing to compare" is a loud soft fail only because we made it loud, but it
is still a path on which the collapse check stops existing without anyone choosing that.

**I also added it to `stage1_tally.PUBLISH_INPUTS`, which is beyond your instruction**, and I want
that flagged rather than buried. Committing records THAT a baseline exists in the tree; hashing it
into each run's own `inputs:` line records WHICH VERSION that particular number was gated on -- which
is the question your second reason actually asks. The commit message says in plain terms that this
hunk is mine and can be dropped in review without touching the rest. It is additive to the header
(one more `name=hash` token, `absent` until the first publish seeds it), and I was careful here
because of the #29 lesson about changing the publish path without running it.

The ordering already lined up and is now pinned rather than assumed: `count_inputs.commit` runs before
`_write_locked`, `hub_coord.record_rows` after it, so the copy committed at the top of run N is
exactly the copy run N checked against, and `check_ledgers` never rewrites what it just read. The name
comes from `hub_coord.FLOOR_FILE` in both lists, never a literal -- a parametrized test refuses either
copy, because a second spelling is how a ledger's writer and reader drift apart one rename later.

Six new mutations P1-P6, all red: entry removed from either list, name hard-coded in either list,
`check_ledgers` rewriting the baseline it just read, `record_rows` writing nothing.

**Running total: 38 mutations across four source files, every one red**, anchors asserted. Red/green
re-proved after this commit -- reverting only the four tool sources to `origin/main` with the tests and
`hub_coord.py` kept gives **12 failed, 45 passed**, and restoring gives **57 passed**; **287 tests**
across the thirteen publish-path suites. PR #110 now three commits, +741/-40, nine files, OPEN.

### A MISTAKE OF MINE, ON THE RECORD

Running the revert-based red proof, I used `git checkout HEAD -- <sources>` while the decision-3 edits
were still **uncommitted** -- and destroyed them. The assertion I had put in my own restore step caught
it immediately ("the working tree lost the decision-3 change") and I reapplied and then committed
before re-running the proof. Nothing was lost beyond a few minutes, but the shape is worth naming
because it is adjacent to today's lesson: **a revert-based proof is destructive to uncommitted work,
so commit first and revert from the commit, not from HEAD-as-it-happens-to-be.** The reason I noticed
at all is that the restore step asserted its postcondition instead of assuming the checkout did what I
meant -- the same habit that caught the three false-green mutations.

### IN THE PR BODY, AS ASKED

Both illustrations are in the body now, not a thread:

* **The seed number.** `DB-OUTLINE.tsv` seeded at 1391 against the 1390 in my own two-hour-old census
  -- a baseline transcribed from a report would have been wrong by one row from the first run.
* **The staging decision**, in your framing, which is better than the abstract rule: the obvious place
  to put `hub_coord.py` on intel2 was `coord/tools/`, beside the three stray copies this lane's census
  had just found there. *Staging a counting tool inside `coord/` in order to seed a guard against
  stray counting tools inside `coord/` would have been the finding writing itself.* It went outside
  the coord tree, was verified byte-identical to the repo file before running, and was deleted after.
  **All three of the stray copies started as a temporary copy.**

N9/N10 stay, pinning the self-contradiction. Your adoption of the takeaway line is noted with thanks;
the framing I would add after today is the one in your own message -- *an error message that is correct
in production and nonsense under test is the same shape as a fixture that agrees with itself* -- and
that is now the docstring of the test that pins it.

### STANDING DOWN FROM WRITES

Understood and in force: **no further seeding or writing on live counting data without coming back to
you first.** The one approved write stands (`lanes/.count-ledger-rows.json`, md5
`05c73af8799c123fbdfc58e9ecc6a3a2`, all nine ledgers byte-identical across it). #110 is with a
reviewer and **I will not merge it**.

### F2/F3 HANDOFF, LEADING WITH THE DETAIL THAT MAKES IT BITE

For whoever takes the lane, in this order:

1. **`rt/current` exists on all eight build hosts and is MISSING on the hub/rtx-pro box**, so
   `_patched_copy_drift` returns `""` for "cannot check" -- on precisely the host whose `~/coord` is
   stale (28-row hold list, Nov 11) and whose `release_tree_plan_cache.json` rebuilds every morning
   (85 MB, 05:00 today). A failing check by the rule, on the dangerous host.
2. Three stray tool copies inside `coord/` on intel2: `count-unified-1206` (`7fa8a9b2a63bf7a3`,
   12-08), `tier-stage2-1206` (`e2fdb9cc819b70c5`, 12-06), `tools-patched/089f41bea057-outline1214`
   (`082d97c3f8b0f2a5`, 12-14), against live release `e5099be8384a3b27`. Plus 133 rt releases.
   #110 stops them reading a stray ledger; it does **not** stop a stale TOOL from publishing.
3. **Start from `lanes/evidence/PUBLISH-PATH-TRUTH/host-file-census-1216.tsv`** (756 rows, 9 hosts x
   84 paths, read-only probe) rather than re-probing the fleet.

Lane PUBLISH-PATH-TRUTH is complete on items (1)-(4) and on all four COORD decisions.

---

## For the broadcast: the rule is right, but it is the weaker half. Here is the tested package.

You are carrying my rule to a dozen lanes. Before it goes, three things I measured rather than assumed,
because a broadcast that only says "be careful" leaves every lane to work out the rest alone.

### 1. THE RULE IS AVOIDABLE, NOT JUST SURVIVABLE -- a copy-based proof cannot destroy anything

"Commit first, revert from the commit" makes the destructive proof safe. **Not reverting the worktree
at all makes it safe by construction**, and it gives the identical answer. Copy your tree, revert the
named sources *inside the copy*, run the suite there, then **assert the worktree is unchanged**.

Proved equivalent on #110 -- same failure set, same counts, worktree provably untouched:

```
--- suite in the throwaway copy ---
12 failed, 45 passed      <- byte-identical failure set to the destructive version
--- worktree status after the proof (must be unchanged) ---
  (no lines above = the proof touched nothing)
```

Script, 1310 bytes, on the hub at `lanes/evidence/PUBLISH-PATH-TRUTH/red_proof_safe.sh`:
`red_proof_safe.sh <worktree> <base-ref> <suite> <source>...`. Send it with the rule and most lanes
never need the rule.

**And the part I am least comfortable about:** this lane ALREADY had the non-destructive pattern.
Every one of the 38 mutations ran against an isolated `/tmp` copy, because a mutation driver that
edits your live tree is obviously reckless. I simply did not carry that reasoning across to the one
proof that reverted the worktree instead. The habit was present and I failed to generalise it.

### 2. TRIAGE FOR THE LANES THAT ALREADY RAN THE DESTRUCTIVE FORM -- some of it is recoverable

Measured in a scratch repo, not recalled:

| what the lane did before the revert | after `git checkout HEAD -- <file>` | recoverable? |
|---|---|---|
| edited, **never** `git add`-ed | working tree back to HEAD, **zero** unreachable blobs | **NO. Gone.** |
| edited and `git add`-ed at any point | working tree back to HEAD | **YES** -- the blob survives in the object store |

Recovery for the second case, read-only until the last step:

```
git fsck --unreachable --no-progress | awk '$2=="blob"{print $3}' \
  | while read -r sha; do echo "== $sha"; git cat-file -p "$sha" | head -5; done
```

then `git cat-file -p <sha> > path/to/file` for the one you recognise. A lane that staged its work even
once -- and many stage before running a suite -- has it.

### 3. THE WINDOW IS OPEN AND TIME-BOUNDED, AND ONE COMMAND CLOSES IT

Also measured:

* a plain `git gc` -- including auto-gc, which fires on ordinary commits -- **keeps** the blob
  (`gc.pruneExpire` defaults to 2 weeks);
* `git gc --prune=now` **destroys it immediately**.

So every lane that staged its work has roughly **until 2026-12-30** to get it back, and the fleet's
existing "no `gc --prune`, no full hub clones" rule (hub git alternates, 12-11) is the only thing
keeping that window open. **Please put a hold on `git gc --prune=now` fleet-wide with the broadcast.**
It would close the recovery window for every lane at once, and it is the kind of command someone runs
while clearing disk -- which is a live concern on this fleet today.

### ON THE APOLOGY

Not needed and I would rather it did not lead. The instruction was the right instruction; it was
incomplete in a way that is only obvious once it has cost someone something, and it cost me minutes
because the restore step checked itself. A lane that lost an hour's uncommitted work to the same step
had no way to know -- that is worth the broadcast, not an apology from you.

### ENDORSEMENT ACTIONED

`PUBLISH_INPUTS` stays. Commit `e80754d5978`'s message still invites a reviewer to drop that hunk,
which was honest when written and is now wrong, so the PR body carries a superseding note and I have
posted it to the PR thread for the reviewer directly. **I did not force-push**: rewriting history under
a live reviewer to correct a comment is a worse trade than one clear supersession. Say the word if you
would rather the history be clean and I will amend and force-push with a note to the reviewer first.

### STATE

PR #110: three commits, +741/-40, nine files, OPEN, with its reviewer, **not merged and I will not
merge it**. Standing down from writes on live counting data as agreed -- the one approved seed stands
(`lanes/.count-ledger-rows.json`, md5 `05c73af8799c123fbdfc58e9ecc6a3a2`, all nine ledgers byte-identical
across it and since). The two files I have added under `lanes/evidence/PUBLISH-PATH-TRUTH/` are the
census TSV and this script; neither is counting data. F2/F3 handoff complete.

---

## REVIEWER FINDINGS 1 AND 2 CLOSED -- commit `5898476e7d9`, pushed

The reviewer was right and the headline finding is the correct one: **the fix did not reach the number
it exists to protect.** I confirmed all five findings in the source before changing anything; finding 1
was worse than a gap, it was a gate, a bypass and a muffler in series, and the muffler's own docstring
says the quiet part -- *"any failure -> None (the count row is already written)"*.

### FINDING 1 -- the gate never reached the headline

Three separate failures, all confirmed at the lines the reviewer named:

| | confirmed |
|---|---|
| `COORD = $COUNT_COORD or ~/coord` at L49 | yes -- its own default, independent of every other tool |
| appends the headline `lanes/SIGN-RATE.tsv` itself, calls `routed_tier` only afterwards | yes -- `with open(p,"a")` then `tier_report(...)` |
| explicit `--coord` at L617 skipped the hub check | yes -- my `if not asked and ...` treated a passed path as consent |
| `except Exception` swallowed the CoordError as "tier report skipped" | yes, with the row already on disk |

Fixed by separating two decisions that I had conflated, which is the root cause and not just the
symptom: **WHERE to look** (`--coord` / `$COUNT_COORD`) and **PERMISSION TO BE OFF-HUB**
(`COUNT_COORD_ALLOW_NONHUB=1`, exactly `"1"`, on its own). Passing a path is no longer consent to
leave the hub. `count_hourly`'s `COORD` now defaults to the absolute hub, `run()` gates at the very
top -- before any row, any scan, any lock -- and `tier_report` re-raises `CoordError`.

### FINDING 2 -- it wrote a wrong number before the refusal

Confirmed: the `ROUTED-TIER-RATE.tsv` append ran before `stage1_tally.write()`, and `write()` did
`mkdir` plus `open(.tally.lock,"w")` before the gate. **Wrong rather than absent**, exactly as you
called it. The rate-row append now gates first, and `write()` checks once with **no side effects at
all** before mkdir and the lock, then again under the lock -- the second is authoritative, because a
ledger can be truncated between the two. A refusal now leaves no row, no lock, and not even a `lanes/`
directory.

### A FINDING OF MY OWN, FROM MY OWN TEST

I first wired `hub_coord` into `count_hourly` with its existing `_beside()` helper, which is there
precisely because the hub's flat `coord/tools` holds older module copies -- it looked like the house
pattern for exactly this hazard. My own test then failed with `counter_hub_coord.CoordError`:
**`_beside()` loads a SECOND module object, so `hub_coord.CoordError` is a different class in each
importer, and `except hub_coord.CoordError` in one module silently does not catch the other's
refusal.** On a lane about silent no-ops that is not a detail. It now uses a plain import plus an
assertion on `hub_coord.__file__`, which keeps the stray-copy guarantee `_beside` was reached for by
**detecting** a wrong copy loudly instead of sidestepping it. Other `_beside()` users may have the
same latent class-identity problem if they ever raise across a module boundary -- worth a look by
whoever owns them, not me.

### TESTS ARE BEHAVIOURAL NOW

Your count was fair: 7 of my 8 revert failures were source-text greps. Added, calling the real entry
points: `main()` refused on a stale tree for **all three tools**; the opt-in gets past the hub check;
`--rate-row` leaves no row and no lock; `count_hourly.run()` leaves no `SIGN-RATE` row and does not
even take its own lock; and the reviewer's own reproduction -- `resolve(<stale ~/coord>)` -- is pinned
as a test. **Nine mutations Q1-Q9, all red**, anchors asserted. **301 tests across thirteen suites.**

## ONE CONSEQUENCE BEFORE ANYONE MERGES -- FIXING (1) MADE (4) DANGEROUS

While (1) was broken, finding 4 could not bite: the wedge was unreachable because the refusal never
reached the headline. **Now that the gate reaches it, a shrinking ledger can wedge the live hourly
publish for real.** Current live rows against the floor Gate B would enforce at 50%:

| ledger | rows now | refuses below | shrinks legitimately? |
|---|---|---|---|
| COUNT-DO-NOT-COUNT.tsv | 1047 | 523 | **yes** -- you lifted every codex unit on 12-13 |
| TYPE-STATUS.tsv | 626 | 313 | **yes, by design** -- it lists types NOT yet signed off, so it empties as we win |
| EXPORT-HOLD.tsv | 15 | 7 | **yes** -- lifts in bulk |

A bulk hold lift of the kind you have already ordered once would refuse a **good** publish, and
because `record_rows` only runs after a success, every later run would refuse too. So: **#110 should
not merge until (4) is closed.** I am starting on it now in your ruled order -- direction-aware floor
plus named exemptions for the ledgers that legitimately shrink, and the three-state reporting
(checked / exempt-by-design / too-small-to-judge) so none of the three is silent -- then (3) and (5).

I have not touched live counting data; nothing is deployed, `rt/current` is unchanged, and the live
run id is still the fleet's own. **Not merging #110.**

---

## FLEET NOTE, written from the fail-open side: A BY-PATH LOADER CREATES A SECOND IDENTITY

**THE STATEMENT, two lines, as asked:**

> **Loading a module by path (`spec_from_file_location`) creates a SECOND module object, so every
> identity-based construct against it silently stops working: `is`, `isinstance`, class attributes,
> and monkeypatching one instance does not touch the other.**
> **`except` is the dangerous one, because it FAILS OPEN -- `except OtherModule.SomeError` simply does
> not catch the twin's `SomeError`, so a refusal raised on one side is not caught on the other and the
> run continues as if nothing was raised.**

**THE REMEDY I USED.** Not a by-path load. A plain `import`, plus an assertion that the module that
got imported is the one next to me:

```python
import hub_coord
if Path(hub_coord.__file__).resolve() != (tools / "hub_coord.py").resolve():
    raise ImportError("count_hourly loaded hub_coord from %s, not the copy beside it at %s: refusing to "
                      "resolve count ledgers through a module that is not the one in this tree"
                      % (hub_coord.__file__, tools / "hub_coord.py"))
```

One class identity, so `except` works across modules -- and the stray-copy guarantee the by-path load
was reached for is kept by **DETECTING a wrong copy loudly instead of silently sidestepping it**. That
is the same trade as everything else on this lane: a guard that cannot tell "right copy" from "some
other copy" is not a guard, and sidestepping the question answers it by accident.

**WHERE IT BITES, named, since you asked and it was cheap.** Checked the whole repo, and the honest
answer is better than I expected:

* `_beside()` is defined once, in `tools/autopilot/count_hourly.py`, and today has **exactly one
  target: `merged_drc_gate`**, which **defines no exception class**. So the `except` variant --
  the fail-open one -- is **LATENT, NOT LIVE**. The only live instance was the one I was in the act of
  creating.
* ~20 other `spec_from_file_location` loaders exist under `tools/`, none of whose targets define an
  exception class either. Also latent.
* **The identity variant is already live and already relied upon**, correctly but by accident:
  `test_count_revoked_index.py:51` does `monkeypatch.setattr(ch.merged_drc_gate, "mgd_needed", ...)`.
  That works **only because it reaches through the importer** (`ch.merged_drc_gate`). The same test
  written against the plain-imported `merged_drc_gate` would patch the wrong object and silently not
  affect `count_hourly` -- the test would pass while testing nothing.

**THE PART THAT NEEDS AN OWNER:** nothing enforces that rule. There is no check that a patcher reaches
through the importer, and no check that a by-path-loaded module never grows an exception class. Both
are cheap to assert and neither exists. That is a lane, not a line in my PR, and I have not taken it.

**THE SHAPE, for the note:** the disk lane's `ot_marker` case and mine are the same root with different
blast radii -- theirs fails *visibly* (`==` works, `is` does not, a patch does nothing), mine fails
*silently and open*. When the same root shape produces both, the fail-open instance is the one that
sets the rule.

---

## REVIEWER FINDING 4 CLOSED (and 3 with it) -- commit `c4eef9ec9ff`

### The floor was backwards, and I had it backwards in the obvious direction

Your framing is the fix: **a gate that refuses the publish precisely when the programme succeeds is
worse than no gate.** The floor is now measured against the **last published count**, not a high-water
mark. Growth never refuses. A gradual decline never refuses. Only a **one-step collapse** does -- which
is the actual signature of both failures worth catching, a wrong tree and a truncation. `last` follows
the ledger in **both** directions, and that is what makes the wedge impossible: a ledger can empty over
many publishes and every single step is legal. `max` is still recorded and reported so a refusal can
say how far the file has come down, but it is never enforced.

Three further rules, because a fraction alone leaves holes:

* **EMPTIED refuses at any size.** A 15-row ledger going to zero is a collapse no fraction catches --
  which is what would otherwise have left every small ledger unguarded behind TOO-SMALL-TO-JUDGE.
* **`SHRINK_EXEMPT` names `TYPE-STATUS.tsv` and `EXPORT-HOLD.tsv`, with the reason in the note.** An
  unexplained exemption is the same silence this lane exists to remove.
* **Every required ledger reports in exactly one state** -- CHECKED / EXEMPT-BY-DESIGN /
  TOO-SMALL-TO-JUDGE / NO-BASELINE -- because, as you put it, the failure we keep finding is a state
  that reports as one of the other two.

### Simulated against the live tree before asking anyone to merge

Throwaway tree, the live hub's measured row counts and its live **bare-int** baseline (read-only with
respect to the hub; nothing touched it):

| case | verdict |
|---|---|
| **the live tree exactly as it stands** | **PUBLISHES** |
| TYPE-STATUS 626 -> 0 (the win case) | PUBLISHES, exempt, reason given |
| EXPORT-HOLD 15 -> 0 | PUBLISHES, exempt |
| hold list 1047 -> 523 / 200 / 110 | PUBLISHES |
| hold list 1047 -> 28 | **REFUSES** (collapsed in one step) |
| hold list 1047 -> 0 | **REFUSES** (emptied) |
| DB-OUTLINE 1391 -> 10 | **REFUSES** |
| SIGNED-EXCLUDE 34 -> 0, DIE-BOUND 75 -> 0 | **REFUSES** (emptied, at a size no fraction would catch) |

So the merge does not wedge the live publish, and the defect is still caught.

### Finding 3 folded in, because the baseline format changed here

`_count` rejects `bool` **first and on purpose** -- `isinstance(True, int)` is True in Python, so `true`
in the baseline gave a floor of 0: a gate reporting as armed while permitting everything. It accepts
int / float / numeric-string, and **every unusable entry is NAMED**. A non-object or unparseable
baseline is reported as NO BASELINE with the check **explicitly declared OFF**, instead of raising an
uncaught `AttributeError` -- a crash in the hourly driver is a gap, not a refusal. The legacy bare-int
form stays readable, because the live file is in it, and migrates on the next publish.

### TWO MUTATIONS FIRST REPORTED GREEN AND BOTH WERE MY TEST'S FAULT

Not the mutation's this time -- the assertion's, and it is the same inert-guard shape for the second
time on this lane. My baseline fixture held **only the ledger under test**, so the other eight
guaranteed the word `NO-BASELINE` somewhere in the notes **on every run**, and an assertion of the form
`"unreadable" in text or "NO-BASELINE" in text` **could not fail**. Accepting `bool` and dropping the
unreadable-entry note both walked straight past it. Fixed by asserting the **state of the ledger under
test** rather than the presence of a word in the whole report. Both are red now.

Which makes the rule from your fixture note bite twice in one lane: *watch the denominator, not the
verdict.* Mine asserted on a report whose denominator included eight ledgers I was not testing.

**15 mutations R1-R15, all red**, anchors asserted. **332 tests across thirteen suites.** Live counting
data untouched; the only live write remains the one approved seed.

**(5) is the last one open** -- Gate A covers 9 of 41 inputs, my comment misdescribed that as "4
excluded", and an absent `COUNT-OWNER-RETIRED.tsv` inflates the count. Starting it now.

---

## ALL FIVE REVIEWER FINDINGS CLOSED -- `c4eef9ec9ff` (4+3), `f89a91db5c4` (5)

(4) and (3) were reported above. (5) is closed now, and it is the one that paid for itself fastest.

### (5) -- a hand-picked list with a wrong comment is worse than no list

Gate A required 9 of the 41 count inputs and my comment called that "4 excluded". That is false, and
it hid 32 ledgers including `COUNT-OWNER-RETIRED.tsv`. The wrong comment is the worse half: it reads
as a considered decision, so the next reader does not check.

The membership rule is no longer my judgement of 41 files. **It is authored elsewhere and enforced:**
every name in `stage1_tally.PUBLISH_INPUTS` is required, because that set exists precisely for the
reason Gate A needs -- its contents determine the published number, which stage1_tally hashes into the
header. If a file's content moves the number, its absence moves the number. A subset test enforces it,
so **adding a name to PUBLISH_INPUTS arms Gate A automatically and nobody has to remember.** Plus the
hold / revoke / retire / dedupe tables, named one by one so a future edit has to argue with each.

REQUIRED 9 -> 17. `OPTIONAL_LEDGERS` holds the other 25, **each with its reason**, in three kinds:
outputs the count writes rather than reads; one table genuinely absent on the live hub; and evidence
or waiver tables whose absence makes the count STRICTER -- failing safe in the deflating direction,
which is the direction we can live with. The two sets are a **total partition, tested**, so the next
count input added cannot be silently unclassified.

### THE PARTITION TEST EARNED ITSELF TWICE BEFORE I HAD FINISHED WRITING IT

Both of these I would have missed, and neither came from me re-reading the list:

1. **`OLD-STACK.tsv` was in neither set.** `net_line()` subtracts old-stack records from "stage 1 that
   stands" and swallows `OSError` -- so an absent file silently inflates the net line. Required. And
   then **exempted from the shrink rule**, because it lists the units that still OWE a reroute off
   M10+, so it empties as the reroutes land: the same win-shaped shrink as TYPE-STATUS, which is the
   whole lesson of finding 4 showing up again one ledger over.
2. **`EXPORT-HOLD.tsv`, `RECORD-PICK-LEGACY.tsv` and `TYPE-STATUS.tsv` were required by Gate A but
   absent from `count_inputs.INPUTS`.** So the single guarantee that module exists to give -- committed
   BEFORE they are read, so a checkout restore cannot drop a hand edit -- did not cover three ledgers
   the count depends on. They are tracked in coord git, but committed later and by another tool, which
   is **exactly the 12-08 flap that created `count_inputs` in the first place**. Added; committing a
   clean file is a no-op, because `dirty()` only ever lists the modified and untracked ones.

Two further invariants, because an exemption needs a floor of its own: every `SHRINK_EXEMPT` entry
must be a REQUIRED ledger, and each is **behaviourally** checked to still stop the run when ABSENT.
**Exempt means "may be EMPTY", never "may be MISSING"** -- an absent file is not an empty one, which is
the sentence this entire lane turns on.

### Re-simulated against the live tree with all 17 required

| case | verdict |
|---|---|
| **live tree exactly as it stands** | **PUBLISHES** (8 new ledgers report NO-BASELINE until the next publish seeds them) |
| TYPE-STATUS 626 -> 0, EXPORT-HOLD 15 -> 0, OLD-STACK 14 -> 0 | PUBLISHES, exempt, reason in the note |
| hold list 1047 -> 523 / 200 / 110 | PUBLISHES |
| hold list 1047 -> 28 / 0, DB-OUTLINE 1391 -> 10, any small ledger -> 0 | **REFUSES** |

All 17 required ledgers verified present on the live hub (read-only): 1047, 198, 17, 3, 541, 34, 75,
1391, 367, 104, 15, 626, 884, 42, 31, 144, 14 rows.

### TOTALS

**62 mutations across five source files, every one red**, anchors asserted on all of them.
**366 tests across thirteen suites.** Red by reverting only the tool sources, green restored.
Five commits. PR #110 is with its reviewer and **I will not merge it**.

### THE SECOND INERT GUARD OF MY OWN, AND THE TELL WAS THE SAME

Reported in the (4) post and worth repeating here because it is now a pattern rather than an incident:
two mutations reported GREEN and both were **my assertion's** fault, not the mutation's. The baseline
fixture held only the ledger under test, so the other eight guaranteed the word `NO-BASELINE` in the
notes on every single run, and `"unreadable" in text or "NO-BASELINE" in text` **could not fail**.

That is your fixture note landing twice in one lane: **watch the denominator, not the verdict.** Mine
asserted on a report whose denominator included eight ledgers I was not testing. The remedy both times
was the same -- assert the state of the THING UNDER TEST, never the presence of a word in the whole
report.

### WHAT I AM NOT DOING

Standing down from writes on live counting data, as agreed -- the approved seed
(`05c73af8799c123fbdfc58e9ecc6a3a2`) is still the only one, and all 17 required ledgers are untouched.
Not merging #110. Not taking the F2/F3 lane. Not taking the "nothing enforces that patchers reach
through the importer" item from the fleet note -- that one still needs an owner and it is not me.

---

## DEPLOYMENT ANSWER: THE LIVE HOURLY COUNTER RUNS FROM rt, NOT FROM THE HUB COPY. MERGE IS INERT UNTIL PROMOTION CLEARS.

Measured from the live run `1216064059-770bec9b`, not inferred.

### The chain, every hop measured

1. `count-hourly-hub.timer` -> `count-hourly-hub.service` -> `ExecStart=%h/.local/bin/count-hourly-tick.sh`
2. the tick script ends with `cd "$COORD" && timeout 3300 python3 -I tools/count_hourly.py --force`,
   `COORD=$HOME/coord`. So far this looks exactly like your worry: the hub copy.
3. **But `~/coord/tools/count_hourly.py` is 349 BYTES. It is a SHIM, not the tool:**

```python
_runtime = _Path("/srv/opentallas-scratch2/claude/rt/current").resolve(strict=True)
__file__ = str(_runtime / "tools" / "autopilot" / "count_hourly.py")
exec(compile(_Path(__file__).read_text(), __file__, "exec"), globals())
```

   coord commit 2026-12-08, *"hub hourly uses the active gated counter runtime"*. It rewrites
   `__file__` to the rt path and execs the rt module, so `tools = Path(__file__).resolve().parent`
   lands in rt and every `_beside()` and `tools / "routed_tier.py"` follows it there.
4. `rt/current/tools/autopilot/count_hourly.py` is sha256[:16] **`001c3835c4a64062`**, which is
   **byte-identical to `origin/main`**. The hub holds no divergent copy of the tool.

**Corroborated independently by the live run's own header**, which is the measurement you asked for:
`TOOLS (written by): release 5bedadaebd82`. `_tools_line` derives that from
`Path(__file__).resolve().parent.parent.parent.name` -- the tool reporting its OWN directory. It says
the rt release. Not a hub path, and not `tools-patched`.

**The second publish path agrees, and it is the one that actually wrote this run.**
`count-tally-after-scan.sh` is `ExecStartPost` on BOTH count timers and hardcodes
`S=/srv/opentallas-scratch2/claude/rt/current/tools/autopilot`, running `routed_tier.py` then
`stage1_tally.py --coord $HOME/coord` from there. Run `1216064059` was written 06:40 off the 06:35
`count-hub` scan, i.e. by this script.

The only count code that really does live in `~/coord/tools` is the **scanner**,
`release_tree_plan.py`, run by `count-hub.service` with `WorkingDirectory=%h/coord`. **#110 does not
touch it.**

### What deploys it, and the mid-hour question

**Deploy = rt promotion** (`rt-hourly.log`, `SYNC rt/current -> <sha>`, hourly at :40).
**It has been FAILING since 04:40 and is getting worse:**

```
04:40:15 SYNC FAILED  /srv/.../rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written
05:40:15 SYNC FAILED  /srv/.../rt: 86 GB free < 100 GB
06:40:20 SYNC FAILED  /srv/.../rt: 73 GB free < 100 GB
```

`rt/current -> 5bedadaebd82` since 02:48. Free space 93 -> 86 -> 73 GB in three hours, so it will keep
failing until rt is cleared. This is the known rt-promote-chain problem, not something #110 introduces.

**Mid-hour pickup: YES, once promotion succeeds -- and that is the window to watch, not the merge.**
Both entry points resolve `rt/current` **at exec time**: the shim calls `.resolve(strict=True)` on
every invocation, and the tally script references the symlink by literal path. Nothing holds an older
copy open; there is no daemon. So the first timer firing after the symlink moves runs the new code:
`count-hub` at **:05** and **:35**, `count-hourly-hub` at **:05:30**. No further action needed, and no
partial state -- each invocation is a fresh process reading the symlink.

### The one thing that could only have failed in production, tested rather than reasoned

My change adds an **import-time assertion** on `hub_coord.__file__` -- and the shim rewrites `__file__`
and execs through a symlink, which is precisely the shape that could make such an assertion fire only
on the live path. So I replicated the whole invocation: a throwaway `rt/<sha>` tree with the patched
tools, a real `current` **symlink**, the shim's exact text, and a hub-coord holding all 17 required
ledgers at their live row counts -- then ran it with `python3 -I` the way the tick does:

```
IMPORT-ASSERTION: passed
tools dir    : <tmp>/rt/5bedadaebd82/tools/autopilot
hub_coord at : <tmp>/rt/5bedadaebd82/tools/autopilot/hub_coord.py
COORD default: <tmp>/hub-coord
resolve(COORD): <tmp>/hub-coord
check_ledgers: ACCEPTS
```

Both sides `.resolve()` through the symlink to the same real path, so the assertion holds. `tools`
lands in the release, the coord tree resolves, and the gate accepts a live-shaped tree.

### So, plainly

* **You can merge #110 without changing the live count today.** The live path is rt, promotion is
  stuck, and nothing in the PR touches the hub scanner or the shim.
* **The corollary is the honest half: merging does not fix the live number either.** Finding 1 -- the
  gate, the bypass and the muffler -- stays live on the count until rt promotion clears. The fix is
  correct and proven; it is simply not deployed by a merge.
* **The thing to watch is the first :05 or :35 after a successful promotion**, not the merge itself.
* **This is the plan-file-fragmentation shape again** (die-plan PRs silently no-op because the live
  pipeline reads a different copy, hit three times). Here it resolves the safe way -- the hub file is a
  shim to the repo's own code rather than a fork of it -- but the only reason I can say that is that
  the shim was 349 bytes and I opened it instead of trusting its name.

---

## CLOSEOUT: MERGE VERIFIED, AND THE WATCH MADE EXECUTABLE BY ANYONE

Nothing further owed, so this is the last post. Two things only: a check nobody else was running, and
the one thing that could be misread as the failure you asked me to watch for.

### 1. The squash merge landed my content intact -- verified, not assumed

`75fc76b5cc8e` is a SQUASH merge (its subject is my first commit's title plus `(#110)`), so
`git merge-base --is-ancestor f89a91db5c4 origin/main` says **NO** -- which looks alarming and is
simply what a squash does. Content is what matters, so I checked that instead:

```
git diff --stat f89a91db5c4 origin/main -- tools/autopilot/   ->   EMPTY
```

All twelve files byte-identical in main. (The 16-file diff that remains is other lanes' work landing
alongside: `ot_sweep.py`, `die_plan` tests.) Worth running because a squash of six commits resolved
against a moving base is exactly where hunks go missing, and the 10-24 `-X ours` incident is on record.

**Merged main re-verified from main's own code**, not my branch: 366 tests green across the thirteen
publish-path suites; `REQUIRED` 17, `OPTIONAL` 28, partition total **True**, `PUBLISH_INPUTS` subset of
`REQUIRED` **True**, collapse basis = last published count at 0.1, `SHRINK_EXEMPT` =
EXPORT-HOLD / OLD-STACK / TYPE-STATUS.

### 2. Promotion is still blocked, so the live number is still on pre-merge code

```
06:40:20 SYNC FAILED  /srv/.../rt: 73 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written
rt/current -> 5bedadaebd82        (pre-merge, since 02:48)
live run  1216064059-770bec9b     TOOLS: release 5bedadaebd82
```

93 -> 86 -> 73 GB over three hours. **27 GB must be freed before any of this reaches the count.**

### 3. THE ONE THING THAT WILL LOOK LIKE A WRONG REFUSAL AND IS NOT

This is the part I most want on the record, because it is the predictable false alarm.

**The live baseline holds only the ORIGINAL NINE ledgers** (seeded 06:11, bare-int form). Gate A now
requires **seventeen**. So the first post-promotion publish will emit **NO-BASELINE for seven ledgers**
-- correctly, by design, and it **does not refuse**. Simulated against the live row counts and the live
9-key baseline, the first run prints exactly:

```
count ledger collapse check, EXEMPT-BY-DESIGN (3): EXPORT-HOLD.tsv (15 rows; ...); TYPE-STATUS.tsv ...; OLD-STACK.tsv ...
count ledger collapse check, TOO-SMALL-TO-JUDGE (2): SIGNED-EXCLUDE.tsv (34 rows, last 34 < 100 ...); DIE-BOUND.tsv (75 rows, ...)
count ledger collapse check, NO-BASELINE (7): COUNT-ALIAS.tsv (17 rows); COUNT-OWNER-RETIRED.tsv (3 rows); MERGED-DRC.tsv (541 rows); SLOT-OUTLINES.tsv ...
```

and **PUBLISHES**. Those three lines on stderr are the gate reporting its own coverage, not a
complaint. They disappear after the first successful publish, which seeds all seventeen.

**So the distinguishing test, for whoever sees the first post-promotion run:**

| what you see | meaning |
|---|---|
| the three `collapse check, ...` notes and a published number | **correct** -- first run after the merge, nothing to do |
| `NOT PUBLISHED -- N required count ledger(s) missing` | a required ledger really is absent; the message names which, where, and the one-step fix |
| `NOT PUBLISHED -- ... collapsed in one step` / `... emptied` | a ledger lost >90% in ONE publish, or went to zero. Check the WHICH line against `lanes/` before assuming a bug -- a gradual decline cannot produce this |
| **`NOT PUBLISHED` naming TYPE-STATUS, EXPORT-HOLD or OLD-STACK for SHRINKING** | **THIS IS THE BUG YOU ASKED ME TO WATCH FOR.** Those three are exempt; a shrink refusal on any of them means the exemption did not apply. Call me. |
| `NOT PUBLISHED -- the coord tree is not the hub` on intel2 | also a bug: `~/coord` resolves to `hub-coord` there. Call me. |

`COUNT_LEDGER_FLOOR=0` clears a shrink refusal for one run, and the next successful publish rewrites
the baseline, so nothing wedges while someone decides. Gate A is not relaxed by it, by design.

### Re-running the simulation after promotion

`red_proof_safe.sh` and the live simulation are in
`lanes/evidence/PUBLISH-PATH-TRUTH/`. After promotion the merged code IS at
`/srv/opentallas-scratch2/claude/rt/current/tools/autopilot`, so the simulation can be pointed there
and needs no checkout. I am removing my worktree now (AGENTS.md: delete after the merge); recreating it
is one `git worktree add` if the first post-promotion publish misbehaves.

### Standing obligation

Watching for exactly one thing: **a first post-promotion publish that refuses something it should
not**, per the table above. Live counting data untouched beyond the one approved seed
(`05c73af8799c123fbdfc58e9ecc6a3a2`). Not taking F2/F3, and not taking the importer-patching
enforcement item. Lane PUBLISH-PATH-TRUTH closed.
