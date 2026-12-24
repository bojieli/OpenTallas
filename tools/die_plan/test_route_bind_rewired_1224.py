"""TOOLFIX 12-24 (COORD, cl911743eb db 1afd56ec): the router's iteration 0 rewired one net -> `ROUTE_BIND REFUSED router-rewired` naming the net(s), keeping the router's own output
(<work>/router_changed.<sha12>.odb) with its sha as the next base; the verdict stays a refusal, no receipt; a fixed-point database keeps nothing."""
import hashlib
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_bind as RB  # noqa: E402
from test_route_bind import odb  # noqa: E402
from test_route_receipt_guard import CLEAN_DIGEST, fake_router  # noqa: E402

NET = r"u_bound.w_u_r0_u_s3_cfg\[21\]"
DIFF = {"nets": {"seed": 271658, "final": 271658, "removed": 1, "added": 1,
                 "first_removed": [NET + " terms=2:84e9 attrs=USE SIGNAL wires=6:e325"], "first_added": [NET + " terms=2:84e9 attrs=USE SIGNAL wires=7:5737"]}}


def digest(equal, difference=None):
    return lambda self, *a, **k: dict(CLEAN_DIGEST, equal=equal, **({"difference": difference} if difference else {}))


def test_a_rewired_net_is_refused_with_its_name_and_the_routers_output_is_kept(tmp_path, monkeypatch):
    monkeypatch.setattr(RB.Session, "digest", digest(False, DIFF))
    p = odb(tmp_path / "base" / "6_final.odb")
    with pytest.raises(RB.Refused) as e:
        RB.check_only(p, "img", runner=fake_router(0), mem=8)
    exc = e.value
    kept = list((tmp_path / "base").rglob("router_changed.*.odb"))
    assert exc.code == "router-rewired" and isinstance(exc, ValueError) and len(kept) == 1
    sha = hashlib.sha256(kept[0].read_bytes()).hexdigest()
    t = str(exc)
    assert NET in t and "1 removed, 1 added" in t and str(kept[0]) in t and sha in t and "stays refused" in t and "NEXT base" in t
    assert kept[0].name == "router_changed.%s.odb" % hashlib.sha256(p.read_bytes()).hexdigest()[:12]
    assert not list((tmp_path / "base").rglob("after.odb")) and RB.receipts(tmp_path / "base") == []


def test_the_cli_prints_one_refused_line_with_the_new_code_and_exits_3(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(RB.Session, "digest", digest(False, DIFF))
    p = odb(tmp_path / "base" / "6_final.odb")
    real = RB.check_only
    monkeypatch.setattr(RB, "check_only", lambda *a, **k: real(*a, runner=fake_router(0), mem=8, **k))
    rc = RB.run_check(SimpleNamespace(odb=str(p), image="img", docker="docker", base_odb=None, base_sha256=None))
    out = capsys.readouterr().out.strip().splitlines()
    assert rc == 3 and len(out) == 1 and out[0].startswith("ROUTE_BIND REFUSED router-rewired %s " % hashlib.sha256(p.read_bytes()).hexdigest()[:12])
    assert "OK" not in out[0] and RB.receipts(tmp_path / "base") == []


def test_a_database_the_router_leaves_alone_keeps_nothing_and_gets_its_receipt(tmp_path, monkeypatch):
    monkeypatch.setattr(RB.Session, "digest", digest(True))
    p = odb(tmp_path / "base" / "6_final.odb")
    RB.check_only(p, "img", runner=fake_router(0), mem=8)
    assert not list((tmp_path / "base").rglob("router_changed.*")) and not list((tmp_path / "base").rglob("after.odb")) and len(RB.receipts(tmp_path / "base")) == 1


def test_no_copy_to_keep_says_nothing_about_a_next_base(tmp_path, monkeypatch):
    p = odb(tmp_path / "base" / "6_final.odb")
    assert RB.keep_router_copy(tmp_path / "nope.odb", tmp_path, p) is None
    monkeypatch.setattr(RB.os, "replace", lambda *a: (_ for _ in ()).throw(OSError("cross-device")))
    (tmp_path / "after.odb").write_text("x")
    assert RB.keep_router_copy(tmp_path / "after.odb", tmp_path, p) is None and (tmp_path / "after.odb").exists()
    t = RB.rewired_text(p, "a wire moved", None)
    assert "a wire moved" in t and "NEXT base" not in t and "not listed" in t and "stays refused" in t


def test_rewired_nets_reads_both_lists_once_and_ignores_other_shapes():
    assert RB.rewired_nets(DIFF) == [NET]
    assert RB.rewired_nets({"nets": {"first_removed": ["a terms=1", "b terms=1"], "first_added": ["b terms=2"]}}) == ["a", "b"]
    assert RB.rewired_nets("a wire moved") == [] and RB.rewired_nets(None) == [] and RB.rewired_nets({"nets": None}) == []
