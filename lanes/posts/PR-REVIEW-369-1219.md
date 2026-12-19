# PR #369 review: M11 ledger push, `check` fix and install script

- PR: https://github.com/bojieli/OpenTallas/pull/369 (follow-up to merged #362)
- Head reviewed: `8519dc337b6a67878ccf4789a8ebbe45e61c99fc`; merge base with main `f8856ebd8e32`
- Read-only: nothing merged, no hub write, no PR comment. The install script was run only against a temp HOME with a fake `systemctl` and a fake `ssh`.
- Method: path-limited `git archive`; the snapshot and hold suites (62 passed); `bash -n` on the script; 5 reviewer probes.

## Verdict: APPROVE, with two small fixes that should land before `--write` is run on the hub

Nothing in this PR weakens the gate. The `check` fix and the installer do what they say. Two things are missing: the installer and `push` do not check that they run on the hub (finding 1), and one sentence of the new docstring understates what a spoofed hostname gives (finding 2).

## Install script, point by point

| Question | Answer | Evidence |
|---|---|---|
| Dry by default | yes | no flag: rc 0, no file written, no `systemctl` call. `--Write`, `-w`, `write`, `--write=1` are all dry |
| What dry does | syntax-parses both files, checks the rt, then runs `push --dry-run` and `check` from a temp copy | both are read-only on the hosts (`cat`, `test -e`); the temp dir is removed by a trap, none left |
| What `--write` touches | exactly 4 files and the timer | `~/.local/lib/ot-m11/m11_ledger_push.py`, `ot_m12_hold.py`, `~/.config/systemd/user/m11-ledger-push.service`, `.timer`; then `daemon-reload`, `enable --now` the timer |
| Path / permissions | all under the user's HOME, default umask, user systemd (lingering is on at the hub); temp dir from `mktemp -d` | no `sudo`, nothing outside HOME |
| Writes on build hosts | none by the installer | the only remote commands are the rehearsal's reads |
| Idempotent | yes | a second `--write`: rc 0, adds only four `.bak-<UTC>` files |
| Atomic | per file (copy to a temp name, `mv -T`) | a failure part-way leaves a mix of new and old files; `set -e` stops the script |
| Rollback | one printed line: `systemctl --user disable --now m11-ledger-push.timer` | backups are kept but there is no restore command; after a rollback the host snapshots expire in 2 h and M11 runs there are held again |
| rt gate | refuses (exit 3) unless the hub's `rt/current` hold has the snapshot reader | it checks the hub's copy only, not each host's; `OT_M11_OVERRIDE_RT=1` skips it |

## Findings

### 1. MEDIUM: nothing checks that this is the hub

Neither the installer nor `m11_ledger_push.py push` compares the hostname. Probes:

- The installer ran `--write` to completion on this machine, which is not the hub.
- `push` run off the hub with a file at the ledger path sends that file out as the snapshot: rc 0, the receiving host's snapshot verifies, and a kit bound in the forged file is admitted there. The meta records `source` but the reader never checks it.

Consequences: `--write` on a build host by mistake leaves a timer there that pushes whatever sits at that host's `~/coord/lanes/M10-M11-EXCEPTIONS.tsv`. And any lane on a host with ssh to the others can run `push --ledger FILE` by hand; the hub's next push replaces it without a TAMPER report, because the file matched its own meta. The second case is the known same-uid residual, widened from one host to every host the caller can reach.

Asked for: the installer refuses off the hub (`hostname` = `tolerant-swine`), `push` refuses off the hub unless a test override is set, and the reader requires `meta.source` to be the hub's name. All three are spoofable, like the existing hostname rule, but they stop the accident and raise the cost.

### 2. LOW: one docstring sentence is wrong

The new text says a lane that spoofs the hostname "gets a bound row for a kit dir it controls and nothing the snapshot did not already give it". Probe: with the hostname spoofed, a file at the hub path holding an unbound row is read as the hub ledger, and another lane's kit with that unit name in its path is admitted. That is a name grant, which a snapshot never gives. The sentence should say so. The push does still report the planted file as TAMPER.

### 3. LOW

- `check` now returns 4 with a one-line message when `ot_m12_hold.py` is not beside it (probe: rc 4, no traceback). Fixed.
- The installed `ot_m12_hold.py` is a second copy that will drift from rt; it is used only by `check`.
- `check` is still not called by any timer or fleet-watch.
- Two `--write` runs within the same second would overwrite the first run's backups.

## Reproduce

`/tmp/r347/scripts/test_probes_369.py`. Tree copy deleted.
