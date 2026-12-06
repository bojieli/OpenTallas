# Wave placement review, 2026-12-06 11:40 PST

## KV kv3_hg_v3, attempt 1

Viewed epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_hg_v3/gen/kv3_hg_v3/review/{macro_pg_overlay,flight_lines,rudy}.png. BAD. The 36 macro placements form a regular grid, but the narrow horizontal crossings and the central column concentrate routing demand. The PG overlay shows zero pin-strap intersections across 34,457 macro pin rectangles. The database has no halo metadata. Placement-estimate setup WNS is -1887 ps with 249 endpoints below -150 ps. The flight-line renderer mapped zero endpoints, so the picture cannot locate those worst paths. Put the strip and relay changes into the successor form and use its timed placement to check which crossings improve.

## QC slw_fe_v2__cle312294d, attempt 2

Viewed epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_fe_v2__cle312294d/attempt_2/gen/slw_fe_v2__cle312294d/run/layout_review/place/{layout,density}.png. BAD. The macro-free relay placement has a narrow centerline and a dense central lump, with separate hot spots on the boundary. The report measures 91.9% peak local density and 664.7 um fanout spread. Seat the long fanout and boundary repeaters closer to their sinks and distribute the central stages along the pin bands. The images contain no neighboring partition for a pin-by-pin abutment check.
