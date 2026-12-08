# FLEET: hard-coded host lists missing intel3 / epyc14 (2026-12-08)

Live hosts: intel2, epyc7, epyc8, epyc9, epyc10, epyc13, epyc14, intel3. Never add terminated hosts.
Method: scan of hub timer/service scripts, rt/current tools, coord/bin and tools, and scripts of running processes (hub and localhost).
A list built inside a one-off shell wait, or from only one or two host names, can escape this scan: check your own.

## Fixed by FLEET
| tool | was missing | note |
|---|---|---|
| coord/tools/release_tree_plan.py HOSTS (counter) | intel3 | pushed 04a4d0963c3 |
| coord/tools/signed_store_ingest.py LIVE (ingest) | intel3 | pushed 04a4d0963c3 |
| ~/bin/protect-sync.py, ~/bin/clean4-keep-sync.sh (cleanup protect lists) | epyc14, intel3 | also named terminated intel1/epyc2; verified 3/3 files on intel3 |
| ~/.local/bin/ot-reserve (die-waiter reservation) | intel3 | was calling terminated epyc2, intel1, epyc4 |
| ~/.local/bin/ot-sizes-sync, earlyoom_watch.sh | intel3 | |
| ~/merge-queue/bin/lane-remote-audit.sh | epyc14, intel3 | |
| tools: ot_cas, auto_owner/stall_watch, ot-gate-once defaults | terminated hosts removed | commit 1b0c43a8adb (push in progress) |

## Already complete
ot-run, ot-fairshare, watchdog (wave_jobs.FLEET), auto_export, kit_wave.json, ot-tools-follow/drift (drop-in), kit sign-off tool swap.

## For the owning lane to fix
| owner | script | missing |
|---|---|---|
| STACK-TOOLS | coord/tools/kit_hooks/run.sh (edits live kits' hooks) | intel3 |
| STACK-TOOLS | LAYERS2/headqc.py; lanes/evidence/LAYERS2/pinland/pinlandsweep.py | epyc13, epyc14, intel3; intel3 |
| AUTO-CLOSE2 | AUTO-CLOSE/ac2watch.py | epyc14, intel3 |
| COL-CREDIT | COL-CREDIT/cfg7/roll.sh, gwatch.py, keepall.sh | intel3 (keepall also epyc14) |
| COL-FP | COL-FP/colfp_retry.sh | intel3 |
| S81-WIDEN-BIND | hub ~/wb_chan_all.sh and its wait loop | epyc14, intel3 |
| S81-LEAF-ERR | hub ~/leaferr_tools/patrol_hub.sh | intel3 |
| S81-DISPATCH | lanes/evidence/S81-DISPATCH/export.sh (export) | epyc14, intel3 |
| S81-LEAF-SVC | private_specs/S81-LEAF-SVC/watch.py | epyc14, intel3 |
| QC-PLACE | QC-PLACE/qcp_watch.sh; tmp/qcplace/bin/qcp_when_free.sh, qcp_bind_then.sh | intel3 |
| SIGN-QC-HEAD (and qcsignfix) | scratchpad sqh/mon_all.sh; tmp/qcsignfix/qsf_auto.sh, qsf_watch.sh | intel3 |
| SIGN-S81 | scratchpad signs81/watch.sh | intel3 |
| S81-SVC | scratchpad S81-SVC/watch.sh | epyc14, intel3 |
| S81-DSDV | scratchpad dsdv/watch3.sh | epyc14 |
| MDRC-CORES | localhost ~/bin/ot-merged-drc/cron.sh and holders/*.sh | intel3 |
| explorer owner | tools/fleet_viz/layout_store.py per-host roots (layouts there may not be found) | epyc14, intel3 |
| merge queue | tools/fleet/ot-merge-queue GATE_BUILD_HOSTS (its test already fails on main) | epyc14, intel3 |

## Dormant (no timer runs them; fix before next use)
coord/bin/near_close.py, stand-down.sh, unit_fail_check.sh; coord/tools/route_results.py, rsz_crash_watch.sh; ~/bin/kitops6-slangwait.py.

## Needs a decision
localhost PID 2019484 (old session's killreport.sh, ADMIT-TUNE-1) ssh-es terminated intel1 and epyc2 every hour and posts to
COORD-REVIEW-QUEUE.md. It is not mine; I have not stopped it. Recommend stopping it.
