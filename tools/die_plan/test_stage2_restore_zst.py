"""DB-ZST (PR A): the stage-2 restore fetcher reads <name>.zst when <name> is absent."""
import hashlib
import subprocess as sp

import pytest

import stage2_restore as R



def test_restore_fetcher_reads_a_zst_and_raises_on_a_broken_one(tmp_path):
    body = b"".join(hashlib.sha256(str(i).encode()).digest() for i in range(3000))
    (tmp_path / "u").mkdir()
    (tmp_path / "u" / "6_final.odb.zst").write_bytes(sp.run(["zstd", "-q", "-c"], input=body, capture_output=True).stdout)
    f = R.fetcher(str(tmp_path), "hub")
    dst = tmp_path / "out.odb"
    assert f("u", "6_final.odb", str(dst)) and dst.read_bytes() == body
    assert f("u", "6_final.spef", str(tmp_path / "nothing")) is False                  # absent: False, as before
    (tmp_path / "u" / "6_final.odb.zst").write_bytes(b"junk")
    with pytest.raises(RuntimeError, match="broken"):
        f("u", "6_final.odb", str(tmp_path / "out2.odb"))
