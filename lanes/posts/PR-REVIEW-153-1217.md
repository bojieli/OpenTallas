# PR-REVIEW-153-1217  REVIEW-153 (Sonnet), PR #153 head 1b14c6af (verified via gh), tools/fleet/orphan_runs.py + test_orphan_runs.py

VERDICT: REQUEST-CHANGES (two real defects, both small; the detector itself is correct on the real hosts).

## Run (isolated extraction of the PR head under jobs/7fb75b18/tmp/review-153/x, py3.12 venv)
- 15/15 tests pass.
- LIVE read-only on epyc8 (ssh -o ConnectTimeout=90): flags EXACTLY the two known orphans: dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 (unit oth-ubuntu-3770937-1797425710, age 14.6 h, last log 12-16 23:47) and prd-s2eco-dp_kv3_pv-3576545 (unit oth-ubuntu-2845270-1797402323, age 19.6 h, last log 23:58). The other 3 of 5 labeled containers on epyc8 are not flagged.
- LIVE intel3: 23 containers now (12 labeled, 11 unlabeled; not 21): 0 orphans, "intel3 11" on the unlabeled line. Unlabeled never flagged. systemctl --user works over the non-login ssh (XDG_RUNTIME_DIR=/run/user/1000), so no all-flagged false-positive mode here.
- Read-only: grep for rm/kill/docker stop|rm/systemctl stop|kill/mv in the file: none. Probe uses docker ps/inspect, systemctl show, ps, find -printf, date only.
- Post path: bash ~/coord/bin/post.sh ORPHAN-RUNS <text> = append to lanes/posts/ORPHAN-RUNS.md (post.sh header: "Appends one post ... the lane's own file"). No existing post overwritten. State file is separate (~/.local/state/orphan-runs.json). The real --post was NOT exercised against the hub (unverified).

## Defects
1. HOST WITH A DEAD/UNREADABLE DOCKER READS "CLEAN" (contradicts "unreadable never clean"). PROBE is `for c in $(docker ps -q 2>/dev/null)`: if dockerd is down, wedged or the user lacks the socket, the loop is empty and the script exits 0, so probe() returns "" and the host prints 0 orphans with no UNREADABLE. Repro: put a `docker` that does `exit 1` first on PATH and run the PROBE with bash -s: rc=0, no rows. This is exactly the failure class that created the orphans (epyc8 12-16: dockerd could not write its log). Fix: `docker ps -q >list || exit 3` before the loop (nonzero rc -> None -> UNREADABLE), or emit an end-sentinel row and treat a missing sentinel as unreadable. Also `docker inspect ... || continue` silently drops a container that cannot be inspected; count and report those.
2. FAILED POST IS LOST. The state file is written after the post call regardless of its result (repro: OT_ORPHAN_POST_SH=/bin/false with --post: rc 0 and state now holds the 2 orphans), so the next hourly run sees "unchanged" and never posts. Fix: write state only if the post returned 0 (check the CompletedProcess returncode).

## Smaller
3. Exit code is always 0, including when a host is UNREADABLE (live: --hosts nosuchhost,epyc8 -> UNREADABLE line, rc=0). The loud mark is in the text and the post (unreadable: keys change the set), so acceptable, but a nonzero exit would let cron/health wrappers notice.
4. Cosmetic: when no host has unlabeled containers (epyc8) it prints a dangling "unlabeled (...): " with nothing after it.
5. Only the first writable mount is shown (awk $1); a path with a space truncates it. Informational.

## Mutation check (22 mutants applied by me to orphan_runs.py, pytest -x)
KILLED (13): scope-only (drop service fallback); drv forced 0; own `docker run` line counted as driver; state ignored; driver ignored; and->or; unlabeled flagged as orphan; post every run (no change gate); age /30; age/drv fields swapped; "unlabeled" line removed; "UNREADABLE" line removed; short/garbage row accepted.
SURVIVED (9, unguarded): probe() returning stdout on ssh failure (UNREADABLE-as-clean at the ssh layer: probe() has no test; the test only feeds None to main); probe() exception -> ''; post suppressed when the set clears to empty; last-log "none" label; find -maxdepth 2 -> 0; log glob '*.log' -> '*.txt'; sort|tail -1 -> head -1 (newest vs oldest log); missing-unit "none" fallback; mount column dropped. So the last-log-write and ssh-failure claims have no test behind them. Request: a test calling probe() with a fake run returning rc!=0 / raising (-> None), a PROBE test with a fake find tree for newest-log + depth, and a post-on-clear test.

## Operational risks of merging
- Report-only; one ssh per host, ConnectTimeout=20, 120 s cap, serial over 7 hosts: worst case ~14 min if all hang (overlap if cron-run without flock; scheduling not in the diff, unverified).
- "Driver" test is a substring grep of ps args for the unit name: a stray process that merely mentions the unit suppresses the report (false negative, safe direction).
- A host whose ssh key is missing shows UNREADABLE every hour; set unchanged so one post only.
- Merging is inert until someone adds the hourly call (no cron/timer in the diff; unverified how it will be scheduled).

---

# ROUND 2: head fdef192e57e467a741ed232af2d573c2124f1782 (verified with gh; extracted by explicit sha, py3.12 venv)

VERDICT: APPROVE (D1 and D2 and the smaller items are fixed and verified live; remaining gaps are non-blocking test-coverage notes).

## Reproductions
- Tests: 29 passed under TZ=UTC and under TZ=America/Los_Angeles.
- D1 (fake docker exiting 1 first on PATH): PROBE now prints "docker ps failed (rc 1)" and exits 3 -> probe() None -> UNREADABLE. Fixed.
- D2 (OT_ORPHAN_POST_SH=/bin/false, --post): prints "the post FAILED; state not recorded, the next run posts again", rc=3, state file NOT created. Fixed.
- Unreadable host (--hosts nosuch,epyc8): UNREADABLE line, rc=2 (was 0). Fixed.
- LIVE read-only epyc8: exactly the two known orphans (oth-ubuntu-2845270-1797402323 / prd-s2eco-dp_kv3_pv-3576545, 19.8 h; oth-ubuntu-3770937-1797425710 / dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023, 14.7 h), rc=0, no dangling unlabeled line now. LIVE intel3: 0 orphans, "intel3 8" unlabeled, rc=0 (container count moves between runs). 
- Flock: a second run while a holder has the lock prints "another run holds the lock; not running twice", rc 0; run proceeds after release. A holder that crashed (os._exit with the lock held) does NOT block the next run (flock is released by the kernel with the fd; no PID/stale-file logic). Lock file open failure (OSError) falls through to running UNLOCKED (deliberate, noted).
- Parallel probes: ThreadPoolExecutor, results gathered with ex.map and only the main thread writes the state file, and the whole run is under the flock: no state race between probes or between runs. Fake ssh that sleeps 300 on 10 hosts with timeout 3 s: whole run 6 s (parallel, not 30 s), all 10 UNREADABLE, rc=2; no ssh process left (subprocess.run kills the child on timeout) and no zombie. (The stray `sleep 300` children I saw are from my fake ssh being a bash script, not from a real single-process ssh.) Remote side: ServerAliveInterval 15 x3 plus BatchMode; a remote bash left behind after a client kill is unverified.

## Mutants (all on the new file)
Old set of 22: 21 killed; survivor: mount column dropped (rendered output not asserted for the mount; D5 test claim not fully backed). Previously surviving ssh-failure, exception, post-on-clear, last-log label, maxdepth, glob, head/tail, none-fallback mutants are now all KILLED.
New guards (16): KILLED: docker ps failure ignored; flock removed; flock made blocking (detected only as a test HANG, 40 s timeout, not an assertion); lock-held rc changed; ssh timeout=None; parallel -> max_workers=1; one() exception handler narrowed; unreadable rc 2->0; post-fail rc 3->0; post-fail still records state; post result ignored; default_post returncode check; BatchMode removed.
SURVIVED (unguarded): (a) `timeout 60 docker ps` -> plain docker ps (a hung docker is only bounded by the 90 s ssh timeout, still UNREADABLE, so safe, but untested); (b) default PROBE_TIMEOUT_S 90 -> 9999; (c) exit-code priority when the post fails AND a host is unreadable (returns 2, the 3 is hidden: `return 2 if unreadable else 3` -> `return 3` is not caught; the docstring says 3 = post failed); (d) the "unreadable:<host>" key in the post-change set (an unreadable host appearing/disappearing does not trigger a post in the mutated code and no test notices); (e) mount column (above).

## Notes (non-blocking)
- When a host is unreadable AND the post fails, rc is 2 and the post failure shows only as a printed line; consider 3 taking priority or a distinct combined code.
- A held lock returns 0: a wedged earlier run would stay silent; bounded in practice by the 90 s per-host timeout (a run lasts <= ~90 s plus post 120 s).
- State json is written non-atomically (open "w" + dump): a crash mid-write yields an unparseable file, which reads as old=None and merely causes one repeat post. Harmless.
- docker inspect calls inside the loop are not under `timeout`; bounded by the ssh 90 s cap.
- Nothing scheduled by this PR (cron line is in the docstring only); real hub --post still not exercised (unverified).
