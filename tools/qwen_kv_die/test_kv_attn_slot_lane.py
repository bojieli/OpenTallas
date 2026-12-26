"""KV-HUB-HGI 12-25: the RESULT slot's own way from the d2d end to the attention programme is part of its age."""
import json
import os
import sys
import unittest
from pathlib import Path

os.environ.setdefault('OT_KV_HUB_UNBOUND', '1')
os.environ.setdefault('OT_KV_HUB_BOOT_VALUES', 'none')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_static_programme as C  # noqa: E402
sys.path.insert(0, str(C.ROOT / 'tools' / 'qwen_split'))
import d2d_link_calendar as L  # noqa: E402


class SlotLane(unittest.TestCase):
    def test_t10_numbers(self):
        # t10 image: CMD at the programme pin on edge 752, slot leaves the d2d end on 3420 (core event 3419 + pin register),
        # 104 stages -> age 2774 = compiled_tx_first that the RTL bench tb_attn_link_slot.sv accepts, one edge off faults
        self.assertEqual(L.result_slot_age(3420, 752, 2, 104), 2774)
        self.assertEqual(L.result_slot_age(3420, 752, 2, 0), 2670)

    def test_both_directions_are_one_law(self):
        for n in (0, 9, 104):
            s = L.result_slot_for(1751, 660, 2, n)
            self.assertEqual(L.result_slot_age(s, 660, 2, n), 1751)

    def test_every_stage_moves_the_service_end_by_one(self):
        pr = C.profile('die', json.loads((C.ROOT / C.AGES).read_text()))
        base = C.service_end_of(dict(pr, attn_service_pad=0, tx_slot=0))
        for n in (1, 104):
            self.assertEqual(C.service_end_of(dict(pr, attn_service_pad=0, tx_slot=n)), base + n)

    def test_missing_lane_stops_unless_colocated(self):
        rx = dict(edges=106)
        with self.assertRaises(ValueError):
            C.attention_slot_edges(dict(d2d_to_attention_rx=rx))
        self.assertEqual(C.attention_slot_edges(dict(d2d_to_attention_rx=dict(edges=0))), 0)
        self.assertEqual(C.attention_slot_edges(dict(d2d_to_attention_rx=rx, d2d_to_attention_tx_slot=dict(edges=104))), 104)


if __name__ == '__main__':
    unittest.main()
