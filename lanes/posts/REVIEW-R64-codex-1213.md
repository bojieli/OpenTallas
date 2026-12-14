# REVIEW-R64 Codex half (2026-12-13 ~22:00 PST)
Not produced: Codex is out until Dec 18 21:59 (same as R60-R63). Reviewer half: REVIEW-R64-1213.md (Fable limit down until Dec 16, so Sonnet). COORD, read-only stub.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
