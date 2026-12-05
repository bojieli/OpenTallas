# HEAD R21 clock and reset stitch

The original 80 nm clock NDR, with 160 nm spacing, left two M8.W.4 markers, one M8.S.7 and one M8.S.8 in the clock window. A default-width reset beside a start signal had a separate M8.S.8 marker. Both windows cross the R21 tile seam at x = 8998.946 µm.

| Stock die-metal deck measurement | R21 | Clock edits only | Clock and reset edits |
| --- | ---: | ---: | ---: |
| Clock window M8/M9 width and spacing | 4 | 0 | 0 |
| Reset window M8/M9 width and spacing | 1 | 1 | 0 |
| Clock window minimum distinct-net M8 clearance, nm | 160 | 1080 | 1080 |
| Reset window minimum distinct-net M8 clearance, nm | 40 | 40 | 1280 |
| Full stitched export M8/M9 width and spacing | 9122 | 9118 | 9117 |
| Full stitched export, every deck category | 63121 | 63117 | 63116 |

The scoped rule sets M8 and M9 width to 120 nm and spacing to 1000 nm. Two complete clock nets, ck_n1345 and ck_rn1345_0, use new M8 tracks between their original via centers. Their long parallel runs have 2040 nm edge clearance. The M9 relay segment uses the same rule. The reset rstw_sp3_rst_o_0 moves up 16 tracks (1280 nm), including its two standard VIA78 landings. Its two M7 access wires shorten by that distance, with their opposite endpoints fixed. The neighboring start signal retains its source geometry. The DEF assigns the rule to precisely these three nets.

KLayout 0.30.0 ran the same unmodified R21 die-metal deck over each full GDS. Scoring counts any marker whose bounding box intersects the stated window. Before and after, the clock window also contains three V5.M6.AUX.2 and four V7.M8.AUX.2 markers. The reset window contains four V7.M8.AUX.2 markers. The R21 die-metal input omits power nets and macro interiors. R21 is a partially routed stitched database.

The 833 ps plan was retained. Timing, routed die sign-off, block-merged DRC and equivalence were outside this regional measurement. There is no 5_2_route.json or 6_final.odb for this ECO. No signed count changes.

## Replay

Use an isolated fleet scratch directory and ot-run for the layout jobs. The input digests and archived reports are in SHA256SUMS and measurements.json. The source DEF is epyc9 academic-wide-1201/head_r21_native/tiles/merged.def. The other three inputs are epyc7 HEAD-PDN/deck/{shapes.txt.tag,die_metal.gds,die.lydrc}. All of those host paths are relative to /srv/opentallas-scratch2/claude.

With S pointing to this source directory, execute these commands from the scratch directory. KLayout and its Ruby and Python scripting support must be available.

```bash
python3 "$S/route.py"
klayout -b -r "$S/geometry.py"
for variant in die_metal candidate; do
    klayout -b -r die.lydrc -rd in_gds="$PWD/$variant.gds" -rd report_file="$PWD/$variant.lyrdb"
done
mkdir reset
(
    cd reset
    ln ../candidate.gds die_metal.gds
    python3 "$S/reset.py"
    klayout -b -r "$S/geometry.py"
    klayout -b -r ../die.lydrc -rd in_gds="$PWD/candidate.gds" -rd report_file="$PWD/candidate.lyrdb"
)
python3 "$S/score.py"
python3 "$S/clearance.py"
```

For the OpenDB cross-check, stage reset/candidate.def as candidate.def, the clock patch.json, the platform tech and RVT cell LEFs, and ot_s81hd_spn_strip.lef. Run `openroad -no_init -python -exit "$S/replay.py"`. The script imports all paths and terminals of the three edited nets, writes their ODB and DEF, and compares the round-tripped upper-metal rectangles against the full-layout GDS patch. The seven terminal connections and ten upper-metal wires passed with OpenROAD v2.0-17598-ga008522d8. That binary cannot read the newer whole-die source ODB schema (0.139 versus 0.98), so the regional cross-check uses the routed DEF.

Full DEF, GDS and KLayout report artifacts are on epyc7 under CODEX-AQ/reset. The three-net ODB and round-tripped DEF are on epyc9 under CODEX-AQ/final. The full GDS uses the original stitched die geometry with the enumerated route rectangle changes.
