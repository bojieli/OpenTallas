# QC-OWNER cbn_q00__cld7bf7197 stage-1 GRT continuation

Viewed the source kit's placement and previous GRT images at epyc8:/srv/opentallas-scratch2/claude/QC-OWNER/cld7bf7197/gen/cbn_q00__cld7bf7197/run/layout_review/place/layout.png and ../grt/congestion.png. Four paired macros have facing edges and a continuous cross-shaped channel. Dense macro-edge bands and three localized utilization hotspots appear in the top center channel, with the opposite half more open. The existing report flags 9,635 cells above 90% capacity, density 86.3% and 648.2 µm fanout spread. Fine pin alignment, relay coverage, tap skew and PG connectivity need stage-specific numerical evidence. No placement, PDN or pin edits in the canary. Verdict: issues accepted for resuming GRT from the saved CTS checkpoint with the stage-1 hold adapter disabled. Read final GRT overflow and the hotspot distribution before DRT.

## Recovered global route

I opened the floorplan, density and global congestion images from exact 5_1_grt.odb b3a8422326f1 on epyc8, at /srv/opentallas-scratch2/claude/QC-OWNER/cld7-final-grt-review-1206/images. The four hard macros retain a 129.6 µm middle vertical channel and a 60.48 µm cross-channel. Peak local cell fill is 0.536. The middle cross-channel is clear in the congestion image. The residual route pressure is concentrated near the lower-west macro's left edge and near its right-side internal access. Signal GRT reported 51 total overflow across 50 recorded boxes. The native post-hook checked 917,446 PG terminals with zero opens and the antenna check had zero net or pin violations.

ISSUES-ACCEPT for a private Stage 1 detailed-route attempt from this exact GRT checkpoint. Check final marker classes in both west access areas before timing or export credit.
