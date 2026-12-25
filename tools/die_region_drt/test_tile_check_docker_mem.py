import os
import subprocess
from pathlib import Path

SH = Path(__file__).resolve().parent / "tile_check.sh"


def argv_of_first_docker(tmp_path, env=None):
    bindir = tmp_path / "bin"
    bindir.mkdir()
    log = tmp_path / "docker.argv"
    (bindir / "docker").write_text(f'#!/bin/bash\nprintf "%s\\n" "$@" > {log}\nexit 1\n')
    (bindir / "docker").chmod(0o755)
    (bindir / "readlink").write_text('#!/bin/bash\necho "${@: -1}"\n')          # the rt path of the script need not exist where the test runs
    (bindir / "readlink").chmod(0o755)
    e = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", TILE_CHECK_ROOT=str(tmp_path / "root"))
    e.pop("TILE_CHECK_DOCKER_MEM", None)
    e.update(env or {})
    subprocess.run(["bash", str(SH), "t1"], env=e, capture_output=True, text=True, timeout=60)
    return log.read_text().split()


def test_default_memory_is_60g(tmp_path):
    a = argv_of_first_docker(tmp_path)
    assert a[a.index("--memory") + 1] == "60g"


def test_env_overrides_the_memory(tmp_path):
    a = argv_of_first_docker(tmp_path, {"TILE_CHECK_DOCKER_MEM": "28g"})
    assert a[a.index("--memory") + 1] == "28g"
