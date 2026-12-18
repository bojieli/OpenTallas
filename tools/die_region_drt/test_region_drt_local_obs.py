"""Regression for interior terminals erasing an entire face of the clipped macro."""
import random
import unittest

import region_drt as r


class Rect(tuple):
    def xMin(self):
        return self[0]

    def yMin(self):
        return self[1]

    def xMax(self):
        return self[2]

    def yMax(self):
        return self[3]


class LocalPinAccess(unittest.TestCase):
    def test_distant_metal_survives_on_every_affected_layer(self):
        layers = ('M4', 'M5', 'M6', 'M7')
        pin = Rect((200, 3800, 232, 4100))
        index = r._pin_apertures([(layer, pin) for layer in layers], 96)
        remote = (16438096, 5364037, 16438128, 5394787)
        near = (200, 3650, 232, 4300)
        for layer in layers:
            self.assertEqual(r._outside_pin_access(layer, remote, index), [remote])
            self.assertEqual(r._outside_pin_access(layer, near, index),
                             [(200, 3650, 232, 3704), (200, 4196, 232, 4300)])
        self.assertEqual(r._outside_pin_access('M8', near, index), [near])
        self.assertEqual(r._outside_pin_access('M7', near, {}), [near])

    def test_overlapping_pin_windows_conserve_area(self):
        rng = random.Random(3177)

        def rect():
            x, y = rng.randrange(-7, 11), rng.randrange(-8, 9)
            return Rect((x, y, x + rng.randrange(1, 18), y + rng.randrange(1, 17)))

        def cells(q):
            return {(x, y) for x in range(q[0], q[2]) for y in range(q[1], q[3])}

        for _ in range(250):
            source = rect()
            pins = [rect() for _ in range(rng.randrange(1, 8))]
            index = r._pin_apertures([('M7', p) for p in pins], 1, size=4)
            expected = cells(source)
            for x, y, u, v in pins:
                expected -= cells((x - 1, y - 1, u + 1, v + 1))
            seen = set()
            for piece in r._outside_pin_access('M7', source, index, size=4):
                occupied = cells(piece)
                self.assertTrue(occupied and seen.isdisjoint(occupied))
                seen |= occupied
            self.assertEqual(seen, expected)


try:
    import odb
    from openroad import Design, Tech
except ImportError:
    odb = None


@unittest.skipIf(odb is None, 'run under OpenROAD Python for the OpenDB fixture')
class MacroCut(unittest.TestCase):
    def test_interior_pin_preserves_unrelated_obstruction(self):
        self.check_cut(cached=False)

    def test_interior_pin_with_cached_obstructions(self):
        self.check_cut(cached=True)

    def check_cut(self, cached):
        import os
        import tempfile
        from pathlib import Path
        from unittest.mock import patch

        layers = []
        for i in range(1, 10):
            direction = 'HORIZONTAL' if i % 2 == 0 else 'VERTICAL'
            layers.append(f'LAYER M{i}\n TYPE ROUTING ;\n DIRECTION {direction} ;\n'
                          f' PITCH 0.080 ;\n WIDTH 0.040 ;\n SPACING 0.040 ;\nEND M{i}')
        macro = """
MACRO tile
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 20 BY 20 ;
  PIN clk
    DIRECTION INPUT ;
    PORT
      LAYER M7 ;
      RECT 12.0 5.0 12.04 5.32 ;
    END
  END clk
  OBS
    LAYER M7 ;
    RECT 18.0 1.0 18.04 2.0 ;
    RECT 12.0 4.0 12.04 6.0 ;
  END
END tile
END LIBRARY
"""
        with tempfile.TemporaryDirectory() as temp:
            lef = Path(temp) / 'tile.lef'
            lef.write_text('VERSION 5.8 ;\nUNITS\n DATABASE MICRONS 1000 ;\nEND UNITS\n'
                           + '\n'.join(layers) + macro)
            tech = Tech()
            tech.readLef(str(lef))
            design = Design(tech)
            db = design.getDb()
            chip = odb.dbChip_create(db, db.getTech())
            block = odb.dbBlock_create(chip, 'local_obs')
            block.setDieArea(odb.Rect(0, 0, 54000, 21600))
            block.setCoreArea(odb.Rect(0, 0, 54000, 21600))
            for layer in db.getTech().getLayers():
                grid = odb.dbTrackGrid.create(block, layer)
                grid.addGridPatternX(40, 675, 80)
                grid.addGridPatternY(40, 270, 80)
            inst = odb.dbInst_create(block, db.findMaster('tile'), 'u0')
            inst.setLocation(0, 0)
            inst.setPlacementStatus('FIRM')
            inst.findITerm('clk').connect(odb.dbNet_create(block, 'clock'))
            reg = dict(win=[10.8, 0.0, 32.4, 21.6], local_pin_obs=True, like_full=True,
                       terms={'clock': [['W', 'M8', 5240]]})
            cache = {}
            if cached:
                import tiles
                master = inst.getMaster()
                key = (master.getLib().getId(), master.getId(), str(inst.getOrient()))
                cache[key] = tiles.cache_master_obstructions(master, str(inst.getOrient()), {'M7'})
            env = {'DRD_OUT': str(Path(temp) / 'region.odb')}
            with patch.dict(os.environ, env), patch.dict(r.OBS_ARRAYS, cache, clear=True):
                r.cut(db, reg)
            boxes = [o.getBBox() for o in block.getObstructions()]
            self.assertEqual(sorted((b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in boxes),
                             [(12000, 4000, 12040, 4904), (12000, 5416, 12040, 6000),
                              (18000, 1000, 18040, 2000)])
