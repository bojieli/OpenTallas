import pytest

import bksel_qrx_view as qrx


def test_qrx_uses_only_original_track_and_keeps_lower_pin_access():
    lef = b"  PIN ck[0]\n        RECT  386.388 129.12 386.436 129.6 ;\n  END ck[0]\n"
    names = ["ck[0]", "f_s_n[674]", "f_s_n[751]", "f_s_n[752]"]
    stacks = {name: {"stack": [[layer, 1, 2, 3, 4] for layer in ("M4", "M5", "M6")]} for name in names}
    out, selected = qrx.restrict_access(lef, stacks)
    assert out == lef.replace(b"386.388", b"386.400").replace(b"386.436", b"386.424")
    assert selected["ck[0]"]["stack"] == []
    for name in names[1:3]:
        assert selected[name]["stack"] == [[layer, 1, 2, 3, 4] for layer in ("M4", "M5")]
    assert len(selected[names[3]]["stack"]) == 3
    for malformed in (out, lef + lef, lef.replace(b"386.388", b"386.387")):
        with pytest.raises(ValueError):
            qrx.restrict_access(malformed, stacks)


def test_qrx_refuses_wrong_database_before_write(tmp_path):
    bad = tmp_path / "other.odb"
    bad.write_bytes(b"earlier implementation")
    dest = tmp_path / "out"
    with pytest.raises(ValueError, match="SHA256"):
        qrx.stage(bad, bad, bad, bad, bad, dest, bad)
    assert not dest.exists()
