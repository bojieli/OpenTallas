"""ot_stage_shares: stage-2/3 containers are lowered from their live processes; stage-1 work is never lowered."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_stage_shares as T   # noqa: E402

OR = '/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -exit -no_init -threads 8 '


class Classify(unittest.TestCase):
    def test_late(self):
        self.assertEqual(T.classify('a', ['klayout -b -r /out/beol.lydrc -rd in_gds=/out/w.gds']), 'drc')
        self.assertEqual(T.classify('a', ['openroad -no_init -exit /tools/eco2_session.tcl']), 'hold/timing')
        self.assertEqual(T.classify('a', [OR + '/work/pregrt_ff_hold.tcl']), 'hold/timing')
        self.assertEqual(T.classify('so_12_ff_9', ['openroad -no_init -exit /out/session.tcl']), 'hold/timing')
        self.assertEqual(T.classify('a', ['/usr/bin/python3 -s /work/lec.py /work --netlist x']), 'lec')

    def test_stage1_never(self):
        for p in (OR + '-no_splash /x/scripts/detail_route.tcl', OR + '/x/global_place.tcl',
                  'openroad -threads 4 -no_init -metrics /w/5_2_route.json -exit /w/r.tcl',
                  'openroad -threads 4 -no_init -python -exit /short_scan.py',
                  '/x/yosys/bin/yosys -v 3 -c /work/ot_synth_canon.tcl', 'bash /work/orfs_hold_mm.py'):
            self.assertIsNone(T.classify('a', [p]), p)
        # a LEC beside a route keeps the container at stage-1 priority
        self.assertIsNone(T.classify('a', ['python3 -I /work/lec.py /work x', OR + '/x/detail_route.tcl']))

    def test_plan_lowers_once_and_restores_when_back_in_stage1(self):
        hold, route = [OR + '/work/pregrt_ff_hold.tcl'], [OR + '/x/detail_route.tcl']
        self.assertEqual(T.plan([('i', 'n', 128, hold)], {}), [('lower', 'i', 'n', 128, 'hold/timing')])     # OWNER 12-08: raised to builds' weight
        self.assertEqual(T.plan([('i', 'n', 17600, hold)], {}), [])
        self.assertEqual(T.plan([('i', 'n', T.LOW, hold)], {'i': 17600}), [])
        self.assertEqual(T.plan([('i', 'n', T.LOW, route)], {'i': 17600}), [('restore', 'i', 'n', 17600, 'stage1')])
        self.assertEqual(T.plan([('i', 'n', T.LOW, ['sleep 1'])], {'i': 0}), [])
        self.assertEqual(T.plan([('i', 'n', 128, route)], {}), [])      # not ours: left alone


if __name__ == '__main__':
    unittest.main()
