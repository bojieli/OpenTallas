# QC r002t placement review

I opened the six exact r002t plan images on epyc10 at /srv/opentallas-scratch2/claude/QC-PUB/plan-review-r002t-closure-1206.

| Type | Geometry finding | Disposition |
| --- | --- | --- |
| coll_s | Twelve SRAM sites form two groups. The fault station near the first group is at the end of a diagonal and the next site is between the central SRAM rows. Two modeled legs reach at most 350 µm. The northward crossing still needs its routed layer and reset reach checked. | Placement measurement |
| sle_hc1 variants pve230954c and pv77c16c8a | Both show the same narrow west feedthrough with four turns and a transverse lower leg. The modeled maximum hop is 229.3 µm. The plan view omits the actual clock sink loads. | Placement and clock load measurement |
| sle_fe_v2 | The east and west face paths still converge into the macro-free center around x310, y910. The peak plan demand estimate is 6.05×. The private placement tests the rank-band change. | Public route held |
| slw_sc_v2 | Multiple stations converge at the northeast core's west edge and turn to its north side. The peak plan demand estimate is 5.94×. | Public route held |
| phy_serdes_b | The heat view cannot model this bare PHY wrapper. Actual macro outline leaves 4.104 µm inside the north tile edge. Increasing that strip by 43.2 µm overlaps the adjacent hard PHY by 39.096 µm. | Public route held |

I opened the exact W4 banked-column pilot's preliminary floorplan and density images from epyc9 /srv/opentallas-scratch2/claude/QC-SEAMS/w4-banked-review-1206/floorplan-images. It is a 1296 × 1296 µm open, macro-free tile. The horizontal top power straps are regularly spaced and reach the center trunk. This snapshot precedes pin assignment and cell placement. A placement review is pending the exact placed database from inherited unit 2033579.
