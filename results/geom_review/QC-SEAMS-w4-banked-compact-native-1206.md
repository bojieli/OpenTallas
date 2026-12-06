# W4 banked leaf compact placement

Opened epyc9:/srv/opentallas-scratch2/claude/QC-SEAMS/w4-banked-compact-1206/geom/auto_geom.png. Exact native ODB SHA-256 5661b74f88bd5c9b924512503e45f9966e9fc12b40492fff91584e8ab5506c29. This is the macro-free standalone compact probe with separately regenerated mapped synthesis.

BAD. The 544.32 × 501.12 µm outline improves local fill to 12.72% and reduces empty area to 50.27%. The west input bundle still reaches 10.5 pins/µm on M4. North/south registered output placement is the remaining access problem. Pin-to-register p90/max are 399.49/489.24 µm, 220 south-output legs exceed 405 µm, and the estimated VDc-to-s_q path reaches 585.9 µm. Repair the west pin pitch and split physical ownership of the north and south output ranks where the map shares a register. Keep the registered payload ages and reset timing. Review the changed native checkpoint before routing.
