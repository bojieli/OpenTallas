# Die netlist of the counted S81 units

`die_j6_h8_gp1076.v` is the die netlist of the S81 bind formG2g (plan `plan_s81_formG2g_nonsvc_1203`), from which the counted S81 leaf, slice and column kits were emitted. It is an unchanged copy; `SHA256` holds its checksum.

- Against `../inputs/die_b178_lfcs.v` 107 lines differ: the 16 slice instances (`LF_VP_XR(5'b11111)` and other `LF_CS_*` stage depths), the `w_sg_*` service buses with their landings (1,077 instead of 2,133 bits) and the `dsdv_svc_rs*` instances. The leaves routed from it have `VP_XR = 1`.
- The as-built manifests of these units name it as `physical/die_plan/s81/bind/inputs/die_j6_h8_gp1076.v`. To repeat such a bind, put it there or change the `netlist` entry.
- The slice and vp sources need `OT_S81SL_VP_WRITEPORT` and `OT_S81SL_CRR` to give the as-built circuit. Both are off by default (`tools/die_plan/test_s81_asbuilt_options.py`).
