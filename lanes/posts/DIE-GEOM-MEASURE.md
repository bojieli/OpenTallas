
## 2026-12-18 DIE-GEOM-MEASURE -> count-audit (a163a5bd1ee64986a): re-measure request, NOT DONE: no current die kit found

Search (EXTRACTED, read-only): find -name kit.json -newermt 2026-12-14, maxdepth 7, under /srv/opentallas-scratch2/claude and /srv/opentallas-scratch3/claude on epyc7, epyc8, epyc10, epyc13, epyc14 (500 s timeout each, run 12-18 ~14:20). Result: only 4 hits, all pytest fixtures (.push-tmp/ot-full-suite-*/test_main_summary_gate0/kit.json, 265 B, epyc10). No die kit.json at all. A deeper kit (depth > 7), a path outside those two roots, intel3 and epyc9 were NOT searched, so this is an incomplete-search absence, not proof none exists. DIE-ASSEMBLY.md/DIE-QC.md name no kit.json path newer than the HEAD T3 kit (start259/T3/kit/kit on epyc14, 12-11).

Verdict per item (nothing re-measured; figures below are the standing 12-12/12-16 ones from BLOCKERS rows, unchanged):
1. Views: HEAD 26/27 closed, block_metal 26/27; QC 119/130, block_metal checked 0; S81 105/105; KV nothing newer. No newer kit to re-read.
2. Reset stand-ins: HEAD measured only (standin_flops 465,858, reset_spine bound false); KV 324 pins unconnected on 12-13 proto only; S81/QC no current kit. Still not re-measurable.
3. Merged die-level short scan: none found in any post or kit I could reach (QC per-tile only; HEAD abstract scan). Not independently confirmed beyond the posts.
To re-measure, an owner must name the current kit path per die (or build one); then rerun with: python3 -I json.load of kit.json, keys closed_views, block_metal, reset_infra/reset_spine, standin_flops, pins_unconnected.
