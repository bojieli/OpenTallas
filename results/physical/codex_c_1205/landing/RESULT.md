# Four HGI soft landings and the column D bus mapping

The R5f flat bound parent joins two distinct incoming words. Head 2 receives the low 16 bits of eN as its e input. Head 3 receives the high 16 bits of tN. Both consume the same 1,559-bit t input. The routed east pilot's direct assignment of the tN payload to the entire t bus fails the cycle-by-cycle miter on all 1,022 sampled edges.

| Column D bits | R5f source after the original input station and lane padding |
|---|---|
| a_bt[15:0] | eN[31:16] |
| a_bt[1558:16] | tN[1542:0] |
| a_be[15:0] | eN[15:0] |
| a_be[31:16] | tN[1558:1543] |

The west eN landing takes the parent’s ft6 reader START stage 1 and clocks three additional START relays with the original raw resets. Its 33-bit narrow ring drives the original boundary station. The tN input to the packer is the parent’s already-registered 1,559-bit payload after its one-cycle lane pad. Any extra broadcast pipeline rank belongs on both buses.

The east ft0, ft2 and ft5 landings use 2-, 49- and 16-bit narrow rings. Their writer STARTs and forwarded clocks are independent. The ft2 reader uses the shared fourth ft0 relay. Their 1/2/0 entry stations and four subsequent column ranks give the flat parent’s 5/6/4 FT station totals. The ft0 collector is in reset region 2, the ft2/ft5 collector is in region 12, and the west eN collector is in region 21. The parent supplies their next-level collection logic and actual raw and gated reset taps.

## RTL measurement

The oracle extracts the R5f parent’s landing, reader relay, local collector, and complete FT station statements and obtains the t/e concatenations from the two gather instances. Bound-parent SHA256 is 7d8b4da0ec7d14a7c30e0bcbf7e22a609bb87f5a6d8d7fede0b2de74d86adc10. D1 has no corresponding bound parent RTL available at its bind output.

The epyc7 run oth-ubuntu-2049459-1796489277 compared all payloads, epochs and local collector outputs at 1,022 rising edges. It exercised four clock phases, two reset releases, distinct west/east reader START timing and an interrupted ft2 sender. It measured zero mismatches, 665 cycles with all collectors ready and 205 with region 12 reporting a fault. Asserted ft0, ft2, ft5 and eN epochs occurred on 453, 492, 451 and 455 edges respectively. Three mutants produced 1,022, 909 and 907 mismatches for direct tN packing, bypassing an ft2 register and disconnecting eN’s west reader START, respectively.

The four downstream stations in the bench use the flat parent’s common FT reset. The integrated column reset distribution and clock-tree timing still require verification. The bench receives already-registered tN and externally driven reset roots, START and clock inputs. It measures the subcircuits above. Parent equivalence, composition, P&R and timing are separate evidence.

Run `bash run.sh BIND_RTL_DIR EMPTY_OUTPUT_DIR` through ot-run. BIND_RTL_DIR contains the R5f kv3_hgi_part.sv and bind_cells.sv. Common RTL is read from the current worktree commit. The measured input hashes and mutation logs are in bench1.log.
