"""the hermetic ot-heavy conf file of a pytest session (conftest.py) is removed when the session ends (397 files piled up in /tmp of epyc10)"""
import os, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent


def test_conf_file_is_removed_at_exit():
    r = subprocess.run([sys.executable, "-c", "import os, conftest; p = os.environ['OT_HEAVY_CONF']; assert os.path.exists(p); print(p)"],
                       cwd=H, capture_output=True, text=True, env=dict(os.environ, PYTHONPATH=str(H)))
    assert r.returncode == 0, r.stderr
    p = r.stdout.strip().splitlines()[-1]
    assert os.path.basename(p).startswith("ot-heavy-test-") and not os.path.exists(p)
