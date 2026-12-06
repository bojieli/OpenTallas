# S81 row 3 clock tap assignment

Inputs, logs, code and membership records are under the epyc8 CODEX2-SVC/stock directory. The primary placed database has SHA-256 13f1b152817f0e332e25b7d755e71d6415f5ec32f838292f06488e5308c5fa1d. The guarded-spurs database has SHA-256 0d9883b58235e786c9bd9a71194df2a2fc5f2646afc582feb3154f0d391b726d. Database object names, macro pin coordinates, instance locations, tap net order and sink membership read by the splitter were serialized in ctsdeps/{primary,guarded}.tsv.

The standalone OpenROAD runs read the placed database and execute the kit's pre-CTS clock assignment through its final cap summary at cap 800, reach 400 µm, pitch 172.8 µm and cascades enabled. Each membership file lists tap name, sink instance name, and master pin name in native iteration order. The production candidate includes the ordinary subsequent native hook as well. These standalone measurements cover the cap portion of the hook.

Run `bash evidence/cts_cap/verify.sh` from stock to independently compare records. See ctsfix/clock_taps.patch for the candidate against tools/die_plan/clock_taps.tcl. Candidate builds an ordered index of recipient taps with remaining room on each pass. The spatial filter applies with a positive absolute radius. Exact per-pair bounds and post-move occupancy/span checks remain in place. The stock map lookup had zero calls in the first 12 passes; no global tap map cache was introduced.

|Experiment|epyc8 unit|
|---|---|
|Native individual pass profiling, 19,303 ordered candidate records across 12 passes|oth-ubuntu-2542657-1796527461|
|Spatial filter sample comparisons, complete primary accelerated membership|oth-ubuntu-2654301-1796527590|
|Full original golden membership|oth-ubuntu-2766330-1796527721|
|Primary/guarded dependency census|oth-ubuntu-2832346-1796527800|
|Full production-shaped accelerated membership, guarded and initial pytest attempt|oth-ubuntu-2967411-1796527958|
|Regression retry with pinned autopilot module path|oth-ubuntu-3120626-1796528155|

The first 12 spatial-filtered candidate passes took 2.948304 s versus 13.086065 s with the original. The first actual cascade took 6.846039 s versus 42.964501 s over 47 eligible donor taps. Each paired sample had byte-identical ordered candidates. Production-shaped nearest split plus cap on guarded took 148.151 s, assigning 37,241 sink moves in 12,380 ejections. The first test attempt passed 60 tests and stopped at an isolated PYTHONPATH error for goal_table. The retry includes the pinned tools/autopilot directory.

## Full comparison

The independent original golden completed successfully in 895.659 s nearest plus cap. The guarded production candidate took 148.151 s (6.05× wall-time ratio). All 73,548 tap, instance and pin entries in the original on primary, accelerated primary and accelerated guarded runs matched byte-for-byte, including record order. Each membership SHA-256 was 33cbd4b0b1abf3743a89e92792e4724920ed1c4b5d3829ef8b710f7fb63ff2ae. Both reported the same remaining capacity warning for clk_t22 at 860 vs cap 800. The initial reach/cap values and resulting warning are part of the original behavior. Initial 73,738 dependency records also matched on primary and guarded. See verification.txt for the full output.

Existing tested modules passed 61/61 on corrected runner. Three new signed-boundary/tie order, between-pass capacity, and absolute/relative eligibility cases passed in 0.20 s (epyc8 oth-ubuntu-3226261-1796528274). Place test_clock_tap_recipient_tiles.py beside test_clock_taps_cap_recheck.py to reuse its OpenDB mock. No active primary runner, branch, or die plans were modified.
