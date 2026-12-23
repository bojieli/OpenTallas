import hashlib
import subprocess
from pathlib import Path

CAT = str(Path(__file__).resolve().parent / "archive_cat.sh")


def run(*a):
    return subprocess.run(["sh", CAT, *map(str, a)], capture_output=True)


def test_plain_and_zst_give_the_same_bytes_and_a_missing_name_fails(tmp_path):
    body = b"library(x){ cell(a){} }\n" * 5000
    (tmp_path / "a_tt.lib").write_bytes(body)
    (tmp_path / "b_tt.lib.zst").write_bytes(subprocess.run(["zstd", "-q", "-c"], input=body, capture_output=True).stdout)
    for n in ("a_tt.lib", "b_tt.lib"):
        r = run(tmp_path / n)
        assert r.returncode == 0 and hashlib.sha256(r.stdout).hexdigest() == hashlib.sha256(body).hexdigest()
    r = run(tmp_path / "c_tt.lib")
    assert r.returncode == 1 and r.stdout == b"" and b"neither" in r.stderr


def test_a_corrupt_zst_fails_loudly(tmp_path):
    (tmp_path / "d.lib.zst").write_bytes(b"not zstd at all")
    assert run(tmp_path / "d.lib").returncode != 0
