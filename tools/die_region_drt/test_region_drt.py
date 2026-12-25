import argparse
import contextlib
import io
import json
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import region_drt as r


class FullDieRoute(unittest.TestCase):
    def test_guide_strips_cover_the_box_on_the_router_grid(self):
        s = r.guide_strips((0, 0, 108000, 10800), True, 2700)
        self.assertEqual(s, [(0, y, 108000, y + 2700) for y in range(0, 10800, 2700)])
        v = r.guide_strips((10800, 0, 21600, 108000), False, 2700)
        self.assertEqual(v, [(x, 0, x + 2700, 108000) for x in range(10800, 21600, 2700)])

    def test_square_follows_the_layer_direction_and_unaligned_edges_stay(self):
        self.assertEqual(r.guide_strips((0, 0, 5400, 5400), False, 2700),
                         [(0, 0, 2700, 5400), (2700, 0, 5400, 5400)])
        self.assertEqual(r.guide_strips((0, 100, 9000, 3000), True, 2700),
                         [(0, 100, 9000, 2700), (0, 2700, 9000, 3000)])

    def test_checkpoint_script_stops_after_the_guides(self):
        t = r.ckpt_tcl('global_route\n' + r.CKPT_AT + '\nestimate_parasitics\n')
        self.assertLess(t.index('write_db /out/ckpt_grt.odb'), t.index('estimate_parasitics'))
        self.assertIn('exit 0', t)
        with self.assertRaises(SystemExit):
            r.ckpt_tcl('global_route\n')

    def test_route_script_reads_the_prepared_checkpoint(self):
        t = r.full_tcl(8, 3, False)
        self.assertIn('read_db /work/ck/ckpt_drt.odb', t)
        self.assertIn('set_routing_layers -signal M2-M9', t)
        self.assertNotIn('extract_parasitics', t)

    def test_only_clock_reservations_are_removed(self):
        rects = [('M8', 0, 10, 1000, 11),      # PG stripe
                 ('M8', 100, 20, 300, 21),     # clock reservation, horizontal
                 ('M9', 50, 100, 51, 400),     # clock reservation, vertical
                 ('M7', 5, 5, 13, 40)]         # band share on a signal layer
        self.assertEqual(r.clock_reservations(rects, 1000, 1000), [1, 2])

    def test_abutted_pins_join_their_nets_only(self):
        shapes = [('M4', 0, 0, 10, 2, 'a', 'OUTPUT'), ('M4', 10, 0, 20, 2, 'b', 'INPUT'),     # end to end
                  ('M4', 20, 5, 30, 7, 'c', 'INPUT'),                                          # apart
                  ('M6', 10, 0, 20, 2, 'd', 'INPUT'),                                          # other layer
                  ('M4', 19, 1, 25, 3, 'e', 'INPUT')]                                          # overlaps b
        groups, st = r.touching_groups(shapes)
        self.assertEqual(groups, [['a', 'b', 'e']])
        self.assertEqual((st['touching_pairs'], st['driver_pairs']), (2, 0))

    def test_touching_pins_on_two_nets_are_an_error(self):
        class Block:
            def getNets(self):
                return []
        real = r.touching_groups
        r.touching_groups = lambda shapes: ([['a', 'b']], dict(touching_pairs=1, driver_pairs=0))
        try:
            with self.assertRaisesRegex(SystemExit, 'touching pins on different nets'):
                r.check_abutted_nets(None, Block(), merge=False)
        finally:
            r.touching_groups = real
        self.assertEqual(r.check_abutted_nets(None, Block(), merge=False)['nets_removed'], 0)


class ClockRule(unittest.TestCase):
    def test_abutted_and_dead_intruder_pins_become_obstructions(self):
        src = Path(r.__file__).read_text()
        self.assertIn('abut_nets.add(nm)', src)
        cut = src[src.index("stats['abutted_pin_obs'] = 0"):src.index("print('DRD pins/guides'")]
        self.assertIn('abut_nets | dead', cut)
        self.assertIn('ipins.get(nm', cut)
        self.assertIn('dbObstruction_create', cut)
        self.assertIn('pgpins', src)
        self.assertIn("stats['pg_pin_obs']", src)

    def test_rule_is_the_kit_footprint(self):
        # ASAP7 M8/M9: minimum width 40, pitch 80 dbu -> 2W = 80, spacing to the 5-track footprint edge = 160
        self.assertEqual(r.ndr_rule(40, 80), (120, 140))
        self.assertEqual(r.ndr_rule(40, 80, 80), (120, 80))
        kit = (Path(r.__file__).resolve().parent.parent / 'die_plan' / 'die_trial.py').read_text()
        self.assertEqual(int(re.search(r'(?m)^NDR_TRACKS = (\d+)', kit).group(1)), r.NDR_TRACKS)

    def test_the_global_route_gets_the_rule_before_it_routes(self):
        combo = ('set_global_routing_layer_adjustment M8 0.4\n'
                 'if {[catch {global_route -allow_congestion} e]} { puts $e }\n' + r.CKPT_AT + '\n')
        t = r.ckpt_tcl(combo)
        self.assertLess(t.index('create_ndr -name OT_DIECK_NDR'), t.index('catch {global_route'))
        self.assertGreater(t.index('create_ndr'), t.index('M8 0.4'))
        self.assertIn('odb::dbObstruction_destroy', t)
        self.assertIn('(5 * [$L getPitch] - 3 * [$L getWidth]) / 2.0', t)
        self.assertIn('0.08 * [$ot_blk getDbUnitsPerMicron]', r.ckpt_tcl(combo, '0.08'))
        self.assertNotIn('create_ndr', r.ckpt_tcl(combo, 'none'))
        with self.assertRaises(SystemExit):
            r.ckpt_tcl(r.CKPT_AT + '\n')

    def test_spacing_to_the_clock_per_layer(self):
        s = r.Spacing({'M8': 160, 'M9': 160}, search=1000, cell=2000)
        s.add('M8', (0, 0, 10000, 80), 'ck_n0')
        s.probe('M8', (0, 240, 500, 280), 'a')          # 160: on the rule
        s.probe('M8', (4000, 160, 4500, 200), 'b')      # 80: inside the shield track
        s.probe('M9', (0, 90, 40, 500), 'c')            # other layer: no clock there
        s.probe('M8', (0, 5000, 500, 5040), 'd')        # farther than the search radius
        self.assertEqual(s.min['M8'][:3], (80.0, 'b', 'ck_n0'))
        self.assertEqual((s.viol, s.near), ({'M8': 1}, {'M8': 2}))
        self.assertNotIn('M9', s.min)
        self.assertEqual(r.box_gap((0, 0, 10, 10), (13, 14, 20, 20)), 5.0)

    def test_vias_and_window_terminals_follow_the_rule(self):
        self.assertEqual(r.wide_via_box((-27, -20, 27, 20), 40), (-60, -60, 60, 60))
        self.assertEqual(r.wide_via_box((-80, -20, 80, 20), 40), (-80, -60, 80, 60))
        # ASAP7 M8 / M9 min area 0.00752 um2: 0.080 wide metal needs 0.094 -> half length 48 dbu along the layer
        self.assertEqual(r.wide_via_box((-27, -20, 27, 20), 40, 7520, True), (-60, -60, 60, 60))
        self.assertEqual(r.wide_via_box((-20, -20, 20, 20), 40, 40000, False), (-60, -168, 60, 168))
        self.assertIn('[$l getArea]', r.ndr_tcl())
        self.assertIn('if {"$base/[$l getName]" eq "VIA89/M8"}', r.ndr_tcl())
        with self.assertRaises(SystemExit):          # 47-mm via metal: area scaled by dbu^2 twice (2026-12-01)
            r.wide_via_box((-20, -20, 20, 20), 40, 7520 * 1000 * 1000, True)
        # 2W, spacing 160: a default wire needs 220 between centres -> tracks +-1, +-2 stay free; 2S: +-1
        self.assertEqual(r.terminal_clearance(80, 160, 40, 40, 80), (140, 2))
        self.assertEqual(r.terminal_clearance(80, 80, 40, 40, 80), (60, 1))
        t = r.ndr_tcl()
        self.assertIn('foreach base {VIA78 VIA89}', t)
        self.assertLess(t.index('addUseVia'), t.index('setNonDefaultRule'))

    def test_clock_tap_ports_take_the_rule_width(self):
        self.assertEqual(r.widened_pin_box((380, 880, 420, 1200), 40), (340, 880, 460, 1200))
        self.assertEqual(r.widened_pin_box((0, 0, 80, 320), 40), (-20, 0, 100, 320))
        self.assertIn('ports_widened=$ot_wide', r.ndr_tcl())

    def test_grt_layer_range_decides_whether_the_clock_layers_are_accounted(self):
        combo = 'set_routing_layers -signal M4-M7 -clock M8-M9\nglobal_route\n' + r.CKPT_AT + '\n'
        self.assertEqual(r.grt_layers(combo), ('M4-M7', False))
        t = r.ckpt_tcl(combo, signal_layers='M4-M9')
        self.assertIn('set_routing_layers -signal M4-M9 -clock M8-M9\n', t)
        self.assertEqual(r.grt_layers(t), ('M4-M9', True))
        self.assertIn('-signal M4-M7', r.ckpt_tcl(combo))
        with self.assertRaises(SystemExit):
            r.ckpt_tcl('global_route\n' + r.CKPT_AT, signal_layers='M4-M9')

    def test_patch_rects_from_the_wire_codes(self):
        codes = [(96, 7), (68, 100), (14, -40), (11, -20), (11, 40), (11, 20), (12, 0)]
        self.assertEqual(r.patch_rects(codes), [(-40, -20, 40, 20)])
        with self.assertRaises(SystemExit):
            r.patch_rects(codes[:4])

    def test_window_script_is_valid_bash(self):
        with tempfile.TemporaryDirectory() as td, contextlib.redirect_stdout(io.StringIO()):
            r.stage(argparse.Namespace(out=Path(td) / 'w', win='0,0,10,10', ckpt='/x/ckpt.odb', spef='', libs='',
                                       clock_lat='', threads=4, mem=8, drt_iters=2, clock_ndr='footprint',
                                       gcell=5.4, like_full=True))
            sh = (Path(td) / 'w' / 'start_region.sh').read_text()
            self.assertNotIn('${{', sh)                       # 'bad substitution': every window cut failed
            self.assertIn('${DRD_ABUT_MERGE:-0}', sh)
            self.assertIn('-e DRD_GCELL_UM=5.4 ', sh)
            self.assertEqual(subprocess.run(['bash', '-n', str(Path(td) / 'w' / 'start_region.sh')]).returncode, 0)

    def test_report_carries_the_measurement(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / 'ck').mkdir()
            (d / 'ck' / 'combo.log').write_text('OT_CLOCK_NDR OT_DIECK_NDR nets=3\n[WARNING GRT-0273] Disabled NDR (x) for net: n\n')
            self.assertEqual(r.clock_ndr_result(d)['status'], 'not measured')
            (d / 'clock_ndr.json').write_text('{"violations": {"M8": 0}}')
            (d / 'drt.log').write_text('OT_TIME step=write_odb s=1\nOT_FLOW_DONE\n')
            (d / 'routed.odb').write_text('x')
            with contextlib.redirect_stdout(io.StringIO()):
                r.report(argparse.Namespace(dir=td))
            j = json.loads((d / 'result.json').read_text())['clock_ndr']
            self.assertEqual(j['violations'], {'M8': 0})
            self.assertEqual(j['grt_rule_disabled_nets'], 1)

    def test_run_scripts_measure_after_the_route(self):
        self.assertIn('DRD_CLK=/work/routed.odb', Path(r.__file__).read_text())


if __name__ == '__main__':
    unittest.main()


def test_centered_cropped_router_grid_keeps_both_edges_wider_than_a_thick_track_pitch():
    from region_drt import centered_gcell_axis

    for hi in range(800_000, 802_160):
        edge = centered_gcell_axis(5400, hi, 2160)
        assert edge["first"] >= 1080 and edge["last"] >= 1080
        assert abs(edge["first"] - edge["last"]) <= 1
        assert edge["origin"] + (edge["count"] - 1) * 2160 + edge["last"] == hi
    assert centered_gcell_axis(100, 500, 2160) == dict(origin=100, count=1, first=400, last=400)


def test_13_layer_tile_router_grid_preserves_physical_track_arrays():
    from types import SimpleNamespace
    from region_drt import set_gcell_grid, thick_edge_tracks

    xs = list(range(720, 200_000, 720))
    ys = list(range(125, 200_000, 720))
    vertical = SimpleNamespace(getGridPatternX=lambda _: (720, len(xs), 720), getGridX=lambda: xs)
    horizontal = SimpleNamespace(getGridPatternY=lambda _: (125, len(ys), 720), getGridY=lambda: ys)
    layers = {"M12": horizontal, "M13": vertical}
    die = SimpleNamespace(xMin=lambda: 177, yMin=lambda: 123, xMax=lambda: 181_147, yMax=lambda: 180_580)
    used = {}
    grid = SimpleNamespace(resetGrid=lambda: used.clear(),
                           addGridPatternX=lambda *args: used.update(x=args),
                           addGridPatternY=lambda *args: used.update(y=args),
                           getNumGridPatternsX=lambda: 1, getNumGridPatternsY=lambda: 1)
    block = SimpleNamespace(getDieArea=lambda: die, getGCellGrid=lambda: grid, findTrackGrid=lambda layer: layer)
    tracks = thick_edge_tracks(block, layers)
    old = xs[:], ys[:]
    result = set_gcell_grid(None, block, 1350, thick_tracks=tracks)
    assert result["pitch"] == 2160 and used["x"][2] == used["y"][2] == 2160
    assert result["x"]["first"] >= 1080 and result["y"]["last"] >= 1080
    assert (xs, ys) == old
    assert thick_edge_tracks(block, {"M9": None}) is None
