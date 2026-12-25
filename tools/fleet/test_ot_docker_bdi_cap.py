"""12-07: the dirty-page cap is large when the docker disk also holds scratch, small when docker has the disk to itself."""
import os
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(tmp_path, scratch_disk, extra=None):
    bin_ = tmp_path / "bin"
    bin_.mkdir(exist_ok=True)
    (bin_ / "findmnt").write_text("#!/bin/bash\ncase \"${@: -1}\" in */scratch) echo /dev/%sp1;; *) echo /dev/nvme0n1p1;; esac\n" % scratch_disk)
    (bin_ / "lsblk").write_text("#!/bin/bash\ncase \"$*\" in *PKNAME*) x=${@: -1}; x=${x#/dev/}; echo ${x%p1};; *MAJ:MIN*) echo 259:0;; esac\n")
    for f in bin_.iterdir():
        f.chmod(0o755)
    bdi = tmp_path / "bdi" / "259:0"
    bdi.mkdir(parents=True, exist_ok=True)
    (bdi / "max_bytes").write_text("0")
    (bdi / "strict_limit").write_text("0")
    env = dict(os.environ, PATH="%s:%s" % (bin_, os.environ["PATH"]), OT_BDI_SYS=str(tmp_path / "bdi"), OT_BDI_SCRATCH="/x/scratch", **(extra or {}))
    subprocess.run(["bash", str(HERE / "ot-docker-bdi-cap")], env=env, check=True, capture_output=True)
    return int((bdi / "max_bytes").read_text())


def test_shared_disk_gets_32_gib(tmp_path):
    assert run(tmp_path, "nvme0n1") == 32 << 30


def test_docker_only_disk_keeps_4_gib_and_override_wins(tmp_path):
    assert run(tmp_path, "nvme1n1") == 4 << 30
    assert run(tmp_path, "nvme1n1", {"OT_BDI_MAX_BYTES": "123"}) == 123
