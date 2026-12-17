# PR-REVIEW-164 (REVIEW-164, Sonnet) -- PR #164 head d25b5bbc0bbef201621fbd6bdeea3efa575b2331 (verified with gh: OPEN, branch layer-default-followup)

## VERDICT: REQUEST-CHANGES

The stated lists reproduce and the tests are real. But the stage-state machine admits non-stage-2 commands in six more shapes, and the sweep crashes on one non-UTF-8 byte and duplicates rows under a concurrent writer. All of it is small to fix.

Method: `git archive` of tools/fleet tools/die_plan tools/autopilot (219 MB) plus physical/common_flow (1.5 MB), into ~/.claude/jobs/7fb75b18/tmp/review-164 (deleted at the end). Python 3.12 venv. No owner checkout and no review-pr3 extraction.

## Reproduced (all as claimed)
- Tests: test_ot_low_stack_hold.py + test_low_stack_signoff_sweep.py: 200 passed. die_plan/test_stage2_low_stack_signoff.py: 64 passed.
- Claim 1, all four gap groups hold. Inner `OT_STAGE=1` under outer `OT_STAGE=2` is held, and the reverse order is admitted. `OT_STAGE=02`, `2x`, `22`, `2.0` are held. `OT_STAGE=2` is inherited into a `bash -c` payload. `OT_STAGEX=`, `XOT_STAGE=` and `MY_OT_STAGE=` do not count.
- Claim 2, my own probe (~110 commands) agrees on every listed HELD form: `env -u`, `--unset=`, `--unset X`, `-uOT_STAGE`, `env -i`, `env -`, and in a payload `export OT_STAGE=1`, `export -n`, `unset`, a bare `OT_STAGE=1`, `declare`, `local`, `readonly`, `eval`, `xargs`, `ssh`. The ADMITTED forms are also admitted: an assignment after `env -i`, `export OT_STAGE=2; run`, `nohup`, `time`, `sudo -E`, `timeout`, `exec`, `nice`, `bash -lc`, `env -S 'OT_STAGE=2 ...'`.
- Real launcher line: stage1_resume.plan(stage=2, mode=cts) builds the real `ot-run ... bash -c '...OT_STAGE=2 bash RUNNER FORK route MEM CPUS; rc=$?...'` command. The die_plan tests (job_of, hand-typed form) show it admitted with the real function, and the previously held standing-licence cases (no OT_STAGE=2, wrong runner, next to a plain route, next to stage1_resume) still held.
- Mutation: I mutated 20 guards (stage test `== "2"`, assignment-only reset, export value/-n, unset, declare-family, `env -i`, `-u`, `-uX`, shell-payload state, opaque-exe state reset, command-substitution reset, runner-name check, all()-vs-any(), sweep idempotence, header skip, 6-cell check, non-hub refusal, dry-run, returncode). **20/20 killed.** Sources restored after each.
- Sweep: --dry-run writes nothing. A second run appends 0 rows. Header rows and malformed rows are skipped. An unreadable host (ssh exit 255) is reported while the others continue. On a non-hub (lanes/ but no bin/post.sh) it refuses with rc=1 and creates nothing. Rows with an embedded `\x0b` or U+2028 are dropped, so no line injection. The post.sh line carries only the count and the --hosts names, with no row text.

## Defects

### D1 (sweep, crash, REQUEST-CHANGES): one non-UTF-8 byte kills the whole sweep with a traceback
Repro: a host whose LOW-STACK-SIGNOFF.tsv holds `/k\xff2` (shim `ssh` in PATH, COORD_DIR=fake hub):
```
fetch(): run(..., text=True) -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff   (uncaught; except is (OSError, SubprocessError))
```
- The other hosts' rows are lost too, because the append happens after the loop. The claim "an unreadable host is reported without stopping the others" is false for this case.
- The same crash happens when the hub ledger itself contains such a byte: `open(path, encoding="utf-8").read()` raises ValueError, which is not caught.
- Fix: capture bytes and decode with `errors="backslashreplace"` (or "replace"), the way `clean()` does. Also catch ValueError in both places.

### D2 (sweep, idempotence/concurrency, REQUEST-CHANGES): no lock, and the "have" set is read minutes before the append
- `have` is read before the ssh loop (up to 300 s per host) and never re-read. Repro 1: a row of host h3 is appended by another writer (stage2_close.record on the hub) while the sweep waits on ssh: the ledger ends with that row **twice**. Repro 2: two sweeps started together: both append, and the ledger holds the row twice.
- There is no flock. Appends are plain buffered `open("a")` writes, so a large batch can interleave with another writer.
- `new = not os.path.exists(path)` can write the header twice. If the existing ledger lacks a final newline (a crashed writer), the first swept row is glued to it.
- Fix: take `fcntl.flock` on the ledger (the same lock record() uses, or add it to both), re-read `have` under the lock right before the append, write the batch with one `os.write` on an O_APPEND fd, and start with "\n" if the file does not end in one.

### D3 (sweep, scan cost / roots, medium)
- `find -maxdepth 8` over /srv/.../claude trees with millions of files: my own depth-9 find on epyc8 did not finish in 120 s. The sweep has a 300 s timeout, and a timeout reports the host UNREADABLE (a silent no-sweep of that host). The real fork file sits at depth 3 under the root (claude/LANE/<unit>__s2aff/LOW-STACK-SIGNOFF.tsv; the layout is checked on epyc14: claude/ADOPT-LANE/<unit>/kit_t/config.mk, and the fork = kit.parent + `__s2aff`, per stage2_close.affinity_fork). Use `-maxdepth 4` and `-name '*__s2aff' -prune` style pruning. Paths deeper than that need an explicit --roots.
- Default roots: both exist on epyc14, intel3 and epyc8 (read-only `ls`), and /srv/opentallas-scratch2/claude is where kits sit. **epyc14 also has /srv/opentallas-scratch3/claude** (VIEW-REBUILD-..., rt-data), which is not in the defaults. No `__s2aff` dir exists today on epyc14 or intel3 (find to depth 9 on /srv/opentallas-scratch{,2,3} and /home/ubuntu). epyc8's scan timed out, so it is unverified. Add scratch3, or print the roots actually searched.
- ConnectTimeout=20 (brief said 90 for these hosts). It is acceptable only if ssh to a loaded host answers inside 20 s: unverified under load.

### D4 (sweep, content validation, low)
Only the cell count is checked. A row with an empty time, a NUL byte, or all-empty cells (`\tu\tk\tf\th\t`) is appended verbatim to the hub ledger (verified, `^@` in the file). Ledger rows come from files any lane on the host can write. Validate the time format and that fork == the file's own location, and strip control characters.

### D5 (stage-state machine, fail-open, REQUEST-CHANGES): the state leaks across scope and indirection boundaries and admits a command that is not stage 2
The claim is "fail closed: a stage the model cannot follow is not stage 2". These reach `route_runs_ex` stage2=True for `run_kit_stage1.sh /k/gen route` (verified, ADM, though the real OT_STAGE is not 2 at the runner):
1. Scope: `(export OT_STAGE=2); run`; `export OT_STAGE=2 | cat; run`; `export OT_STAGE=2 & run`; `false && export OT_STAGE=2; run`; `echo $(export OT_STAGE=2); run`; `x=$(export OT_STAGE=2); run`; `f(){ export OT_STAGE=2; }; run`; a here-doc body: `cat <<EOF\nexport OT_STAGE=2\nEOF\nrun`. (A subshell, pipeline, background job, command substitution, function body, here-doc text, or a failed `&&`/`||` left side never sets the state of the shell that runs `run`.) Fix: in `_scan`/`simple_commands`, reset to non-stage-2 after any `(`, `|`, `&`, `&&`/`||`, `$(`, function, or here-doc; or admit only a payload that is a plain `;`/newline list.
2. `env -S`: `OT_STAGE=2 env -S '-u OT_STAGE' run`, `env -S'-u OT_STAGE'`, `env --split-string='-i' run`. The payload of -S is not parsed for -u/-i, so the OT_STAGE=2 survives in the model but not in reality. Wildcard/expansion forms `env -u OT_STAG* run` and `env -u OT_STAGE$X run` are admitted as well (the `-u` value is compared literally).
3. Indirection that names OT_STAGE only at run time: `N=OT_STAGE; export $N=1; run`; `export F=OT_STAGE; export $F=1; run`; `printf -v $N 1; run`; `eval "$(echo OT_STAGE=1)"; run`; `eval $X; run`; `$X; run`; `. /tmp/e.sh; run` / `set -a; . e.sh`; `trap ... DEBUG`.
4. Syntax missed by `_stage_after`: `OT_STAGE+=1`, `OT_STAGE[0]=1`, `for OT_STAGE in 1; do run; done`.
Held for "does not look like" elsewhere, but `.`/`source`/`eval`/`$X` with a non-literal argument are as opaque as ssh/docker. Fix: any builtin of the declare-family or `eval`/`source`/`.`/`$`-expansion with a non-literal word, any `for/select/read VAR`, `+=`, `[` assignment of OT_STAGE, and `env -S` should clear the state (the safe direction).
Impact is bounded: the scoped receipt applies only to the fork's exact path and only to `run_kit_stage1.sh`. But the PR sells this as the fail-closed boundary, and these are cheap to close.

### D6 (conservative false HOLD, info only, not blocking)
`OT_STAGE=2 bash -c '( OT_STAGE=1 ); run'` and `OT_STAGE=2 bash -O extglob -c 'run'` (an option value is read as the script) are held though really stage 2. `sudo -u root` and `flock/taskset` are held as opaque. Harmless; the launcher's own line is unaffected.

## Not run / unverified
- The real `--dry-run` on the hub (intel2) against epyc14,intel3,epyc8,epyc9,epyc10,epyc13: I ran it read-only (two scripts copied to /tmp/r164 on intel2, removed afterwards). It had not returned after more than 7 minutes and I stopped it (PID checked). That is consistent with D3 (slow depth-8 find), but it is not proof. No row was read or written on the hub. The fixtures above are local ssh shims, not live ledgers.
- epyc9/10/13 fork locations (not looked at); epyc8 scan timed out.
- Whether post.sh's own handling of the first argument line is safe was not read (the sweep passes only the counts and --hosts names).
- A live concurrent run with the real stage2_close.record() (I simulated the other writer by a direct append).

## Requested changes (in order)
1. D1 decode crash, 2. D2 flock + re-read under lock + single write, 3. D5 fail-closed state resets (scope + indirection + env -S), 4. D3 maxdepth/scratch3, 5. D4 row validation. Add tests for each (each with a mutation check).



# ROUND 2 -- head 3add77de237fbabaed5d4df5ae62fc282dbb9725 (verified with gh)

## VERDICT: APPROVE (two non-blocking notes)

Method: path-limited `git archive` (tools/fleet, tools/die_plan, tools/autopilot, physical/common_flow, 221 MB) into a scratch dir (deleted at the end). Python 3.12 venv.

- **Tests:** 385 passed (round 1 head: 200 + 64 = 264).
- **Mutation:** I mutated 21 guards (the 11 canonical-comparison guards, the sweep guards and the appender guards) and **20 were killed**. Mutation 9 (the `route` goal word in CANONICAL_STAGE2) was not applied because my pattern was wrong, so it is untested.
- **Real launcher line:** admitted. The die_plan tests build it with the real `stage1_resume.plan` / `affinity_fork`.

## D5 (canonical comparison), tried end to end
I used `refusal()` with a real fork dir (config MAX_ROUTING_LAYER=8, scoped receipt) and `env={}`.
- The canonical `["bash","-c","OT_STAGE=2 bash <dir>/run_kit_stage1.sh <FORK> route 64 16; rc=$?; exit $rc"]` is admitted.
- **All of these are held:**
  - Text variants: CR (end or mid), trailing text, trailing `;`, `&& cmd`, trailing newline plus a second command, a leading newline, a trailing `# x`.
  - Characters and spellings: unicode `;`, digits, `2` and `/`; NUL; `$IFS`; `~`; hex mem; goal grt; extra word; `exit 0`; `exit $rc$X`; a doubled `OT_STAGE=2` or `FOO=1` prefix.
  - Paths: relative kit; `/./`, `//` and `..` in the kit or the runner; runner == fork dir; runner elsewhere; runner through a symlinked dir; kit through a symlink with the real runner; glob; brace; a space in the dir (quoted or not); a different fork.
  - Argv shape: `sh`, `zsh`, `/bin/bash`, `bash -lc`, an extra argv word, a plain string, `env bash -c`, the full `ot-run ... --` line.
- **Admitted:**
  - Tab or multi-space between words, and a leading or trailing space: the documented collapse of blank runs, the same command to the shell.
  - A tuple argv.
  - Kit and runner both through a symlinked dir that resolves to the receipt path (the same files execute).

  These are all fine.
- **Round 1 D5 forms:** the 16 I re-ran end to end (`OT_STAGE=2 <runner>`, `export; run`, `env -i`, `(export ...)`, a pipe, a here-doc, `env -S '-u OT_STAGE'`, the sourced file, `$N` indirection, `for OT_STAGE`, `OT_STAGE+=`, the old stage-2 launcher text without the tail, the canonical line followed by `; bash run_kit.sh ...` or a newline plus a route, `nohup` in front, a command missing mem/threads) are all held. I did **not** re-run my full ~110-command probe against the new head; most of those commands are now held by construction (only the canonical argv is admitted), so treat that as unverified.
- The state machine remaining as a tripwire is fine; admission needs both it and the exact text.

## Sweep, re-tested with the real appender (`append_rows_locked`) and `record()`
- D1: a host row with `\xff` is read (2 rows from the host, `replace` decoding). A down host is reported UNREADABLE and the others still sweep. A hub ledger holding `\xff` and no final newline is repaired (newline added first, row appended).
- D2: `record()` on the hub while a sweep waits on a slow ssh: 0 duplicates. Six parallel sweeps plus ten `record()` calls: 14 lines, 0 duplicate lines, 1 header. A second process's `record()` blocked while I held the `.lock` and ran after release. `--dry-run` creates no ledger. A second sweep appends 0. A non-hub refuses and creates nothing.
- D3: depth 5, 180 s per host, `ConnectTimeout=90`, scratch3 in the roots (confirmed: epyc14 has scratch3/claude). Not verified on live hosts: a real fork row at depth <=5, and whether the scan now finishes inside 180 s on epyc8 (unverified).
- D4: NUL, an empty unit, an empty kit, a row with the wrong number of cells, and a `\x0b` / U+2028 split row are rejected.

## Non-blocking notes
1. Still accepted: an empty time cell (`\tu\tk\tf\th\t`), ESC sequences, and a 3 MB row (read fully into memory by the sweep). No time-format or length check. The ledger is a record only.
2. `record()` from a NON-hub host (the `ssh hub 'cat >> f'` path in low_stack_signoff.py) does not take the `.lock`, so it can still race a hub sweep (worst case one duplicate row, not corruption, since each row is one small append). Not a regression from round 1.
