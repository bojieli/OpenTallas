# S81 h10_r2 BFTILE

The h10_r2 BFTILE is detailed-routed with official router DRC zero and antenna
violating nets zero. The original routed export and six populated child layout
sources are on epyc13 at `CODEX3-COLREP/bft10/ot_s81_bftile__t1`.

The SHA-matched final ODB timed on epyc9 has EXTRACTED TT setup +183.20 ps and
worst internal FF hold +23.487768 ps at 833 ps, with no negative internal
endpoints. The +23.487768 ps path is recorded separately from the path-group
summary. The complete FF census found 288 negative input-start endpoints on
`pl_i`, with all-path worst −25.96 ps. All 21 measured TT and FF arrival rows
match the verified physical roots. The independent all-layer scan had zero
shorts on 24,616,459 shapes.

Fresh advisory DRC and full populated merged DRC are pending. The final ODB
SHA-256 is
`2c8674a397155614a90f6c9405f685d2a948a07b3308626242a9236cf95d0440`.

## Fully populated merged DRC on the seed

The seed failed the stock merged check with 397 new hard-core markers. There
were 336 M4.S.5, 56 M5.S.5, two M6.S.3, two M4.S.4 and one V4.M5.AUX.2.
The deck reported zero new parent or unchecked markers and verified all 316
same-pin landings. The check included all six hard logic layouts. The generated
4096x72 ROM was allowed to be empty. The seed remains unsigned.

The repair plan covers 180 small RECT trims on 170 signal nets, 17 localized
data reroutes, one clock-tap route change and a VSS stripe trim. The candidate
requires new native and merged DRC checks, short scans and extracted timing.
