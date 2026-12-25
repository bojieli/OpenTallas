"""Many terminal jobs must not repeatedly tokenize the same large live argv."""
import unittest
from unittest import mock

import autopilot as A


class ProcessOwnershipTest(unittest.TestCase):
    def setUp(self):
        A.process_staging_roots.cache_clear()

    def test_large_live_parent_is_parsed_once_for_distinct_nested_kits(self):
        root = '/srv/opentallas-scratch2/claude/parent/e2'
        argv = 'python3 /home/ubuntu/.local/bin/ot-run --stage=' + root + " -- python3 -c '" + 'x' * 50000 + "'"
        with mock.patch.object(A.shlex, 'split', wraps=A.shlex.split) as split:
            for i in range(30):
                self.assertTrue(A.process_uses_kit(argv, root + '/kit' + str(i)))
            self.assertFalse(A.process_uses_kit(argv, root + '0/kit'))
            self.assertEqual(split.call_count, 1)
            changed = argv.replace('/parent/e2', '/parent/e3')
            self.assertFalse(A.process_uses_kit(changed, root + '/kit'))
            self.assertEqual(split.call_count, 2)

    def test_malformed_and_literal_live_clients_retain_ownership(self):
        kit = '/srv/opentallas-scratch2/claude/parent/e2/kit'
        self.assertTrue(A.process_uses_kit("ot-run --dir 'unfinished", kit))
        self.assertTrue(A.process_uses_kit('docker run ' + kit + '/run', kit))
        self.assertFalse(A.process_uses_kit('docker run ' + kit + 'ty/run', kit))

    def test_existing_exclusions_skip_parsing_before_ownership_work(self):
        lines = '123 20 python3 autopilot.py ignored\n124 30 ssh host ignored\n125 40 python3 -I - ignored\n'
        with mock.patch.object(A, 'sh', return_value=(0, lines, '')), \
                mock.patch.object(A, 'process_uses_kit', side_effect=AssertionError('excluded process parsed')):
            self.assertEqual(A.hub_procs('/srv/opentallas-scratch2/claude/example'), [])


class LiveClientTest(unittest.TestCase):
    def test_client_detection_accepts_any_first_option(self):
        py = 'python3 /srv/opentallas-scratch2/claude/rt/0770aba07e65/tools/fleet/ot-run '
        for opts in ('--mem 64 --threads 8', '--die --mem 96', '--hosts epyc13 --mem 32', '--priority die --hosts epyc8 --mem 80'):
            self.assertTrue(A.is_otrun_client(py + opts + ' -- bash x'), opts)
        self.assertTrue(A.is_otrun_client('/usr/bin/python3 /home/ubuntu/.local/bin/ot-run --mem 64 -- x'))
        self.assertFalse(A.is_otrun_client('ssh -n epyc13 cd / && ot-run --mem 4 -- x'))
        self.assertFalse(A.is_otrun_client('bash -c ot-run --mem 4'))

    def test_live_lane_from_private_kit_and_lane_dir(self):
        import ownership as O
        a = 'ot-run --mem 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/x/private/S81-FORMG2/slice_station__t5_1130/gen/slice_station__t5'
        self.assertEqual(O.live_lane(a), O.current_lane('S81-FORMG2'))
        b = 'ot-run --mem 8 --dir /srv/opentallas-scratch2/claude/MERGED-DRC/out'
        self.assertEqual(O.live_lane(b, {'MERGED-DRC': ''}), 'MERGED-DRC')
        self.assertEqual(O.live_lane(b, {}), '')


if __name__ == '__main__':
    unittest.main()
