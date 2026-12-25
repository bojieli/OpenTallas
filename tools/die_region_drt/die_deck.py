#!/usr/bin/env python3
"""Sign-off geometry check of die metal: the platform KLayout deck (ASAP7 asap7.lydrc, the deck of the block merged-GDS
sign-off) cut to its M4-M9 / V3-V8 sections, on the die wires and vias of a routed database (tile or merged die).

    die_deck.py export  (openroad -python; DRD_GDSX=routed.odb DRD_GDSX_OUT=shapes.txt)   database metal -> box list
    die_deck.py gds shapes.txt out.gds      (klayout -b -r die_deck.py -rd mode=gds ...)
    die_deck.py run  --odb routed.odb --out DIR                                          host: export, GDS, deck, report

Contents: every net's wire, via and patch metal at the database widths, and the block pins those nets end on (M4 up).
Block bodies are not in the layout: the check is die wire against die wire / via / pin.
"""
import collections
import json
import os
import re
import sys
from pathlib import Path

GDS = {'M1': 19, 'M2': 20, 'M3': 30, 'M4': 40, 'M5': 50, 'M6': 60, 'M7': 70, 'M8': 80, 'M9': 90,
       'V1': 21, 'V2': 25, 'V3': 35, 'V4': 45, 'V5': 55, 'V6': 65, 'V7': 75, 'V8': 85}
SECTIONS = ('M4', 'V4', 'M5', 'V5', 'M6', 'V6', 'M7', 'V7', 'M8', 'V8', 'M9', 'V3')
# Four decks are cut from the platform asap7.lydrc by one awk program, `-v mode=...`:
#   platform   unmodified platform rules (section cut only)
#   wband      AUX.2 axis fix + M8 / M9 W.2-W.4 length bands (CONFIRMED against DRM Table 3.18.1): the headline count
#   full       wband + M8 / M9 S.4-S.8 selected by shape WIDTH (UNDECIDED reading of DRM 3.18; never the headline alone)
#   edge       wband + M8 / M9 S.4-S.8 read literally: between FACING edges, one of them in the length band (diagnostic)
MODES = ('platform', 'wband', 'full', 'edge')
HEADLINE = 'wband'
LYRDB = {'platform': 'platform', 'wband': 'wband', 'full': 'die', 'edge': 'edge'}     # file stem of each deck / report
# ot_wide(layer, v): morphological opening by a square of side v - 1 dbu, i.e. the parts of width >= v (width v - 1 dbu
# is removed, width v kept).  A symmetric sized(-d) alone can only erode an even number of dbu, hence the 1-dbu shifts.
# (The deck is XML: .and / .or, never & or <.)
OT_WIDE = ('ot_wide = lambda { |l, v| h = (v / 2).nm - 1.dbu; c = l.sized(-h); c = c.and(c.moved(1.dbu, 0.dbu)); '
           'c = c.and(c.moved(0.dbu, 1.dbu)); c = c.or(c.moved(-1.dbu, 0.dbu)); c = c.or(c.moved(0.dbu, -1.dbu)); c.sized(h) }')
AWK = ('BEGIN {if (mode == "") mode = "full";\n'
       ' if (mode !~ /^(platform|wband|full|edge)$/) {print "unknown mode " mode > "/dev/stderr"; bad=1; exit 7}}\n'
       '{sub(/\\r$/, "")}\n'
       # HEAD-PDN 12-05: the platform deck checks the upper-metal width of V5 / V7 along the wrong axis (M6 / M8 are
       # horizontal, like M4 whose rule V3.M4.AUX.2 uses angle 0): it flags every width-matched via inside a wire.
       'mode != "platform" && /output\\("V(5\\.M6|7\\.M8)\\.AUX\\.2"/ {if (!sub(/with_angle\\(90\\)/, "with_angle(0)")) {print "AUX2 anchor moved" > "/dev/stderr"; bad=1; exit 7}}\n'
       # HEAD-NDR 12-05 (README "M8 / M9 deck corrections"): M8 / M9 W.2-W.4 length bands as DRM Table 3.18.1 (the
       # platform code is one band short of its own messages and never checks >= 1800 nm).
       r'mode != "platform" && /output\("M[89]\.W\.[234]"/ {'
       r' if (/"M[89]\.W\.2"/) r = sub(/with_length\(0\.\.400\.nm\)/, "with_length(400.nm..1200.nm)");'
       r' else if (/"M[89]\.W\.3"/) r = sub(/with_length\(400\.nm\.\.1200\.nm\)/, "with_length(1200.nm..1800.nm)");'
       r' else r = sub(/with_length\(1200\.nm\.\.1800\.nm\)/, "with_length(1800.nm..100.mm)");'
       r' if (!r) {print "M8/M9 width anchor moved" > "/dev/stderr"; bad=1; exit 7}}' '\n'
       # S.4-S.8, width reading: a marker counts when it touches a shape part at least as WIDE as the rule's threshold
       # (DRM Fig. 3.18.1(b) W1; the PDK tech LEF SPACINGTABLE is width-indexed).
       r'mode == "full" && /output\("M[89]\.S\.[45678]"/ {'
       r' if (!match($0, /^m[89]\.space\([0-9]+/)) {print "M8/M9 spacing anchor moved" > "/dev/stderr"; bad=1; exit 7}'
       r' l = substr($0, 1, 2); v = substr($0, 10, RLENGTH - 9) + 0;'
       r' if (!sub(/interacting\(m[89]\.edges\.with_length\([^)]*\)\)/, "interacting(ot_wide.call(" l ", " v "))"))'
       r' {print "M8/M9 spacing anchor moved" > "/dev/stderr"; bad=1; exit 7}}' '\n'
       # S.4-S.8, literal edge reading: separation of the in-band edges from any edge.  The platform form instead picks a
       # whole marker that merely touches a long edge, so it also flags a tip-to-tip pair next to a long SIDE edge.
       r'mode == "edge" && /output\("M[89]\.S\.[45678]"/ {'
       r' if (!match($0, /^m[89]\.space\([0-9]+\.nm, projection\)\.polygons\.interacting\(m[89]\.edges\.with_length\([^)]*\)\)/))'
       r' {print "M8/M9 spacing anchor moved" > "/dev/stderr"; bad=1; exit 7}'
       r' rest = substr($0, RLENGTH + 1); l = substr($0, 1, 2); v = substr($0, 10) + 0; match($0, /with_length\([^)]*\)/);'
       r' band = substr($0, RSTART, RLENGTH);'
       r' $0 = l ".edges." band ".separation(" l ".edges, " v ".nm, projection).polygons.merged" rest}' '\n'
       '/^info\\("DRC section"\\)/ {print; if (mode == "full") print "' + OT_WIDE + '"; drc=1; keep=0; next}\n'
       'drc && /^###/ {keep = ($2 ~ /^(%s)$/); if (keep) print; next}\n'
       '!drc || keep {print}\n'
       'END {if (bad) exit 7; print "</text>"; print "</klayout-macro>"}\n' % '|'.join(SECTIONS))


DECK_PATCHES = {
    'platform': 'none (platform asap7.lydrc, section cut only)',
    'wband': 'V5.M6.AUX.2 / V7.M8.AUX.2 edge angle 90 -> 0 (horizontal upper metal); M8 / M9 W.2-W.4 length bands as DRM '
             'Table 3.18.1 (confirmed)',
    'full': 'wband + M8 / M9 S.4-S.8 selected by shape width >= threshold (DRM Fig. 3.18.1(b), tech LEF; UNDECIDED reading)',
    'edge': 'wband + M8 / M9 S.4-S.8 between facing edges, one edge in the length band (literal table reading; diagnostic)',
}
UNDECIDED = re.compile(r'M[89]\.S\.[45678]$')

# V7.M8.AUX.2 asks the 32 nm V7 cut (platform VIA78, V7.W.1) to be exactly as wide as M8, whose minimum width is 40 nm
# (M8.W.1): no legal wire satisfies it (R21 die: 28,676 markers = all 28,676 V7 cuts).  Reported apart, never dropped.
UNSATISFIABLE = ('V7.M8.AUX.2',)


def split_markers(c):
    """-> (markers that a legal layout could clear, markers of rules no legal layout can meet)"""
    return ({k: v for k, v in c.items() if k not in UNSATISFIABLE}, {k: v for k, v in c.items() if k in UNSATISFIABLE})


def export():
    import odb
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import region_drt as R
    import tiles as T
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ['DRD_GDSX'])
    block = db.getChip().getBlock()
    if os.environ.get('DRD_FILL') == '1':
        print('DRD_FILL', json.dumps(R.fill_min_edges(odb, block)), flush=True)
        odb.write_db(db, os.environ['DRD_GDSX_OUT'] + '.filled.odb')
    n = collections.Counter()
    with open(os.environ['DRD_GDSX_OUT'], 'w') as f, open(os.environ['DRD_GDSX_OUT'] + '.tag', 'w') as tg:
        for net in block.getNets():
            if net.isSpecial() or net.getSigType() in ('POWER', 'GROUND') or net.getWire() is None:
                continue
            n['nets'] += 1
            for layer, box, kind, _ in R.wire_shapes(odb, net, tuple(GDS)):
                f.write(f'{layer} {box[0]} {box[1]} {box[2]} {box[3]}\n')
                tg.write(f'{layer} {box[0]} {box[1]} {box[2]} {box[3]} {kind} {int(bool(_))} {net.getName()}\n')
                n[kind] += 1
            for it in net.getITerms():
                for layer, box in T.pin_boxes(it):
                    if layer in ('M4', 'M5', 'M6', 'M7', 'M8', 'M9'):
                        f.write(f'{layer} {box[0]} {box[1]} {box[2]} {box[3]}\n')
                        tg.write(f'{layer} {box[0]} {box[1]} {box[2]} {box[3]} pin 0 {net.getName()}:{it.getInst().getMaster().getName()}/{it.getMTerm().getName()}\n')
                        n['pin'] += 1
    print('DRD_GDSX_DONE', json.dumps(n), flush=True)


def gds(src, dst):
    import pya
    ly = pya.Layout()
    ly.dbu = 0.001
    top = ly.create_cell('die_metal')
    li = {k: ly.layer(v, 0) for k, v in GDS.items()}
    for line in open(src):
        k, x0, y0, x1, y1 = line.split()
        top.shapes(li[k]).insert(pya.Box(int(x0), int(y0), int(x1), int(y1)))
    ly.write(dst)


def markers(lyrdb):
    """{category: count} of a KLayout report database"""
    c = collections.Counter(re.findall(r'<category>\s*\'?([^<\']+?)\'?\s*</category>\s*<cell>', Path(lyrdb).read_text()))
    return dict(c.most_common())


def report(counts):
    """{mode: {category: count}} -> the die_deck.json count fields.  The headline (markers / total) is the confirmed
    corrections only (width bands), so nothing is claimed zero on the undecided S.4-S.8 reading alone."""
    if counts is None:
        return dict(counts=None, markers=None, total=None)
    by = {}
    for m in MODES:
        meas, uns = split_markers(counts[m])
        by[m] = dict(markers=meas, unsatisfiable=uns, total=sum(meas.values()),
                     upper={k: v for k, v in meas.items() if k.startswith(('M8.', 'M9.'))},
                     upper_s4_s8=sum(v for k, v in meas.items() if UNDECIDED.match(k)))
    h = by[HEADLINE]
    return dict(counts=by, headline=HEADLINE, markers=h['markers'], unsatisfiable=h['unsatisfiable'], total=h['total'],
                platform_upper=by['platform']['upper'], side_by_side={m: by[m]['total'] for m in MODES},
                clean_only_under_undecided_reading=h['total'] > 0 and by['full']['total'] == 0)


def run(argv):
    import argparse
    import subprocess
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cmd', choices=['run'])
    ap.add_argument('--odb', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--image', default='openroad/orfs:latest')
    ap.add_argument('--fill', action='store_true', help='apply region_drt.fill_min_edges first (shapes.txt.filled.odb)')
    ap.add_argument('--mem', type=int, default=32)
    a = ap.parse_args(argv)
    out, odbp = a.out.resolve(), a.odb.resolve()
    out.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    for f in ('die_deck.py', 'tiles.py', 'region_drt.py', 'min_edge.py'):
        (out / f).write_text((here / f).read_text())
    (out / 'beol.awk').write_text(AWK)
    sh = ('source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; set -e; cd /o; '
          f'DRD_FILL={int(a.fill)} DRD_GDSX=/db/{odbp.name} DRD_GDSX_OUT=/o/shapes.txt openroad -no_init -python -exit /o/die_deck.py > export.log 2>&1; '
          'klayout -b -r /o/die_deck.py -rd mode=gds -rd src=/o/shapes.txt -rd dst=/o/die_metal.gds > gds.log 2>&1; '
          + ''.join(f'awk -v mode={m} -f beol.awk /OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc > {f}.lydrc; '
                    f'klayout -b -r {f}.lydrc -rd in_gds=/o/die_metal.gds -rd report_file=/o/{f}.lyrdb > drc_{f}.log 2>&1; '
                    for m, f in LYRDB.items())
          + 'sha256sum ' + ' '.join(f + '.lydrc' for f in LYRDB.values()) + ' > deck.sha256')
    rc = subprocess.run(['docker', 'run', '--rm', '--name', f'die_deck_{out.parent.name}_{out.name}', f'--memory={a.mem}g',
                         '-v', f'{out}:/o', '-v', f'{odbp.parent}:/db:ro', a.image, 'bash', '-c',
                         sh + '; rc=$?; chmod -R a+rwX /o; exit $rc']).returncode
    log = (out / 'export.log').read_text() if (out / 'export.log').exists() else ''
    sha = {l.split()[1]: l.split()[0] for l in (out / 'deck.sha256').read_text().splitlines()} if rc == 0 else {}
    rep = dict(rc=rc, odb=str(odbp), fill=re.findall(r'DRD_FILL (.*)', log), deck='platform asap7.lydrc, sections ' + ' '.join(SECTIONS),
               deck_patches=DECK_PATCHES, deck_sha256={m: sha.get(f + '.lydrc') for m, f in LYRDB.items()},
               export=re.findall(r'DRD_GDSX_DONE (.*)', log))
    rep.update(report({m: markers(out / (f + '.lyrdb')) for m, f in LYRDB.items()} if rc == 0 else None))
    (out / 'die_deck.json').write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))
    return rc


if 'mode' in globals():                          # klayout -b -r die_deck.py -rd mode=gds -rd src=.. -rd dst=..
    gds(globals()['src'], globals()['dst'])
elif os.environ.get('DRD_GDSX'):
    export()
elif __name__ == '__main__':
    sys.exit(run(sys.argv[1:]))
