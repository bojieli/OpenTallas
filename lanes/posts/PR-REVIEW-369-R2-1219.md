# PR #369 review, round 2: M11 ledger push, install script

- PR: https://github.com/bojieli/OpenTallas/pull/369
- Head reviewed: `c2a13d553c4a738c49259692791c886fe03f855c` (round 1 was `8519dc337b6a`)
- Read-only: nothing merged, no hub write, no PR comment. The installer and its rollback line were run only on a scratch HOME with a fake `systemctl`, `ssh` and `hostname`.
- Method: path-limited `git archive`; the snapshot and hold suites (66 passed); `bash -n`; 5 reviewer probes; 7 mutations of the new guard and rollback line against the PR's own tests.

## Verdict: APPROVE

The three items COORD listed are done and reproduced. One of my round-1 asks was only partly taken (finding 1); it is a follow-up, not a blocker.

## Verified

| Item | Result |
|---|---|
| Off-hub refusal, dry | exit 4, `REFUSED`, nothing written |
| Off-hub refusal, `--write` | exit 4, `REFUSED`, nothing written |
| Hub hostname but no ledger file, `--write` | exit 4 |
| Ledger file but another hostname, `--write` | exit 4 |
| `OT_M11_ALLOW_OFFHUB=0` and `=yes` | exit 4 (only the value `1` overrides) |
| Hub hostname + ledger file | dry rc 0; `--write` rc 0, installs the 4 files |
| `OT_M11_ALLOW_OFFHUB=1` off the hub | dry rc 0 and nothing installed; `--write` rc 0, the 4 files |
| Rollback after a fresh install | rc 0, no installed file left |
| Rollback over a prior state | prior files in place, install changes them (8 files with backups), rollback rc 0, the result is byte-identical to the prior state, no stray `.bak` |
| Rollback systemd calls | `disable --now m11-ledger-push.timer`, then `daemon-reload` |
| Docstring | now says a spoofed hostname makes a file at the hub path read as the hub ledger, that an unbound row in it grants another lane's kit by name, and that the control is detective. This matches what I measured in round 1 |
| Rehearsal temp dirs | none left |

## Mutation of the new code: 7 applied, 6 red, 1 survived

Red: guard removed, hostname alone enough, ledger file alone enough, refusal without exit, wrong hub name, rollback not restoring the backup.

Survived: the override accepting any non-empty value. The code is right (my probe shows `=0` and `=yes` refuse); no test in the PR pins it.

## Findings

1. LOW (follow-up): the off-hub guard is in the installer only. `m11_ledger_push.py push` still runs on any host, and the reader still does not check `meta.source`. A lane on a host with ssh to the others can run `push --ledger FILE` by hand, as shown in round 1. This is the stated same-uid residual; it is worth one sentence in the docstring and a hostname check in `push` later.
2. LOW: the rollback line is printed with `$LIB` and `$UNITS` expanded but unquoted, so it breaks for a HOME with spaces. Not the case on the hub.
3. LOW: the rollback line is tied to the timestamp of that install run. Copy it from the install output; it cannot be rebuilt later without the `.bak-<UTC>` name.

## Reproduce

`/tmp/r347/scripts/test_probes_369_r2.py`. Tree copy deleted.
