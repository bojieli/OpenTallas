# S81 frame calendar row on FormG2g

Use the guarded operations in `S81-FRAME-CALENDAR-1206.tar.gz` for the S81 source event. They apply to exact live FormG2g `33aebeb712b4` with source manifest `424ae0f88ee5c`. The 206 replace operations preserve the 24 live xo rows. For a successor base, regenerate from the current emitted native graph before composing the row. Each operation compares the old plan value to catch a displaced station or relay.

The first attempt epyc8 `oth-ubuntu-3044531-1796355490` recorded ROW-READY `ae50c2b3e3e2`. G0 PASS with zero errors, PRE zero new findings, strict bind 0 errors, and scoped LATCHECK 356 pass / 0 fail / 591 unobserved. The wrapper stopped after READY when the runtime advanced, before the frame check. Recovery `oth-ubuntu-771179-1796585858` exit 0 used the archived gate and still-live baseline. Emitted-source readback aligned 864 Q and 228 BF groups across all 72 frames. Transfer functions match the prior qualified projection. Baseline `485bc8164fe8` previously had 473 Q and 212 BF unequal groups.

The row changes 165,621 internal sink-bit delays. 115,991 increase by one edge, 39,615 by two, and 10,015 by three, totaling 225,266 bit-cycles. The bit-delay digest changes from `b4b32b20768dc003` to `7e17e53e1031d1c6`. These are internal sink delays. A whole-token retirement result and composed token latency remain open.

The full scope gate on current supported Yosys and runtime `0b4201d1600c` is in epyc8 `/srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar/full_gate_33aeb_1206`. Check `otrun.log` and `gate/ROW-READY.json`. It uses the stock ops parser and its own result directory. Read back the pipeline digest from the full emitted bind before handing the row to the compiler owner. No route, physical sign-off, or live plan switch was made.

The first dispatch was rejected by ot-run argument preflight, which treated its absolute output path as an input. The successor passes a relative output name and resolves it inside the worker. Unit `oth-ubuntu-1039918-1796586466` is admitted. Its command is `run_v2.sh`, with launcher log `otrun_v2.log`.
