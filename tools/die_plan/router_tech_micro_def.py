# router_tech_rules micro DEF (MDRC-ABSTRACT 12-05): python3 router_tech_micro_def.py > micro.def ; then in OpenROAD: read_lef tech[_prl].lef; read_def micro.def; drt::check_drc -output_file x.rpt
# measured: stock tech flags only the abutting PRL=0 pair (Corner Spacing); with OT_ROUTER_TECH_RULES=prl PRL 24/40 nm are Metal Spacing, PRL 44/60 clean (= deck M4.S.5)
# micro DEF: pairs of M4 wires on adjacent tracks (gap 24 nm) with parallel-run lengths PRL; DEF units 4000/um, default width 24 nm
cases = [("a24", 24), ("b40", 40), ("c60", 60), ("d0", 0), ("e44", 44)]
U = 1
lines = ["VERSION 5.8 ;", 'DIVIDERCHAR "/" ;', 'BUSBITCHARS "[]" ;', "DESIGN micro ;", "UNITS DISTANCE MICRONS 1000 ;",
         "DIEAREA ( 0 0 ) ( %d %d ) ;" % (400000, 40000), "GCELLGRID X 0 DO 41 STEP 10000 ;", "GCELLGRID Y 0 DO 5 STEP 10000 ;", "NETS %d ;" % (2 * len(cases))]
y0 = 2000
for i, (n, prl) in enumerate(cases):
    x0 = 20000 + i * 6000       # nm; wire1 spans [x0, x0+200]; wire2 spans [x0+200-prl, x0+400-prl]
    y1, y2 = y0 + 48 * 10 + 3, y0 + 48 * 10 + 3 + 48    # adjacent M4 tracks (offset 3 nm as in tech)
    for k, (a, b, y) in enumerate(((x0, x0 + 200, y1), (x0 + 200 - prl, x0 + 400 - prl, y2))):
        # centre line = span minus the 12 nm half-width extension of a default DEF wire end
        lines.append("- n%s_%d + ROUTED M4 ( %d %d ) ( %d %d ) ;" % (n, k, (a + 12) * U, y * U, (b - 12) * U, y * U))
lines += ["END NETS", "END DESIGN"]
print("\n".join(lines))
