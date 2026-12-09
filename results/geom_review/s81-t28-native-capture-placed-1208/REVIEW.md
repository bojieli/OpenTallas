# S81 leaf t28 native ft4/ft5 capture placement

PASS-COND for CTS only. I viewed native detailed placement b813423f2ccc,
with 27 macros and 12,794 pin shapes. All 36 edited delay cells remain near
the bottom seam and their 12 traced native DFFs. There are no interposed
resizer repeaters on the 12 last-cell-to-DFF legs. The longest of the 48
center-to-center legs is 10.152 µm and the farthest DFF is 9.357 µm from
its seam pin. Native detailed placement reported zero geometric violations.

The checkpoint still reports thousands of over-reach warnings across the
rest of the type. This scoped geometry review supports measuring the CTS
effect at the repaired chains. It carries no timing or global-route release.
