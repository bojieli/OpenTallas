# Leaf t37 VP strobe

Viewed the exact global-placement path image and the proposed physical branch points. The worst 50 ideal-clock setup paths originate at the VP strobe register. Its output drives 151 direct loads including one inverter. That inverter drives 256 loads across a Manhattan span of 627 µm. The ideal report assigns 38,044 ps to the inverter leg alone.

The private candidate uses two trunk buffers, 16 noninverting branches and 16 inverting branches. It reuses the original inverter on one inverting branch. Each branch has at most 16 direct loads, and the proposed maximum branch-to-sink span is 385.843 µm. All branch seats lie outside the saved macro footprints and reserved blockage polygons. The physical branch operation preserves each of the 406 sink polarities, clock edges and register states. Measured placement and timing are pending.
