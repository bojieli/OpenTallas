# HEAD W14a tiled route and seam measurements, 2026-12-01

HEAD adopted plan SHA-256 `24ed59fea755d023de44bec76a3a61a2af34f73bb058298da4c9d63d9ffe5a56`, seal `09871a954648da0fe0ba230e152903895fa3f00da71abdbcb07faa914a8bdc56`. Promoted runtime at audit was `a7b85d871691`. The route is the DIE-INTEG T2 abutment-netlist tiled diagnostic, with the clock rule, at `epyc9:/srv/opentallas-scratch2/claude/DIE-INTEG-1201/DRTNDR/tiles_head/T2`. The route covered 774 tiles in about four hours, used 271.8 core-hours, and had a peak tile RSS of 7.1 GiB. It has 16 tile router markers, 223 merged opens, and zero spacing findings across 63,349 shapes in the seam bands. Whole merged-layout DRC and routed timing remain open.

| Seam | Same-net, same-layer contacts | Layer split |
| --- | ---: | --- |
| `kd__0`, ctl to lep0N | 1,104 of 1,104 | 552 M4 and 552 M6 |
| `ku__0`, lep0N to ctl | 1,104 of 1,104 | 552 M4 and 552 M6 |
| `chE0_t__1`, turnE0a to turnE0b | 566 of 566, including the epoch bit | 283 M5 and 283 M7 |

The East turn's forwarded clock, forwarded START, ready, and fault are four same-net output-to-input pairs with decoded parent wires and complete terminal connectivity according to the merged geometry audit. The primary seam has a separate TT/FF count-align baseline from DIE-TIMING. The worst lower guard margins were 656.8/619.1 ps down and 388.9/474.1 ps up. That baseline used a different timing stage and cannot provide T2 extracted RC.

The root reaches all 294 sampled die-clock stand-in terminals over routed networks whose terminals form one connected component. Adding each physical M7 partition clock terminal to the actual decoded segment and via geometry reveals only 22 of 64 attached at ctl, 46 of 218 at lep0N, zero of seven at turnE0a, and one of five at turnE0b. These counts describe physical contact with the T2 abstracts. All 294 abstract clock ITerms also lack a logical net binding in the merged ODB. The planner's M8 BTerms are explicitly stand-ins. Complete routed timing requires real M8-to-M7 pin attachment, explicit terminal binding, and TT/FF extraction on the same endpoint views. A geometry check must include the physical clock ITerms after re-merge.

The read-only geometry replay reproduced all 223 opens across 49,925 routable nets. The stock output stores 200 names. The full list contains 211 clock-tree nets (126 `ck_n`, 58 `ck_rn`, 27 `ck_qn`), eight West landing companion nets, two West reset nets, and two West START nets. Of the 223, 215 have at least one terminal in t11_3, t11_5, or t11_19. The 34 still-thin T3 seam-plan names have no overlap with the 223 T2 names. The T3 seam-order correction replanned all 774 tiles on the same checkpoint with no cut failures. Its detailed routes and merge were pending at audit time. The same checkpoint leaves the physical clock attachment question for a subsequent bound run.

The 16 tile markers are metal-spacing reports on M4 (6) and M5 (10) across seven hd_tile instances. The corrected truthful abstract has OBS at all 16 marker boxes. Signed child OBS intersects six boxes and is within 120 nm of 13. The children are `u_core.u_b.g_cv.u_eA1` (`ot_s81hd_elemA_cv`, 11 nearby markers) and `u_core.u_b.g_cvb.u_eB` (`ot_s81hd_elemB_cv`, two). Geometry identifies the affected child areas. The full corrected reroute must validate that the markers disappear.

The investigated 05:55 epyc7 failure was an ABSOBS extraction for QC `coll_ftc` (`oth-ubuntu-1085071-1796133201`), independently of the HEAD T2 route. Its same-type map appeared at 06:01 PST and its audit at 06:44. The failed attempt lacked an actionable error in its retained log.

## Source bytes

| Object | SHA-256 |
| --- | --- |
| T2 merged.odb | `c92f62e84f0af0d5ab3247926503d56f3713f152bab1bb66efad884d135eb268` |
| T2 connectivity.json | `0a32d6e7ceb661999a1651dd0b77124625d0b130a74546d4fc5ec14c48a85a46` |
| T2 report.json | `1bce60b73e0c7fc569c66ac038e71527bacfc2deef4b307aafc109e2e588863e` |
| T2 tiles.json | `f384f8990769bf4549c1b5bda685ed0d6f0a3f8fb1fcd1fa57942d56cf0782c0` |
| T2 tiles.py | `ba3d1916f11407ac6762f8098f3d05bf276c217fe3d5a0721f40b6aa5da588fd` |
| T2 region_drt.py | `4241cafe4ce71c9778357ba89c2af770c1b3690bb6ee094086cd99792f964d79` |
| T2 and T3 common ck/ckpt_grt.odb | `7736aa9ae42f04a8e7f29696dc0eea98f2e82a555c4fc07f18289bf0a1200ea3` |
| T3 thin_crossings.json | `914592927f60a2749cf4188c1e8682e16b66f3ae9d8638734489a0b77e10dd1f` |
| DIE-TIMING seam_head.json | `41ed1bbdacd1ee868f760a1222d1116ae60e0adf5c052b3d3bcbe3aac6a93a27` |
| Signed hd_tile 6_final.odb | `a3311d9b966652fdcd24b8314037d110097b63e5560befe5eff7b9d5cba54a2d` |
| HEAD.hd_tile.raw.gz | `b61074c5b5712fc8eba3256134c69f8b7be1bd514d57073c9f4e45d4714168e2` |
| Corrected ot_s81hd_tile_p.lef | `0a1595376065f1cd11297789d0eb992ab1fe5e314305b955dfdeb4623ce6c068` |
| QC coll_ftc normalized map source 6_final.odb | `6f74ab65cf97240ca8ad937d90f61f80c3f23c196af0c445cc3117a6ad4d975e` |

The timing census is at `epyc13:/srv/opentallas-scratch2/claude/DIE-TIMING-1130/seam_head.json`. The signed child source is `intel1:/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_tile__2dd0d8c9fd/base/6_final.odb`. The raw map, corrected LEF, and `block_metal.py` are at `intel2:/srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS/{raw/HEAD.hd_tile.raw.gz,grt/truefull/work/abstracts/ot_s81hd_tile_p.lef,block_metal.py}`.

## Reproduce

Use tools and inputs mounted read-only. All three scripts ran with OpenROAD `26Q3-1510-g6cb3f2b704` from image `sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29`, 8 GiB memory and two CPUs. None invoke routing. Put `block_metal.py`, the corrected LEF, and the raw map in the study directory. OpenROAD writes its normal preamble before the JSON document.

```sh
openroad -exit -python /study/seam_read.py /data
openroad -exit -python /study/marker_trace.py /data /study
openroad -exit -python /study/child_trace.py /signed/6_final.odb /study/markers_t2.json
```

`/data` holds the T2 directory, including the stock geometry and connectivity checker modules. `markers_t2.json` is the JSON from `marker_trace.py`. The full interpreted results are `seams_t2_full.json` and `children_t2.json`.
