# S81 t37 generated CST corridor kit

PASS-COND for placement only. I viewed the generated macro and port
geometry from macro_place.tcl 3eff19df46df and plan_pins.json 23203731495b.
The kit has 27 macros and 5,039 exported pin positions. The shifted LN4/LN14
faces open the central cut. The repaired clk_t57 lands outside the moved
halo and the zoom shows clock access points in the open corridor. The
separate VP strobe-fanout checkpoint uses its own unchanged macro geometry.

Native placed-clock context and post-CTS route demand still decide whether
this corridor correction is suitable for routing.
