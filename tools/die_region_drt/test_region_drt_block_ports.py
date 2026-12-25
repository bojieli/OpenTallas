"""OpenDB checkpoint fixture for an in-window block port without any ITerm."""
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
class RetainedBlockPorts(unittest.TestCase):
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
        block = odb.dbBlock_create(chip, 'block_port_fixture')
        block.setDieArea(odb.Rect(0, 0, 54000, 21600))
        block.setCoreArea(odb.Rect(0, 0, 54000, 21600))
        for layer in db.getTech().getLayers():
            track = odb.dbTrackGrid.create(block, layer)
            track.addGridPatternX(40, 675, 80)
            track.addGridPatternY(40, 270, 80)
        layer = db.getTech().findLayer('M8')
        self.pin_box = (11980, 5220, 12300, 5260)
        for name, port, delta in [('selected_net', 'source_port', 0), ('unrelated_net', 'unrelated_port', 2160)]:
            net = odb.dbNet_create(block, name)
            for port_name, x in [(port, self.pin_box[0]), (f'{port}_outside', 39980)]:
                term = odb.dbBTerm.create(net, port_name)
                pin = odb.dbBPin.create(term)
                odb.dbBox.create(pin, layer, x, self.pin_box[1] + delta, x + 320, self.pin_box[3] + delta)
                pin.setPlacementStatus('FIRM')
            odb.dbGuide_create(net, layer, layer, odb.Rect(10800, 4320 + delta, 43200, 6480 + delta), False)
            odb.dbGuide_create(net, layer, layer, odb.Rect(21600, 15120, 23760, 17280), False)
        self.source = self.directory / 'source.odb'
        odb.write_db(db, str(self.source))

    def cut(self, **options):
        db = odb.dbDatabase.create()
        odb.read_db(db, str(self.source))
        with patch.dict(os.environ, {'DRD_OUT': str(self.directory / 'region.odb')}):
            region.cut(db, dict(win=[10.8, 0.0, 32.4, 21.6], like_full=True, **options))
        return db, db.getChip().getBlock()

    def test_selected_real_port_keeps_its_original_pin_and_the_crossing_guide(self):
        db, block = self.cut(retain_block_ports=['source_port'])
        net = block.findNet('selected_net')
        self.assertEqual(len(list(net.getITerms())), 0)
        self.assertIsNone(block.findNet('unrelated_net'))
        self.assertEqual({p.getName() for p in net.getBTerms()}, {'source_port', 'selected_net__drd1'})
        shape = next(iter(next(iter(block.findBTerm('source_port').getBPins())).getBoxes()))
        self.assertEqual((shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax()), self.pin_box)
        self.assertEqual(shape.getTechLayer().getName(), 'M8')
        guides = [g.getBox() for g in net.getGuides()]
        self.assertTrue(any(g.xMin() <= self.pin_box[0] and g.xMax() >= self.pin_box[2] for g in guides))
        self.assertTrue(any(g.xMax() == 32400 for g in guides))
        self.assertTrue(all(g.yMax() <= 6480 for g in guides))

    def test_ports_without_instance_pins_stay_unselected_by_default(self):
        db, block = self.cut()
        self.assertEqual(len(list(block.getNets())), 0)

    def test_outside_explicit_port_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'wholly inside the window'):
            self.cut(retain_block_ports=['source_port_outside'])


if __name__ == '__main__':
    unittest.main(argv=['test_region_drt_block_ports.py'])
