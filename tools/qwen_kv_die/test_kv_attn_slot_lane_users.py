"""KV-HUB-HGI 12-25 (review of #1582): the two users of the att_tx_slot lane depth that no test held: the quiet edge and the boot ages."""
import gzip
import json
import sys
import unittest
from pathlib import Path

R = Path(__file__).resolve().parents[2]
BOOT = R / 'physical/die_plan/qwen_kvsys/boot_v36'
sys.path[:0] = [str(R), str(BOOT), str(R / 'tools/qwen_kv_die')]
import kv_boot_v36 as B  # noqa: E402
from tools.qwen_kv_die import kv_static_programme as P  # noqa: E402


class SlotLaneUsers(unittest.TestCase):
    def test_quiet_edge_counts_the_slot_lane(self):
        self.assertEqual(P.status_quiet(3742, dict(rx=106, tx_slot=104)), 3742 + 104 + 1)

    def test_programme_uses_the_quiet_edge(self):
        text = Path(P.__file__).read_text()
        self.assertEqual(text.count("expected_quiet=status_quiet(st[0]['cyc'], pr)"), 1)
        self.assertEqual(text.count('expected_quiet='), 1)

    def test_boot_ages_take_the_slot_lane(self):
        rs = json.loads(gzip.decompress((BOOT / 'relay_stages_bound.json.gz').read_bytes()))
        depth = {'srx': 906, 'att_tx_slot': 904}
        seen = set()
        for b in rs['buses']:
            if b['src']['inst'] == 'd2d_kv' and b['dst']['inst'] == 'kvs_attn' and b['src']['port'] in depth:
                b['stages'] = depth[b['src']['port']]
                seen.add(b['src']['port'])
        self.assertEqual(seen, set(depth))
        ages = B.link_overlay(rs)
        self.assertEqual(ages['d2d_to_attention_tx_slot']['edges'], 904)
        self.assertEqual(ages['d2d_to_attention_rx']['edges'], 906)


if __name__ == '__main__':
    unittest.main()
