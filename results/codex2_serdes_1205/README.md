# S81 serdes__t13 closure experiment

The combined ECO targets 833 ps and preserves the logical cycle schedule. At the placed checkpoint, 467,314 nets retained the seed's extracted SPEF and 4,317 changed seed nets used placement RC. STA found a minimum TT setup slack of −39.002 ps, internal FF hold of +10.332 ps, input FF hold of +25.173 ps and output FF hold of −8.625 ps. The 127 negative output endpoints remain a parent boundary obligation under the lane's internal hold criterion. Separate output-only placement passed all 127, with worst FF +33.486 ps.

The earlier routed seed measured TT −136.15 ps and internal FF −156.67 ps. Its router recorded four M5 EOL errors. Fresh standalone DRC recorded 1,568 markers including one M4 short marker. The independent full all-layer scan found zero positive-area shorts across 342,681,028 shapes. Both SRAM interiors and both PMA interiors require a ruling for a definitive merged result.

## Physical changes

The recovered-clock plan places 387 buffers on 78 branches. The combined ECO also inserts 4,473 HB4 cells for 2,053 input endpoints and 166 buffers at 99 internal hold endpoints with little slack. It moves 1,630 pre-existing cells during legalization, at most 4.914 μm. The M5 decoder macro view changes ownership of two existing, electrically connected escape rectangles verified on the signed child database. Its GDS and both timing libraries are identical to the source-bound inputs. One M4 signal net, net144485, is explicitly ripped with its twelve original global guides to obtain a fresh route.

## Durable runs

Work is under `/srv/opentallas-scratch2/claude/CODEX2-SERDES` on epyc9. The active candidate is `combined`. Its natural router metrics and final routed ODB are `combined/5_2_route.json` and `combined/5_2_route.odb`. Router unit `oth-ubuntu-645274-1796524780` stopped on 32 disconnected guides before reporting final metrics. The selective guide repair and DRT retry runs on epyc7 as `oth-ubuntu-2524974-1796527724` under the same lane root. The independent clock-only run is `clock`, router unit `oth-ubuntu-3781823-1796523132`. Each run has an export watcher with per-stage logs. The hybrid STA numbers above are saved in `routed_candidate/preview_{TT,FF}.json` and the corresponding scope minima files.

The OQ repair is on epyc8 under the same lane root. Six coincident station inputs in OQ disconnected 1,784 clock pins. Two in OQRF disconnected 797. The generator now reserves distinct snapped sites for sibling sinks. The production geometry change moves each of the eight affected stations by 54 nm. The eight-sink native CTS regression reproduced two opens and then zero. The repaired OQRF GRT database's native setup check reported zero unclocked registers and twenty unconstrained endpoints. Its original record is preserved.

No die plan, kit wave entry, hold, sign-off count or main-branch change is part of this experiment.
The baseline merged decoder-window check with the routed child produced four new M5.S.5 spacing markers at two physical sites. Merged, parent-only and decoder-only counts were 142,290, 30,369 and 111,919. These sites differ from the two M5 escape rectangles involved in the router's EOL record. The measured inputs and coordinates appear under `seed_merged/`. The source inventory there documents the abstract-only SRAM/PMA interiors.
