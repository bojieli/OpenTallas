# UNIT-FAIL 2026-12-13 23:25:01 (hourly; failed systemd user/system units per live host)
intel2: ok
epyc7: ok
epyc8: ok
epyc9: ok
epyc10: ok
epyc13: ok
epyc14: ok
intel3: ot-disk-autoprune.service

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
