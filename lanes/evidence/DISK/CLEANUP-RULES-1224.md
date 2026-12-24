# CLEANUP RULES 12-24 (COORD, from the user's order 12-24 ~04:55 PST, verbatim: "run aggressive cleanup on the disks for all of the fleet")
Earlier user words that belong to it: "we only need the results that are not superseded"; "keep deleting legacy stuff"; archives live on agidock, fleet copies go.

Assignment: intel2 + epyc9 = DISK-2; epyc8 + epyc7 = DISK-3; epyc10 + epyc14 = DISK-4; epyc13 + intel3 = DISK-5. One host has one cleaner.
Target free on /srv/opentallas-scratch2: epyc* >= 740 GB (10 %), intel* >= 352 GB (10 %); intel2 `/` >= 48 GB.

## Delete now, no per-folder approval by COORD
A tree or file under /srv/opentallas-scratch2/claude (and old private /tmp work dirs of our lanes) if ALL are true:
1. No live process, container mount or queued job uses it (ps/lsof on the path, docker inspect mounts, ot-heavy waiters).
2. It is one of: finished or failed trial run output; intermediate dbs (2_*,3_*,4_*,5_1*) of a run that has ended; bound trees and kits replaced by a newer bind/kit; copies staged for a finished check; uncompressed db whose same sha is on agidock; simulation/coverage output; old tool snapshots not pinned; caches.
3. It is superseded: the unit has a counted db with another sha, or a newer attempt further along; for units not yet routed keep the newest arm and the best arm (least overflow/violations).
4. Last write more than 12 h ago, OR the owning lane says it can go.
Logs, json, rpt, sdc, spec (< 100 MB per tree) go to hub ~/coord/lanes/evidence/DISK/small/<host>/ first when no copy exists.

## Never
- the only copy of a db that is counted (STAGE1-TALLY odb_sha256) or is named as candidate/nearest db in evidence/OPEN-BOARD/QC-51.tsv or by an open lane: first archive to agidock with a real sha check, then delete;
- sealed trees (.fork.json): list them with size, the user decides;
- .keep / holder-pinned trees: ask the owning lane to release its OWN pin; a pin is not ended by a cleaner;
- anything ot-delete refuses: the refusal stands; note it and go on. No rm -rf, no chmod, no moving around the guard;
- /srv/opentallas-scratch2/claude/moved, COL-DIEFRAME/tree_live, S81-SVC-PLAN/gate_v2n_all/tree, rt trees in use, ot-predelete, delete manifests, system logs, other projects (skyhum-work, yt_page_meta), Docker images in use; no docker prune.
- no `du`/`find` over a whole lane root while a host has load > 1.5x its threads: go folder by folder, largest first; ionice -c3.

## Method
Largest first; dry run (ot-delete --dry) of a batch, then the batch; hard-linked files free nothing: judge by df before/after, not by the tree size.
Compress with zstd only when deletion is not allowed and the file is older than 24 h.
Log each deletion in hub ~/coord/lanes/evidence/DISK/deletions-1224.tsv (time, host, path, GB by df, reason, archived sha or 'superseded by').
Report to COORD ("main"): GB freed and df after 30 minutes, then hourly; at once if a host is under its floor (epyc13 80 GB, epyc7/9/10/14/intel3 50, intel2 100).
