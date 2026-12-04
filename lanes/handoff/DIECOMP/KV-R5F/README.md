# KV R5f HGI migration seed

The seed freezes the boundary contract for both base `kv3_hgi` instances, `hgi_ES_0` and `hgi_WS_0`. It uses the sealed R5f plan `11ede0580d2c` and its final strict native bind. The extractor hashes the selected plan, bind outputs, and supplied views. It checks that all 16 logical lanes that touch the two instances have a zero-delta native latency result and that every lane resolves to its bound source and sink.

The two instances share 16 head-eighth core instances and two landing macro instances per type. The seed records their seven selected master views, 17 bound reconvergence groups, and 17 internal station bundles. Logical dataflow uses the terminal endpoints from the bind. The station counts and physical feed-through routes live in the evidence sections.

| Existing slot | Direction | Bits | Stations |
| --- | --- | ---: | ---: |
| ft0 | E to W | 1 | 5 |
| ft2 | E to W | 48 | 6 |
| ft5 | E to W | 15 | 4 |
| ft6 | W to E | 1,056 | 7 |

These slots account for 7,745 payload bit-cycles plus 22 epoch bit-cycles. The exact native RTL carries the epoch as the high bit through every `ot_dp_st` stage on the same clock and reset, for 7,767 total bit-cycles across the four slots. Four of the ft6 ranks lie on a vertical trunk near x642.222 µm. The proposed four-tile cut has to preserve each logical word's delivered cycles and bit order across that trunk. The separate 1,559-bit ingress on L475 contains the 1,543-bit `t1` and 16-bit `e3` fields and delivers in nine cycles. The paired 34-bit return lanes L632 and L1067 deliver in ten cycles each.

Run the extractor on epyc10 against these existing receipts.

```sh
base=/srv/opentallas-scratch2/claude
python3 extract.py \
  "$base/kv-int-r4/c2/gate_lockup_1130/kv_r5f_pub_1203" \
  "$base/KV-PUB-R5/combF/gateF/bind" > hgi-r5f-seed.json
```

The live base `kv3_hgi` kit override remains on E6 plan `a66f248cdac1`, source seal `b08fc780356d`, and bind `KV-HGHI-CLOSURE-1130/e6/gate4/bind`. The paid E6 DRT failure and route geometry are the separate physical reference. The frozen R5f seed describes the die compiler input. The `kv3_hgcol` generator, intra-type SCC extraction, signed archive FF/ODB cross-check, and bit-for-bit replacement proof remain open. No P&R stage was dispatched.
