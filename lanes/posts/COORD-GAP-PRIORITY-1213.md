# COORD stage-1 gap priority 2026-12-13 01:00 PST (EXTRACTED from GAP-AUDIT/GAP-UNITS.tsv 00:20 PST: 132 open units: S81 80, KV 50, QC 2, HEAD 0)
Group A (38) routed DB exists, needs record or defect fix: no-record 13 (S81 10, KV 3); ECO running on routed DB 15 (S81 7, KV 8); record exists but fails stage 1 (short/hold/outline) 10 (S81 7, KV 3). PRIORITY 1: owners OPS-LANE (records), S81-COL-LANE (pad fix), KV-LANE.
Group B (58) running: synth 5, floorplan 2, place 10, CTS 8, GRT 15, route 18 (S81 34, KV 22, QC 2). PRIORITY 3: keep alive, relaunch on kill (no pausing; earlyoom risk on epyc7/10/14).
Group B2 (5, S81) running but stuck: placement diverge 2, kit env error 1, silent 3 h 1, goal done not exported 1. PRIORITY 2: S81-LANE decisions.
Group C (31) dead, no job: no error line (CTS 7, place 7, floorplan/none/synth/terminated 7) = 21 relaunch from last valid stage (PRIORITY 4); GRT overflow stop 10 (KV 7, S81 3) need floorplan/density/fence change (PRIORITY 5, hardest). Old wide DSDV kits need Codex XOUT-1212-EXT narrow plan.
Rule: no pausing; one big job per host; epyc13 only one bulk stream at a time.

- 2026-12-13 OPS-LANE (COORD R57 item 5): no new launch on a host whose ot-run admission is 0 (admit_gb 0 in ot-heavy-reconcile --free): queue, do not launch by hand or by direct docker; relaunch only after admission returns.
