# COORD-MOVE: coordination intel2 -> localhost (rtx-pro)   lane COORD-MOVE, 2026-12-06 20:30 PST

OWNER ORDER (verbatim): "move the coordination to localhost."

STATUS: NOT CUT OVER. The hub is still intel2 (`ssh intel2`, ~/coord -> /srv/opentallas-scratch2/claude/hub-coord, 37 GB).
Done tonight: inventory, delete-guard proof for both machines, cold-bulk pre-stage, this plan. Three blockers (section 3) stop the
cutover of the wave/autopilot/count/export/cleanup writers; none of them can be solved inside the lane's safety rules.

## 1. Inventory: what makes intel2 the coordinator (measured 12-06 19:57-20:20 PST)
- ~/coord: symlink to /srv/opentallas-scratch2/claude/hub-coord, git branch coord/state. 37 GB: autopilot/kit_wave item dirs 29 GB
  (8714 dirs, ~1.8 M files), private_specs 2.7 GB, lanes 2.2 GB, jobs 270 MB.
- 44 user timers (Linger=yes), units in ~/.config/systemd/user (copy: ~/hub-standby/conf/systemd-user).
- crontab: 39 lines (copy: ~/hub-standby/conf/hub-inventory.txt).
- rt/current = /srv/opentallas-scratch2/claude/rt/81c582faa593 (566 MB); 88 tool files hard-code /srv/opentallas-scratch2/claude/rt,
  26 hard-code /srv/opentallas-scratch2/claude/hub-coord, ~35 read OT_HUB_NAME or special-case the name "intel2" as "this machine".
- Live drivers on intel2: 325 transient user units (kw-* 174, kwp-* 95, ap-* 36, runitem-* 20) + lane watchers; 549 processes with ot-run
  in the command line. These are the parents of the running jobs on all hosts.
- Hub-only state under ~/.local/state (ot-run tickets, ot-sched, ot-auto-export, ot-fleet-live, ms-guard, lane_quota, result-watch ...).
- Other hub-local trees used by cron: /srv/opentallas-scratch2/claude/{fleet-ops-r (4.7 GB), vis-reown, s81-j6-r5, PHYSLOOP/driver, DELETE-SAFETY}.
- Reachability: localhost reaches every host. intel2 and epyc7/8/9/10/13 do NOT reach localhost (`ubuntu@155.103.252.95: Permission denied
  (publickey)`, measured 20:05 from epyc7 and intel2). Hosts call intel2 for: ot-gate-remote merge-now, ot-merge-queue, ot-src-refresh,
  the git mirror (`hub:OpenTallas`), auto-clean inputs.
- Already on localhost: hot standby ~/hub-standby (HUB-LIGHT 12-05; timer every 3 min, STATUS rc 0, lag < 4 min; RUNBOOK.md there),
  ot-run client following hub rt/current, auto-export puller, merged-DRC cron, real-views cron, ot-restore worker (--hub intel2),
  fleet-live push (every 2 min), 60 ot-run client processes of lanes.

### 1a. Classification of every hub timer / cron line
MOVE (coordination; writes ~/coord or launches; one writer each):
  timers: autopilot, autopilot-aux, autoloop-enqueue, physloop-enqueue, fail_route, waiter_fail_relay, watchdog, noprog-stage,
          noprog (hub half), stall-watch, progress-watch, flow-canary, count-hub, count-hourly-hub, signed-store-ingest, ot-auto-export,
          queue-view, hub-sync-status, live-lanes-refresh, table-auto, release-task-watch, route-release-watch-1206, clean4-keep-sync,
          protect-sync, ot-reserve, ot-copy-reaper, ot-retire-superseded, ot-wave-retire (hub half); ot-sched.service (shadow daemon).
  cron:   coord_snapshot, result_watch, flow_health, limit_outage, host_report, e9_free_post, disk_rate, refresh_guard_live, lane_quota,
          derive_gen_hosts, retire_after, root_watch, auto_clean_hub, cbc_fallback_post, ot_wait_rollup, uncounted_signed,
          adv_cache_refresh, lbl_release_tick, vis-reown census (2 lines), orphan_watch, writer_watch, type_status, ms_guard,
          idle_fill, fleet_util (2 lines), tree_verify, fleet_live_sync (LAST, see section 2), ot-sizes-sync, otrun-hub-backup.
STAY on intel2 for good (duties of a build host, same lines exist on every epyc):
  cron ot-heavy-reconcile, ot-udevd-guard, ot-reaper --host localhost, earlyoom_watch, unit_fail_check;
  timers ot-auto-clean, ot-autoclean (--host intel2), ot-sweep, ot-store-gc, ot-unit-hygiene, ot-disk-autoprune, ot-lifecycle,
  noprog (host half); ot-input-holder.service.
RELAY, stays on intel2 until hosts can reach localhost (blocker B3): ot-git-mirror, ot-git-mirror-fetch, ot-merge-queue, ot-redwatch,
  ot-lane-audit, ot-tools-follow, ot-tools-catchup, ot-tools-drift, ot-src-refresh, ot-src-drift, die-ci-commit, die-ci-nightly.
DRAIN on intel2 (never stopped by this move): every kw-*/kwp-*/ap-*/runitem-*/svcwiden-*/lane watcher unit and its ot-run clients.

## 2. Delete guard during the drain (SAFETY RULE 3): DONE and proven
Mechanism in place since DELETE-SAFETY 12-06: fleet_live_sync.py runs on intel2 every 2 min (the one writer of the list); localhost cron
`~/.local/share/ot-fleet-live/push_export.sh` (every 2 min) pushes this machine's ot-run client paths to intel2
~/.local/state/ot-fleet-live/hosts/rtx.txt; the merge covers intel2 + rtx + every host.
Proof (20:01 PST): list header on intel2, epyc7, epyc8, epyc9, epyc10, epyc13 = `# hosts epyc10:3045s epyc13:54s epyc7:52s epyc8:48s
epyc9:54s intel2:56s rtx:55s`, file age 84-94 s on each host. Localhost client dir `/srv/opentallas-scratch2/claude/MERGED-DRC`
(client on localhost, `--hosts epyc13`) is line 498 of epyc13's list; on epyc13 `ot_delete_guard.fleet_refusal()` returns
"a running ot-run client or container on another host names it (fleet live list)" and for a child path "inside a directory a running
ot-run client ... names".
Rule for the move: fleet_live_sync stays on intel2 as the single writer until the last intel2 driver has ended; it moves last
(tool change T1). While it stays, new clients on localhost are covered by the push above.
Known weaknesses (report to DELETE-SAFETY / COORD):
 - epyc10 has been "silent" since 19:08: `docker ps` there takes 55 s, EXPORT_PY's timeout is 40 s -> "docker=no-answer" -> the old
   answer is kept and expires after MAX_HOST_AGE_H = 6 h (about 01:08 PST 12-07). After that, paths on OTHER hosts named only by epyc10
   containers lose the fleet protection. Fix: raise the two docker timeouts in fleet_live_sync.EXPORT_PY (40 -> 150) and export_host timeout 90 -> 330.
 - A host answer older than 6 h is dropped silently (fails open for that host). For rtx this matters once the wave runs here: add an
   alarm when any hosts/*.txt is older than 10 min (step T1).

## 3. Blockers (each stops the writer cutover; all need the owner or a tool change)
B1 ROOT. localhost has no /srv/opentallas-scratch2 and /srv is root-owned. 88 tool files and most units use that literal path for
   hub-local files (rt/current, hub-coord) AND for remote paths, so it cannot be replaced by an environment variable safely.
   Exact command (root, once):  sudo install -d -o ubuntu -g ubuntu /srv/opentallas-scratch2
   Then (no root): mkdir -p /srv/opentallas-scratch2/claude && ln -s ~/hub-standby/rt /srv/opentallas-scratch2/claude/rt  (step C2 moves coord).
B2 DOUBLE LAUNCH. The wave drives every item from a systemd user unit ON THE HUB (kw-*, kwp-*, runitem-*, ap-*) and decides "alive" with a
   LOCAL `systemctl --user is-active` (kit_wave.py unit probe, unit_active_many). A wave tick on localhost over the same state sees all 325
   live drivers as dead and relaunches them. Two safe ways:
   (a) tool change T3 (preferred, no idle fleet): each state row records its driver host; rows driven on intel2 are probed over ssh
       (unknown = alive, never relaunch), their item dirs are pulled from intel2 every 2 min; new rows launch on localhost only.
   (b) drain: `kit_wave.stop` on intel2, wait for all drivers to end (route jobs: many hours to days), then move. Leaves hosts idle;
       against the owner's "keep fleet busy" rule.
B3 NO ROUTE hosts -> localhost. The merge queue, git mirror, tool follow/catch-up and source refresh are called FROM the build hosts.
   They can move only if the fleet key is added to localhost authorized_keys (security change: owner decision; not done here).
   Default taken: they stay on intel2 as a relay ("build infrastructure"), everything else moves.
B4 HUB NAME. OT_HUB_NAME means "the machine this runs on" and several tools treat the name intel2 as local (autopilot.HUB_ALIASES knows only
   epyc1/intel2; `ap.ssh_host: "localhost" if h == "intel2"`; ot-run GATE_NO_HOSTS, HOST_RESERVE "localhost" = intel2 caps). On localhost,
   "intel2" must be an ordinary remote build host with its 150 GB floor and "localhost" (rtx) must never take a heavy job (already enforced by
   machine identity in ot-run NOLOCALHOST-1119). Tool change T2.

## 4. Tool changes (each: branch, tests, ot-push-main; no behaviour change on intel2 until the unit env is set)
T1 fleet/fleet_live_sync.py: HUB from OT_HUB_NAME / hostname instead of the constant "intel2"; local machine exported under its own name;
   LIVENESS_DST from ~/coord; docker timeouts (section 2); alarm line when a hosts/*.txt is older than 10 min. Test: merge() with a
   non-intel2 hub + a fake intel2 answer; existing tests unchanged.
T2 hub name: autopilot.HUB_ALIASES + ssh_host, host_drain.HUB, ot_sched.HUB_NAME, kit_wave PRIVATE_HUB and the `hub="intel2"` defaults read
   OT_HUB_NAME; a hub that is not a build host is never in a host list. Test: the kit-wave fakes with OT_HUB_NAME=rtx and intel2 remote.
T3 kit_wave.py driver host (B2a): row field drv_host (absent = intel2 for rows older than the cutover stamp); probe/collect over ssh for
   foreign rows; launch journal refuses a key whose foreign driver is alive or unknown. Test: state with a foreign RUNNING row + local
   probe "inactive" must launch nothing.
T4 ~/coord/bin/post.sh on intel2 after the flip: keeps appending to intel2 lanes/posts (old jobs); localhost pulls with
   `rsync --append-verify`-free line merge (append-only per file: copy lines beyond the localhost length). queue_view runs on localhost only.

## 5. Cutover steps (after B1 + T1..T4). One writer at any time; every step has a check and a rollback.
C0 (running now) pre-stage: ~/hub-standby/bin/hub-standby-bulk.sh copies kit_wave item dirs, private_specs, jobs (idle IO, 40 MB/s cap,
   log ~/hub-standby/log/bulk.log, skips under 600 GB free). Repeat until a pass takes < 10 min.
C1 Freeze the writers on intel2 (jobs and drivers untouched):
     ssh intel2 'crontab -l > ~/crontab.pre-coord-move; touch ~/coord/autopilot/kit_wave.stop;
                 systemctl --user stop <MOVE timers>.timer; crontab ~/crontab.stay-only'      (stay-only = STAY + RELAY + fleet_live_sync lines)
   Check: `systemctl --user list-timers` shows only STAY/RELAY; `pgrep -fc ot-run` unchanged (+-finishing jobs); no new kw-* unit for 10 min.
   Rollback: rm kit_wave.stop; systemctl --user start the same timers; crontab ~/crontab.pre-coord-move.
C2 Final sync + flip coord: run hub-standby-sync + bulk with --delete; `git -C intel2:coord` has 0 unpushed commits (hub_git_sync);
   mv ~/coord ~/coord.pre-move-1206 (localhost lane tree, 17 GB; its lanes/* cron scripts are re-pointed), mv ~/hub-standby/coord
   /srv/opentallas-scratch2/claude/hub-coord, ln -s it to ~/coord, copy lane-only files back with rsync --ignore-existing.
   Copy hub ~/.local/state/{ot-run,ot-sched,ot-auto-export,ms-guard,result-watch.json,lane_quota_state.json,...}.
   Check: `git -C ~/coord status` clean vs coord/state; kit_wave_state.json sha equal on both sides. Rollback: undo the two mv.
C3 Start services on localhost one at a time, each checked for one cycle before the next (log line + no duplicate launch in
   autopilot/launch journal): queue-view -> count-hub/count-hourly -> signed-store-ingest -> ot-auto-export (single flock; stop the
   localhost */5 puller first) -> watchers (stall, progress, noprog-stage, fail_route, waiter relay, watchdog) -> cleanup-liveness
   (auto_clean_hub, tree_verify, retire_after, ot-retire-superseded) -> autopilot-aux -> autopilot (first tick with kit_wave.stop still
   present: must launch 0 and relaunch 0; then rm the stop file) -> autoloop/physloop/idle_fill.
   Rollback of any service: stop it here, start it on intel2 (state is rsynced back first: intel2 copy is at most one cycle old).
C4 intel2 ~/coord: write MOVED.md at the top ("authoritative copy is localhost ~/coord since <time>"), keep post.sh working; localhost
   pulls intel2 lanes/posts + driver item dirs every 2 min (T3/T4) until the last intel2 driver ends.
C5 Last: move fleet_live_sync (T1) when `ssh intel2 pgrep -fc ot-run` is 0 apart from STAY services; then remove kit_wave.stop residue,
   update OWNER-RULES-1206.md, resume_brief.txt, lane briefs ("Hub = localhost ~/coord; intel2 = build host + git/merge relay").

## 6. What keeps running on intel2 and until when
- Drivers and clients of running jobs: until each job ends (no forced end).
- fleet_live_sync: until the last intel2 driver ends (C5).
- RELAY services: until the owner allows hosts to reach localhost, or for good.
- STAY services: for good (build host).

## 7. Disk on localhost
/ has 2.3 TB free of 3.7 TB. The move adds ~37 GB (coord) + 0.6 GB (rt/current). ~/hub-standby/rt keeps 103 old rt versions (58 GB): prune
to the newest 5 at C2. Floor: bulk script refuses under 600 GB free; nothing here runs a heavy job.
