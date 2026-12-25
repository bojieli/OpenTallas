#!/usr/bin/env python3
"""Unit tests for partial_layer_abstract.py, on a small synthetic tile LEF (no OpenROAD, no ODB)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import partial_layer_abstract as PLA

SYNTH_LEF = """\
VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
UNITS
    DATABASE MICRONS 1000 ;
END UNITS

MACRO synth_tile
  FOREIGN synth_tile 0 0 ;
  CLASS BLOCK ;
  SIZE 100.0 BY 100.0 ;
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M8 ;
        RECT  10.0 10.0 10.2 90.0 ;
    END
  END VDD
  PIN clk
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT  50.0 50.0 50.2 50.4 ;
    END
  END clk
  OBS
    LAYER M1 ;
      RECT  0.0 0.0 100.0 100.0 ;
    LAYER M3 ;
      RECT  0.0 0.0 50.0 100.0 ;
      RECT  50.0 0.0 100.0 100.0 ;
    LAYER M8 ;
      RECT  10.0 10.0 10.2 90.0 ;
      RECT  30.0 10.0 30.2 90.0 ;
      RECT  85.0 85.0 99.0 99.0 ;
  END
END synth_tile

END LIBRARY
"""


class TestWholeLayerMode(unittest.TestCase):
    def test_flag_off_is_byte_identical(self):
        out = PLA.transform(SYNTH_LEF, free_layers=set())
        self.assertEqual(out, SYNTH_LEF)

    def test_free_layer_removed_entirely(self):
        out = PLA.transform(SYNTH_LEF, free_layers={'M8'})
        self.assertNotIn('LAYER M8 ;', out.split('OBS')[1].split('END')[0])
        # all three M8 OBS rects (including the one away from any pin) are gone
        obs_body = out.split('OBS\n', 1)[1].split('\n  END\n', 1)[0]
        self.assertNotIn('M8', obs_body)

    def test_other_layers_in_obs_untouched(self):
        out = PLA.transform(SYNTH_LEF, free_layers={'M8'})
        self.assertIn('LAYER M1 ;', out)
        self.assertIn('RECT  0.0 0.0 100.0 100.0 ;', out)
        self.assertIn('LAYER M3 ;', out)
        self.assertIn('RECT  0.0 0.0 50.0 100.0 ;', out)
        self.assertIn('RECT  50.0 0.0 100.0 100.0 ;', out)

    def test_pins_always_preserved_even_on_freed_layer(self):
        out = PLA.transform(SYNTH_LEF, free_layers={'M7', 'M8'})
        # PIN VDD (M8) and PIN clk (M7) sections must be byte-identical to the input
        for pin_block in ("PIN VDD\n    DIRECTION INOUT ;\n    USE POWER ;\n    PORT\n      LAYER M8 ;\n        RECT  10.0 10.0 10.2 90.0 ;\n    END\n  END VDD",
                           "PIN clk\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n    PORT\n      LAYER M7 ;\n        RECT  50.0 50.0 50.2 50.4 ;\n    END\n  END clk"):
            self.assertIn(pin_block, SYNTH_LEF)  # sanity: it's really in the fixture
            self.assertIn(pin_block, out)

    def test_multiple_free_layers(self):
        out = PLA.transform(SYNTH_LEF, free_layers={'M1', 'M8'})
        obs_body = out.split('OBS\n', 1)[1].split('\n  END\n', 1)[0]
        self.assertNotIn('M1', obs_body)
        self.assertNotIn('M8', obs_body)
        self.assertIn('M3', obs_body)

    def test_freeing_unmentioned_layer_is_noop_on_obs(self):
        # M9 never appears in OBS; freeing it must change nothing.
        out = PLA.transform(SYNTH_LEF, free_layers={'M9'})
        self.assertEqual(out, SYNTH_LEF)

    def test_roundtrip_idempotent(self):
        once = PLA.transform(SYNTH_LEF, free_layers={'M8'})
        twice = PLA.transform(once, free_layers={'M8'})
        self.assertEqual(once, twice)


class TestRegionMode(unittest.TestCase):
    def test_flag_off_is_byte_identical_region_mode_too(self):
        out = PLA.transform(SYNTH_LEF, free_layers=set(), region_um=20.0, region_min_frac=0.5)
        self.assertEqual(out, SYNTH_LEF)

    def test_sparse_region_dropped_dense_region_kept(self):
        # M8 region (85,85)-(99,99) is a dense 14x14 square inside a 20x20 region near (80,80):
        # area 196 / 400 = 0.49 -> just under the 0.5 default threshold -> dropped at default,
        # kept at a lower threshold. The two thin straps (0.2 wide x 80 tall) are sparse in
        # every region they touch (0.2*20/400 = 0.01) -> always dropped at any sane threshold.
        out_default = PLA.transform(SYNTH_LEF, free_layers={'M8'}, region_um=20.0, region_min_frac=0.5)
        obs_default = out_default.split('OBS\n', 1)[1].split('\n  END\n', 1)[0]
        self.assertNotIn('RECT  10.0 10.0 10.2 90.0 ;\n      RECT  30.0', obs_default)  # straps gone
        self.assertNotIn('85.0 85.0 99.0 99.0', obs_default)  # just under threshold -> gone too

        out_loose = PLA.transform(SYNTH_LEF, free_layers={'M8'}, region_um=20.0, region_min_frac=0.3)
        obs_loose = out_loose.split('OBS\n', 1)[1].split('\n  END\n', 1)[0]
        self.assertIn('85.0 85.0 99.0 99.0', obs_loose)  # 0.49 >= 0.3 -> kept, byte-exact rect
        self.assertNotIn('10.0 10.0 10.2 90.0', obs_loose)  # strap still sparse -> gone

    def test_region_mode_never_enlarges_a_kept_rect(self):
        out = PLA.transform(SYNTH_LEF, free_layers={'M8'}, region_um=20.0, region_min_frac=0.3)
        # the kept rect's coordinates are byte-identical to the input, never merged/bloated
        self.assertIn('RECT  85.0 85.0 99.0 99.0 ;', out)

    def test_region_mode_pins_preserved(self):
        out = PLA.transform(SYNTH_LEF, free_layers={'M7', 'M8'}, region_um=20.0, region_min_frac=0.3)
        self.assertIn('RECT  50.0 50.0 50.2 50.4 ;', out)  # clk pin on M7, untouched
        self.assertIn('RECT  10.0 10.0 10.2 90.0 ;', out)  # VDD pin on M8 -- wait this exact
        # text also matches the dropped OBS strap; assert via the PIN block specifically:
        self.assertIn('PIN VDD\n    DIRECTION INOUT ;\n    USE POWER ;\n    PORT\n      LAYER M8 ;\n        RECT  10.0 10.0 10.2 90.0 ;\n    END\n  END VDD', out)


class TestMalformedInput(unittest.TestCase):
    def test_unterminated_obs_raises(self):
        bad = SYNTH_LEF.replace('  END\nEND synth_tile', 'END synth_tile', 1)  # drop the OBS's END
        with self.assertRaises(ValueError):
            PLA.transform(bad, free_layers={'M8'})


if __name__ == '__main__':
    unittest.main()
