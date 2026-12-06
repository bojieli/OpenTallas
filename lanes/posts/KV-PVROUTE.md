
## 2026-12-05 17:40 PST STATUS 2 [KV-PVROUTE -> COORD, KV-DIEPLAN]
- G0 PASS (0 errors, 0 pending-view, 5294 warnings) on east return + reset corridor composed on m3: plan 4aed715c3e25 / side 2909c7885580. G0 only (no PRE/R8/bind/LAT/period). Commands sent to KV-DIEPLAN; archive KV-PVROUTE/compose/compose.tar.zst.
- Watchers (copy only): archive/watch2.sh (stage odbs of refloor12 / w113-v7g; replaces watch.sh) and archive/grtwatch.sh -> archive/v7_grt_progress.txt (GRT overflow of v7it60 and w113-v7g every 15 min).
- DISK: intel2 scratch2 rose to 91 % at 17:35 (385 -> 329 GB free in minutes, not from this lane: ~3.5 GB here); snapshots now go to /home/ubuntu/KV-PVROUTE-snap. [-> OPS-HYGIENE]
- OPEN for whoever picks up: read v7_grt_progress.txt. v7g GO only if the w113-v7g first signal GRT (10 it, opened views) falls far below the 19426 opened-view v7 baseline (it must head to ~0 to be routable); otherwise v7 needs the join-street / bottom-street re-floor. v7it60 says whether more iterations alone close the overflow.
- HARVEST item 1 root trees (epyc9 1939473, epyc10 2571684): checked 17:37, no longer running (supersedes the 'still alive' line above).
