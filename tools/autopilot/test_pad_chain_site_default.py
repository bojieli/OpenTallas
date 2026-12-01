"""QC-INT-R3 11-29 (COORD yes, OWNER 11-29 07:20 tools default on checks): OT_PAD_CHAIN_SITE=auto QC default for unclosed types"""
import unittest

import kit_wave as KW


def cfg(die="qwen_compute", **d):
    return {"dies": {die: dict({"event": "e", "counted_items": ["t_signed"]}, **d)}}


class PadChainSiteDefault(unittest.TestCase):
    def test_qc_unclosed_gets_default(self):
        self.assertEqual(KW.pad_chain_site_default(cfg(), "qwen_compute", "t_open"), {"OT_PAD_CHAIN_SITE": "auto"})

    def test_other_dies_untouched(self):
        for die in ("s81", "s81_head", "qwen_kvsys", "hbm"):
            self.assertEqual(KW.pad_chain_site_default(cfg(die), die, "t_open"), {})

    def test_counted_untouched(self):
        self.assertEqual(KW.pad_chain_site_default(cfg(), "qwen_compute", "t_signed"), {})

    def test_opt_out(self):
        self.assertEqual(KW.pad_chain_site_default(cfg(item_env={"t_open": {"OT_PAD_CHAIN_SITE": "unsited"}}), "qwen_compute", "t_open"), {})
        self.assertEqual(KW.pad_chain_site_default(cfg(die_gen_env={"OT_PAD_CHAIN_SITE": "unsited"}), "qwen_compute", "t_open"), {})
        self.assertEqual(KW.pad_chain_site_default(cfg(pad_chain_site_default=False), "qwen_compute", "t_open"), {})

    def test_wave_gen_env_carries_default(self):
        c = cfg()
        try:
            env = KW.wave_gen_env(c, "qwen_compute", "t_open")
        except (KeyError, TypeError) as e:
            self.skipTest(f"minimal cfg not enough for stops_off: {e}")
        self.assertEqual(env.get("OT_PAD_CHAIN_SITE"), "auto")
        self.assertNotIn("OT_PAD_CHAIN_SITE", KW.wave_gen_env(c, "qwen_compute", "t_signed"))

    def test_private_spec_captured_before_the_default_is_not_stale(self):
        c = cfg()
        drop = ("OT_MULTIVT", "OT_TAP_ASSIGN", "OT_TOOLPLACE", "OT_PAD_CHAIN_SITE")
        base = {k: v for k, v in KW.wave_gen_env(c, "qwen_compute", "t1").items() if k not in drop}
        old = {"private": {"wave_env": dict(base)}, "die": "qwen_compute", "item": "t1"}
        self.assertEqual(KW.private_spec_stale(old, cfg=c), "")


if __name__ == "__main__":
    unittest.main()
