# Live tool adoption audit, 2026-11-30 03:49–03:51 PST

The 03:49 snapshot of `autopilot/state.json` selected every RUNNING route-queue job on S81, HEAD, QC, and KV with a concrete source kit. I read all 103 source kits across intel1, intel2, epyc2, epyc7, epyc8, epyc9, epyc10, and epyc13. This cohort excludes independent private run-items. A second snapshot selected the latest materialized RUNNING, ENQUEUED, or ROUTE-HELD row per type with `plan_current=yes` in `autopilot/kit_wave_stages.tsv`. The two cohorts overlap.

| Die | Running route-queue kits | Promoted d8c RT | `OT_TOOLPLACE=1` | Reset tree and removal | `OT_TOOLPLACE_UNSEAT=1` | Current-plan wave materialized | Promoted d8c RT on wave |
|---|---:|---:|---:|---:|---:|---:|---:|
| S81 | 19 | 2 | 16 | 18 | 1 | 31 | 11 |
| HEAD | 6 | 3 | 5 | 6 | 2 | 6 | 4 |
| QC | 76 | 7 | 19 | 35 | 8 | 20 | 4 |
| KV | 2 | 0 | 1 | 2 | 0 | 6 | 0 |
| Total | 103 | 12 | 41 | 61 | 11 | 63 | 19 |

Running kits show 20 distinct stamped runtime revisions and one unstamped kit. In the current-plan wave cohort 7/63 retained seat release, 53/63 had reset tree and removal, and 10/63 had the reset-chain helper file. Running kits held the helper in 3/103. None of either cohort recorded bounded seat release or KEY_RESOLVE. Both cohorts recorded GRT non-port hold and measured hold on every materialized kit. These counts use `config.mk`, `kit_effective_env.json`, and `kit_env_provenance.json` for settings. They use `tools_rev.json` for the copied runtime stamp. Missing entries mean the kit did not record the flag. A helper file establishes that it was available in a kit. Its own physical log establishes execution.

## Where propagation stops

- 03:42 `autopilot/kit_wave_tool_skew.json` reports a 13-commit promotion lag for all four active dies. The wave runs with `tools_from_rt`. The current pointer read on intel2 resolved to `d8c502953ec9`. The 03:22 queue reports `10fd714f069d` unpromoted after intel1 bound-fixture PRE/G0/LAT capacity refusals and the aggregate suite refusal. The recovered identical replica path is in `lanes/handoff/RT-QC-77F2-RELOCATION-1130.md`.
- The kit stores generation inputs in `kit_env_provenance.json`. Runtime refresh may update `tools_rev.json`. First runtime binding writes `.rt_pin_run.json` and later stages retain the run's pin. The ordinary refresh copies matching Tcl/Python/shell assets and specific migrated hooks. A run that resumes from place keeps the actual pre-GPL seat decisions. All 11 harmful-on route clients logged zero refreshed files on route entry and retained their prior RT.
- `OT_KEY_RESOLVE=1` is scoped to type retries. The eight S81 column retry keys depend on a clean sstn view from the new plan, as recorded by BLK-S81-NOROUTE at 02:35. The QC and KV no-latch changes require named plan rows, a compatible strict bind, and regenerated affected types. Bounded seating remains opt-in. The promoted runtime's GRT single-pass residual gate changes when the route reports or stops. It does not move a station or remove congestion.

## Stale seat-release execution confirmed

All 11 source kit configs export `OT_TOOLPLACE_UNSEAT=1`. Every source `3_3_place_gp.log` confirms actual release, 684 to 27,113 generator seats. Running status came from the 03:49 controller snapshot. Stage evidence came from the exact worker path shown by the respective `autopilot/jobs/<id>/a1.log` around 03:51. Stages can advance after this snapshot.

| Type | Route job | Seats released | Latest stage observed | Active seat-preserved same-type route visible |
|---|---|---:|---|---|
| `serdes__t15__cla3d02796` | `491a64ceb2e6` | 19,203 | CTS on intel2 | none found in route queue |
| `hd_ctl` | `4398a7a4afbe` | 1,940 | abstract complete on epyc7, client emitted minimal SIGNED TT +6.61 ps and DRC 0 | none found in route queue |
| `hd_spn_end` | `1f8b3e0d82a6` | 10,058 | abstract complete on intel1 | none found in route queue |
| `sle_fw_v2__cl69f5e854` | `8812dd283d39` | 27,113 | CTS on intel2 | `ca6df712ee1f`, epyc8 |
| `slw_hc0__cl1bc59e1c` | `612d2e5e54ff` | 4,244 | CTS on epyc2 | `0670b52fbe9d`, intel1 |
| `sle_hc2__clcc5e3e61` | `edd7fee40769` | 2,047 | GRT completed on epyc7 | `6c74c0fa6eca`, intel1 |
| `sle_st_b_v1__pvc5a85fd4__pv38472fb8` | `e84b0f1d128c` | 19,348 | GRT completed on epyc9 | none found in route queue |
| `sle_st_b_v2__cl14c98df5__pvcd986c42` | `64204d8d837b` | 20,723 | GRT completed on epyc9 | none active found in route queue |
| `slw_hc1__cl3449ea95` | `95074fbc1cc1` | 2,030 | GRT hold repair on epyc13, 0 hold violators at last read | none active found in route queue |
| `slw_hc3__clccfc3e6b__pv39aac7a1` | `833459353fdf` | 684 | DRT completed on epyc13 | none found in route queue |
| `slw_st_b_v2__pva66d0f22__pv3d7bec84` | `bf070b5984de` | 16,559 | DRT on epyc13 | none active found in route queue |

Seat-preserved alternatives above use older generations and may differ in other physical or timing settings. The audit did not equate them to qualified current defaults or look for every private, newly generating kit. Preserve late-stage and signed evidence. First inspect the three CTS-stage stale jobs against measured WNS, hop evidence, and their exact counterparts. A demonstrably harmful stale attempt should yield to a clean current-plan attempt once its gates and inputs are ready. No bulk action was issued by this audit.
