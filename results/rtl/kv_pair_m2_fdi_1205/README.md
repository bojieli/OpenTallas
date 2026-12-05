# KV replan (m2) x QC compose3 pair image at the bound link latency

PAIR-FDI 2026-12-05. Candidate only: nothing applied, no physical rebuild, not signed off.

- KV bind: KV-DIEPLAN merge2/m2 (plan 4357ce824925, bus_groups sha256 82f7b2e6edb8...). QC bind: QC-PUB-R6 compose3 (glue part sha256 9741a29a86f1...).
- Link PHY hop 6 each direction = PHY model LAT 5 + the one QC glue station (8 pin to pin with both master pin flops). KV wires its master to the macro directly.
- CAL_OFS -10 = KV sequencer EP_SKEW 3 - (KV relay 5 + package 3 + QC relay 5). Stations, relays and EP_SKEW are read from both bound part RTLs by tools/diecomp/pair_link_latency.py (link_latency.json).
- **The 3 package edges are a declared assumption, not a measurement.** The repository holds no package timing model or extraction; 3 is the value its RTL states (ot_qwen_d2d_recovery BUMP 3, qkd_d2d_cal_seq EP_SKEW 3). qfd_sigbump_input is zero cycles with no timing claim.
- Compiled by the row-gate hook code (kv_pair_regen.py --no-install: run_mu833.sh twice, token gate, xdie_period_check) with recipe env OT_KV_LINK_PHY=6 OT_KV_CAL_OFS=-10 (pair_regen.json: PASS).

| | phy 5 / CAL_OFS -8 (results/rtl/kv_pair_cobind_d2_1205) | this record |
|---|---|---|
| token period T | 293,439 | 293,439 (unchanged; 1-user 4,089.4 tok/s compiled) |
| attention service pad | 160 | 164 |
| first token / admission | 1360 / 1284 | 1364 / 1288 |
| TXDP K, KST, HOST_REC_RT, EMB_RT | [176,165,158,3], 97,97,95,95,95,77,77, 161, 155 | same |
| KV boot targets changed | | 1, 3, 11 (others byte identical) |
| static link check, worst o_proj margin | | PASS, 42 edges |

Control: the same compiler at its default (phy 5, CAL_OFS -8) reproduces the m2 gate hook image and all 14 targets byte for byte.

Linked bench as bound: `rtl/test/mu_qwen_pair/run_bound_m2.sh OUT matched|old-kv|old-compute|wrong-period` (results in evidence/).

## Linked bench as bound (evidence/cases.json)

| Compute | KV | Result |
|---|---|---|
| this record | this record | PASS, audit 0 findings, user 0 360/360 over two frames, 13714 C to K and 12707 K to C frames all received and checked, 0 mismatches, 0 master faults, KV minus compute master start -10 on 12 starts |
| this record | phy 5 / -8 record | KV master abort (missing frame) at 5362, in admission |
| phy 5 / -8 record | this record | compute master abort at 4265, in admission |
| this record, period 293376 | this record | KV master abort at 298777, after one token period |

The first matched run at the default cut (2H + 7000) read 12706 of 12707 compute frames checked because the run ended inside a KV TX burst; it is kept as matched_cut2941390. Control-plane bench: tagged payloads, fillers 0/72, no datapath, no token retirement.
