# RF1 parent access trial

The exact routed XRT1 and XRT3 abstracts advertise M7 extensions with a
28 nm track error. Primary shapes and M6 contacts align at the current
origins. Moving the entire macro would disturb these contacts. The standalone
utility stages an alternative parent view. It changes only the classification
of the supplemental rectangles, leaving their exact metal footprints blocked.
The router loses those access points. The sidecar records their former net
and port ownership for audit.

Run once per master using an empty output location. Supply the two pinned
LEFs as `$XRT_SOURCE/1/ot_s81sl_xrt1.lef` and `$XRT_SOURCE/3/ot_s81sl_xrt3.lef`.
Create a fresh directory `$XRT_STAGED`. Use absolute paths visible to both
Python and OpenROAD. The two source digests, expected output digests and
ownership ledger digests live in `s81_xrt_m7_obs.VIEWS`.

```sh
set -eu
for i in 1 3; do
    python3 tools/die_plan/s81_xrt_m7_obs.py \
        "$XRT_SOURCE/$i/ot_s81sl_xrt$i.lef" "$XRT_STAGED/$i"
done
export XRT_SOURCE XRT_STAGED
openroad -threads 1 -no_init -exit -python tools/die_plan/s81_xrt_m7_obs_readback.py
```

## Private measurements on 2026-12-21

The native readback used OpenROAD 26Q3-1510-g6cb3f2b704 in the OT6 image
`sha256:af971398d91e5d154ec40d3df26554efd8790107268a4c7f1e6bb8f222979d34`.
Both masters passed with exact per-port lower signal geometry, PG geometry
and obstruction multiplicities. The native per-pin M7 differences matched
the ledgers including the one owner with two extensions.

| Master | Signal pins | M7 owners | Extensions | Total obstruction rectangles before | After |
| --- | ---: | ---: | ---: | ---: | ---: |
| XRT1 | 7,563 | 139 | 139 | 428,430 | 428,569 |
| XRT3 | 9,122 | 240 | 241 | 549,656 | 549,897 |

The 16 XRT hard-core placements extracted from private parent plan
`34e19b046a840ac3c2bb04b357ea4c09b65c80ea6173dd720ee5f88a6298eb0c`
produced 16 PINTRACK failures on the original LEFs and zero on the staged
views. A 16 nm Y perturbation produced 16 failures. All three checks judged
all 16 placements. This was a focused placement check. Full parent bind,
kit preflight, pin access, detailed routing, DRC and timing must run anew.
No signed view, plan, gate or default generator is updated by this tool.
