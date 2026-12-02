# HEAD W14a truthful native r21 full-die allocation

The reviewed pre-route plan is the stock 600 µm tile plan at 2.7 µm offset for native checkpoint `8b92df9882112828b3db12113fd12e4d2e3d6d27abd0417da5032fef5cc2c111`. The stock planner emitted 775 tiles with work, 50,508 routable nets, 4,808 crossing nets, and 4,963 shared terminal allocations. It found no bisected clock cells or missing seam tracks. The active pruned replay verified the identical checkpoint digest, grid and terminal coordinates and recovered the same 4,963 allocations.

![Exact reviewed seam allocations and thin guide crossings](r21_native_preroute.png)

The 48 thin clock-guide allocations include 41 on M5, six on M4 and one on M8. The smallest represented depth is 0.370 µm. The 57 incident tiles form a separate late-routing cohort. A read-only check traced all 296 target clock inputs to their unique root and found zero of the thin net names on those paths. That count includes ctl 64, lep0N 220, turnE0a seven and turnE0b five. Actual distributed detailed routing and merged electrical connectivity remain the acceptance measurements.

The first eight already-written pruned cuts were admitted for stock routing on epyc9 and epyc13. Their largest checkpoint was 40,592,874 bytes. The two first live route claims were `t0_12` and `t0_19`, respectively. The local readiness retry addressed an ownership mismatch between the root-owned planner directory and the worker. It retained the same checkpoint, route settings and tile data. The source change makes future planners create working directories as the workspace user so ready tiles can overlap cutting.

The durable route driver selects actual completed cuts, measures the largest in each cohort, reserves current storage, and uses the stock shared claim directory with one attempt per tile. It stops its own worker clients if the adopted plan changes. The exact East-turn route and merge use the independently reserved t29_24 canary. The eventual stock same-checkpoint merge is armed after the cut producer and cohort workers finish. Its full or partial status will be visible in the run's geometry report.

| Raw artifact | Exact pointer |
| --- | --- |
| Candidate and worker records | `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native` |
| Saved seams | `55c157e6706ca35468a1f9181fcbde43019467b56ffaae1522fd76930778cf92` |
| Saved thin crossings | `2555d0effefc7038729c7fd2a77babb1ec31729ae8871d3085b6b3b0d531b978` |
| Saved grid and cut manifest | `4f009652c0706c5b7d5ab9ba127cf36f546b129fc91dbf87c84dfdf6e73c43bf` |
| Reviewed physical ancestry | `review/thin-clock-ancestry.log` |
| Early matched cohort and bytes | `review/initial-cohort.json` |
| Ongoing distributed route | `academic-head-r21-native-route-1201.service` |
| Same-checkpoint merge continuation | `academic-head-r21-native-merge-1201.service` |
| Review branch | `codex/die-integ-native-clock-drop-1201` at `58c4305dd7a`, 34 focused tests |
