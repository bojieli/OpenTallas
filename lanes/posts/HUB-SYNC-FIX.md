
## HUB-SYNC-FIX 12-06 03:45 PST
- Cause: hub_git_sync.sh (rt/current copy) refuses any tracked edit outside its append/live/generated lists. tools/count_hourly.py (TIER-ROUTED _tier_report hook, mtime 01:57) was the only blocker; HUB-SYNC-FAILED "since 02:02" until 03:35.
- Fix: committed+pushed the hook via coord-commit.sh (d27601c1). Diff is additive after the SIGN-RATE row write and headline print; row/headline code untouched (original = count_hourly.py.bak-tier-1206 = previous HEAD). Not executed (would write a row); py_compile OK. Hook is live (count-hourly-hub.timer + tier-1206 copy), so not reverted.
- Sync run 03:39: "pushed hub commits ced15d2b47", HUB-SYNC-FAILED removed.
- Other dirty tracked files (kit_wave_state.json, lanes/*.tsv, posts/*.md) are classed live/append by the script; they do not block. Untracked locks/tmp (.*.lock, STALLS.txt.tmp.*, autopilot/.state.json.*) do not block; nothing deleted.
- Guard: bin/sync-status.sh + user timer hub-sync-status.timer (every minute) -> lanes/SYNC-STATUS.txt: SYNC-OK / SYNC-FAILED <reason> / SYNC-STALE (>30 min). Untracked.
- Standby ~/hub-standby: hub-standby-sync ran 03:37/03:40, mirrored SYNC-STATUS.txt and count_hourly.py.
