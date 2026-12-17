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
