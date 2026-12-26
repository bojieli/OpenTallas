"""KV-HUB-HGI 12-25: the native boot compile puts the hub_C lane values into image 10 (they were checked but never written)."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

R = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(R), str(R / 'physical/die_plan/qwen_kvsys/boot_v36'), str(R / 'tools/qwen_kv_die')]
import kv_boot_v36 as B  # noqa: E402
from tools.qwen_kv_die import kv_hub_boot_fields as HB, test_kv_astk_links as L  # noqa: E402

V = {n: max(lo, min(hi, 5)) for n, lo, hi in HB.FIELDS}


class Image10(unittest.TestCase):
    def image(self, values):
        words = list(range(HB.WORDS)) + [0x514B56 << 40]
        return dict(target=10, program=HB.merge(words, values) if values else words, descriptors=[])

    def test_fields_present_and_equal(self):
        self.assertEqual(B.check_hub_fields(self.image(V), V), len(HB.FIELDS))

    def test_dropped_or_other_fields_stop(self):
        for image in (self.image(None), self.image(dict(V, SERVICE_PAD=6)), None):
            with self.assertRaises(ValueError):
                B.check_hub_fields(image, V)

    def test_without_values_the_bits_stay_empty(self):
        self.assertEqual(B.check_hub_fields(self.image(None), None), 0)
        with self.assertRaises(ValueError):
            B.check_hub_fields(self.image(V), None)

    def test_value_file(self):
        self.assertIsNone(B.hub_boot_values({}))
        self.assertIsNone(B.hub_boot_values({'OT_KV_HUB_BOOT_VALUES': 'none'}))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'v.json'
            t = Path(d) / 'l.json'
            t.write_text(json.dumps(L.landing()))
            doc = dict(values=V, d_qk=154, plan_sha256=L.SHA, landing_sha256=hashlib.sha256(t.read_bytes()).hexdigest())
            env = {'OT_KV_HUB_BOOT_VALUES': str(p), 'OT_KV_ASTK_LANDING': str(t), 'OT_KV_ASTK_PLAN_SHA256': L.SHA}
            p.write_text(json.dumps(doc))
            self.assertEqual(B.hub_boot_values(env), V)
            with self.assertRaisesRegex(ValueError, 'OT_KV_ASTK_LANDING is missing'):
                B.hub_boot_values({'OT_KV_HUB_BOOT_VALUES': str(p)})
            p.write_text(json.dumps(dict(doc, plan_sha256='0' * 64)))
            with self.assertRaisesRegex(ValueError, 'plan_sha256'):
                B.hub_boot_values(env)


if __name__ == '__main__':
    unittest.main()
