# Review PR #276 round 3 -- VERDICT: REQUEST-CHANGES at head 562874f970b3c57a20d4eb0289a211b0dd1dcc59 (OPEN). One real false-delete in the new cut-off path; the rest of the delta is good.
Delta vs 6c3d368b: ot_delete_guard.py (+73/-14) and test_kit_consumer_1218.py only. Tests: the 168-test set (kit_consumer, rule6 defaults, kitscope, running_only, sweep suites) passes at the head (198 incl. the ones I did not select, as the author states). Read-only, per-task dir deleted at the end, nothing killed, no delete tool.

## BLOCKER: held_stage2_kits misses the REAL stage2_queue.sh holder
The cut-off path maps each /proc/locks row to a path through /proc/<pid>/fd of the pid the row names. For the production holder the row names a DEAD pid: stage2_queue.sh does `exec {S2_KIT_LOCK}>"$K/.stage2-queue.lock"` then `flock -n "$S2_KIT_LOCK"`; the flock(1) child takes the lock on the shell's open file and EXITS, the shell keeps the fd. Reproduced with the same bash shape (holder.sh): shell pid 2327513; /proc/locks row `FLOCK ADVISORY WRITE 2327515 103:09:25860969`; /proc/2327515 does not exist. Result at the head: held_stage2_kits() -> [] while stage2_lock_held(kit) (dev:inode, no pid) -> True.
Consequence, measured with the guard on tmp fixtures (cap forced to 2 dirs = a cut-off walk), real holder alive, cwd /:
| holder shape | target | walk cut off | result |
| python process holding the fd itself (what the tests use) | kit / relay / lane / run | yes | REFUSED (all four) |
| bash shape of stage2_queue.sh | kit | yes | ALLOWED (false delete) |
| bash shape | relay | yes | ALLOWED (false delete) |
| bash shape | lane dir | yes | ALLOWED (false delete) |
| bash shape | run/ | yes | REFUSED (the kit above is checked by the dev:inode path) |
| either shape | any of the four | no (normal walk) | REFUSED (dev:inode path is pid-free: good) |
So the new cut-off path protects nothing for the holder it was written for, and the tests miss it because their holder helper is a python process that holds the fd in the locking pid (test_a_cut_off_walk_ignores_locks_on_other_files uses the same shape). The 'cut-off entry with no holder deletable' rule is then wrong exactly for the huge trees (mq1/wt, S81-INT-R3/formG) the cap round was about.
Fix: do not trust the pid of the lock row. Find the holder by scanning every readable /proc/<pid>/fd for an fd whose (dev, inode) equals a lock row's and whose readlink ends in .stage2-queue.lock (cost measured: all of /proc/*/fd in about 0.01 s here); better still, for a cut-off walk match only the locks on the same device as the target and treat a lock whose holder cannot be resolved as held (fail closed), since 'unresolved' is rare.
Related fail-open (same function): a row whose /proc/<pid>/fd cannot be listed is `continue`d (OSError ignored): a holder owned by another uid or a container process is skipped. Measured as an unprivileged user: only 928 of 1,446 /proc/<pid> were listable. The guard calls os.listdir directly (the rest of the guard goes through sudo helpers for finds); if it runs unprivileged, root-owned container holders are invisible here. An unreadable-holder lock must count as held, or the scan must run with the same privilege the guard uses elsewhere. Probe: an fd dir with mode 000 and a vanished pid both return [] (silently ignored).
Also: after a cut-off the walk's partial results are thrown away (`inner = []`): kits already found below the target before the cut-off are no longer checked by dev:inode; keep them and check them too.

## Other attacks
- 5 s budget on a slow disk: a cut-off walk goes to the lock path (above), so on a slow or cold disk the BLOCKER decides the outcome. The budget check runs every 1,024 dirs (a single slow scandir can still overrun); the walk is cut off by setting the counter above the cap, so the time budget and dir cap share one path, and a slow disk does not refuse forever (good). Pinned: time budget test RED when removed; time budget 5 s->0 and cap 2,000,000->20 mutants RED.
- Unreadable /proc/locks on a cut-off walk: refuse + guard_alert naming the target and reason: correct, pinned (2 mutants RED).
- Name test (.stage2-queue.lock only) pinned: removing it turns test_a_cut_off_walk_ignores_locks_on_other_files RED.
- Pid namespace / container holder: the host /proc/locks lists the container process by host pid; the mapping then needs the fd dir to be listable (above); a reader inside a different pid namespace sees pid 0 or a translated pid: not exercised.

## Mutants of the new code (11, tests above)
RED (7): held lock under target ignored; any lock counts (name test removed); unreadable /proc/locks not refused; alert not written; walk time budget ignored; cap constant 2,000,000->20; budget 5 s->0.
SURVIVED (4): dir-cap check removed from the walk (equivalent: the next line stops the walk); fd inode check removed (any fd of the pid maps; no test pins that the matched fd is the one with the lock's dev:inode); pid column not required in the lock row; '(deleted)' suffix not stripped. The last three are unpinned.

## Earlier items
Kit root / relay / lane dir / run/ with a real holder, normal (uncut) walk: all REFUSED for both holder shapes (the dev:inode path is pid-free). Round-2 survivors (hex minor, no symlink follow, inside-target + terminal log, shipped constants) now have tests; the cap round-2 finding is resolved in intent: a huge entry is no longer refused forever, but its protection depends on the fix above.
Required change: make the cut-off lock mapping pid-independent and fail closed (unresolved or unreadable holder = held), keep the partial inner kits, and add a test with the real bash holder shape (the holder.sh above, or an equivalent `exec fd> ; flock -n fd` script) in the cut-off case. Not run: containers, other-uid holders, NFS/overlay/btrfs, any delete tool.
