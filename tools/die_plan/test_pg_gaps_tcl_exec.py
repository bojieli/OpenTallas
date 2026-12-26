"""die.pg.domains[].gaps_um: EXECUTE the Tcl cut of pg_regions.gaps_tcl in openroad (the real-pdngen test of test_die_pg_gaps.py only
compares the model with a recorded dump).

A stub `pdngen` creates special wires the way pdngen does (dbSWire + dbSBox stripes on M7/M8/M9, tech-via boxes), then the generated gap script
is sourced (twice: the double-source guard) and `pdngen` is called: the wrapper runs the stub and cuts.  The db is read back and compared:
M8 (horizontal) and M9 (vertical) orientation, the two re-created pieces, untouched neighbours, strict overlap, via removal (a via is removed
only when the gap's layer is one of its two layers), one call of the original pdngen.

Needs `openroad` (env OT_OPENROAD or PATH) and the asap7 tech + stdcell LEF (env OT_ASAP7_LEF_DIR or a known location); skipped with that reason otherwise.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_regions as R  # noqa: E402

OPENROAD = os.environ.get('OT_OPENROAD') or shutil.which('openroad')
LEF_DIRS = [os.environ.get('OT_ASAP7_LEF_DIR', ''), '/OpenROAD-flow-scripts/flow/platforms/asap7/lef',
            str(Path.home() / '.local/opentallas-pdk-asap7-platform/asap7/lef')]
LEF_DIR = next((d for d in LEF_DIRS if d and (Path(d) / 'asap7_tech_1x_201209.lef').is_file()
                and (Path(d) / 'asap7sc7p5t_28_R_1x_220121a.lef').is_file()), None)

pytestmark = pytest.mark.skipif(not (OPENROAD and LEF_DIR), reason=(
    'openroad (OT_OPENROAD / PATH) or the asap7 tech + sc LEF (OT_ASAP7_LEF_DIR) not found: the gap Tcl is executed only where both exist'))


def row(layer):
    return dict(layer=layer, width_um=1.92, pitch_um=8.64, offset_um=4.32, nets=['VDDPHY', 'VSS'])


def die(gaps):
    d = dict(name='phy_t', nets=['VDDPHY', 'VSS'], io=['x'], rect_um=[20, 8.64, 80, 51.84], grid=[row('M8'), row('M9')],
             bumps=dict(rect_um=[20, 8.64, 80, 51.84], pitch_um=45), gaps_um=gaps)
    return dict(outline_um=[100, 60], pg=dict(partition_pg_max='M7', grid=[
        dict(layer='M8', width_um=.48, pitch_um=4.32, offset_um=2.16), dict(layer='M9', width_um=.48, pitch_um=8.64, offset_um=4.32)],
        domains=[d]))


GAPS = [dict(layer='M8', rect_um=[40, 21, 42, 22.2]), dict(layer='M9', rect_um=[30, 25, 31, 27])]

# what the stub pdngen builds, dbu: (net, layer, x0, y0, x1, y1)
STRIPES = [
    ('VDDPHY', 'M8', 29280, 20640, 74400, 22560),     # crosses the M8 gap in x, y inside it           -> two pieces
    ('VSS', 'M8', 24960, 21360, 78720, 23280),        # other net, y overlaps the gap (21000..22200)   -> two pieces
    ('VDDPHY', 'M8', 29280, 29280, 74400, 31200),     # y outside the gap                              -> whole
    ('VDDPHY', 'M8', 10000, 20640, 40000, 22560),     # ends exactly at the gap edge x=40000           -> whole (strict overlap)
    ('VDDPHY', 'M9', 29280, 12000, 31200, 48480),     # vertical, crosses the M9 gap in y 25000..27000 -> two pieces, x unchanged
    ('VSS', 'M9', 33600, 12000, 35520, 48480),        # x outside the M9 gap                           -> whole
    ('VDDPHY', 'M7', 40500, 12000, 41500, 48000),     # other layer inside the M8 gap                  -> whole
    ('VSS', 'M8', 24960, 22200, 78720, 24120),        # starts exactly at the gap's top edge y=22200   -> whole (strict overlap)
]
# (net, via, centre x, centre y): VIA89 = M8/M9, VIA78 = M7/M8, VIA45 = M4/M5
VIAS = [
    ('VDDPHY', 'VIA89', 41000, 21600),                # M8 gap: has M8 -> removed
    ('VDDPHY', 'VIA78', 41000, 21600),                # M8 gap: has M8 -> removed
    ('VDDPHY', 'VIA45', 41000, 21600),                # no M8/M9 -> kept
    ('VDDPHY', 'VIA89', 50000, 21600),                # outside both gaps -> kept
    ('VDDPHY', 'VIA89', 30240, 26000),                # M9 gap: has M9 -> removed
    ('VDDPHY', 'VIA78', 30240, 26000),                # M9 gap, but M7/M8 -> kept
]


def tcl(gaps_text, twice=True, stripes=None, vias=None):
    t = [f'read_lef {LEF_DIR}/asap7_tech_1x_201209.lef', f'read_lef {LEF_DIR}/asap7sc7p5t_28_R_1x_220121a.lef',
         'set vf /tmp/ot_gaps_empty_%d.v' % os.getpid(), 'set fh [open $vf w]; puts $fh "module top(); endmodule"; close $fh',
         'read_verilog $vf', 'link_design top',
         'initialize_floorplan -die_area {0 0 100 60} -core_area {0 0 100 60} -site asap7sc7p5t',
         'set b [ord::get_db_block]; set tech [ord::get_db_tech]',
         'foreach n {VDDPHY VSS} { set nn [odb::dbNet_create $b $n]; $nn setSigType [expr {$n eq "VSS" ? "GROUND" : "POWER"}]; $nn setSpecial }',
         'set ::stub_calls 0',
         'proc pdngen {args} {', '  incr ::stub_calls; set ::stub_args $args', '  set b [ord::get_db_block]; set tech [ord::get_db_tech]', '  set sw [dict create]',
         '  foreach n {VDDPHY VSS} { dict set sw $n [odb::dbSWire_create [$b findNet $n] ROUTED] }']
    for net, layer, x0, y0, x1, y1 in STRIPES if stripes is None else stripes:
        t.append(f'  odb::dbSBox_create [dict get $sw {net}] [$tech findLayer {layer}] {x0} {y0} {x1} {y1} STRIPE')
    for net, via, x, y in VIAS if vias is None else vias:
        t.append(f'  odb::dbSBox_create [dict get $sw {net}] [$tech findVia {via}] {x} {y} STRIPE')
    t.append('}')
    t.append(gaps_text)
    if twice:
        t.append(gaps_text)                      # the double-source guard: the second source must not wrap the wrapper again
    t.append('pdngen -skip_trim -x 1')
    t += ['puts "STUB_CALLS $::stub_calls"', 'puts "STUB_ARGS $::stub_args"',
          'foreach n {VDDPHY VSS} { foreach sw [[$b findNet $n] getSWires] { foreach s [$sw getWires] {',
          '  if {[$s isVia]} { set v [$s getTechVia]; puts "VIA $n [$v getName] [expr {([$s xMin]+[$s xMax])/2}] [expr {([$s yMin]+[$s yMax])/2}]" } '
          '  else { puts "SB $n [[$s getTechLayer] getName] [$s xMin] [$s yMin] [$s xMax] [$s yMax]" } } } }',
          'exit']
    return '\n'.join(t) + '\n'


def run(text):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'gaps.tcl'
        f.write_text(text)
        r = subprocess.run([OPENROAD, '-no_init', '-exit', str(f)], capture_output=True, text=True, timeout=300)
    assert 'Error' not in r.stdout + r.stderr or 'STUB_CALLS' in r.stdout, r.stdout[-800:] + r.stderr[-800:]
    stripes = sorted(tuple([m[0], m[1]] + [int(v) for v in m[2:]]) for m in (l.split()[1:] for l in r.stdout.splitlines() if l.startswith('SB ')))
    vias = sorted((m[0], m[1], int(m[2]), int(m[3])) for m in (l.split()[1:] for l in r.stdout.splitlines() if l.startswith('VIA ')))
    calls = int(re.search(r'STUB_CALLS (\d+)', r.stdout)[1])
    return stripes, vias, calls, r.stdout


EXPECT_STRIPES = sorted([
    ('VDDPHY', 'M8', 29280, 20640, 40000, 22560), ('VDDPHY', 'M8', 42000, 20640, 74400, 22560),
    ('VSS', 'M8', 24960, 21360, 40000, 23280), ('VSS', 'M8', 42000, 21360, 78720, 23280),
    ('VDDPHY', 'M8', 29280, 29280, 74400, 31200), ('VDDPHY', 'M8', 10000, 20640, 40000, 22560),
    ('VDDPHY', 'M9', 29280, 12000, 31200, 25000), ('VDDPHY', 'M9', 29280, 27000, 31200, 48480),
    ('VSS', 'M9', 33600, 12000, 35520, 48480), ('VDDPHY', 'M7', 40500, 12000, 41500, 48000),
    ('VSS', 'M8', 24960, 22200, 78720, 24120)])
EXPECT_VIAS = sorted([('VDDPHY', 'VIA45', 41000, 21600), ('VDDPHY', 'VIA89', 50000, 21600), ('VDDPHY', 'VIA78', 30240, 26000)])


def test_gap_tcl_cuts_what_the_model_says_in_a_real_openroad_db():
    text = R.gaps_tcl(die(GAPS))
    assert 'set ot_pg_gaps' in text
    stripes, vias, calls, out = run(tcl(text))
    assert calls == 1, 'the original pdngen must run once (double-source guard)'
    assert stripes == EXPECT_STRIPES, out[-1500:]
    assert vias == EXPECT_VIAS, out[-1500:]
    assert 'STUB_ARGS -skip_trim -x 1' in out, 'the wrapper must pass the pdngen arguments on'
    # 3 stripes cut (M8 VDDPHY, M8 VSS, M9 VDDPHY) + 3 vias removed; the stripe that only touches the gap edge is not counted
    assert 'OT_PG_GAPS shapes_cut=6' in out


def test_without_the_wrapper_nothing_is_cut():
    # control: the same db with no gap script keeps every stripe whole and every via (the expectations above come from the cut, not the stub)
    stripes, vias, calls, _ = run(tcl('', twice=False))
    assert calls == 1 and len(stripes) == len(STRIPES) and len(vias) == len(VIAS)
    assert ('VDDPHY', 'M8', 29280, 20640, 74400, 22560) in stripes and ('VDDPHY', 'VIA89', 41000, 21600) in vias


# flush edges (PR-REVIEW-4: six boundary mutants stayed green).  M8 gap x 40000..42000, y 21000..22200; M9 gap x 30000..31000, y 25000..27000
FLUSH = [   # (stripe, the pieces that must be left)
    (('VSS', 'M8', 40000, 20640, 60000, 22560), [(42000, 20640, 60000, 22560)]),      # starts at the gap's near edge: no zero-width piece at 40000
    (('VSS', 'M8', 30000, 20640, 42000, 22560), [(30000, 20640, 40000, 22560)]),      # ends at the far edge: no zero-width piece at 42000
    (('VSS', 'M8', 40000, 20640, 42000, 22560), []),                                  # exactly the gap's width
    (('VSS', 'M8', 42000, 20640, 60000, 22560), None),                                # only touches: far x edge -> whole
    (('VSS', 'M8', 20000, 20640, 40000, 22560), None),                                # near x edge
    (('VSS', 'M8', 30000, 19080, 60000, 21000), None),                                # near y edge
    (('VSS', 'M8', 30000, 22200, 60000, 24120), None),                                # far y edge
    (('VSS', 'M9', 29280, 25000, 31200, 40000), [(29280, 27000, 31200, 40000)]),      # the same four cases on the vertical layer
    (('VSS', 'M9', 29280, 10000, 31200, 27000), [(29280, 10000, 31200, 25000)]),
    (('VSS', 'M9', 29280, 25000, 31200, 27000), []),
    (('VSS', 'M9', 29280, 27000, 31200, 40000), None),
    (('VSS', 'M9', 29280, 10000, 31200, 25000), None),
    (('VSS', 'M9', 31000, 10000, 32920, 40000), None),
    (('VSS', 'M9', 28080, 10000, 30000, 40000), None)]
# VIA89 boxes are 40 x 40 dbu: these four only touch the M8 gap, one per edge; the fifth reaches 1 dbu into it
FLUSH_VIAS = [('VSS', 'VIA89', 42020, 21600), ('VSS', 'VIA89', 39980, 21600), ('VSS', 'VIA89', 41000, 20980), ('VSS', 'VIA89', 41000, 22220)]
VIA_IN = ('VSS', 'VIA89', 42019, 21600)


@pytest.mark.parametrize('i', range(len(FLUSH)))
def test_a_stripe_flush_with_a_gap_edge_leaves_no_empty_piece_and_a_touching_one_is_whole(i):
    stripe, left = FLUSH[i]
    stripes, vias, calls, out = run(tcl(R.gaps_tcl(die(GAPS)), stripes=[stripe], vias=[]))
    assert stripes == [stripe[:2] + p for p in ([stripe[2:]] if left is None else left)], out[-600:]
    assert f'OT_PG_GAPS shapes_cut={0 if left is None else 1}' in out.splitlines()


def test_a_via_that_only_touches_the_gap_stays():
    stripes, vias, calls, out = run(tcl(R.gaps_tcl(die(GAPS)), stripes=[], vias=FLUSH_VIAS + [VIA_IN]))
    assert vias == sorted(FLUSH_VIAS) and 'OT_PG_GAPS shapes_cut=1' in out.splitlines(), out[-600:]
