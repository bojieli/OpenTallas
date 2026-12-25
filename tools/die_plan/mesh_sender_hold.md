# Measure east-strip launch timing on the HEAD input window

The TERM27657 input window connects three copies of the east strip to the mesh. Each strip has 65 transmit outputs on the same edge as the reverse capture bank. Shifting the shared clock also moves reverse capture and the incoming stage-to-stage checks. This diagnostic targets only the single-load connections directly before the 65 transmit output buffers.

Use the same physical parent, clock extraction, mode straps, OpenSTA binary and library sets for both measurements. Each analysis root contains separate TT and FF directories with the native die_sta.json files. The two runs must use the same extracted sender and receiver views.

The 3,958 stitched nets include 24 routed parent connections with extracted parent RC. These carry six forwarded clocks and 18 controls. The other 3,285 input data bits use physical abutment and stitched child RC. Each TX group directly abuts on 33 M4 and 32 M6 pins. The clock tree uses 649 port nets.

Generate a trial for an isolated copy of the routed sender using a DEF exported from the same ODB as its Verilog and SPEF. The stage count is explicit. Nine is the measured experiment on this layout.

```sh
python3 tools/die_plan/mesh_sender_hold.py baseline original_sender plan original.def --stages 9 > plan.tsv
```

Review the output list against the live copy before inserting. The plan uses the existing OT_PRD_HOLD_PLAN interface of post_route_drv/hold_eco_internal_insert.tcl. For the shortest Manhattan path through a fixed set of available sites, set the global Tcl variable ot_hei_order_chain to 1 before sourcing the insertion script. This option applies to internal, single-load links with two to ten stages. It uses instance origins, keeps every chosen site and row orientation, and does not predict post-route RC. Leave the variable unset for the default site order. Combining chain ordering with ot_hei_wire_window is rejected before any edits since changing the site order could invalidate the wire bound.

Require the expected number of inserted cells. Freeze unrelated wires, re-route the touched nets, verify shape and terminal equality elsewhere, then re-extract RC and rerun both corners with the new sender. Check power, transition, capacitance, PG connectivity and internal sender timing separately.

```sh
python3 tools/die_plan/mesh_sender_hold.py baseline original_sender compare trial updated_sender
```

The comparison rejects missing groups, changed donors, unproven forwarded clocks, changed unrelated seam or skew measurements, and nonpositive setup or hold on a targeted group. It reports the measured pair skew as a diagnostic. The window excludes other die interfaces, and it can retain existing violations outside the three targets. Neither command authorizes release or changes a kit, ledger or signoff receipt.
