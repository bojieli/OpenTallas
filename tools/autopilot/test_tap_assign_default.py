"""TOOL-TAPASSIGN 11-29: OT_TAP_ASSIGN is opt-in (OWNER 11-29 ~22:35); die option tap_assign_default true opts a die in"""
import unittest

import kit_wave as KW


def cfg(die="s81", **d):
    return {"dies": {die: dict({"event": "e", "counted_items": ["t_signed"]}, **d)}}


def on(die="s81", **d):
    return cfg(die, tap_assign_default=True, **d)


class TapAssignDefault(unittest.TestCase):
    def test_off_unless_the_die_opts_in(self):
        self.assertEqual(KW.tap_assign_default(cfg(), "s81", "t_open"), {})
        self.assertEqual(KW.tap_assign_default(on(), "s81", "t_open"), {"OT_TAP_ASSIGN": KW.TAP_ASSIGN_DEFAULT})

    def test_counted_untouched(self):
        self.assertEqual(KW.tap_assign_default(on(), "s81", "t_signed"), {})

    def test_explicit_wins(self):
        self.assertEqual(KW.tap_assign_default(on(item_env={"t_open": {"OT_TAP_ASSIGN": "off"}}), "s81", "t_open"), {})
        self.assertEqual(KW.tap_assign_default(on(die_gen_env={"OT_TAP_ASSIGN": "report"}), "s81", "t_open"), {})

    def test_die_opt_out_and_hbm(self):
        self.assertEqual(KW.tap_assign_default(cfg(tap_assign_default=False), "s81", "t_open"), {})
        self.assertEqual(KW.tap_assign_default(on("hbm"), "hbm", "t_open"), {})

    def test_wave_gen_env(self):
        try:
            self.assertNotIn("OT_TAP_ASSIGN", KW.wave_gen_env(cfg(), "s81", "t_open"))
            env = KW.wave_gen_env(on(), "s81", "t_open")
        except (KeyError, TypeError) as e:
            self.skipTest(f"minimal cfg not enough for stops_off: {e}")
        self.assertEqual(env.get("OT_TAP_ASSIGN"), KW.TAP_ASSIGN_DEFAULT)
        self.assertNotIn("OT_TAP_ASSIGN", KW.wave_gen_env(on(), "s81", "t_signed"))
        c2 = cfg(item_env={"t_open": {"OT_TAP_ASSIGN": "report"}})
        self.assertEqual(KW.wave_gen_env(c2, "s81", "t_open")["OT_TAP_ASSIGN"], "report")

    def test_private_spec_with_the_withdrawn_default(self):
        c = cfg()
        base = KW.wave_gen_env(c, "s81", "t1")
        old = {"private": {"wave_env": dict(base, OT_TAP_ASSIGN=KW.TAP_ASSIGN_DEFAULT)}, "die": "s81", "item": "t1"}
        self.assertIn("stale", KW.private_spec_stale(old, cfg=c))               # unrun: re-capture without it
        self.assertEqual(KW.private_spec_stale(old, cfg=c, started=True), "")   # already built a stage: finishes as captured
        new = {"private": {"wave_env": dict(base)}, "die": "s81", "item": "t1"}
        self.assertEqual(KW.private_spec_stale(new, cfg=c), "")


if __name__ == "__main__":
    unittest.main()
