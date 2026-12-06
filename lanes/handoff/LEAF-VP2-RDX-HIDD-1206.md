# S81 VP RDX and HIDD on the merged source

Native component RTL at `913dfe71649`; both comparison arms have HIDD enabled. RDX is disabled in the baseline and enabled in the candidate. The bench compares all valid lane inputs, counts observed scheduled operations and compares public VP outputs on their declared output calendars. GAIN, HLOAD, RDOUT, NORMR and the SU row-extension read have one added edge. POST writeback, HR, immediate NORM, SU command forwarding and fault timing are same-cycle.

Both candidate seeds passed 35,959 cycles each with zero output mismatch cycles and zero HIDD lane-pin mismatch cycles. Seed 1 covered 192 GAIN, 224 HLOAD, 56 RDOUT, 1,250 extension reads, 14 NORM, 12 NORMR and 976 POST writes. `OT_S81SL_VP_MUT_RDXTAG` seed 1 caused 1,037 lane-pin mismatch cycles and 3,496 output mismatch cycles. The other negative controls continue in epyc9 `oth-ubuntu-1184406-1796586012`, `/srv/opentallas-scratch2/claude/LEAF-VP2/rdx_hidd_1206`. Read `otrun_admitted.log`, `tag_mutant/run_s2.log` and `stale_calendar/run_s*.log`.

The bundle preserves the bench source, build instructions and first results. Recreate its `src` directory by archiving the paths in `files` from `913dfe71649`. The test covers the merged component source. The separate t74 b0gap floorplan, bound variant kit, ENG op14, and the KV x-port loop retain their own qualification.
