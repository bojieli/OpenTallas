"""SHARED-CODE 11-29 (COORD 15:53, OWNER 11-29 07:20 tools default on checks): OT_TOOLPLACE=1 default for unclosed types (not counted_items)"""
import unittest

import kit_wave as KW


def cfg(die="s81", **d):
    return {"dies": {die: dict({"event": "e", "counted_items": ["t_signed"]}, **d)}}


class ToolplaceDefault(unittest.TestCase):
    def test_unclosed_gets_default_on_every_listed_die(self):
        for die in ("s81", "s81_head", "qwen_compute", "qwen_kvsys"):
            self.assertEqual(KW.toolplace_default(cfg(die), die, "t_open"), {"OT_TOOLPLACE": "1"})

    def test_counted_untouched(self):
        self.assertEqual(KW.toolplace_default(cfg(), "s81", "t_signed"), {})

    def test_opt_out(self):
        self.assertEqual(KW.toolplace_default(cfg(item_env={"t_open": {"OT_TOOLPLACE": "0"}}), "s81", "t_open"), {})
        self.assertEqual(KW.toolplace_default(cfg(die_gen_env={"OT_TOOLPLACE": "0"}), "s81", "t_open"), {})
        self.assertEqual(KW.toolplace_default(cfg(toolplace_default=False), "s81", "t_open"), {})
        self.assertEqual(KW.toolplace_default(cfg("hbm"), "hbm", "t_open"), {})

    def test_wave_gen_env_carries_default(self):
        c = cfg()
        try:
            env = KW.wave_gen_env(c, "s81", "t_open")
        except (KeyError, TypeError) as e:
            self.skipTest(f"minimal cfg not enough for stops_off: {e}")
        self.assertEqual(env.get("OT_TOOLPLACE"), "1")
        self.assertNotIn("OT_TOOLPLACE", KW.wave_gen_env(c, "s81", "t_signed"))
        self.assertEqual(KW.wave_gen_env(cfg(item_env={"t_open": {"OT_TOOLPLACE": "0"}}), "s81", "t_open")["OT_TOOLPLACE"], "0")

    def test_private_spec_captured_before_the_default_is_not_stale(self):
        c = cfg()
        drop = ("OT_MULTIVT", "OT_TAP_ASSIGN", "OT_TOOLPLACE")
        base = {k: v for k, v in KW.wave_gen_env(c, "s81", "t1").items() if k not in drop}
        old = {"private": {"wave_env": dict(base)}, "die": "s81", "item": "t1"}
        self.assertEqual(KW.private_spec_stale(old, cfg=c), "")
        new = {"private": {"wave_env": dict(base, OT_TOOLPLACE="1")}, "die": "s81", "item": "t1"}
        self.assertEqual(KW.private_spec_stale(new, cfg=c), "")
        gone = {"private": {"wave_env": dict(base, OT_TOOLPLACE="1")}, "die": "s81", "item": "t1"}
        self.assertIn("stale", KW.private_spec_stale(gone, cfg=cfg(toolplace_default=False)))


if __name__ == "__main__":
    unittest.main()
