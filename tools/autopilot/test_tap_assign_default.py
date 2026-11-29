"""TOOL-TAPASSIGN 11-29 (COORD 506f8ff): OT_TAP_ASSIGN default for unclosed types (not counted_items)"""
import unittest

import kit_wave as KW


def cfg(die="s81", **d):
    return {"dies": {die: dict({"event": "e", "counted_items": ["t_signed"]}, **d)}}


class TapAssignDefault(unittest.TestCase):
    def test_unclosed_gets_default(self):
        self.assertEqual(KW.tap_assign_default(cfg(), "s81", "t_open"), {"OT_TAP_ASSIGN": KW.TAP_ASSIGN_DEFAULT})

    def test_counted_untouched(self):
        self.assertEqual(KW.tap_assign_default(cfg(), "s81", "t_signed"), {})

    def test_explicit_wins(self):
        self.assertEqual(KW.tap_assign_default(cfg(item_env={"t_open": {"OT_TAP_ASSIGN": "off"}}), "s81", "t_open"), {})
        self.assertEqual(KW.tap_assign_default(cfg(die_gen_env={"OT_TAP_ASSIGN": "report"}), "s81", "t_open"), {})

    def test_die_opt_out_and_hbm(self):
        self.assertEqual(KW.tap_assign_default(cfg(tap_assign_default=False), "s81", "t_open"), {})
        self.assertEqual(KW.tap_assign_default(cfg("hbm"), "hbm", "t_open"), {})

    def test_wave_gen_env_carries_default(self):
        c = cfg()
        try:
            env = KW.wave_gen_env(c, "s81", "t_open")
        except (KeyError, TypeError) as e:
            self.skipTest(f"minimal cfg not enough for stops_off: {e}")
        self.assertEqual(env.get("OT_TAP_ASSIGN"), KW.TAP_ASSIGN_DEFAULT)
        self.assertNotIn("OT_TAP_ASSIGN", KW.wave_gen_env(c, "s81", "t_signed"))
        c2 = cfg(item_env={"t_open": {"OT_TAP_ASSIGN": "report"}})
        self.assertEqual(KW.wave_gen_env(c2, "s81", "t_open")["OT_TAP_ASSIGN"], "report")

    def test_private_spec_captured_before_the_default_is_not_stale(self):
        c = cfg()
        base = {k: v for k, v in KW.wave_gen_env(c, "s81", "t1").items() if k not in ("OT_MULTIVT", "OT_TAP_ASSIGN")}
        old = {"private": {"wave_env": dict(base)}, "die": "s81", "item": "t1"}
        self.assertEqual(KW.private_spec_stale(old, cfg=c), "")
        new = {"private": {"wave_env": dict(base, OT_TAP_ASSIGN=KW.TAP_ASSIGN_DEFAULT, OT_MULTIVT=KW.MULTIVT_DEFAULT)}, "die": "s81", "item": "t1"}
        self.assertEqual(KW.private_spec_stale(new, cfg=c), "")
        gone = {"private": {"wave_env": {"OT_TAP_ASSIGN": KW.TAP_ASSIGN_DEFAULT}}, "die": "s81", "item": "t1"}
        self.assertIn("stale", KW.private_spec_stale(gone, cfg=cfg(tap_assign_default=False)))


if __name__ == "__main__":
    unittest.main()
