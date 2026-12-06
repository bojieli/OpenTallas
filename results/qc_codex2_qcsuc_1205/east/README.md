# East SU_C upper-layer routing trial

The input is the accepted r5 sle_su_c post-CTS setup/hold repair at 833 ps. The OpenROAD TT placement session reproduced WNS −99.67 ps and TNS −594.11 ps. In that session 12 endpoints had negative slack and seven fell below −42 ps. The worst path, red.ir[0][242] to red.ic[242], spent 414.712 ps in wire delay out of 791.891 ps of data delay. The fault-to-x_ctl_o[57] path spent 407.099 ps in wire delay out of 815.385 ps. The full set of negative endpoints is in `critical_endpoints.tsv`.

The selector examined 72 paths with slack below +75 ps. It assigned 185 signal nets with hops of at least 65 µm to M4–M8 and 215 nets with hops of at least 120 µm to M6–M8. Each net receives the range of its first qualifying hop in slack order. `promoted_nets.tsv` identifies every net, its selected layer, the hop distance, path slack and endpoint. The longest selected hop was 288.7 µm. The routing-layer-aware placement estimate gave TT WNS +75.74 ps and TNS 0.00 ps. These values precede global routing and extraction.

The original admitted unit was epyc9 `oth-ubuntu-76748-1796523830`. Its durable kit and frozen inputs are under `/srv/opentallas-scratch2/claude/CODEX2-QCSUC/east`. The repaired ODB SHA256 is `243f58f1183bef258f0221c3caa544c29e4a017ce6c0fb021fa4961ed04eb85c`. `inputs.sha256` pins the physical inputs, helper scripts and original SDC. The ot6 image ID is `sha256:564af5a390ba03c19b6717262f34c674d66548fc9bfe022eec10c9f40aee9749`.

To replay on epyc9 from this directory, choose a fresh sibling kit under the lane. The preparer checks the frozen input hashes and hardlinks its inputs when possible. The route driver runs both containers as the invoking user and records each stage under the new kit.

```bash
lane=/srv/opentallas-scratch2/claude/CODEX2-QCSUC
python3 prepare.py "$lane/east" "$lane/east_replay"
cd "$lane/east_replay"
ot-run --hosts epyc9 --no-spill --mem 64 --threads 12 --dir "$PWD" -- bash "$PWD/route_upper.sh"
```

The first container uses the TT selection frame with `OT_CTS_MULTISCENE=0`. It sets `OT_EST_NET_LAYERS=1` after applying the per-net routing-layer properties. The second container starts the FF GRT pass on the promoted ODB with `OT_GRT_TRANSITION_MODE=edge_outline`, `OT_DRT_TOP_WRONGWAY=1`, the kit FF macro configuration, FF-bound virtual clock and a 40 ps hold repair margin. TT GRT repair gets a fresh reload and keep check before detailed routing. The placement figures above establish no routed sign-off result.
