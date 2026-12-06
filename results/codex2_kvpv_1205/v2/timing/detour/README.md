# Whole-type v2 data ECO and guide attachment repair

At 833 ps, independent OpenROAD sessions reloaded the final saved ODB and measured TT setup of −41.7111 ps and FF internal hold of +5.6510 ps with global-route parasitics. The clock-guide and clock-terminal signature matched for all 4,148 clock nets. Both estimator logs contained zero EST-0026 missing-pin warnings.

The first edit removed 657 unbranched, noninverting data buffers near measured congestion. Each accepted edit preserved the original driving pin and every original data load across the two nets. The static net bounding-box reduction was 13,423.28 µm. The subsequent edit moved seven buffers by 3.24 µm onto free legal row sites, restored the seven missing pin attachments and routed the two data nets on the bit-10 path on M6–M8. The additional nets were net256007 and net458831. The formerly worst bit-10 path improved from −44.009 ps to −34.456 ps. Neither edit changed clocks or constraints.

The measured input and candidate databases, stage receipts, checksums, original kit and units are in evidence.json. Both added nets have saved guide rectangles on M6 and M7, with lower-metal pin access. Full routing discards the inherited guide and access catalog, installs all three native exact macro views, verifies every layer property and recomputes the full clock and signal populations.
