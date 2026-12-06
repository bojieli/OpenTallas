# KV pair as bound: package-delay and station controls of the linked bench (KV-PAIR, 2026-12-06)

Evidence only: nothing applied, no physical build. Control-plane bench (tagged payloads; no datapath, no token retirement, fillers not verified).

Vehicle: `rtl/test/mu_qwen_pair` linked pair bench in its bound form (QC FDI glue station each way; forwarded epoch path
= KV relay 5 + package P + QC relay 5 edges, EPB = 10 + P), 2,941,486 edges, real die masters and UCIe PHY model (LAT 5).
Scripts: `run_bound_pkg.sh`, `run_bound_pkg_par.sh` (source d66581cac9). Units on epyc13: oth-ubuntu-2788109-1796548737,
oth-ubuntu-3740505-1796551302.

Records: new = `results/rtl/kv_pair_apply_m3_1205` (link phy 6, CAL_OFS -10); old = `results/rtl/kv_pair_cobind_d2_1205`
(link phy 5, CAL_OFS -8; include sha256 c4a857e65bbd, targets 1/3/11 byte-identical to the image the KV row gate m5 installed).

| image | station | package P (EPB) | result |
|---|---|---|---|
| new | yes | 3 (13), no override | PASS, user0 360/360, C->K 13714/13714, K->C 12707/12707, 0 mismatches, K-C start -10 |
| new | yes | -1, 0, 1, 2 (9..12) | FAIL, compute master abort at edge 4261..4264 |
| new | yes | 4, 5, 6, 7 (14..17) | FAIL, compute master abort at edge 4265 |
| new | no | 3 (13) | FAIL, abort 4264 |
| old | yes | 3 (13), no override | FAIL (REC VERDICT FAIL), abort 4265 |
| old | yes | 0, 1, 2, 4 (10, 11, 12, 14) | FAIL (abort 4263, 4264, KV 5362, 4265) |
| old | no | 1 (11) | PASS 360/360 (the unbound assumption the image was compiled for) |

Reading: the phy-6 / -10 image admits the link only at exactly 3 package edges (no tolerance); the phy-5 / -8 image admits
the bound pair at no package value. The package value itself stays DECLARED: nothing here measures it.

`cases_seq.tsv` (sequential run, stopped after EPB 12 when the parallel form took over) and `cases_par.tsv` hold the rows;
`manifests/` the per-case manifest and checker JSON.
