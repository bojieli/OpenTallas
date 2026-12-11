# COORD DECISIONS 2026-12-09 (COORD record; not owner rules; owner entries in OWNER-RULES-1206.md win)
Stamped from `date` 12:59 PST.
- HEAD die replan +259.2 um north: kept the 259.2 x 855 um 514-bit lk_WN0->lep0N_w channel (no rebuild of counted lep0N_w); condition: channel-local overflow extracted from the GRT map after GRT2; reconsider if >0. Reset receipt: geometry-only rebase, labelled; native requal PENDING (TOKEN, non-gating).
- HEAD spot ECO (restore method failed fresh DRC 832): two arms. (a) examples hd_spn_eshim_tx, hd_host_n (router clock re-route accepted, fresh DRC 0 + short scan + full re-time by SIGN-QC-HEAD decide); (b) rebuild with reservation on epyc9 (8 types). Wave 3 held. Fresh check_drc is required for every ECO/incremental record.
- QC die: M8 opener (real-metal-aware opening of block-abstract M8 cover; 324 -> 8 on t13_20) approved; die route restarts from opened inputs, per-tile release as the 119 real-metal files land; 13:00 cutoff swaps routed re-pinned blocks; old results kept as fallback.
- S81 die: candidate 33.76 x 26.39 mm (static, unpublished): examples only; strict bind of t2_att C running.
- Columns: counted columns still carry 'merged deck not run'; landing checks must use each column's own core builds (ROM masters empty by owner decision 12-03); replication hold released for clipped starts only.
- NARROW (S81 dsdv): equivalence PENDING vs original RTL (xs4_equiv 21/21 + frame lockstep 0/973 with fail control); token price -0.21/-0.29% accepted (owner: slower loops OK).
- Cleanup approvals: sealed trees (5, +376 GB), bind-gate cache, rt-data prune, tap-grid-r5 softflop: done by FLEET with ot-delete/guarded steps; logged in ft-deletes.log.
- epyc13: hold lifted for work whose results are exported promptly (FLEET read-only check: 370 MB/s idle, 50 C, 0 NVMe errors; no formal SMART test); owner decision on replacing it stays open.
- Not decided here (owner): S81 growth confirmation, strap-over-spot relaxation, Codex PID 4053287, intel3 24 h floor.
