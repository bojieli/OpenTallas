"""TOOLFIX-E 12-21: the rtx pull with the kit binding files, end to end: the real rtx_pull / pull_unit / copy_bulk / host_tar with `ssh` replaced by a local shell shim
(no host, no hub): the binding files this PR adds are best effort after the INDEX row, everything else stays verified exactly as on main."""
import argparse
import builtins
import hashlib
import json
import os
import shutil
import stat
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402

INDEX_HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
SOFT = ("config.mk", "kit_env_provenance.json", "kit_plan.json")          # added by the probe of this PR


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def pull(tmp_path, monkeypatch, after_hash=None, small_first=True, stage_only=False, soft=SOFT, extra_core=("constraint.sdc",), soft_in_db_dir=(), bulk_hook=None, unit_extra=None,
         pre_indexed=False, copy_bulk_stub=None):
    t = tmp_path
    home, rtx, kit = t / "home", t / "rtx", t / "kit"
    base, sod = kit / "base", t / "signoff"
    for d in (home / ".local/state/ot-auto-export", rtx, base, sod):
        d.mkdir(parents=True)
    (rtx / "INDEX.tsv").write_text(INDEX_HEAD)
    (base / "6_final.odb").write_bytes(b"ODB" * 100000)
    (base / "6_final.def").write_bytes(b"DEF" * 1000)
    (sod / "signoff.json").write_text(json.dumps(dict(verdict="SIGNED")))
    files = [[str(base), "6_final.odb"], [str(base), "6_final.def"], [str(sod), "signoff.json"]]
    for n in tuple(extra_core) + tuple(soft):                       # extra_core: a record file on main that shares a binding name (inputs.sdc)
        d = base if n in soft_in_db_dir else kit
        (d / n).write_text("orig " + n + "\n")
        files.append([str(d), n])
    shas = {f: sha(Path(d) / f) for d, f in files}
    u = dict(key="k1", die="d", unit="u1", element="u1", kind="t", record=sha(sod / "signoff.json"), odb_sha=shas["6_final.odb"], odb_size=300000, src="s",
             mode="host", host="h", files=files, shas=shas, lec={"v": 0}, counted=True, bytes=1, kit_binding_files=list(soft))
    if stage_only:
        u["stage_only"] = True
    u.update(unit_extra or {})
    if pre_indexed:                                                  # the INDEX row and the small files are there, the bulk is not (a pass that was cut after the row)
        dd = rtx / "d" / "u1"
        dd.mkdir(parents=True)
        for d_, f_ in files:
            if not AE.is_bulk(f_) and f_ not in soft:
                shutil.copy(Path(d_) / f_, dd / f_)
        (rtx / "INDEX.tsv").write_text(INDEX_HEAD + AE.index_row(u))
    (home / ".local/state/ot-auto-export/pending_rtx.json").write_text(json.dumps([u]))
    if after_hash:
        after_hash(kit, base, sod)
    shim = t / "fakessh.sh"
    shim.write_text('#!/bin/sh\nshift\ncd "$FAKE_HOME" || exit 97\nexec sh -c "$1"\n')
    shim.chmod(shim.stat().st_mode | stat.S_IXUSR)
    said, calls = [], []
    monkeypatch.setenv("FAKE_HOME", str(home))
    for name, value in (("SSH", [str(shim)]), ("RTX_ROOT", str(rtx)), ("LOST_FILE", str(t / "pending_lost.txt")), ("SMALL_FIRST", small_first), ("RESERVE_GB", 0), ("RTX_WORKERS", 1),
                        ("make_room", lambda: None), ("legacy_record_shas", lambda: []), ("send_rtx_verified", lambda hub, report=None: None), ("lec_index_row", lambda u: ""),
                        ("say", lambda *a: said.append(" ".join(map(str, a))))):
        monkeypatch.setattr(AE, name, value)
    monkeypatch.setattr(AE, "open", lambda p, *a, **k: builtins.open(str(t / "rtx.lock") if p == "/tmp/ot-auto-export-rtx.lock" else p, *a, **k), raising=False)   # never the real pull lock
    monkeypatch.setattr(AE, "_PROBE_SCRIPT", [0.0, None])
    real = AE.copy_bulk

    def copy_bulk(host, d, fs, dest, tries=3, wait=0, **kw):
        calls.append((os.path.relpath(d, t), list(fs), tries))
        if bulk_hook:
            bulk_hook(home, rtx)
        if copy_bulk_stub:
            return copy_bulk_stub(host, d, fs, dest, tries=tries, wait=wait, **kw)
        return real(host, d, fs, dest, tries=tries, wait=0, **kw)
    monkeypatch.setattr(AE, "copy_bulk", copy_bulk)
    AE.rtx_pull(argparse.Namespace(hub="hub"))
    dest = rtx / "d" / "u1"
    inbox = home / ".local/state/ot-auto-export/rtx_done.jsonl"
    return dict(row="u1" in (rtx / "INDEX.tsv").read_text(), dest=dest, have=sorted(p.name for p in dest.iterdir()) if dest.is_dir() else None,
                odb_ok=dest.is_dir() and (dest / "6_final.odb").exists() and sha(dest / "6_final.odb") == shas["6_final.odb"],
                lost=Path(AE.LOST_FILE).read_text().strip() if Path(AE.LOST_FILE).exists() else "", said=said, calls=calls,
                receipts=[json.loads(x) for x in inbox.read_text().splitlines()] if inbox.exists() else [], partial=(rtx / "d" / "u1.partial").exists())


def edit_soft(kit, base, sod):
    (kit / "config.mk").write_text("edited by a lane\n")
    (kit / "kit_plan.json").write_text("edited plan\n")


def remove_soft(kit, base, sod):
    for n in SOFT:
        (kit / n).unlink()


def edit_odb(kit, base, sod):
    (base / "6_final.odb").write_bytes(b"XDB" * 100000)


def test_untouched_unit_lands_with_all_binding_files(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch)
    assert r["row"] and r["odb_ok"] and {"config.mk", "kit_plan.json", "kit_env_provenance.json", "constraint.sdc"} <= set(r["have"])


def test_edited_binding_files_never_block_the_row_or_the_database(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, after_hash=edit_soft)
    assert r["row"] and r["odb_ok"] and r["lost"] == "" and all(x.get("ok") for x in r["receipts"]) and not r["partial"]


def test_removed_binding_files_never_block_the_row_or_mark_the_record_lost(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, after_hash=remove_soft)
    assert r["row"] and r["odb_ok"] and r["lost"] == ""
    assert any("rtx bulk" in s and "FAILED (record kept, row counted)" in s for s in r["said"])      # logged, never fatal


def test_unreadable_binding_file_never_blocks_the_row(tmp_path, monkeypatch):
    if os.geteuid() == 0:
        pytest.skip("root reads mode 000")
    r = pull(tmp_path, monkeypatch, after_hash=lambda kit, base, sod: os.chmod(kit / "config.mk", 0))
    assert r["row"] and r["odb_ok"] and r["lost"] == ""


@pytest.mark.parametrize("name,kw", [("small_first_off", dict(small_first=False)), ("stage_only", dict(stage_only=True))])
def test_a_wrong_database_is_still_refused_when_the_unit_has_binding_files(tmp_path, monkeypatch, name, kw):
    """N1: the sha check of a database that is NOT deferred (small-first off, stage_only) must not be switched off by the binding files"""
    r = pull(tmp_path, monkeypatch, after_hash=edit_odb, **kw)
    assert not r["row"] and r["dest"].exists() is False
    assert any("rtx sha mismatch" in str(x.get("err")) and "6_final.odb" in str(x.get("err")) for x in r["receipts"]), r["receipts"]


def test_the_same_wrong_database_is_refused_without_binding_files_too(tmp_path, monkeypatch):
    r = pull(tmp_path, monkeypatch, after_hash=edit_odb, small_first=False, soft=(), extra_core=())
    assert not r["row"] and any("6_final.odb" in str(x.get("err")) for x in r["receipts"])


def test_a_record_file_that_main_verified_stays_verified_before_the_row(tmp_path, monkeypatch):
    """N3: constraint.sdc here is inputs.sdc (not in kit_binding_files): an edit between the hub hash and the pull is an sha mismatch as on main"""
    r = pull(tmp_path, monkeypatch, after_hash=lambda kit, base, sod: (kit / "constraint.sdc").write_text("edited"))
    assert not r["row"] and any("constraint.sdc" in str(x.get("err")) for x in r["receipts"])


def test_a_missing_binding_file_in_the_database_dir_does_not_restream_the_database(tmp_path, monkeypatch):
    """N5: the binding file is its own group, tried once; the database group is streamed once"""
    r = pull(tmp_path, monkeypatch, after_hash=lambda kit, base, sod: (base / "config.mk").unlink(), soft_in_db_dir=("config.mk",))
    assert r["row"] and r["odb_ok"]
    db_calls = [c for c in r["calls"] if "6_final.odb" in c[1]]
    assert len(db_calls) == 1 and "config.mk" not in db_calls[0][1] and db_calls[0][2] == 3
    assert [c for c in r["calls"] if c[1] == ["config.mk"]] == [(os.path.relpath(str(tmp_path / "kit" / "base"), tmp_path), ["config.mk"], 1)]


# ---- AGIdock: the small record and its MANIFEST, with the same local shim (host side and AGIdock side)
def agidock(tmp_path, monkeypatch, after_hash=None, soft=("config.mk", "kit_env_provenance.json"), sub="a", libs=None):
    t = tmp_path / sub
    kit, sod, agi_root, home = t / "kit", t / "signoff", t / "agi", t / "home"
    for d in (kit, sod, agi_root, home):
        d.mkdir(parents=True)
    (sod / "signoff.json").write_text("{}")
    files = [[str(sod), "signoff.json"]]
    for n in ("config.mk", "kit_env_provenance.json", "constraint.sdc"):
        (kit / n).write_text("orig " + n + "\n")
        files.append([str(kit), n])
    (kit / "kit_plan.json").write_text("{plan}\n")
    files.append([str(kit), "kit_plan.json"])
    for n, text in (libs or {}).items():
        (kit / n).write_text(text)
        files.append([str(kit), n])
    shas = {f: sha(Path(d) / f) for d, f in files}
    sizes = {f: (Path(d) / f).stat().st_size for d, f in files}
    u = dict(die="d", unit="u1", element="e", record="r" * 64, host="h", signoff=str(sod / "signoff.json"), odb_sha="a" * 64, odb_size=1, files=files, shas=shas, sizes=sizes,
             display=[], display_shas={}, kit_binding_files=list(soft) + ["kit_plan.json"], kit_plan=dict(path=str(kit / "kit_plan.json"), size=sizes["kit_plan.json"]),
             kit_binding_missing=["sdc_lint.json"])
    if after_hash:
        after_hash(kit)
    host_shim, agi_shim = t / "host.sh", t / "agi.sh"
    host_shim.write_text('#!/bin/sh\nshift\nexec sh -c "$1"\n')
    agi_shim.write_text('#!/bin/sh\nexec sh -c "$1"\n')
    for f in (host_shim, agi_shim):
        f.chmod(f.stat().st_mode | stat.S_IXUSR)
    said = []
    for name, value in (("SSH", [str(host_shim)]), ("AGI", [str(agi_shim)]), ("AGI_ROOT", str(agi_root)), ("say", lambda *a: said.append(" ".join(map(str, a))))):
        monkeypatch.setattr(AE, name, value)
    err = AE.export_agi_meta(u)
    return err, agi_root / "d" / "u1", said, u


def test_agidock_record_carries_the_small_files_and_the_plan_binding_in_the_manifest(tmp_path, monkeypatch):
    err, dest, said, u = agidock(tmp_path, monkeypatch)
    assert err is None and {"config.mk", "kit_env_provenance.json", "constraint.sdc", "signoff.json"} <= {p.name for p in dest.iterdir()}
    assert not (dest / "kit_plan.json").exists()                                                  # rtx-only bulk
    man = json.loads((dest / "MANIFEST.json").read_text())["kit_binding"]
    assert man["kit_plan"] == dict(path=u["kit_plan"]["path"], size=u["sizes"]["kit_plan.json"], sha256=u["shas"]["kit_plan.json"]) and man["missing"] == ["sdc_lint.json"]


def test_agidock_edited_binding_file_is_a_logged_warning_not_a_refusal(tmp_path, monkeypatch):
    err, dest, said, _ = agidock(tmp_path, monkeypatch, after_hash=lambda kit: (kit / "config.mk").write_text("edited"))
    assert err is None and dest.is_dir() and any("KIT-BINDING" in s and "differ" in s for s in said)


def test_agidock_vanished_binding_file_does_not_stop_the_record(tmp_path, monkeypatch):
    err, dest, said, _ = agidock(tmp_path, monkeypatch, after_hash=lambda kit: (kit / "kit_env_provenance.json").unlink())
    assert err is None and dest.is_dir() and any("KIT-BINDING" in s and "not streamed" in s for s in said)


def test_agidock_core_file_changes_still_refuse_the_record(tmp_path, monkeypatch):
    """constraint.sdc is not in kit_binding_files here (inputs.sdc on main): verified as before"""
    err, dest, said, _ = agidock(tmp_path, monkeypatch, after_hash=lambda kit: (kit / "constraint.sdc").write_text("edited"), soft=("config.mk",))
    assert err and "sha mismatch on AGIdock" in err and "constraint.sdc" in err and not dest.exists()


# ---- wiring that sits in nested functions or in the ledger
def test_the_pending_rtx_list_carries_the_deferred_binding_names(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    u = dict(state="meta", die="d", unit="u1", odb_sha="a" * 64, files=[["/k", "config.mk"]], shas={"config.mk": "b" * 64}, kit_binding_files=["config.mk"])
    AE.save_ledger({"units": {"k": u}})
    pend = json.loads((tmp_path / "pending_rtx.json").read_text())
    assert pend[0]["kit_binding_files"] == ["config.mk"]                               # the pull on the archive host decides the deferral from this list


def test_export_one_calls_drop_unreadable_binding():
    import ast
    calls = [n for n in ast.walk(ast.parse(Path(AE.__file__).read_text())) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "drop_unreadable_binding"]
    assert len(calls) == 1 and [getattr(a, "id", None) for a in calls[0].args] == ["u", "hs"]


def test_agidock_meta_stores_a_view_lib_as_lib_zst_with_the_plain_sha_in_the_manifest(tmp_path, monkeypatch):        # TOOLFIX 12-24 zst-only gap (c)
    import subprocess
    lib = "library (m) { cell (m) { } }\n" * 50
    monkeypatch.setattr(AE, "LIB_ZST", True)
    err, dest, said, u = agidock(tmp_path, monkeypatch, libs={"m_tt.lib": lib})
    assert err is None
    assert (dest / "m_tt.lib.zst").is_file() and not (dest / "m_tt.lib").exists()
    assert subprocess.run(["zstd", "-dc", str(dest / "m_tt.lib.zst")], capture_output=True).stdout == lib.encode()
    assert json.loads((dest / "MANIFEST.json").read_text())["files"]["m_tt.lib"] == hashlib.sha256(lib.encode()).hexdigest()      # the manifest keeps the PLAIN sha
    assert AE.agi_sha_check(str(dest), u["shas"], ["m_tt.lib", "signoff.json"]) == ""          # the reader still verifies it through zstd -dc
    assert (dest / "signoff.json").is_file() and (dest / "constraint.sdc").is_file()            # non-lib files stay plain


def test_agidock_meta_lib_stays_plain_when_the_switch_is_off(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "LIB_ZST", False)
    err, dest, said, u = agidock(tmp_path, monkeypatch, libs={"m_tt.lib": "library (m) { }\n"})
    assert err is None and (dest / "m_tt.lib").is_file() and not (dest / "m_tt.lib.zst").exists()
