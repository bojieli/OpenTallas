# Compute and KV pair link regression

Both matched images delivered 13,711 compute-to-KV and 12,632 KV-to-compute flits over ten user-0 token windows. Each die issued one admission start and 360 layer starts. The period between successive token starts measured 293,439 edges on both dies. With 1.2 GHz assumed, that interval corresponds to 4,089.4 scheduled token windows/s.

| Case | First observed transport outcome |
| --- | --- |
| December 5 matched | All 26,343 flits passed |
| December 3 onet/R5f matched | All 26,343 flits passed |
| Old compute, new KV | Compute missing frame at edge 4,256 |
| New compute, old KV profile, new target 11 | KV missing frame at edge 5,386 |
| New compute, entire old KV side | Compute unexpected frame at edge 4,256 |
| Compute period 293,376, KV period 293,439 | KV unexpected frame at edge 298,765, after 1,265 C-side and 1,372 K-side receives |
| December 3 shared epoch at both sequencer inputs | Compute missing frame at edge 4,245 |
| December 3 bound die relays plus 0 / 1 / 2 / 3 package edges | Missing at 4,255 / PASS / unexpected at 4,256 / unexpected at 4,256 |

Run `python3 rtl/test/mu_qwen_pair/run_slot_link.py OUT` through ot-run with Verilator on PATH. The base is `claude/kv-period-cobind-1205` at `58dfbdd4e5fbf25ee857ce88b20abc3736b57d24`. The December 3 input is `kv_img_mu833_1203_onet`. The December 5 input is `kv_pair_cobind_d2_1205`. Both represent the single-user, five-token calendar.

The previous pair vehicle observed control appointments with the D2D fault input tied low. It counted user 0 as served 360/360 even with either side stale. The new component bench runs both sequencers, both transmit and receive calendars, the slot SRAMs, the full-width CRC links and independent receive scoreboards on one clock. Compute uses the production AUTO sequencer at its master boundary. The bound KV BC4 tile loads target 11 on its boot interface, reads the actual profile viamap from its ROM macro and changes its own segment bases after admission. Source pulses, image hashes and static period equality cannot by themselves satisfy the receive checks. Each receiver must deliver the correct 548-bit tagged word, on the expected port, with the correct kind, beat and per-port ordinal. The positive runs also compare every admission and layer start on both sides against the earlier full control-plane trace.

## Epoch and service boundaries

The compiler specifies KV calendar start minus compute calendar start as −8 edges. The KV ROM tile includes EP_SKEW=3. For the matched test the bench therefore delivers the compute epoch 11 edges after the KV epoch, at the compute master reference used by kvs_compute_end. This is an explicit interface condition. The seven-register bidirectional channel models the compiled five-edge PHY and the two master pin edges. The shared-epoch control keeps the same ROMs, target 11 and link topology and delivers both epochs on the same edge.

The payload generators model external producers at each image’s per-port capture depth. The run measures scheduled transport for ten token windows. It excludes attention arithmetic, token retirement, full-die epoch distribution, post-layout delays and filler-user service. Multiplying ten token windows by a core-clock assumption gives a schedule rate. An end-to-end tokens/s measurement requires a retiring workload. No physical record or sign-off count changes as a result of this bench.

The December 3 R5f KV bind and the QC-PUB-R6 gate carrying that compute image instantiate TXDP values [174, 162, 155, 3] and [19, 18, 1, 21], respectively. The R5f boot record and the onet record have byte-identical pair includes and target 11. The bound KV master sends epoch directly to its calendar tile and through five relay edges to its bump. The bound QC path has five relay edges from its bump to the master. Those two RTL paths account for ten of the eleven modeled edges. The remaining edge is a package/interface assumption. The as-bound instance strings, file hashes and relay declarations are in `r5f_inputs.json`. The bench instantiates the common static-link RTL, with the recorded capture depths. The hardened SAFE wrappers and physical package are outside its boundary.
