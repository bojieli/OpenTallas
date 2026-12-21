# S81 selector relay placement experiment

The signed-view trial for `bk_sel__t2` exposes two problems. The last L
register driving Q0 lane 26 is 319.65 µm from its input pin. The measured
fast-corner path missed setup by 97.30 ps. All eight remaining congested
global-route edges at the northwest corner of C carry S relay traffic.
The final registers approach the north-facing inputs from the west.

This utility projects one private alternative on the measured placement
grid. It redistributes four ranks across 515 L lanes and 865 S lanes.
Both final S ranks now sit north of C. Individual intermediate spans can
increase. The table gives maximum Manhattan distances in µm.

| Bank | Earlier spans, measured | Earlier spans, projected | Final span, measured | Final span, projected |
|---|---:|---:|---:|---:|
| L | 320.76 | 315.90 | 320.91 | 151.58 |
| S | 210.60 | 206.28 | 166.29 | 36.12 |

## Reproduce the private overlay

The private evidence bundle `BK267-BK7-redistributed.zip` has SHA-256
`5aa4b0d7cdd05c8915a9dfd4b6fe6aab30bb708b060a8124b6d8a49971ea81fd`.
The six input digests are also checked individually. The bundle includes
the candidate builder and its visual comparison. Use a fresh output
directory with Python 3.10+ and Tcl 8.6.

```sh
unzip BK267-BK7-redistributed.zip -d evidence
python3 tools/die_plan/s81_selector_relay.py evidence selector-trial
```

The control checks the actual generator table and replays the measured
register order through the kit's four grid-search procedures. All 45,386
matched relay locations must reproduce exactly. The original 19 unmatched
keys are listed in the receipt and remain untouched. Moving 5,520 selected
registers can let later registers claim vacated sites. The second pass
identifies 441 such registers. The third pass pins those requests inside
their original bins and requires all 39,866 unaffected matched relays to
stay exactly in place. The overlay holds 5,961 requests in µm. Its SHA-256
is `2bf2d526b2278d25a373f4c5328f050e6a7478b2d3db0c4e835a74fecd05e45f`.

The replay uses the measured register size, macro halos, die limits and
grid. The overlap check models the 81,853 recorded positions as 1080 by
270 nm cells. It excludes new buffers, newly synthesized logic, dynamic
obstructions and changes in traversal order. The helper emits only a
marked overlay and receipt. It changes no active plan or generator.

Regenerate a separate private kit before testing these requests. Compare
its station table against the receipt, check actual placement and pin
access, then run clock balancing, buffer sizing, both timing corners,
routing and DRC. The shorter geometry alone cannot predict setup slack.
The original path contained 239.06 ps of cell delay against a 225.89 ps
budget. Strap qualification remains a separate requirement.
