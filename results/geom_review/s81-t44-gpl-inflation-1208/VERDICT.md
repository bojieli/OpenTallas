# S81 t44 cl f4ea6d4b placement recovery

Viewed the saved failed placement and its reported HPWL trace. The earlier physical arm exited at 1.54 times its converged HPWL. The current arm exited at 18.20 million µm, 2.06 times its converged same-netlist minimum, after 44.74% aggregate artificial inflation. Movable utilization was 0.589% and timing-driven resizing added zero area.

The private placement candidate keeps timing-driven and routability-driven GPL active. It caps routability inflation at 1.20 using OpenROAD's native GPL option. It reuses the saved floorplan, keeps the HPWL rejection limit of 1.3, and keeps the existing M9 layer ceiling and route-overflow gates. Detail routing requires a new placement review.
