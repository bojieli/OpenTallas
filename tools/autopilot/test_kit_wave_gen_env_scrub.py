"""a stale OT_GPL_PLAIN_OPTIN on the gen host must not reach the generator unless the spec names it
    python3 -m pytest -q tools/autopilot/test_kit_wave_gen_env_scrub.py"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave  # noqa: E402


def _seen(prefix, host):
    return subprocess.run(["bash", "-c", prefix + 'printf %s "${OT_GPL_PLAIN_OPTIN-UNSET}"'], capture_output=True, text=True,
                          env={**os.environ, **host}).stdout


def test_unnamed_key_is_unset_on_the_gen_command():
    assert _seen(kit_wave.gen_env_scrub({}), {"OT_GPL_PLAIN_OPTIN": "1"}) == "UNSET"
    assert _seen(kit_wave.gen_env_scrub(None), {"OT_GPL_PLAIN_OPTIN": "1"}) == "UNSET"


def test_named_key_is_left_to_the_spec():
    env = {"OT_GPL_PLAIN_OPTIN": "1"}
    assert kit_wave.gen_env_scrub(env) == ""
    assert _seen("export OT_GPL_PLAIN_OPTIN=1; ", {}) == "1"
