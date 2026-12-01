"""tests for tools/die_plan/eco2/routed_ckpt.py (TOOL-ECO 2026-11-29): seed-tree selection, store round trip, retention"""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import routed_ckpt as RC  # noqa: E402


def mk_kit(root, nick="dp_x", final=True, big=False):
    k = root / "kit"
    b = k / "run" / "results" / "asap7" / nick / "base"
    b.mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = x\n")
    (k / "hooks").mkdir()
    (k / "hooks" / "a.tcl").write_text("puts a\n")
    (k / "eco_20261129_1").mkdir()
    (k / "eco_20261129_1" / "junk.txt").write_text("old eco\n")
    (k / "signoff").mkdir()
    (k / "signoff" / "signoff.json").write_text(json.dumps({"name": "dp_x", "verdict": "NOT SIGNED", "checks": {
        "setup_tt": {"wns_ps": -60.0}, "hold_ff": {"wns_ps": -3.0}, "drc": {"count": 0}}}))
    if final:
        (b / "6_final.odb").write_bytes(b"odb")
        (b / "6_final.spef").write_text("*SPEF\n")
    (b / "4_cts.sdc").write_text("create_clock\n")
    (b / "3_place.odb").write_bytes(b"not part of the seed")
    if big:
        with open(k / "huge.bin", "wb") as fh:
            fh.truncate((RC.SMALL_MB + 1) << 20)
    return k


def test_seed_files_selects_small_kit_files_and_routed_base(tmp_path):
    k = mk_kit(tmp_path, big=True)
    rels = [r for r, _ in RC.seed_files(k)]
    assert "config.mk" in rels and "hooks/a.tcl" in rels and "signoff/signoff.json" in rels
    assert "run/results/asap7/dp_x/base/6_final.odb" in rels and "run/results/asap7/dp_x/base/6_final.spef" in rels
    assert "run/results/asap7/dp_x/base/4_cts.sdc" in rels
    assert not any(r.startswith("eco_") for r in rels)              # earlier ECO roots are never part of a seed
    assert "run/results/asap7/dp_x/base/3_place.odb" not in rels    # pre-route stages are not ECO seeds
    assert "huge.bin" not in rels                                    # large kit files stay out


def test_seed_files_refuses_unrouted_kit(tmp_path):
    k = mk_kit(tmp_path, final=False)
    with pytest.raises(SystemExit):
        RC.seed_files(k)


@pytest.fixture
def store(tmp_path, monkeypatch):
    s = tmp_path / "ot-store"
    monkeypatch.setenv("OT_STORE", str(s))
    return s


def test_put_get_round_trip_and_index(tmp_path, store):
    k = mk_kit(tmp_path)
    row = RC.put(k, die="KV")
    assert row["name"] == "dp_x" and row["die"] == "KV" and row["signoff"]["tt"] == -60.0 and row["files"] >= 6
    assert [r["tree"] for r in RC.read_index(str(store))] == [row["tree"]]
    dest = tmp_path / "seed"
    sha = RC.get("dp_x", str(dest))
    assert sha == row["tree"]
    assert (dest / "run/results/asap7/dp_x/base/6_final.odb").read_bytes() == b"odb"
    # a staged seed is a private writable copy, never a hardlink into the store
    f = dest / "config.mk"
    assert os.stat(f).st_nlink == 1 and os.access(f, os.W_OK)
    # the kit itself is untouched (no inode shared with the store)
    assert os.stat(k / "config.mk").st_nlink == 1
    with pytest.raises(SystemExit):
        RC.get("dp_x", str(dest))                                    # never stage into an existing dir


def test_retention_keeps_newest_two_pins(tmp_path, store, monkeypatch):
    import ot_store
    k = mk_kit(tmp_path)
    shas = []
    for i in range(3):
        (k / "config.mk").write_text(f"export DESIGN_NAME = x{i}\n")
        t = 1000 + i
        monkeypatch.setattr(RC.time, "time", lambda t=t: t)
        shas.append(RC.put(k, keep=2)["tree"])
    pins = {n for n in ot_store.refs(str(store))} if hasattr(ot_store, "refs") else set()
    names = {RC.ref_name("dp_x", s) for s in shas}
    assert RC.ref_name("dp_x", shas[0]) not in pins
    assert {RC.ref_name("dp_x", s) for s in shas[1:]} <= pins


def test_replica_push_pins_and_indexes_on_the_replica(tmp_path, store, monkeypatch):
    import ot_store
    k = mk_kit(tmp_path)
    pushed, cmds = [], []
    monkeypatch.setattr(ot_store, "push", lambda st, sha, host, **kw: pushed.append((sha, host)))

    class R:
        returncode = 0
    row = RC.put(k, replica="epyc7", run=lambda cmd, **kw: (cmds.append(cmd), R())[1])
    assert pushed == [(row["tree"], "epyc7")] and row["replicas"] == ["epyc7"]
    remote = [c[-1] for c in cmds if c[0] == "ssh"]
    assert any(" ref " + RC.ref_name("dp_x", row["tree"]) in r for r in remote)
    assert any(" index-add " in r and row["tree"] in r for r in remote)


def test_failed_replica_push_keeps_local_copy_without_replica(tmp_path, store, monkeypatch):
    import ot_store

    def boom(*a, **kw):
        raise ot_store.StoreError("host gone")
    monkeypatch.setattr(ot_store, "push", boom)
    row = RC.put(mk_kit(tmp_path), replica="epyc7", run=lambda cmd, **kw: None)
    assert row["replicas"] == [] and RC.read_index(str(store))[0]["tree"] == row["tree"]


def test_index_add_refuses_unknown_tree(tmp_path, store):
    row = dict(schema=RC.SCHEMA, name="dp_x", tree="0" * 64, t=1)
    with pytest.raises(SystemExit):
        RC.main(["index-add", json.dumps(row)])
    assert RC.read_index(str(store)) == []
