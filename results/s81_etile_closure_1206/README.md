# S81 ETILE routed seed and repair

The seed is `ot_s81_etile__t1` from COL-TILES' completed route, copied to epyc10 at `/srv/opentallas-scratch2/claude/CODEX3-COLREP/etile_seed`. The tooling is pinned to `4d12c951c6f9612a9ac161de95950505f557757c`. The clock period is 833 ps.

The detailed-route SPEF and propagated-clock replay returned TT setup +46.13 ps and internal FF hold −28.508446 ps. All 30 endpoint slacks agreed within 0.006 ps of the original report. Targeted TT setup and reset recovery slack across the 30 hold endpoints was at least +680.327881 ps. Both corner sessions measured 12 physical core clock-pin arrivals. Source-latency offsets in these seed sessions came from the kit's plan contract. The seed report does not qualify the tile for release.

The original `5_2_route.json` records zero router DRC and zero antenna violations. A fresh native check found 67 markers, including one Short marker between `clk_c2` and the west ROM-element macro. The independent same-ODB all-layer scan found zero shorts and zero net pairs over 7,763,791 shapes. The input hashes bind these checks to the retained ODB.

The original merged verdict counted 16 markers with three filled masters. It declared both ROM-element logic masters empty. The full-deck recipe uses both restreamed signed logic layouts and limits empty cells to the generated ROMs. The incremental repair uses the measured 30-pin hold census. Its plan requested 51 HB4 cells, which were placed legally before incremental rerouting.

All runtime paths and unit logs are in the epyc10 lane directory. See the hub lane post for current status.

## Combined route

The combined ECO completed native detailed route on epyc13 in unit `oth-ubuntu-3021868-1796549301`. The exported route database has SHA-256 `904dbeebd32369c589b33fa74b73158033667227677953918b1913921846da66`. All 447 frozen clock wires kept their pre-route geometry after the separately measured 1 nm clock patch trim.

The exact database has router DRC 0 and antenna violations 0. Fresh native DRC found 68 advisory markers. The independent all-layer short scan found zero short pairs over 7,764,952 shapes. All 12 physical core tap roots match their declared clock keys on the candidate. The final routed timing and fully populated merged verdict are separate gates.

The re-extracted combined route returns +46.13 ps TT setup and +5.49 ps in the asynchronous FF path group. The +2.20 ps worst all-path FF result starts at the `arst_n` input. The complete FF census records zero negative internal endpoints. Each of the 30 original hold endpoints is now at least +29.537539 ps FF, with a minimum TT setup or recovery slack of +578.186035 ps. The two exact routed tap-arrival tables each contain 12 rows.

## Fixed signal caps

The full five-master deck on the first combined route reported eight line-end
markers. It found no new parent or unchecked markers. All 153 parent-to-child
same-pin contacts were independently witnessed.

The follow-up froze the four corrected signal nets alongside 447 clock nets.
It completed native DRT with zero router DRC and zero antenna net violations.
Its exact routed ODB SHA-256 is
`9226be9fadc30e957f8e1773ca9c37c595547d1deb939490badc2e621d66d334`.
A separate all-layer scan found zero shorts on 7,764,952 shapes. OpenDB
confirmed all four corrected rectangles and all 12 physical tap roots on this
exact ODB.

The fixed-tip route has EXTRACTED TT setup +46.13 ps and worst internal FF hold
+3.306411 ps at 833 ps, with zero violating internal endpoints. Twelve physical
clock tap endpoints match the fresh propagated TT and FF arrival measurements.
The native router DRC and the independent all-layer short count are zero. The
fresh advisory DRC check reported 72 markers. The ODB, DEF, Verilog, SDC, SPEF,
LEF and both corner timing libraries are retained on epyc8.

The complete stock merged DRC is **PASS** with zero new hard-core, parent or
unchecked markers. The five hard-logic layouts were populated. Only the
4096x72 and nested 4096x274 generated ROMs were left empty. The exact parent and
child ownership check witnessed all 153 same-pin landings.

The fixed-tip ETILE is **SIGNED** under the race gates at 833 ps. Final
receipt: `fixed_tips/signoff.json`. Routed export and both timing libraries:
`epyc8:/srv/opentallas-scratch2/claude/CODEX3-COLREP/etile_fixed_tips_timing`.
