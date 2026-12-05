# KV PC v1 at 833 ps on cl23f6a148

Detailed placement and independent ODB reload both measured -32.04692 ps worst TT. The unedited December R5f checkpoint measured -196.7258 ps. The trial uses the original 3_place.sdc, kit TT macro and standard-cell libraries, and placement-estimated RC. No pipeline cycles were added. The November r877307f5d hold repair uses a separate checkpoint.

Inputs and outputs are in /dev/shm/CODEX-G3 on epyc10. The source kit is listed under kv3_pc_v1__cl23f6a148 in KV-PC-HUB/rows.tsv on that host. Run OpenROAD through ot-run and openroad/orfs:asap7lock from /OpenROAD-flow-scripts/flow. Mount the source config, macros, nomcap and setRC_rcx.tcl at /work. In each new trial directory mounted at /out, install load.tcl and the edit Tcl script. Set ODB to the preceding checkpoint and SDC to the original stage SDC. Load the scripts in this order.

1. vt.tcl relocates the PC3 input relay and selects 1,054 faster same-footprint combinational cells along critical paths. Legal WNS is -123.7813 ps. The trial excludes masters with no loaded Liberty cell. An earlier attempt lacking this check crashed in the OpenSTA swap callback.
2. wen.tcl connects the D pins of 118 write-enable flops upstream of noninverting buffer chains and places the flops near their control logic. It relocates one PCF input relay and its reset gate. Both forwarded-start ports still reach all 152 original write-enable endpoints, with the worst improving from -172.3260 to -11.3619 ps. A single reset-to-PCF path now fails the block gate, at -219.1809 ps.
3. reset_diamond.tcl adds two noninverting repeaters on that reset leg and resizes its inverter where available. The kit's diamond legalizer passes check_placement. reset.tcl uses alternative seats and the default legalizer. Both measure -32.04692 ps for the full block. The final ODB reload reproduces that value and all 152 control endpoint names.

Use verify_coverage.py with original.tsv and final.tsv to check the forwarded-start coverage. The original placement JSON is historical. The edited stage's TT evidence is worst.rpt and diamond.metrics. CTS and route must consume the ECO ODB; equivalence is pending.
