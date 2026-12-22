#!/usr/bin/env bash
# Seeded POSITIVE CONTROL for the SCREEN-ONLY BEOL deck (beol_screen_deck.py).  Not part of CI; needs docker.
#
#   tools/die_region_drt/beol_screen_control.sh OUTDIR [IMAGE]      (IMAGE default openroad/orfs:asap7lock)
#
# In the image: cut the platform asap7.lydrc into OUTDIR/asap7_beol_screen.lydrc, build OUTDIR/control.gds with known
# violations, run the screen deck on it (OUTDIR/control.lyrdb) and check that every seeded rule category is reported:
#   M3.S.1      two 40 nm M3 bars 8 nm apart (rule 18 nm).  40 nm, not 18: the platform M1-M3 S.1 code drops a marker
#               that touches an edge under 36 nm (with_length(0..36.nm)), and the 18 nm end edges of minimum-width
#               bars always touch it.  So the platform deck itself reports no M3 marker at all (no S.1, nor S.2-S.6)
#               for two 18 nm bars 8 nm apart (checked 12-21, KLayout 0.30.7).  A clean M1-M3 S.1 from either deck
#               is weak evidence.
#   M4.S.1      two 24 nm M4 bars 10 nm apart (rule 24 nm)
#   M6.S.1      two 32 nm M6 bars 10 nm apart (rule 32 nm)
#   V4.M4.EN.1  a V4 at the flush end of an M4 wire of via width: no M4 enclosure on any side
#   V4.AUX.1    a V4 with no metal at all
# that no front-end category (WELL / FIN / GATE / ACTIVE / ...) appears, and that the unmodified platform deck run on
# the same GDS (no front-end layers, so it finishes) reports exactly the same categories and counts.
# Exit 0 only when all of that holds.
# A pass proves the screen deck fires on those seeded rules; it is never sign-off evidence.
set -euo pipefail
out=$(mkdir -p "$1" && cd "$1" && pwd)
image=${2:-openroad/orfs:asap7lock}
here=$(cd "$(dirname "$0")" && pwd)
cp "$here/beol_screen_deck.py" "$out/"
cat > "$out/control_gds.py" <<'EOF'
import pya
ly = pya.Layout(); ly.dbu = 0.001; t = ly.create_cell('beol_control')
def B(l, *b): t.shapes(ly.layer(l, 0)).insert(pya.Box(*b))
B(30, 0, 0, 1000, 40);        B(30, 0, 48, 1000, 88)            # M3 gap 8
B(40, 2000, 0, 3000, 24);     B(40, 2000, 34, 3000, 58)         # M4 gap 10
B(60, 4000, 0, 5000, 32);     B(60, 4000, 42, 5000, 74)         # M6 gap 10
B(40, 6000, 0, 7000, 24);     B(45, 6976, 0, 7000, 24); B(50, 6976, -500, 7000, 500)   # V4 flush with the M4 end
B(45, 8000, 0, 8024, 24)                                        # V4 without metal
ly.write(out)
EOF
docker run --rm -v "$out:/o" "$image" bash -c '
  set -e; cd /o
  python3 beol_screen_deck.py --src /OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc --out asap7_beol_screen.lydrc
  klayout -b -r control_gds.py -rd out=/o/control.gds > gds.log 2>&1
  klayout -b -r asap7_beol_screen.lydrc -rd in_gds=/o/control.gds -rd report_file=/o/control.lyrdb > drc.log 2>&1
  klayout -b -r /OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc -rd in_gds=/o/control.gds \
    -rd report_file=/o/platform.lyrdb > platform.log 2>&1
  klayout -v; chmod -R a+rwX /o'
python3 - "$out/control.lyrdb" "$out/platform.lyrdb" <<'EOF'
import collections, re, sys
def cats(p): return collections.Counter(re.findall(r"<category>\s*'?([^<']+?)'?\s*</category>\s*<cell>", open(p).read()))
c, plat = cats(sys.argv[1]), cats(sys.argv[2])
print('categories:', dict(sorted(c.items())))
want = ('M3.S.1', 'M4.S.1', 'M6.S.1', 'V4.M4.EN.1', 'V4.AUX.1')
miss = [w for w in want if not any(k.startswith(w) for k in c)]        # V4.AUX.1: the platform label lacks a comma
front = [k for k in c if not re.match(r'(M[1-9]|V[0-8])\.', k)]
print('seeded missing:', miss, ' non-metal categories:', front, ' same as platform deck:', c == plat)
ok = not miss and not front and c == plat
print('POSITIVE CONTROL', 'PASS' if ok else 'FAIL', '(SCREEN deck only; not sign-off evidence)')
sys.exit(0 if ok else 1)
EOF
