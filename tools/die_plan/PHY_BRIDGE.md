# PHY bridge: register partitions between a rigid PHY and partners that moved

Lane PHY-BRIDGE, 2026-12-22. Tool: `tools/die_plan/phy_bridge.py`. Bench: `rtl/test/phy_bridge/`.
Every number below is marked MEASURED (a tool or a run printed it), READ (taken from the plan or the RTL) or ESTIMATE.

## Why

The S81 die grows and the HBM PHY (`phy_hbm`, type `phy__t1`, a hard database) keeps its shape. The svc_lo blocks
above it (`rs__t1` .. `rs__t6`, `rs_w__t1`) and the engine beside it move, so their pins no longer meet the PHY's pins:
a strip (432 um, up to about 750 um) lies between the faces and each partner's pin window is shifted sideways by
604.8, 1209.6 or 2419.2 um. A bridge is a partition in that strip which carries each port across in registered hops.

## What a bridge is

Nothing new is generated. The plan already has a pure-register partition: the `slice_station__t*` types, with
`contents: []` and only `ft_slots`. A bridge is the same thing in a new shape: one ft slot per port, each a chain of
`stations` `ot_dp_st` registers (payload, reset-less, plus the lane's reset epoch bit). `gen.py rtl` and `bind.py`
write its module, `Plan.lane_latency()` prices it (one cycle per station) and the die's `LAT_` package hands the new
lane depth to the RTL. `phy_bridge.py` adds what was missing: the rows (types, partitions, split ports, lane lists,
exact per-bit sites) and the contract those rows must keep.

    phy_bridge.py rows  PLAN.json --hard phy_hbm [--strip-h 432] [--shift svc_2=604.8,...] [--hard-shift X]
                        [--hop-um 380] --out ROWS.json [--tsv SITES.tsv]
    phy_bridge.py check ROWS.json [--plan PLAN.json] [--proven-depth 31]
    phy_bridge.py apply PLAN.json ROWS.json OUT.json
    phy_bridge.py mini  ROWS.json BRIDGE --out MINI.json      (stand-alone plan of one bridge: gen.py rtl / phys)
    phy_bridge.py bench ROWS.json BRIDGE --out DIR            (module, planted faults, bench tables)

`rows` reads both pin windows from the plan's geometry (partition origin, orient, type-frame window). It therefore
runs unchanged on a re-floored plan; on the base plan, `--shift` and `--strip-h` move the partners for it.

Geometry of one port: `along` = sideways shift of the partner's window, `across` = gap between the faces,
`path = |along| + across`, `stations = ceil(path / hop-um)` (at least 1), then made equal per partner and direction.
Station 0 is the face register at the in pin (the kit places it there, `face_flops.tcl`). Stations 1 .. k-1 get exact
sites as a **sheared row bank**: bit i of station j sits at its in pin plus j/k of (along, across). Every bit of every
hop then travels path / k, the ribbons of two ports never cross and the bit order equals the pin order.
Bridges whose spans along the face overlap are merged into one partition, because a bridge must touch both faces and
two of them cannot be stacked.

Names: partition `phy_br_<first>_<last partner>`, type `phy_bridge__<tag>`, module `s81p_phy_bridge__<tag>`, slots
`ft0 ..` in pin order (each slot's note names its port). The existing port id stays on the partner side, because the
partner's sidecars are keyed by it; the PHY side gets `<id>_br`; the lane lists both.

## The interface (READ from plan 33aebeb712b4 and the RTL)

Each svc_lo block holds two `dsfd_ctrl_rg3` controllers with two pseudo-channels each, so four pseudo-channels per
block. One core clock, plain seams (no clock landing band on these ports), every bus = payload + one epoch bit.

| port (per block) | direction | bits | content per pseudo-channel |
|---|---|---|---|
| `dfi__<svc>__phy_hbm__0` | svc_lo to PHY | 1368 (4 x 342) | `k_v`, `k_we`, `k_addr` 30, `k_len` 4, `k_tag` 17, `k_wdata` 256, `k_wstrb` 32, `kr_rdy` |
| `hbmrd__phy_hbm__<svc>__0` | PHY to svc_lo | 1120 (4 x 280) | `k_rdy`, `k_wr_done`, `kr_v`, `kr_tag` 17, `kr_beat` 4, `kr_data` 256 |
| `flt` (svc_8 only) | PHY to svc_lo | 1 | `k_rdy[16]`; `k_oor` takes its seat in the data port |

svc_0 reaches the PHY through two feed-through slots of svc_2; svc_14 through the engine, across the east seam.

Is an added cycle safe? One answer per relation:

| relation | kind | safe with added cycles | why |
|---|---|---|---|
| `k_v` with address, tag, write data | valid + payload, one port | yes | they travel together in one slot |
| request against PHY queue | end-to-end credit, 8 credits = PHY queue depth 8 | yes, at any depth | a credit returns with the completion; a longer round trip lowers the rate, never the safety. MEASURED to 31 / 31 |
| `k_rdy` | check only (`k_bad` if the PHY refuses) | yes, if it has the depth of the completions | hence contract rule 1; it binds `flt` of svc_8 to its data port |
| `kr_v` / `kr_rdy` | valid / ready across two lanes | yes, because `kr_rdy` never falls | the landing FIFO (8 deep) is drained every cycle; MEASURED `kr_rej` 0 in every run. A skid buffer in the bridge would not repair a real stall across two lanes and must not be added |
| reset | data registers are reset-less, the producer flushes them | yes, if reset is held longer than the deepest lane | contract rule 6 |

No bus was found on which added cycles are unsafe. The one condition a reader must not lose: `kr_rdy` is safe only
while the controller's landing FIFO drains every cycle. A change that lets it stall needs an end-to-end credit first.

## Contract (`phy_bridge.py check`; exit 1 on a violation)

1. Equal depth: all ports of one partner in one direction have the same station count.
2. Pure pipeline: a slot holds stations and nothing else. No enable, valid gating, skid or FIFO; a bridge type has no
   contents, no buses and is not hard.
3. Every per-bit hop is at most the plan's station reach (405 um); `--hop-um` (380) is the design target below it.
4. Order, width and layers are those of the port; both pin windows lie on the bridge's faces; one site per bit.
5. Each lane with its bridge stays inside the depth the transport gate has run (`--proven-depth`, 31).
6. Reset is held for more cycles than the deepest lane (`reset_min_cycles` in the rows).
7. Seam (rows made with `--stagger GAP`): the sheared ribbons of two ports that flow in opposite directions are not closer than 20 um in a staggered bridge, and a moved pair is at least 0.9 x GAP apart. The stagger moves the internal stations of the left ribbon of a seam west and of the right one east by GAP/2/(1+|along|/across), and across by the same amount the other way, so every end hop keeps its Manhattan length, the station count is unchanged and `--stagger 0` gives the first release's rows bit for bit. Why: ft3 | ft4 of `phy_br_8_12` touch at x = 2358.7 um and their station-2 hop buffers piled into one 12 x 15 um box (global route overflow 466, 1855 detailed-route markers).

`tools/die_plan/test_phy_bridge.py` breaks each rule in good rows and expects its message.

## Checks

- Transport gate, `rtl/dsrom_sys/s81_ph/ctrl/test/run_ctrl_pcr_transport.sh`: the real controller against the real
  PHY controller and the device model through delay lines. The depth list now includes the bridged lanes
  (`OT_TRANSPORT_DEPTHS` replaces it).
- Bridge bench, `rtl/test/phy_bridge/run_phy_bridge_bench.sh ROWS BRIDGE OUT`: the generated bridge module between
  the two real controllers, beside a directly connected pair that runs the same request list. It checks every bit of
  every slot against a delayed copy each cycle, order and loss at the PHY, equality of both logs with the direct
  pair, and a reset in mid traffic. Controls, one planted fault each, must fail: a dropped station, two crossed
  bits, a stuck bit, a valid-gated station, a broken epoch chain, two crossed ports, the controller's credit mutant
  and a reset shorter than the lane. It also reads the module with the bind's frontend (`read_slang`) without
  `--allow-use-before-declare`.

## Results of 2026-12-22

Transport gate (MEASURED, epyc10, unit oth-ubuntu-1824631-1797952652, peak memory 0.35 GB, 1 min 49 s): depths
0/0, 1/0, 2/2, 5/4, 5/5, 7/7, 10/9, 10/10, 11/14, 15/12, 20/21, 21/22, 31/31, three traffic mixes each:
39 of 39 good runs pass (3000 requests each; duplicates 0, lost 0, PHY refusals 0, response refusals 0), 39 of 39
credit-mutant runs fail. `good.out` sha256 9c7660f9fa7b, `mut.out` d0ec249ee519
(epyc10 `/srv/opentallas-scratch2/claude/PHY-BRIDGE/transport2/out`).

Bridge bench (MEASURED, epyc10, unit oth-ubuntu-1828017-1797952661, peak memory 0.35 GB, 5 min 40 s) on the east
bridge `phy_br_8_12` of the PHY-fixed 432-um form (7 slots, 7472 bits, 8 stations each, module sha256 3855d6b4de86):
7 of 7 good runs pass (seeds 1 to 7; source stall 0, 5, 30, 50 percent; write share 0, 30, 60 percent; two clock
ratios; reset of 31 and 64 cycles in mid traffic; one run without reset), each with 0 wire errors in 67,000 to
112,000 checked cycles of all 7472 bits, and logs equal to the direct pair. All 8 controls fail as they must.
`read_slang` reads the module (56 stations). `good.out` e688a1822d8f, `controls.out` 2404df897f72
(epyc10 `/srv/opentallas-scratch2/claude/PHY-BRIDGE/bench/r2/out`).

| control | what catches it |
|---|---|
| dropped station | wire check (81,757 cycles), epoch check; the protocol itself still passes, as it should on a latency-insensitive bus |
| crossed bits (tag) | wire check, order check (900), comparison with the direct pair |
| stuck bit (response data) | wire check (41), comparison (1) |
| valid-gated station | wire check, order check, stale requests after reset (65,999), PHY refusals |
| broken epoch chain | epoch check only (2 cycles) |
| crossed ports | wire check, order check, comparison, stale requests |
| controller credit + 1 | order check, PHY refusals (4 and 5) |
| reset of 1 cycle | order check, 2 stale words after reset: rule 6 is a real condition |

The first bench run (r1, epyc9) failed in 4 of 7 good runs, in the direct pair as well: the bench's request source
sent the first request of the second run before the controller's own reset release. The source now waits 64 cycles.

## Bridges of plan 33aebeb712b4 (MEASURED by `rows`; all four forms pass `check`)

PHY fixed, strip 432 um (rows sha256 c0b7ccd8fab1):

| partition | origin um | outline um | slots | bits | stations | station flops | worst bit hop um |
|---|---|---|---|---|---|---|---|
| `phy_br_2_6` | 12242.88, 1330.56 | 4648.32 x 432 | 8 | 9960 | 3 (svc_2, svc_0), 5 (svc_4, svc_6) | 39,840 | 346.5 |
| `phy_br_8_12` | 17452.8, 1330.56 | 5927.04 x 432 | 7 | 7472 | 8 | 59,776 | 357.4 |
| `phy_br_eng` | 20960.64, 725.76 | 2695.68 x 552.96 | 2 | 2490 | 8 | 19,920 | 337.9 |

Lane depth in cycles, before to after: svc_2 2 to 5; svc_4, svc_6 2 to 7; svc_8, svc_10, svc_12 2 to 10;
svc_0 8 to 11 down and 11 to 14 up; svc_14 13 to 21 down and 14 to 22 up. Reset at least 23 cycles.

Other forms: strip 751.68 um gives 4 / 6 / 9 stations (rows 734191c9eba4). PHY shifted 1209.6 um east with a 432-um
strip gives five bridges with 3, 2, 2, 5 and 4 stations (rows 7ae7326f058a); svc_4 and svc_6 then cross straight,
but they do not abut while a strip exists. PHY shifted with 751.68 um: 4 / 2 / 6 (rows 7f817c4293f2).

## Kit recipe

- Outline: the strip height by the span from the first PHY window to the last shifted partner window, on the
  8.64-um lattice (table above). Signals M2 to M9 in the kit; M10 and M11 stay free for die signals, M12 and M13
  for power, clock and reset.
- Cells (ESTIMATE): station flops plus 25 percent for clock, hold and reset buffers: about 74,700 for the east
  bridge. Density 0.9 percent of the outline; the strip is a wire channel with registers in it.
- Clock: one tap per 400 um (the R4 grid), 30 taps for the east bridge (READ from the generated kit). At 59,776
  sinks that is about 2000 sinks a tap, above the 1500 the S81 types use; 40 taps keep it (ESTIMATE). Every flop
  lies within 216 um of its tap row, inside the 405-um reach.
- Sideways wires (ESTIMATE): wires per um of strip height = pin density (4.6 per um) x shift / strip height.

| form | east bridge demand per um | against M4 + M6 at 60 percent (21.9) | with M8 + M10 (34.2) |
|---|---|---|---|
| PHY fixed, 432 | 25.7 | 118 percent | 75 percent |
| PHY fixed, 751.68 | 14.8 | 68 percent | 43 percent |
| PHY shifted, 432 | 12.9 | 59 percent | 38 percent |
| PHY shifted, 751.68 | 7.4 | 34 percent | 22 percent |

  So the PHY-fixed form needs the taller strip or M8 for signals; with the PHY shifted, 432 um is enough.
- Trial kit: `phy_bridge.py mini` then `gen.py phys`, goal `grt`, with a `DO_NOT_COUNT` file in the kit.

Trial kit result: see the section below when it is filled in; until then no placement or route number of a bridge is MEASURED.
