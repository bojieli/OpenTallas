import hashlib
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tx_edge_view as tx


def overlap(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


@pytest.mark.parametrize("broad,tip", list(tx.PINS.values()))
def test_exact_partition(broad, tip):
    left, right = tx.remainder(broad, tip)
    assert overlap(left, right) == overlap(left, tip) == overlap(right, tip) == 0
    for box in (left, right):
        assert overlap(box, broad) == overlap(box, box) > 0
    assert overlap(left, left) + overlap(right, right) + overlap(tip, broad) == overlap(broad, broad)
    assert overlap(tip, broad) == 24 * 23


@pytest.mark.parametrize("tip", [(1, 3, 3, 6), (2, 4, 5, 5), (5, 1, 6, 5), (1, 0, 2, 2)])
def test_reject_wrong_corner(tip):
    with pytest.raises(ValueError):
        tx.remainder((0, 0, 5, 4), tip)


@pytest.fixture
def files(tmp_path, monkeypatch):
    odb, lef, out = [tmp_path / f for f in ("db", "input", "output")]
    odb.write_bytes(b"source")
    data = "MACRO dsdv_idx_tx_n32\n"
    for pin, (wide, tip) in tx.PINS.items():
        data += f"  PIN {pin}\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n    PORT\n      LAYER M5 ;\n"
        data += "        " + tx._rect(wide) + "        " + tx._rect(tip) + f"    END\n  END {pin}\n"
    data += "  OBS\n    LAYER V4 ;\n     RECT  0 0 1 1 ;\n  END\nEND dsdv_idx_tx_n32\nEND LIBRARY\n"
    lef.write_text(data)
    monkeypatch.setattr(tx, "SIGNED_ODB", hashlib.sha256(odb.read_bytes()).hexdigest())
    monkeypatch.setattr(tx, "INPUT_LEF", hashlib.sha256(lef.read_bytes()).hexdigest())
    monkeypatch.setattr(tx, "OUTPUT_LEF", hashlib.sha256(tx._transform(data).encode()).hexdigest())
    return odb, lef, out


def test_only_broad_shapes_move_no_clobber(files):
    odb, lef, out = files
    raw = lef.read_bytes()
    assert tx.build(*files)["do_not_count"]
    pins, obs = out.read_text().split("  OBS\n")
    assert obs.startswith("    LAYER V4 ;\n     RECT  0 0 1 1 ;\n    LAYER M5 ;\n")
    assert obs.count("RECT") == 9
    for broad, tip in tx.PINS.values():
        assert tx._rect(tip) in pins and tx._rect(broad) not in pins
    for existing in (out, lef, odb):
        before = existing.read_bytes()
        with pytest.raises(FileExistsError):
            tx.build(odb, lef, existing)
        assert before == existing.read_bytes()
    assert lef.read_bytes() == raw


@pytest.mark.parametrize("bad", ["SIGNED_ODB", "INPUT_LEF", "OUTPUT_LEF"])
def test_digest_gate(files, bad, monkeypatch):
    monkeypatch.setattr(tx, bad, "0" * 64)
    with pytest.raises(ValueError, match="SHA256 mismatch"):
        tx.build(*files)
    assert not files[-1].exists()


def test_missing_edge_rejected(files):
    text = files[1].read_text().replace("561.516", "561.517")
    with pytest.raises(ValueError, match="pin geometry"):
        tx._transform(text)
