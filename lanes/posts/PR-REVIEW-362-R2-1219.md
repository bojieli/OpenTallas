# PR #362 review, round 2: M11 exceptions ledger snapshot for build hosts

- PR: https://github.com/bojieli/OpenTallas/pull/362
- Head reviewed: `aa208a0faf6f2175dd4536555751144060d57fd8` (round 1 was `17b59c777342`); merge base with main `26c38da693fa`, which is the merge of #358, so the branch contains it
- Read-only: nothing merged, no hub write, no PR comment. Hub looked at read-only: its hostname is `tolerant-swine`, the value of the new `HUB_HOSTNAME` constant.
- Method: path-limited `git archive`; the PR's suite plus the exception, postgen, hold, `grt_layer_gate` and kit_wave suites (326 passed); 8 reviewer probes; 22 source mutations.

## Verdict: APPROVE

Both round-1 change requests are fixed and reproduced, and so are the lower items. The remaining forgery path is the one the module text describes. What is left is deploy and documentation detail.

## Round-1 items

| Item | Status | Evidence (probe) |
|---|---|---|
| Blocker: snapshot full row granting by name | fixed | forged full row bound to `/no/such/kit`: two unrelated kits HELD at the hold, no postgen grant. Genuine confirmed row pushed: its own kit admitted and granted, another lane's same-token kit HELD and refused |
| High: ssh timeout aborting the push | fixed | hung first host: `ERROR hang`, the later host is pushed, exit 3, SUMMARY line |
| Host-local ledger file | fixed | off the hub the file is ignored, the snapshot is used, an unrelated kit stays HELD; the push reports `TAMPER` (exit 1); the HELD line says the file is ignored off the hub; on the hub the same file is used |
| Forged provisional expiry | fixed | `expires` 2099, +49 h and +48 h 10 min refused; +47 h admitted |
| HELD line reason | fixed | corrupt, stale and deleted snapshots each name their reason after `exception ledger:` |
| Interrupted push | fixed for the write step | ssh dropped while the meta temp file is written: exit 3, the old pair is intact and still verifies, no temp files left |
| Clock skew | fixed | host 5 s and 55 s behind the hub accept a fresh snapshot; 2 min behind does not; 119 min old accepted, 121 min refused |
| Untested branches | fixed | failed write, failed rename and unreadable host meta now have tests |

## Can a lane on a build host admit a kit with no real hub row?

Yes, and the module docstring says so. Probe `test_RESIDUAL_what_a_forger_gets`: the lane edits two files (snapshot and meta) and adds a full row bound to its own kit dir with that kit's own macro_place sha256. No hub row and no M9 evidence are needed. Result: that one kit is admitted at the hold and granted at postgen.

What limits it:

- Only the exact kit dir named. A same-name, same-placement kit in another directory is HELD and refused.
- At postgen the kit's current placement must hash to the bound sha, and the receipt records `from_snapshot: true` with the file's sha256, so the forged file is identifiable afterwards.
- It lasts at most until the next push (10 min), which silently replaces the file. The push does not report it, because file and meta matched. To keep the grant the lane has to re-forge after every push.
- No name grants, and no provisional expiry beyond 48 h 5 min.

For scale: `OT_LAYER_PROBE=1` in the launching environment already admits any stack13 kit at the hold with no file edits, so the snapshot adds no new capability there. The control is detective, as stated.

## Hostname check: can it be spoofed?

- Not by environment or file. `socket.gethostname()` is the kernel name; setting `HOSTNAME` / `HOST` changes nothing (probe).
- Yes by namespace or root. Probe: inside `unshare -r -u`, after `hostname tolerant-swine`, `gethostname()` returns `tolerant-swine` with no privileges. Lanes also keep sudo. A lane that does this and puts a file at `~/coord/lanes/M10-M11-EXCEPTIONS.tsv` gets name grants from it.
- Detection still works for that case: the push tests for the file on the host regardless of hostname and reports `TAMPER`. So this is the same class as the snapshot forgery (same uid, detective control), with a higher cost and a report. The docstring lists the hostname rule as limit (1) but does not say it can be spoofed; one sentence should be added.

## Findings (all low, none blocking)

1. `check` cannot run as deployed. The install note copies only `m11_ledger_push.py` to `~/.local/lib/ot-m11/`; `check` imports `ot_m12_hold` from the same directory. Probe: the script alone gives `ModuleNotFoundError` for `check` (`push` is fine). Copy `ot_m12_hold.py` beside it, or have `check` verify without the import.
2. `check` is not wired to anything. A dead timer is still silent unless someone runs it; hosts go to held after 2 h (fail closed) and the HELD line now says the snapshot is stale.
3. A rename that half completes (data renamed, meta not) leaves a pair that does not verify (held), and the next clean push reports `TAMPER` for it (probe). The window is two `mv` in one remote command, so this is rare, but a TAMPER right after an ERROR on the same host should be read with that in mind.
4. A host more than 5 min behind the hub refuses a fresh provisional row until the lag has passed (its expiry looks more than 48 h 5 min away). Fails closed.
5. The PR body still describes round 1 ("hub ledger if the host has it", 22 tests, 17 mutations). The module docstring is current.
6. Carried from round 1 and unchanged: worst-case strike delay is 2 h when pushes stop right after one succeeded; normal is one timer period.

## Mutation: 22 applied, 22 red

Hub-path trust (any host, never, wrong hostname), expiry cap (dropped, widened), skew (unlimited, none), HELD note, unbound snapshot rows, the #358 rule reverted, fallback to the hub-path file, timeout handling, per-host exception handling, local-file report, exit codes, failed write, failed rename, unreadable meta, rename order, `check`, SUMMARY line.

## Deploy notes

After merge: copy `m11_ledger_push.py` and `ot_m12_hold.py` to the hub's `~/.local/lib/ot-m11/`, install and enable the timer, then promote rt so the hosts get the new hold (until then they keep refusing). After the first push, run `check` once and confirm one host by hand.

## Reproduce

`/tmp/r347/scripts/test_probes_362_r2.py`, `spec_362_r2.py` with `mutate_any.py`, `mutation-run-362-r2.log`. Tree copy deleted.
