# UCIe PHY view with FDI clock output: what the delivered PHY must meet

`ot_qfd_ucie_x64_phy` stands in for a PHY that will be bought in. The QC block `coll_ucie` is built on these requirements.

**Clocks**

- Block clock = core clock / 6 (4998 ps at 833 ps core period).
- FDI clock `lclk` = 5 x block clock (999.6 ps), driven by the PHY.
- Both come from one source, and their phase is fixed: every fifth rising edge of `lclk` falls on a rising edge of the block clock. All data, status and reset paths between core and PHY rely on this; there is no synchronizer.
- **Allowed phase error of `lclk` against the block clock at the pin, jitter and clock tree difference included: at most 80 ps early or 98 ps late.** This is provisional: smallest setup slack of the crossings in the placed block (TT, ideal clocks, before setup repair). The routed block gives the final range.

**Start-up**

- `rst_n` acts at once and is released on a block clock edge.
- `tx_up` rises at most 17 `lclk` edges after that. This is the behaviour of the model, not a value from a PHY supplier.
- No word may be sent before `tx_up` has arrived at the sender. In QC that is up to 37 core clocks after the reset release in `coll_ucie`: 27 until the PHY is up, 4 through the gearbox (`OT_UCIE_TIMING`), 6 on the way to `coll_core`. A link test right after reset must wait that long; an earlier word raises a fault.
