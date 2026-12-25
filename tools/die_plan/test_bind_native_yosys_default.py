"""NATIVE-YOSYS-DEFAULT 11-29: the bind runs the one qualified native Yosys (sha256 pinned) when OT_BIND_YOSYS is unset; any other binary,
a missing one, OT_BIND_YOSYS=docker or OT_BIND_YOSYS_DEFAULT=docker -> docker; an explicit OT_BIND_YOSYS path pins as before"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_elab as E  # noqa: E402


def _exe(tmp_path, body=b"#!/bin/sh\n"):
    p = tmp_path / "yosys"
    p.write_bytes(body)
    p.chmod(0o755)
    return p, hashlib.sha256(body).hexdigest()


def test_only_the_qualified_bytes_are_used(tmp_path):
    p, sha = _exe(tmp_path)
    assert E.qualified_native_yosys((str(tmp_path / "none"), str(p)), sha) == str(p)
    assert E.qualified_native_yosys((str(p),), "0" * 64) is None


def test_knobs(tmp_path, monkeypatch):
    p, sha = _exe(tmp_path)
    monkeypatch.setattr(E, "QUALIFIED_YOSYS_PATHS", (str(p),))
    monkeypatch.setattr(E, "QUALIFIED_YOSYS_SHA256", sha)
    monkeypatch.setattr(E.qualified_native_yosys, "__defaults__", ((str(p),), sha))
    monkeypatch.delenv("OT_BIND_YOSYS", raising=False)
    monkeypatch.delenv("OT_BIND_YOSYS_DEFAULT", raising=False)
    assert E.bind_yosys() == str(p)
    monkeypatch.setenv("OT_BIND_YOSYS_DEFAULT", "docker")
    assert E.bind_yosys() is None
    monkeypatch.delenv("OT_BIND_YOSYS_DEFAULT")
    monkeypatch.setenv("OT_BIND_YOSYS", "docker")
    assert E.bind_yosys() is None
    monkeypatch.setenv("OT_BIND_YOSYS", "/opt/pinned/yosys")
    assert E.bind_yosys() == "/opt/pinned/yosys"


def test_shipped_pin_is_the_ab_qualified_build():
    assert E.QUALIFIED_YOSYS_SHA256.startswith("db403febed0d")
