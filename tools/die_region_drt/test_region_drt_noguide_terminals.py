"""DRD-SEAM-NOGUIDE (2026-12): a net with a real in-window sink pin PLUS a die-wide seam BTerm (reg['terms'],
tiles.py) can have ZERO die-level GRT guide reaching this tile -- a short clock-leaf hop is routinely CTS-routed
with no guide box at all.  region_drt.cut must still write a route.guide line for it, or the tile's detailed
router silently leaves it unrouted: T3-SEAM found this at the T3 die-tile merge (28 open ck_* clock nets of
9,949 checked, e.g. ck_n15627 in tile t7_1 -- that tile's net has exactly this shape: 0 ITerms, one real BTerm
sink pin (t_lk_WS0__clk_t59) and one seam BTerm (ck_n15627__drd1), zero wire shapes after detailed route)."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import region_drt as region

try:
    import odb
    from openroad import Design, Tech
except ImportError:
    odb = None


@unittest.skipIf(odb is None, 'run under OpenROAD Python for the OpenDB fixture')
class NoGuideTerminalsStillGetARouteGuide(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)
        lef = self.directory / 'fixture.lef'
        layer_defs = []
        for i in range(1, 10):
            direction = 'HORIZONTAL' if i % 2 == 0 else 'VERTICAL'
            layer_defs.append(f'LAYER M{i}\n  TYPE ROUTING ;\n  DIRECTION {direction} ;\n'
                              f'  PITCH 0.080 ;\n  WIDTH 0.040 ;\n  SPACING 0.040 ;\nEND M{i}')
        lef.write_text('VERSION 5.8 ;\nBUSBITCHARS "[]" ;\nDIVIDERCHAR "/" ;\n'
                       'UNITS\n DATABASE MICRONS 1000 ;\nEND UNITS\n' + '\n'.join(layer_defs) + '\nEND LIBRARY\n')
        tech = Tech()
        tech.readLef(str(lef))
        design = Design(tech)
        db = design.getDb()
        chip = odb.dbChip_create(db, db.getTech())
        block = odb.dbBlock_create(chip, 'noguide_fixture')
        block.setDieArea(odb.Rect(0, 0, 54000, 21600))
        block.setCoreArea(odb.Rect(0, 0, 54000, 21600))
        for layer in db.getTech().getLayers():
            track = odb.dbTrackGrid.create(block, layer)
            track.addGridPatternX(40, 675, 80)
            track.addGridPatternY(40, 270, 80)
        layer = db.getTech().findLayer('M8')
        # the net's one real sink pin (like t_lk_WS0__clk_t59 in the live ck_n15627/t7_1 case), well inside the
        # window.  No guide is created for the net at all: the die-level global router left this clock-leaf hop
        # without a guide box (CTS commonly routes such a hop directly, with no GRT guide).  The net's OTHER
        # terminal -- the seam BTerm -- is not pre-made here: it is created by cut() itself from reg['terms'],
        # exactly as tiles.py's real seam plan supplies it.
        net = odb.dbNet_create(block, 'leaf_net')
        net.setSigType('CLOCK')
        self.sink_pin_box = (25000, 9000, 25320, 9040)
        term = odb.dbBTerm.create(net, 't_sink__clk')
        pin = odb.dbBPin.create(term)
        odb.dbBox.create(pin, layer, *self.sink_pin_box)
        pin.setPlacementStatus('FIRM')
        self.seam_track = 5240               # y of the W-edge seam terminal cut() will synthesize via reg['terms']
        self.source = self.directory / 'source.odb'
        odb.write_db(db, str(self.source))

    def cut(self, terms=None):
        db = odb.dbDatabase.create()
        odb.read_db(db, str(self.source))
        reg = dict(win=[10.8, 0.0, 32.4, 21.6], like_full=True)
        if terms is not None:
            reg['terms'] = terms
        with patch.dict(os.environ, {'DRD_OUT': str(self.directory / 'region.odb')}):
            region.cut(db, reg)
        return db, db.getChip().getBlock()

    def test_sink_pin_and_seam_pin_both_kept_and_guided_with_no_source_guide(self):
        db, block = self.cut(terms={'leaf_net': [['W', 'M8', self.seam_track]]})
        net = block.findNet('leaf_net')
        self.assertIsNotNone(net, 'the net must stay routable: it has two real terminals, not one')
        bterms = {b.getName() for b in net.getBTerms()}
        self.assertEqual(bterms, {'t_sink__clk', 'leaf_net__drd1'})
        seam_box = next(iter(block.findBTerm('leaf_net__drd1').getBPins())).getBoxes()[0]
        seam_box = (seam_box.xMin(), seam_box.yMin(), seam_box.xMax(), seam_box.yMax())
        guides = [(g.getLayer().getName(), g.getBox()) for g in net.getGuides()]
        self.assertTrue(guides, 'a net with two live pins in the window must get a route.guide entry '
                                 'even when its own checkpoint guide list was empty (the production bug: '
                                 'ck_n15627 in tile t7_1 got zero route.guide lines and zero routed wire)')
        # the synthesized guide must span both pin boxes so detailed route can actually join them
        for box in (self.sink_pin_box, seam_box):
            self.assertTrue(any(g.xMin() <= box[0] and g.xMax() >= box[2]
                                 and g.yMin() <= box[1] and g.yMax() >= box[3] for _, g in guides),
                             f'no synthesized guide covers pin box {box}')

    def test_a_single_pin_in_the_window_still_gets_no_guide(self):
        # the fallback must not fire for a genuinely one-terminal-in-tile net: no seam term this time
        db, block = self.cut()
        net = block.findNet('leaf_net')
        self.assertIsNone(net, 'a single remaining terminal is unroutable and must be dropped')

    def test_a_stray_guide_touching_neither_terminal_still_gets_a_real_guide(self):
        # DRD-SEAM-NOGUIDE, the actual production mechanism (ck_n15627/t7_1): the net is NOT guide-less here --
        # one guide fragment clips into the window (e.g. a trunk segment whose bounding box straddles the seam
        # from the neighbour tile), but it sits far from both real terminals, so the live-component pruning
        # discards it (`if len(live) <= 1: return boxes` used to return this empty/useless prune directly,
        # before the term_fallback existed for this branch).
        db = odb.dbDatabase.create()
        odb.read_db(db, str(self.source))
        block = db.getChip().getBlock()
        net = block.findNet('leaf_net')
        layer = db.getTech().findLayer('M8')
        stray_box = odb.Rect(28000, 15000, 28800, 15200)      # inside the window, far from the sink pin and the
        # W-edge seam pin -- clipped/kept, not dropped, so `boxes` is non-empty entering connected_guides
        odb.dbGuide_create(net, layer, layer, stray_box, False)
        reg = dict(win=[10.8, 0.0, 32.4, 21.6], like_full=True, terms={'leaf_net': [['W', 'M8', self.seam_track]]})
        with patch.dict(os.environ, {'DRD_OUT': str(self.directory / 'region_stray.odb')}):
            region.cut(db, reg)
        net = block.findNet('leaf_net')
        self.assertIsNotNone(net, 'the net must stay routable: it has two real terminals, not one')
        guides = [(g.getLayer().getName(), g.getBox()) for g in net.getGuides()]
        self.assertTrue(guides, 'a stray guide fragment touching neither real terminal must not leave the net '
                                 'guide-less: fall back to the terminal-spanning bbox guide')
        seam_box = next(iter(block.findBTerm('leaf_net__drd1').getBPins())).getBoxes()[0]
        seam_box = (seam_box.xMin(), seam_box.yMin(), seam_box.xMax(), seam_box.yMax())
        for box in (self.sink_pin_box, seam_box):
            self.assertTrue(any(g.xMin() <= box[0] and g.xMax() >= box[2]
                                 and g.yMin() <= box[1] and g.yMax() >= box[3] for _, g in guides),
                             f'no guide covers pin box {box}')


if __name__ == '__main__':
    unittest.main(argv=['test_region_drt_noguide_terminals.py'])
