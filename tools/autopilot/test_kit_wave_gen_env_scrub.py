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


def test_exports_prefix_scrubs_then_exports():
    assert kit_wave.gen_env_exports({"OT_A": "x y"}) == "unset OT_GPL_PLAIN_OPTIN; export OT_A='x y'; "
    assert kit_wave.gen_env_exports({"OT_GPL_PLAIN_OPTIN": "1"}) == "export OT_GPL_PLAIN_OPTIN=1; "


def test_both_launch_sites_build_their_env_through_the_helper():
    """source test: the type gen (genv) and core gen (cenv) assignments each call gen_env_exports; the heavy launch function cannot be
    built here, so the call sites are pinned by AST"""
    import ast
    tree = ast.parse((Path(__file__).resolve().parent / "kit_wave.py").read_text())
    seen = {"genv": 0, "cenv": 0}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and n.targets[0].id in seen:
            if any(isinstance(c, ast.Call) and getattr(c.func, "id", "") == "gen_env_exports" for c in ast.walk(n.value)):
                seen[n.targets[0].id] += 1
    assert seen == {"genv": 1, "cenv": 1}, seen
