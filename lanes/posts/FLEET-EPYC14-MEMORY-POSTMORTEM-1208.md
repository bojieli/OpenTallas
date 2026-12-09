# epyc14 memory incident, 2026-12-08 20:43-20:54 PST (04:43-04:54 UTC)   [FLEET]

## What ran
- epyc14 (1 TB). DIE-ASSEMBLY chain3 (DIE-S1-OTHERS/cnt) ran its column check as ONE admitted ot-heavy unit, oth-ubuntu-2534188-1796790351, admitted at 200 GB; it started 6-10 docker containers of 55-89 GB each (cap 100 GB, die class): 328-650 GB. A second unit, oth-ubuntu-1398539 (3 containers, 242 GB), the tile planner oth-ubuntu-2557169 (7 containers, 128 GB) and DIE-QC's planner (one container, 238 GB, cap 320) ran alongside. Container memory was outside the unit's scope, so admission never saw it.
- MemAvailable fell to 2-3 % (4-26 GB) at 04:42 UTC.

## Kills (earlyoom, 34 process kills, 22 job deaths, 04:40-04:54 UTC; EXTRACTED from earlyoom journal and ot-deaths.log)
QC: cbf_q01_s2 detail route at 70 % (unit 29018-1796756266, exit 143), sle_fe_v2 (CTS, 137). Columns: h10_r0_p4 pv07945c1e and pvcc166a6d (x2), h9_r1 pvbb600efe pve273b259 pva7e46565, h9_r0_p2 pva2793873, h9_r0_p6 pv0012ba28, h9_r0_p4 pv91095415, h10_r2 clac068e56, h9_r0_p5 pvc1b82625. KV: kv3_hgi_v2__cle0015330 5_2_route. S81: svc_hi t3_rs placement, dsdv mus_C GRT, leaf t30 stage-2 ECO, short check so_2488368. No HEAD job died. Owners told 21:55-22:10 PST; resumes: COL-FP 4 on epyc14 (checkpoints), COL-CREDIT 3 duplicates, SIGN-S81 t30 on epyc8, QC-PLACE sle_fe_v2 on intel3; QC-SIGNFIX restarted cbf_q01_s2 from global route (progress lost).

## What changed
1. DIE-ASSEMBLY stopped oth-ubuntu-2534188 (epyc14 back to 333 GB free, 633 GB available); its column check reruns on epyc7, 3 x 45 GB under ot-run admission.
2. main 69bf65ad3d4 / 2e6e..: ot-oom-rank protects QC/HEAD routes at any age and any stage-5 route after 1 h (cbf make was still oom_score_adj 500).
3. main (ot-heavy-docker FANOUT_GATE): a unit's second and later docker run waits until MemAvailable >= 64 GB + max(declared, 0.6 x cap), at most 30 min, then proceeds; OT_HEAVY_DOCKER_GATE=0 disables. Only units started after about 21:30 PST have it (units pin their rt copy).
4. epyc14 held for new work 20:59-21:3x (FLEET-DIEMEM), then released; the FLEET-DIEROUTE hold (19:03 on epyc7/8/9/10/14) is lifted on every host (22:00 PST): it was a non-memory admission gate and cost QC-SIGNFIX four coll_core deaths.
5. Open: running units that fan out under one unit (tiles_chain3_tiles, tiles_headcnt_fix_t13/t14, tiles_qc8r_tiles, tiles_qc8r_fix_t26/t27/t28) are not charged; owners asked to submit each worker as its own ot-run --mem job.
