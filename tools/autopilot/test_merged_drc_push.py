"""FLEET-R3 12-03: two records that share a core push the same file at once (cbn_q00 died on the shared .tmp name)"""
import threading
from pathlib import Path

import merged_drc_queue as Q

# a local shell in place of ssh; the pause between decompress and rename makes the two pushes overlap
FAKE_SSH = ["bash", "-c", 'shopt -u patsub_replacement 2>/dev/null; c=$2; eval "${c/ && mv / && sleep 0.5 && mv }"', "x"]


def test_concurrent_pushes_of_one_core(tmp_path, monkeypatch):
    src = tmp_path / "src"
    src.mkdir()
    (src / "6_final.odb").write_bytes(b"odb" * 4096)
    dst = tmp_path / "work" / "core" / "m__0123abcd"
    monkeypatch.setattr(Q, "SSH", FAKE_SSH)
    gate, errors = threading.Barrier(2), []

    def one():
        gate.wait()
        try:
            Q.push(str(src), str(dst))
        except Exception as e:                       # noqa: BLE001
            errors.append(e)

    threads = [threading.Thread(target=one) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors
    assert (dst / "6_final.odb").read_bytes() == (src / "6_final.odb").read_bytes()
    assert sorted(p.name for p in Path(dst).iterdir()) == ["6_final.odb"]


def test_failed_push_leaves_no_temporary(tmp_path, monkeypatch):
    src = tmp_path / "src"
    src.mkdir()
    (src / "6_final.odb").write_bytes(b"odb")
    dst = tmp_path / "dst"
    monkeypatch.setattr(Q, "SSH", ["bash", "-c", 'shopt -u patsub_replacement 2>/dev/null; c=$2; eval "${c/ && mv -f / && false && mv -f }"', "x"])
    try:
        Q.push(str(src), str(dst))
    except Exception:                                # noqa: BLE001
        pass
    else:
        raise AssertionError("a failed rename must raise")
    assert list(dst.iterdir()) == []
