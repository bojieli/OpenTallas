# HEAD East split clock trial

The partition period is 833 ps. The East R baseline uses the predecessor's physical hold-repaired ODB and measured split-die source-latency rows. Those rows came from global-route RC. The corresponding partition numbers were also from placement RC. The East H input is the hl10 private kit.

The clock candidate pads early R taps using the existing die clock builder. The pad count is a sizing estimate. The source is the predecessor's split tree and site-checked tap receipt. The route script measures fresh TT and FF tap arrivals from the same detailed-routed die clock geometry. The binding script compares each local BPin center against the measured tree's named die site before writing either corner's SDC. It preserves the original virtual clocks and their IO constraints.

The full evidence, kit inputs, and artifacts live under /srv/opentallas-scratch2/claude/CODEX3-HEADCLK. The R baseline is on epyc8, and the H build and clock candidate are on epyc13. This branch records the trial scripts. The private die plan and routed databases stay on the compute hosts.

The reset ECO moves the R origin-reset D input to the local u_rrl_125 raw relay. In the CTS seed, the old source is 747.630 um away by Manhattan distance. The local relay is 13.932 um away and shares the capture flop's clk_t27 leaf. Both generated RTL cones deliver rst_root_n after six rising-edge stages. The ECO preserves the release cycle and removes the seven private buffers on the old branch. Routed timing and full equivalence remain pending.

The first combo detailed-route attempt stopped at pin access. Its global-route ODB and guides are retained. The access retry loads that ODB, keeps the clock connectivity and macro geometry, and installs the native M1–M3 tracks from the generated clock kit. Its extraction measures the clock fixture with the data nets removed. A separate physical partition route and merged DRC are still required for each block.

The original R global route with clock-first reservations stopped at 130651 overflow. The reset ECO route uses simultaneous clock and data global routing, with M2/M3 adjustment 0.40 and M4–M8 adjustment 0.15. The same timing constraints and real tap sites feed this recovery.

The full clock fixture exited 137 in track assignment under the 64 GB admitted allocation. The regional recovery retains the complete paths from the same original die root to all 311 R/H/West taps and keeps the first side-branch loads. It reads the output driver from each tap's actual ODB net. Some tree records identify the node before the final polarity inverter. The original site receipt is still independently checked when the measured rows are bound. The cutter comes from CODEX2-HEADDIE/access/region_drt.py, copied into the durable regional3 run directory.

The 40 GB and 84 GB full-path regional tries exited 137 during track assignment. A private epyc9 retry keeps the guide neighborhoods and verifies that every detailed wire and via remains inside the retained obstacle coverage with a 2 um guard. It uses the same physical graph and original routed-clock root. The prerequisites for publishing its TT/FF RCX bundle include passing that coverage check.

On R, the simultaneous GRT strategy stopped at 68271 overflow. The checkpoint retained all 1622331 guide boxes on 145171 nets, and pin access passed in DRT before the router rejected the congestion annotations. The next private probe preserves a hash of every guide rectangle and layer per net, removes only that diagnostic annotation, and runs the same detailed router with the same physical obstructions. The failed original checkpoints are kept. Any route still needs the router's DRC metrics, the all-layer short scan, and extracted timing for qualification.

The H direct route on epyc10 starts from the private H CTS checkpoint with
ODB SHA-256 `4df2d4733fa72475b9edac8d644ee2e8682731cf99f92c9619c61df4dc99b136`
and SDC SHA-256 `eba96b5d16cd51a7ddd4ae5c2d7de62dea68f8b5d0f9818ca1b48fab0f9fe341`.
The private kit config sets `OT_GRT_CLOCK_FIRST=0` and `OT_TAP_GRT_PRE=0`.
`run_h_direct.sh` invokes ORFS GRT with the kit FF macro libraries and
the configured hold margin, followed by detailed route, export, and audits.
`after_h_direct.sh` waits for the final ODB, SPEF, and netlist and uses the
same clock extraction receipt as R.

The R saved-guide run reached DRT iteration 1 and failed with DRT-0255 in
three workers on `u_ist_o_h2r1_p_0/net113399`. The two-pin net traversed all
three workers on an M6 guide whose south edge coincided with the worker
boundary at y=796.860 µm. The retry moves that M6 guide south by 1.140 µm
and keeps its original transverse connections. The reopened ODB receipt in
`r_drt4/guide_shift.json` verifies both terminal rectangles and every
other guide box. The retry still uses native pin access, detailed routing,
and the ordinary physical and timing checks.

The R guide-shift retry advanced past the original affected M6 net and
exited in DRT iteration 1 with DRT-0255 on two other nets. The epyc13
capacity retry restarts native GRT from reset-ECO CTS SHA-256
`d2749554da69fcceefb53c750453fad3e406024bde6aedbfcd7c8f2142ebd181`.
It sets GRT capacity reductions to 0.12 on M2/M3 and 0.15 on M4 through M8.
The routing layer bounds, tap geometry, power geometry, and timing
constraints come from the same reset-ECO checkpoint. It uses the same
direct ORFS runner as H and keeps the native GRT and DRT outcomes.

## 12-06 restart

The lower-derate native R arm ran on epyc9 and finished GRT with 8,663
estimated overflow across 145,171 guided nets. The previous simultaneous
routing arm had 68,271 estimated overflow. The saved failed GRT ODB is the
input to the new R DRT run. All 1,612,373 guide boxes matched before and
after clearing the congestion flags. The per-net box and layer digest was
d55575ee7d8c20253b129abaeebdadaba84365bce241921cf547cecaa549c25d.
The resumed detailed-route unit is codex3-headclk-r-capacity-drt-e9.service
(oth-ubuntu-2913533-1796570358). Detailed routing and extracted STA are open.

H continues its native FastRoute arm on epyc10. The CUGR arm starts from
the same H CTS ODB and SDC and uses 6% routing capacity reductions on
M2/M3 and 2.5% on M4 through M8. This arm skips the ORFS incremental GRT
timing repair. It uses the standard DRT, fill, and finish stages.

Each stage-1 export uses the completed 5_2_route ODB and writes a DEF and
SHA-256 receipt before the fresh DRC and short scan. The timing services
wait for the routed export receipt and final partition SPEF, then use
the scoped clock's routed ODB, extraction manifest, and physical tap
locations. The H host has the byte-identical source tree. The merged
layout check waits for the timing record and validates that any empty
macro falls within the owner's allowed classes.

The CUGR arms are on epyc13. The H waiter on epyc10 was still in memory
admission and was canceled before it started. The epyc13 H input ODB and SDC
match the original checkpoint SHA-256 values. R uses the reset ECO CTS
checkpoint and uses the same incremental-repair setting as H. The R
configuration edit deleted the last line before appending its replacement.
The running R log confirms the default M2/M3 layer adjustments of 0.40.
The H log confirms the configured 0.06 and 0.025 layer adjustments.
The runners are identical.
The admitted units are codex3-headclk-r-cugr-e13.service
(oth-ubuntu-846142-1796571079) and codex3-headclk-h-cugr-e13.service
(oth-ubuntu-855589-1796571110).

The first CUGR launches stopped in the kit's native non-port GRT hook.
That hook requires BC/FF even when ORFS incremental repair is disabled.
Both retries now use the kit's FF GRT config and preserve their original
CTS checkpoint hashes. Both logs are written separately from the first
launches. The epyc13 retries are codex3-headclk-r-cugr-ff-e13.service
(oth-ubuntu-931949-1796571338) and codex3-headclk-h-cugr-ff-e13.service
(oth-ubuntu-931797-1796571338).

The epyc9 clock fixture exited 137 in detailed-route optimization
iteration 1 under a 96 GB allocation. Its completed initial iteration
reported 14,073 intermediate markers and 46,489 um of routed wire. The
job did not produce a completed clock ODB or SPEF. The recovery
codex3-headclk-clock-region6-e10.service (oth-ubuntu-1090449-1796576767)
starts from the byte-identical scoped checkpoint under a 224 GB
allocation. Both clock source hashes are in regional6/input.sha256.
Partition routing and stage-1 export continue independently. The
timing6 services read the new clock coverage and RCX receipts from
epyc10 when the partition and clock outputs are ready.

Both conventional-grid R detailed routes reached optimization iteration 1
and hit DRT-0255. The epyc9 regenerated-guide arm failed on
u_ist_o_h2r1_p_1/net119590 near y=796.860 um. The epyc13 CUGR arm failed on
net119808 and u_ist_i_rs3_p_0/net113745 near y=509.580 and y=505.590 um.
The wider-worker arm uses the epyc13 CUGR checkpoint and replaces the
0.57 um DRT GCell pitch with 5.70 um, preserving every guide rectangle
and its net and layer. It uses four workers and goes straight to DRT.

The larger-worker native-guide R arm on epyc9
(codex3-headclk-r-large-native-e9.service, oth-ubuntu-2561800-1796577662)
uses the same 5.70 um worker recipe with the normalized FastRoute seed.
Native DRT reopened the new GCell pitch and 1,612,373 guide boxes were
preserved in the grid change.

The local7 clock fixture retains all 220 R/H target taps. The shared
chain from ck_b284 through ck_b8308 has eight edges and nine clock
cells, counting both endpoints. The input stem at ck_b284
is specific to the fixture. The region is 2.00452562904 square mm
with 877 clock nets. The full-root scope is 22.1928423598 square mm.
The local arm routes with the same scoped obstruction check and
sweeps input slew at 30, 120, and 300 ps. Its output remains separate
from the full-root RCX bundle used by the timing6 services.
Its epyc9 unit is codex3-headclk-clock-local7-e9.service
(oth-ubuntu-2767420-1796578285).

The H default-clock arm (epyc8 codex3-headclk-h-default-clock-e8.service,
oth-ubuntu-3061949-1796581388) removes the local non-default routing
rule on 558 clock nets from the checksum-matched H CTS seed. It
leaves their connectivity, placement and tap sites intact. It uses
native FastRoute with 0.06 M2/M3 and 0.025 upper-layer reductions,
without the separate conservative per-GCell PG adjustment. Existing
physical PG and OBS geometry is retained. The arm skips incremental
GRT timing repair and continues to native DRT.

The epyc10 full-root clock retry also exited 137, during track
assignment under the 224 GB allocation. It emitted no routed clock
database or SPEF. The current timing7 services are a local-root
sensitivity check. They run only after a partition has an exported
detail route and local7 has six complete tap-arrival samples. Each
30, 120, and 300 ps entry-slew sample binds the exact physical R/H
tap sites, uses its own clock SPEF and the partition's detailed-route
SPEF, and preserves the standard TT/FF checks. The result identifies
the ck_b284 stimulus scope. Full-root timing remains open.

The original H native epyc10 arm (oth-ubuntu-3632256-1796559178)
terminated during GRT output. The kit/run output directory was absent
and the process could not save a guide ODB or metrics. There is no
final congestion measurement for that attempt.

The R first-pass export arm (epyc13 oth-ubuntu-331016-1796589189)
restores 0.57 um GCell pitch from the larger-grid CUGR checkpoint.
It preserves the hash of all 1,297,923 guide boxes by net and layer.
Native DRT passed pin access and is running with droute_end_iter 0.
The standard complete-design connectivity check still runs. If it
passes, the Stage 1 service immediately exports the ODB/DEF and
reports router DRC, fresh geometry DRC, and all-layer shorts against
that ODB. The ordinary optimization arms continue independently.

East R's first-pass run passed OpenROAD's full-design connectivity
check. The routed ODB and DEF exported on epyc13 were regenerated
with identical hashes after the original directory was reclaimed.
The current export is at
epyc8:/srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_extract_e8/export_native.
The original exported ODB was a hardlink to ORFS's completed 310523163-byte
5_2_route.odb. The route reports 7708887 um of wire and 1916101 vias.
The final router count for this arm is 101945 DRC violations from the
linked 5_2_route.json. The exported DEF is 291961402 bytes and ends
with END DESIGN. The ODB and DEF hashes are in the paired
r_initial_export/routed.sha256. This establishes Stage 1 for East R.
Fresh OpenROAD DRC counted 43082 advisory violations. The all-layer
scan found 25827 shorts across 16325 net pairs and 3005 macro overlaps.
Both checks used the exported ODB hash. The DRC and short checks fail.

On epyc8, standard filler placement failed with DPL-0050 for SLVTN.
A separate Stage 2 extraction from the same routed ODB ran RCX on
1969211 routed wires and emitted a complete SPEF with 145426 nets.
The subsequent VDD connectivity check reported two unconnected M5
shapes and exited PSM-0069. The SPEF remains available for timing.
This route has no passing merged DRC or extracted timing result.

The East R phase-shift arm retains the native 570 DBU GCell pitch and
shifts the origin by 285 DBU in each direction. It preserves all 1297923
net/layer guide boxes and digest beb6c8e3a84a0f97c0d813f22a4ef11b669c9917af589327a4d026055725fbcd.
The conventional native and CUGR optimizations failed with a maze path
error in iteration 1. This tests whether moving the grid's worker
boundaries avoids those errors without changing the route guides.

East H's native run estimated 1956242 overflow across 230888 nets.
The post-antenna parasitics estimate raised EST-0005 before it saved the
guide ODB. H's independent CUGR run saved its guide ODB. Its detailed
router stopped with DRT-0255 on _041877_ in iteration 1. The epyc8 and
epyc13 first-pass arms use that exact checkpoint, preserve the native
complete-design connectivity check, and publish independently of fill
or timing.

The epyc13 first-pass clock recovery uses the exact ck_b284 window,
guide obstruction receipt and tree of the optimising epyc9 arm. It
uses eight threads with a 64 GB cap and the native connectivity check
before saving. A separate East R timing service waits for the complete
six-sample digest and scope witness. Each timing milestone from that
service identifies the first-pass clock and its native final DRC count.

The half-pitch R arm passed pin access and raised DRT-0155 on an M1
guide because the stored signal layer range started at M2. A config
override alone retained that stored range. The retry asserts M1–M8
on the loaded ODB in the documented pre-detail-route hook.

The ck_b284 first-pass route saved ODB SHA256
13eda5b021acca7767e23b7279330bcd81e389c6939f33c76cd88360235f69ac.
All 44297 routed shapes met the 2 um obstruction scope guard. The
router counted 7652 markers and the all-layer scan found eight shorts
across three net pairs. The first OpenRCX and OpenSTA sample, TT with
30 ps slew at the local entry, measured all 68 East R and 152 East H
tap arrivals. Those rows are clock-only evidence. The remaining local
entry-slew samples use the same verified clock ODB and stored driver
map. Full-root clock phase and partition timing remain open.

The separate three-net repair keeps the original routed shape and via
sequence on every other clock net. It verifies each retained wire
after native DRT and performs a new scope and all-layer short scan
before publishing any repaired-clock extraction. The first-pass
artifacts remain independent.

The six first-pass clock RCX samples completed on epyc8 using the
checksum-matched epyc13 clock ODB. At the 120 ps input slew, centered
TT offsets were -228.63 to +21.52 ps for R and -32.95 to +27.32 ps for
H. Centered FF offsets were -204.04 to +44.35 ps for R and -26.52 to
+23.49 ps for H. These local clock-only offsets use each partition's
median non-core tap as the reference. The exact rows and SPEF hashes
are in clock_firstpass64/measurements. The first-pass clock still has
eight shorts across three pairs.

The sample export uses the physical drivers.json written by the
ck_b284 cutter and tools/die_plan/trial_tap_arrivals.py at the fixture's
tools/trial_tap_arrivals.py. The resumed job reused the completed
TT 30 ps RCX sample and checked the routed ODB against the obstruction
coverage receipt before processing the other five samples.

East R first-pass characterized at 833 ps with the 120 ps local clock
entry sample. The R ODB and clock checksums and all 68 physical tap
bindings are in r_nominal_extracted/tap_receipt.json. Full RVT, LVT and
SLVT Liberty yielded zero register clock-census errors in both corners.
TT setup is -381.72 ps, with 328 endpoints below -42 ps. Of those,
308 are in region 0 TX ingress. Internal FF hold is -184.92 ps,
with 453 register-to-register violations. The reset ECO path
u_rrl_125 to u_cland_origin_rst measures +739.2509 ps setup at TT
and +16.5429 ps hold at FF. The route and the local clock still
carry the DRC and short failures documented above.

The earlier RVT-only diagnostic omitted 11716 register/latch clock
arrivals, so its setup and hold readings were discarded. The corrected
STA kit loads the actual VT libraries used by the routed standard cells
and the matching nominal clock input-cap copies. The first-pass router,
RCX and STA evidence remains a characterization of the local clock
region. The worst setup path crosses two TX ingress stations and the
new private build places two additional stations between them. No die
plan or placement coordinates are published on this branch.

The narrower clock repair routed each of the three implicated nets
in its own window, with nearby routed geometry represented as
obstructions. The wire encoders replayed the three resulting routes
into the original local clock block. The independent audit compared
geometry and found 874 unaffected wire nets, 881 unchanged instance
placements, and all 877 unchanged terminal maps.

The repaired local ODB SHA256 is
52e2481fb2b54d1a056c5e37673b52fe412e8dea1a2675bb787dcaa029520789.
Full local design connectivity passed. All 44320 routed shapes
passed the obstruction-scope check with the 2 um guard. The all-layer
signal short scan returned zero. Fresh OpenROAD DRC counted 5872
advisory violations. The separate short scanner reported 5197 macro
overlaps. The six new RCX samples each measure the full set of 68 R
and 152 H taps from this repaired ODB. The original die root above
ck_b284 remains outside the scope of this measurement.
