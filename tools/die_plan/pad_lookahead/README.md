# Pad look-ahead (class PAD-LOOKAHEAD)

Design note of lane SLE-CTL-RTL, 2026-12-22. Unit: QC `sle_ctl__cla4f6f12f`.

## What is measured

Source: the routed database of `QC-SLECTL-1215/armB_H9D` on epyc10 (`6_final.odb` sha256 `5ed12eb12f78…`, final SPEF, kit
SDC, TT libraries of the kit). My own read-only STA reproduces the kit report: WNS −401.21 ps, TNS −52,709.14 ps,
541 violating endpoints, 379 of them below the accepted −42 ps. The endpoint list is
`SLE-CTL-RTL/sta/out/endpoints.tsv` on epyc7 (sha256 `f59b07b96728…`).

The 541 endpoints are two classes, not one.

| class | endpoints | below −42 ps | worst | path |
|---|---|---|---|---|
| A: rp write select | 473 | 344 | −401.21 | `u_r8b_strap_r8pad_u_rp_chd_q_1` pad flop → strap tap mux → `u_u_rp` select AND3 → vtw mux → `u_ist_x_su_c_p2_o_0` (421) and `u_ist_x_su_c_p1_o_0` (52) |
| B: tap macro launch | 66 | 35 | −153.15 | hard macro `u_u_tap` output → first stations `u_ist_b_hw_hc2_o_0` (31), `u_ist_b_hw_hc1_o_0` (33), and two `hc1_o_0 → hc1_o_1` hops (−72.42) |
| other | 2 | 0 | −9.68 | one `u_tap → b_hw_hc0_o_0`, one pad → `u_u_ctl/chd_q` |

Class B does not pass through `u_rp`. Nothing in this change touches it; it needs a seat or macro-launch fix of its own.

Segments of the worst class A path (data 1,131 ps from launch clock edge to the D pin, plus 93 ps of clock skew against it):

| segment | ps |
|---|---|
| pad flop clk→q and inverter | 71 |
| 7:1 strap tap mux of `ot_dp_dly_cnt` (AND2, AO32, OR5, AO22) | 125 |
| `chd_q[519]` broadcast to the 89 select AND3 (6 buffers, fan-out 22 and 15) | 381 |
| AND3 of the write group | 86 |
| select to its mux bits (3 buffers) | 191 |
| mux (AND2, AO21), 4 buffers and wire to the station flop | 277 |

Every class A endpoint goes through the select; no path that carries only data fails.

## Why not the two forms on the table

`qfd_dv_s8_rp1` is combinational from `chd_q` / `tw_*` to `vtw_*`, and its inputs are aligned by the R8 pad of the bind
(fixed common pad + per-instance strap count). In this unit `cmd_q[115:34]` arrives with pad 0 (`x_fw_p2_i_q` read
directly); every other input of `u_rp` is padded up to it.

* (a) A registered read stage at the strap output delays `chd_q[535:0]` by one cycle against `cmd_q[115:34]`, which has no
  pad to give. Keeping the alignment would need one more cycle on `cmd_q`, then on `ctl_cmd` / `ctl_chd` into `u_ctl`, on
  all other inputs of `u_ctl`, and on every output lane of the partition.
* (b) Delaying all outputs of `u_rp` by L cycles moves `vtw_*` in lanes `x_su_c_p1` / `x_su_c_p2` (27 cycles in the plan
  latency table) and `ctl_cmd` / `ctl_chd` against the other inputs of `u_ctl`. The R8 table and the strap ties of the
  receiving partitions, or the lane cycles, would have to change.

Both change a fixed latency number outside this unit.

## Chosen form: the leaf holds the last stages of its own pad

The registers already exist. The pad in front of `u_rp` is 6 + count stages for `chd_q[535:0]` and 9 + count stages for
`tw_*`. They stand as a straight shift chain in front of the leaf, where they shorten nothing: one flop per bit has to
reach every reader of that bit through the leaf's logic.

`qfd_dv_s8_rp1_la #(PRE, PRE_NC)` has the ports and the function of `qfd_dv_s8_rp1`. It reads `chd_q[PRE_NC-1:0]` and
`tw_*` PRE cycles early and holds the last PRE stages itself:

* `tw_*`: PRE stages, as the pad had; their only reader is the vtw mux, so the last stage sits at the mux.
* rope data `chd_q[511:0]`: three kept chains, one per reader (ctl pass-through, `vtw_data[511:0]`, `vtw_data[1023:512]`).
* write select: per chunk the kept arm copy as today, and a registered copy P of `chd_q[519] & chd_q[518]`. The product
  is formed two cycles early, registered once per write group (4 flops), then once per chunk (89 flops); the broadcast
  that costs 381 ps today has a cycle of its own.
* state (`sid`, `rp_arm`, `rp_k`, `rp_base`), `ctl_cmd`, `ctl_chd`, `fault`: the rp1 equations on the aligned copy.

`kit_pad_lookahead.py` (plan key `partition_types[T].pad_lookahead`, opt-in) rewrites the private kit copy of the bound
module: PRE stages come out of the fixed common pad of exactly the strap sites that feed the early ports, and the
instance is re-typed. Pad + leaf depth per bit stays base + count.

### Consumers and fixed latency holders

| item | effect |
|---|---|
| `ctl_cmd`, `ctl_chd`, `fault` → `u_ctl`, `pc_bad` OR | same cycle as before |
| `vtw_we/kind/addr/data` → `u_ist_x_su_c_p1_o_0`, `u_ist_x_su_c_p2_o_0` | same cycle as before |
| plan latency table, lanes `x_fw`, `x_fw_p1`, `x_fw_p2`, `b_tw_data`, `x_stm` in and `x_su_c_p1`, `x_su_c_p2` out | untouched |
| R8 table, `strap_r8pad_*` ties at the parent, `ot_dp_dly_cnt` banks (`r8_strap_lec`) | untouched |
| `bind_latency`, LATCHECK (read the bind, not the kit) | untouched |
| schedule, compiler, calendar | see no change: no port of the partition moves |

Read after write: the table write order and the read path are unchanged; the bench reads a written entry back through
two `qfd_dv_s8_crh_rp1` tables on each side. `rp1` has no ready / valid and no credit; a stall is an idle gap inside an
epoch, and the 8-beat epoch state is the unchanged `rp_arm` / `rp_k`.

Reset: the arm copies keep their asynchronous reset and reset synchroniser form. P, the data chains and the `tw_*`
chains are reset-less, like the pad stages they replace. `vtw_*` therefore equals rp1's at every time, also during
reset; the bench compares twice per cycle across asynchronous reset pulses.

Other users of `qfd_dv_s8_rp1`: the file is not edited. Without the plan key the kit RTL is byte-identical
(`kit_pad_lookahead.apply` returns its input; checked on the real bound module of this unit, see the PR).

## Timing after the change (estimate, from the measured segments)

Not measured: no place and route was run by this lane.

* vtw path: flop clk→q 56–71, AND2 about 25, 12 local mux loads about 60, mux about 55, local wire about 30: about 230 ps of
  data. Against 833 − 10 setup − 93 skew (the skew of today's worst pair) that leaves about +500 ps. The inputs of each
  mux bit are three flops with no other reader, so the placer can put all of them at the station.
* Upstream hops are wire only. Today's trip from the pad bank to the station costs about 720 ps of buffers and wire
  (381 + 191 + about 150). With PRE stages it is split over PRE + 1 cycles. PRE 2 closes if the placer spreads the
  stages (about 360 ps a hop) and can miss by tens of ps if it leaves both stages at one end; PRE 3 has a hop to spare
  (about 240 ps each). Recommended kit value: **PRE 3**. The fixed pads allow up to 6.
* The first hop still starts at the strap tap mux (125 ps); it now ends in a flop.

* Unchanged and still tight: the next-state broadcast of the 89 arm copies (`cmd_q` pad flop → `nx` → arm copy) has
  +45.77 ps today (measured) and keeps its form. `cmd_q[115:34]` has no pad, so this path cannot be made early.
* Improved as a side effect: pad → `u_ctl/chd_q` (−9.23 ps today, measured) loses the strap tap mux; it starts at a
  leaf flop.

Cost at PRE 3: +1,024 × 3 rope-copy flops, +89 + 4 + 2 select flops; the `tw_*` and ctl stages only move.

Synthesis of the leaf alone with the flow's yosys 0.68 and `ot_keep_regs.tcl` (measured, epyc13
`SLE-CTL-RTL/syn/`): every declared copy survives.

| form | reset flops | reset-less flops | expected reset-less |
|---|---|---|---|
| `qfd_dv_s8_rp1` | 118 | 0 | 0 |
| `_la` PRE 2, NC 536 | 118 | 5,315 | 2 × 2,611 + 89 + 4 |
| `_la` PRE 3, NC 536 | 118 | 7,928 | 3 × 2,611 + 89 + 4 + 2 |
| `_la` PRE 3, NC 1038 | 118 | 9,434 | 3 × 3,113 + 89 + 4 + 2 |

At PRE 3 the fixed pads lose 3 × 1,587 flops (536 + 27 + 1,024 per stage), so the unit gains 3,167 flops net.

## Files

* `qfd_dv_s8_rp1_la.sv`: the leaf form. It lives beside the tool because kit source trees are pinned snapshots that
  predate it and the runtime snapshot carries `tools/` only. `bind.py kit-rtl` writes it into the kit as
  `kit_pad_lookahead.sv` and enters its modules in the closure index. It is not appended to the bound module text:
  bind reads the bound module's ports from that text by line pattern.
* `../kit_pad_lookahead.py`, `../test_kit_pad_lookahead.py`: transform, fail-closed cases, bound-level simulation,
  mutations.
* `rtl/test/qwen_dv/s8/tb_rp1_la.sv`, `tools/qwen_dv/run_s8_rp1_la.sh`: leaf bench and its mutants.

## Kit parameter

```json
"pad_lookahead": [{"inst": "u_rp", "pre": 3, "nc": 536}]
```

in `partition_types["sle_ctl__cla4f6f12f"]` of the plan the kit is generated from. The kit then carries
`kit_pad_lookahead.json` (which pad stages moved, `cycles_changed: 0`) and `kit_pad_lookahead.sv` (the leaf form).
