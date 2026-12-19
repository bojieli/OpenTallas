# PR #362 review: M11 exceptions ledger snapshot for build hosts

- PR: https://github.com/bojieli/OpenTallas/pull/362
- Head reviewed: `17b59c7773424ce5425d3dc8ef8958caecbeb72d`; merge base with main `5dfa00eb0770` (the branch does not contain #358)
- Read-only: nothing merged, no hub write, no PR comment. Hub looked at read-only: nothing is deployed yet (`~/.local/lib/ot-m11` and the timer do not exist); `HOSTS` matches the hub's ssh config (epyc7, 8, 9, 10, 13, 14, intel3); user lingering is on.
- Method: path-limited `git archive`; the PR's suite plus the exception, postgen and hold suites (297 passed); 8 reviewer probes; 23 source mutations.

## Verdict: REQUEST-CHANGES (two items, both small)

The design is sound and fails closed in every case I tried. Two things have to change before merge: the "bound rows only" claim is false on this branch (finding 1), and one hanging host stops the push for every later host (finding 2).

## Findings

### 1. BLOCKER: on this branch a snapshot full row grants by unit name

The PR filters the snapshot to rows with a bind, and says a snapshot "grants only rows BOUND to a kit, never by unit name". But `exceptions()` on this branch still puts every non-provisional row in the name set, bind or not. That is fixed by #358, which this branch does not contain.

- Probe `test_HOLE_snapshot_full_row_grants_by_name_without_358`: a lane appends `anyarm M11 "forged [bind kit=/no/such/kit sha=000...]" arm (not counted)` to the host snapshot and fixes the meta. Two unrelated kits in other lanes with `anyarm` in their path, one with a different placement, are admitted. The next push reports `ok`, no TAMPER. So the forgery is not limited to the kit the row names.
- Probe `test_genuine_full_row_on_a_host_is_a_name_grant_without_358`: no forgery needed. A genuine confirmed full row, pushed, admits another lane's same-token kit on the host.
- With #358's `exceptions()` substituted, both are HELD and the bound kit is still admitted.

The PR's own residual test uses a forged row with no bind, so it does not see this.

Asked for: rebase on main after #358 merges (or carry its `exceptions()` change), and add a test with a forged full row that has a bind to another path and must admit nothing but that path.

### 2. HIGH: an ssh timeout on one host aborts the push for all later hosts

`default_run` calls `subprocess.run(..., timeout=60)`. `TimeoutExpired` is not caught in `push_one` or `push`. Probe `test_a_hanging_host_stops_the_push_for_every_later_host`: with the first host hanging, `push` raises and the next host gets no snapshot. The PR's "unreachable host" test uses rc 255, not a timeout.

Effect: one hung host (epyc7 is first in the list) stops strikes from reaching the other six for up to 2 h, after which their snapshots expire and every M11 run there is held. Asked for: catch the timeout per host, report `ERROR <host>`, go on; test it.

### 3. Forgery: the residual is stated honestly, with two gaps

Once #358 is in, a forged bound row admits only the kit dir it names at the hold, and postgen additionally needs the bound macro_place sha256 (probe: forger's own kit admitted at the hold, postgen refuses a wrong sha). A lane with a shell can already set `OT_LAYER_PROBE=1`, so the snapshot adds no new capability at the hold. The PR text says this plainly. Two things it does not say:

- MEDIUM, a host-local ledger file wins and is invisible to the push. `ledger_path` uses `~/coord/lanes/M10-M11-EXCEPTIONS.tsv` when the host has it. `~/coord` exists on build hosts as a stub. Probe: a lane creates that file with one unbound row; `ledger_path` returns it, an unrelated kit is admitted by name, and the push reports `ok`. This path existed before the PR, but it makes "never by unit name on a host" untrue and bypasses the TAMPER report. Suggested: the push also reports a host that has a ledger file at the hub path.
- LOW, "provisional rows die at their own expiry" holds for genuine rows only. The 48 h cap is in the writer; the reader accepts any `expires`. A forged provisional row with `expires=2099` is admitted (probe).

### 4. Staleness, strike window and clock skew (quantified)

- Normal case: a strike on the hub reaches a host at the next push, so within 10 min plus timer accuracy (30 s) plus the push run time.
- Worst case: 2 h. If pushes stop reaching a host right after one succeeded and the strike follows, the host keeps admitting until that snapshot is 2 h old. Probe: struck right after a push, no later push: admitted at minutes 0, 9, 60 and 119, held at 121. It is 2 h, not 2 h + 10 min, because the age counts from the last successful write.
- The 48 h provisional expiry is judged on the host from the row itself, so a stale snapshot never extends it.
- Hub timer dead: all hosts go to held after 2 h. Fail closed, acceptable. Nothing alerts; the only signal is the timer journal.
- Clock skew. The age is host clock minus hub write time. A host 5 s behind the hub rejects a fresh snapshot for 5 s after each push ("-4 s old"); a host more than 10 min behind never accepts one. A host ahead by d shortens the limit to 2 h minus d. All fail closed. Suggested: allow a small negative age (for example 60 s).

### 5. Fail-closed cases confirmed

Deleted snapshot: held. Empty snapshot with a matching meta: verifies, no rows, held. Corrupt bytes, no meta, garbled meta, stale, future, wrong sha: held (PR tests; mutations S01 to S06 red). A push interrupted between data and meta leaves a pair that does not verify: held until the next push.

### 6. LOW items

- The HELD line does not say why the snapshot was not used. `ledger_path` drops the reason from `snapshot_ok`, so a lane with a stale or skewed snapshot sees only the generic "needs the unit in EXCEPTIONS.tsv". Add the snapshot reason to the hold text.
- False TAMPER. After an interrupted push (data replaced, meta not), the next clean push reports `TAMPER <host>` (probe). A deleted or emptied snapshot is not reported at all.
- One unreachable host makes every run exit 1, so a TAMPER on another host is easy to miss in a journal that is always red.
- The temp name uses the hub pid only; a manual push at the same time as the timer could collide. The state dir is created with the default umask (single uid, so no real exposure).
- `source` and `hub_mtime_utc` in the meta are written but never checked.

## Mutation: 23 applied, 20 red, 3 survived

| id | broken | reading |
|---|---|---|
| L06 | a failed write is ignored | untested: a push that fails on the write step would report `ok` |
| L10 | an unreadable host meta is not a tamper | untested |
| L05 | ssh error on the read ignored | near-equivalent: the write then fails and reports the error |

Red: sha compare, age limit, future, the 2 h constant, unreadable meta, unverified snapshot used, hub ledger precedence, explicit path, unbound rows from a snapshot, snapshot never used, `now` plumbing, postgen reader and `from_snapshot`, tamper detection and exit code, write order, dry run, host name check, meta sha, atomic write.

## Deploy notes

Needs #358 merged first, then this PR, then the hub timer and an rt promotion (until then hosts keep refusing, fail closed). After the first push, check one host by hand: `snapshot_ok` true and the sha256 in the meta equal to the hub ledger's.

## Reproduce

`/tmp/r347/scripts/test_probes_362.py`, `spec_362.py` with `mutate_any.py`, `mutation-run-362.log`. Tree copies deleted.
