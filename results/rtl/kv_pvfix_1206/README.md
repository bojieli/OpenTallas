# KV PV receiver alignment: cheaper structural fix (KV-PVFIX, 2026-12-06)

**Three of the four pad groups of the full-pad alignment candidate are not needed.** The bound KV die misaligns V, E, the joins and the result trunk at the PV receivers (CODEX2-PVALIGN record `results/rtl/kv_pvalign_1205`). This record measures a smaller fix on the same binds: m5 (`KV-DIEPLAN/merge5/m5/bind`, plan a01117758706) and the live base (`REFLOOR-KV/gate4/bind`, plan 5974a7f6a577), both on epyc10 under `/srv/opentallas-scratch2/claude`. The m5 V-halfword and E-phase extractions are byte-identical to the m4 ones of the earlier record.

| Part | Full-pad candidate | This fix | Status of this fix |
|---|---:|---:|---|
| E at the bank take | 869,376 pe2 pad bits plus a common phase 129 edges after take | 0 pad bits, take unmoved; 10,215 flops in 16 lead cells | simulated, see below; flop count static |
| Result trunk | 825,488 pad bits (m5, both pairs) | 24,720 pad bits | simulated, both binds |
| 64 early V halfwords | 409,600 pad bits as 64 sink rows | 83,968 flops as 14 shared tapped lines | static arithmetic only |
| 716 crossing V halfwords +1/+2, vport_WN_3 +6, join pipe deletions | KV-PVALIGN rows | unchanged | not re-tested here |

Flop counts are register-bit counts from parameters and ledgers. Nothing here was synthesised, placed or routed.

## E: launch the read from the request

The e-read of a V word is launched by `qkd_pv16_vport_b.out_valid`, the edge that also launches the word's header. On the bound die the read round trip is longer than header plus command by one constant per V port: 16 ports, each constant over its 64 halfwords (m5: EN 63/100/28/129, ES 49/96/14/122, WN 63/90/31/125, WS 65/91/23/126; base: each 6 less). No boot or calendar word moves the read against the take.

The V port holds the request for DQ + RT + 4 edges before it publishes. `qkd_pv16_erlead` launches the read from that request, `LEAD` edges before `out_valid`, and recomputes its tap from the boot `{DQ, RT}` word. The die sources astk owner 0 `read_v` / `read_addr` from `rd_valid` / `rd_t`. `qkd_pv16_vport_be` is the same thing as one master with two extra pins.

| Bench | What is real RTL | Result |
|---|---|---|
| `run_erlead.sh` (lockstep) | V port, lead cell, landing model; requests every second edge and every edge | 16/16 m5 ports pass (5.7k to 5.9k edge checks each); lead one edge early and one edge late fail on all 16; an out-of-range boot word sets the sticky fault |
| `run_ephase.sh` (system) | pair control tile with boot FIA, V port, lead cell, eight owner cells; every link at its landed depth | m5 and base: 48/48 fix runs put E on the take edge with the answering owner's value (16 ports, owners 0, 3, 7); 144/144 controls miss it: as bound today (late by exactly that port's L), lead one edge short, lead one edge long |

Four ports (EN_3, ES_3, WN_3, WS_3) need a lead longer than DQ + RT + 2 by 25/18/22/23 edges on m5. Either the lead cell takes the request that many edges before the V port's pr pin (`ADV`; their pr landing is 87 to 91 stages above the bound depth), or their DQ word rises to 40/33/37/38 with the pr landing shortened equally, which needs the DQ bound raised from 15. Neither form has been through a bind.

A third form needs neither: the request starts at the pair control tile in hub_C, and in the die netlist the read fork (`n_pvh_<Q>_<i>__f0`) also leaves the header there, after the V port's output has travelled back. A lead cell in hub_C takes the request at its source (`ADV` = the landed request depth) and drives the existing fork. Only the hub_C type changes; the line is longer (at most 38,490 flops over 16 cells on m5, a static upper bound). The lockstep bench covers this parameter range (`hub_*` cases). It has not been through a bind either.

`kv_pv_erlead_regen.py regen|check` derives LEAD and ADV per port from a bind and fails closed. The lead must be regenerated from the bind the row produces: the accepted +6 on the vport_WN_3 header changes that port's lead.

**Open on the compile side.** The read now reaches the owners earlier than as-built relative to the header's arrival at the control tile: by 50 to 70 edges on EN, 43 to 66 on ES, WN, and 70 to 92 on WS, depending on the owner. Against that, the bound header arrives 212 edges later than in the law the compiler uses (RL 231 against 19), and the bound EP offsets move the last EP's write 69 edges later. The static sum leaves at least 71 edges, assuming the as-built die matches the bench the law was measured on. This has not been run on the ASTK calendar bench.

## Request tag skew on four ports (new finding)

The pair control tile issues a request on every edge of the feed, each with a new tag. Both binds land `pr_t` one stage off `pr_valid` on four of the 16 V ports: EN_0 (63 / 62), EN_1 (84 / 83) and ES_1 (84 / 83) get the tag one edge early, WN_0 (62 / 63) one edge late; as-built both are equal. `run_prskew.sh` drives the real V port with one row of 64 requests: aligned, all 64 tags are published in order; with the tag one edge early or late all 64 published tags are wrong and the V port itself raises no fault (`prskew.log`). The control tile compares every arriving tag with its walk, so these ports would abort the command. The earlier receiver benches drove the header directly and could not see this. Fix: land `pr_t` at the `pr_valid` depth (+1 stage on 14 bits for three ports, -1 for WN_0, whose landing is 19 stages above the bound depth). `kv_pv_erlead_regen.py` now refuses a bind with this skew.

## Result trunk: pad control and stream bits only

`ot_qwen_tp8_pv_join_t` holds its result until its next one, and an inject node samples it only on its select. The earlier repair pads that held data: 441,344 of 453,308 bits on pair 0 and 359,424 of 372,180 on pair 1. `trunk_ctl.py` (derived from `rtl/test/kv_pvalign_join/full_trunk.py`) leaves the held data at its bound depth and keeps every other pad.

| Bind, pair | Beats exact | Shift vs generator | Pad bits, full | Pad bits, control only |
|---|---:|---:|---:|---:|
| m5 and base, pair 0 | 64/64 | 99 | 453,308 | 11,964 |
| m5 and base, pair 1 | 64/64 | 94 | 372,180 | 12,756 |

Three negative controls fail as they must on both binds and pairs: one select pad a stage short (4 wrong tuples), one stream pad a stage short (60 wrong, 62 beats), join data not held (62 wrong). The held data is 0 to 56 edges early at its node. The longest remaining pads are 99/94 stages on the 16 epoch bits at the header and 18 on two select bits; all others are 14 or fewer. The trunk nodes are not hard cores, so these are not relay_depth sink rows; the plan form is open.

## Early V: one line per source piece

Each V port's same-partition halfwords all read one 128-bit piece of its output, which also feeds four crossing halfwords that must not move. One tapped delay line per piece, feeding only the same-partition sinks, is 83,968 flops over 14 lines (`pvfix_tables.json`, from KV-PVALIGN `fix_v_rows.json`). This is arithmetic on the same delays, not a simulation, and the plan form (an inner station on the net, or a source-side row) has not been tried.

## kv3_pv_v1n

This type is partition pv_N_1 and holds vport_EN_2 and vport_WN_2, whose 16 same-partition halfwords are the earliest of all (71 to 74 stages on top of the type's existing 4-stage source pipe on `qkd_pv16_vport_b.out_v_lo`). It must be included: excluded, 16 of the 64 early halfwords stay wrong. The source pipe is the shared-line mechanism, but it is keyed by module, and the two ports of the type need different depths (75 and 77 in total, plus one more stage on half of their sinks), while the schema refuses a sink row on bits that have a source pipe. With today's schema the working form is to delete the source pipe and give the 16 halfwords sink rows of 75 to 78 stages (156,672 flops for this type). The cheap form (two lines, 19,456 flops plus 1,024 for the odd sinks) needs source pipes keyed by instance or sink rows allowed on top of a source pipe. The same limit applies to every type with two V ports.

## Not done

- No plan row script, no die netlist change, no gate (G0, PRE, bind, kit generation).
- No compile, token period or tok/s; the full-pad price of +228 edges per PV operation included the 129-edge E phase, which this fix removes, but the new price is not measured.
- No physical run and no density check.

## Files and units

Benches and tools: `rtl/qwen_sys/kv_pvfix_20261206/`, `rtl/test/kv_pvfix_1206/`, `physical/die_plan/qwen_kvsys/r8/kv_pv_erlead_regen.py` (6 unit tests). Logs beside this file: `erlead.log` (lockstep, 62 cases), `ephase_m5.log`, `ephase_base.log` (192 runs each), `prskew.log`, `trunk_m5_summary.json`, `trunk_base_summary.json`, `erlead_table_m5.json`, `pvfix_tables.json` (leads, 14 early-V lines, trunk control-pad ledger). All runs were on epyc10 through ot-run: oth-ubuntu-3958502-1796547387 (trunk), oth-ubuntu-15146-1796547779 (system bench, both binds), oth-ubuntu-297549-1796548402 and oth-ubuntu-469163-1796548812 (lockstep, wrapper, hub form, request skew, system bench rerun from this layout); all exited 0. Working directory: `/srv/opentallas-scratch2/claude/KV-PVFIX`.
