# JOB-CENSUS 2026-12-06 ~14:45 PST (FLEET-OPS-R5)

Method: `docker ps` + `docker stats` + log activity (20 min) + container mounts (owner dir) + lane post mtime, on epyc7/8/9/10/13 (77 containers on epyc8/9 inspected in full; epyc7/10/13 age census only). Full per-container table (host-less, epyc8+epyc9): scratchpad census.txt of FLEET-OPS-R5.

## Stops (exact container/unit; each reason recorded; none was iterated by a live lane)
| host | container | unit | GB freed | reason |
|---|---|---|---|---|
| epyc8 | drcabort-router-3155399 | oth-ubuntu-3154267-1796489987 | 27.6 | TOOL-ABORT p5 tool-validation replay, 22 h, lane post 12-05 18:16 (12 h stale); the abort question was already answered (DPL replay past abort, measured), not a signoff row |
| epyc8 | otc-3834696-24385 | oth-ubuntu-3834444-1796474783 | 9.6 | KV-HG-TILE-w geom_grt, 26 h, GRT "extra iteration 33/50", 0 log lines in 20 min, lane post 12-05 05:06 |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | (CODEX-AJ pmem8) | 10.3 | CODEX-AJ memory-mapping probe, 18 h silent, lane post 12-05 17:00, no row depends on it |
| epyc9 | dpkit-kv3_pv-985998 | oth-ubuntu-947626-1796482749 | 34.4 | old PV route 24 h, DRT 205k violations at 30% (measured) on a netlist the PV plan replaces (CODEX2-KVPV / KV-PVROUTE: v2-detour arms now the route) |
| epyc9 | dpkit-coll_core-2559779 | (QC-RESIDUE coll_r1) | 37.0 | DRT iteration 2 at 277,712 violations after 22 h (292k -> 277k, about 5% per iteration): cannot reach DRC 0 |
| epyc9 | dpkit-KIT-1986106 | oth-ubuntu-1985167-1796505670 | 27.0 | COL-STUCK37 original colstuck-repD2route, silent; superseded by healed D2ck route (KIT-2976598, running) per COL-D2-RESUME 12-05 17:35 |
| epyc9 | dpkit-hd_lep0N_h-3744004 | oth-ubuntu-3732599-1796499937 | 6.0 | HEAD-PDN copy 19 h, GRT extra iteration 14/30, lane post 12-05 16:05; hl10/hl11 (HEAD-HL8) are the live arms |
| epyc10 | dpkit-hd_lep0N_h-2228881 | (HEAD-CTL-SHIFT v4a0) | 6.0 | 26 h copy from the 11-30 wave, lane post 12-05 08:49 |

Freed (RSS of stopped containers): epyc8 47.5 GB, epyc9 104.4 GB, epyc10 6.0 GB, epyc7/epyc13 0.

## NOT stopped, with reason
- dsdv_slice_lepw_mu_C__t1: epyc7 18 h is DSDV/pg1 (DSDV-PG), epyc8 13 h is SVC2/pg2 (SVC2 lane, 1000 log lines/20 min): different gen dirs and lanes, NOT exact duplicates; both live.
- hd_lep0N_h hl10 / hl11 and hd_lep0N hl11 (HEAD-HL8, epyc9): live arms.
- p3ovf-route-v1 (epyc10, 17 h): lane ended but job is mid-DRT (60%, 70 violations) and could sign; left running, needs a harvest owner (recommend NEARMISS).
- epyc13 kv3_pv_v3e (24 h, setup -155 ps in its repair table): looks hopeless but epyc13 is outside the epyc8/9 priority and KV critical path was excluded; recommend KV-PVROUTE rule on it.
- epyc8 col_h10_r0_p1 pvd7af8531 (S81-NNFD-R3, 2 days, 43.6 GB): DRT iteration 14, violations 814 -> 770 (still moving); lane ended 12-03. Recommend S81-COL-REP decide; it is the largest remaining low-value candidate.
- epyc8 CODEX2-QCSUC cl19 export (42 GB, 11 h) and codex2-colrep-route upper (22.9 GB, silent 11 h): lanes still posting (06:38); candidates if COORD wants more headroom.
- 262 h QC-DRT-TAIL waiter and 62 h S81-CALVIEW while-true: not found any more on epyc8 or the hub (already gone). Hub residue: `tail -n0 -F .../opus-fix-s81-colrom-r6/bindEH.log` pid 37177, 13 days, harmless, left.

## Admission result (COORD priority)
Before: epyc8 MemAvailable 84 GB, epyc9 247 GB(buff/cache incl.). After stops: epyc8 about 118-128 GB, epyc9 about 290-318 GB. epyc8 target of +150 GB headroom NOT met (+44 GB; refilled by other lanes' arrivals as freed); the 18 SVC-ARRIVAL ladder gen jobs (12 GB each, --hosts epyc8) were still queued at last look (~14:45); none had been admitted yet. epyc9 +100 GB: met (HEAD gates are no longer memory-bound there, HL8 hl11 admitted earlier). To clear epyc8 further without breaking rules: pin-free option is ot-run rerouting of the --hosts epyc8 ladder to epyc9 (114 GB free) -- ladder jobs were launched with --hosts epyc8, COORD/SVC-ARRIVAL decision.

## Ended Codex lanes and orphaned work (LIVE-LANES now marks ENDED-codex)
- CODEX3-QCSEAM (ended 02:41; post refreshed by a monitor): two reset-hold ECO routes in DRT with no verdict (W3/W4 receiver reset hold -94.3 / -57.7 extracted). Recommend owner QC-PUB + a fresh Sonnet lane QC-SEAMS (its row r002u fails since 02:02).
- CODEX3-QCNKH (ended 05:24): nk 5a5bf603 related-pair skew 466/373 ps above the 80 ps rule, full LEC pending, fresh DRC 456. Recommend QC-INTEGRATOR (already retargets parent merged runs to nk).
- QCNODE (ended 01:53; not in LIVE-LANES): ECO routes for node a0k10t (fresh DRC 233) unfinished. Recommend QC-RESIDUE.
- CODEX3-KVPVROW (ended 04:09): v12-a probe unharvested (plateau ~6.5-8k overflow same as v7/v12e). Recommend KV-PVROUTE.
- CODEX3-KVEC (ended 04:54): KV ec fresh-DRC 257, ec3/ec4/ec7 equivalence not equivalent. Recommend KV-DIEPLAN-J / LEC-NEW.

## LIVE-LANES rebuild
~/coord/lanes/LIVE-LANES.tsv rewritten from post mtime (backup LIVE-LANES.tsv.bak-census-1206): columns now include model and post_age_h. Result: 50 live (post <= 8 h), 4 ENDED-codex, CODEX2-BFT 10 h stale, TOOL-ABORT 12 h stale, MERGED-DRC 71 h, kw43-wave-1109n 205 h (ended). Model column: CODEX* = codex; others have no per-lane model record on the hub, labelled agent-id-fable-or-sonnet / sonnet-default (default per owner 11-29), not verified per lane.

## Addendum 12-06 (COORD FLEET-TRIAGE tier 1 + stale waiters)
Stopped by exact unit: epyc8 dpkit-svc_hi_dsdv_svc_rs__t4-1040460 (oth-ubuntu-1038903-1796537568, SVC-ARCH row3 probe, 3.5 GB, post 12-05 22:11); epyc7 dpkit-dsdv_slice_c1x_C__t9-2232107 (DSDV d1, 4.8 GB, DSDV-PG pg3/pg4 are the live arms). Earlier stops already covered drcabort-router, otc-3834696 and epyc10 hd_lep0N_h-2228881.
Killed 10 stale ot-run waiter clients by exact PID (noprog smell/vis_review requests from 11-25/26, ~10.4 days old, host-pinned to old host names): epyc8 22068 1926062 3239012 4017656; epyc10 68583 211208 750724 974009 1634432 3267479.
NOT done, awaiting direct owner confirmation: tier-2 stops (LEC-NEW epyc13, CODEX2-KVPV v2 runs, eco2-base-652083, CODEX-Y v12e), PG-AUDIT / QC-PUB-R6 / noprog-review waiters, hub scratch2 mass deletion, COREGDS-PACK deletion/archive, and removal of hold-back logic from ot-delete/protect.d/retire tools. Reason: the instruction reached me only as a relayed coordinator message (owner approvals are not relayable per standing rule), the preamble says delete only what I created through ot-delete, and these are irreversible whole-fleet deletions plus removal of the safeguards. Needs the owner (or an owner-signed brief) and RETIRE-FIX.
