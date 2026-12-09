import os, subprocess, pathlib
H = pathlib.Path(__file__).resolve().parent


def test_shim_bin_wrapper_runs_the_rt_shim(tmp_path):
    real = tmp_path / "realdocker"
    real.write_text('#!/bin/bash\nprintf "%s\\n" "$@"\n'); real.chmod(0o755)
    r = subprocess.run(["bash", str(H / "shim-bin" / "docker"), "run", "--memory=100g", "img"], capture_output=True, text=True,
                       env=dict(os.environ, OT_REAL_DOCKER=str(real), OT_HEAVY_MEM_GB="12", OT_HEAVY_DOCKER_TRAP="0"), timeout=30)
    assert "--memory=12g" in r.stdout.split()


def test_ot_heavy_prefers_its_own_shim_dir():
    s = (H / "ot-heavy").read_text()
    assert 'shim-bin/docker' in s or '"$_shim/docker"' in s
    assert s.index('_shim=') < s.index('elif [ -x /usr/local/lib/ot-heavy/bin/docker ]')
