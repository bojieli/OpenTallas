"""GRT-FLOW-FIX 12-17 (COORD GO, count-audit design): lanes/evidence/GRT-LAYER-FINDINGS.tsv.  The kit writes GRT_LAYER_CHECKED.json after every compared GRT (clean or finding); the host
probe of auto_export carries it; the hub appends a row bound to the exported database sha.  No check = no row (never clean).  Exclusive-create header, locked append, malformed rows
reported.
    python3 -m pytest -q tools/autopilot/test_grt_layer_table_1217.py"""
import hashlib
import json
import multiprocessing
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
sys.path.insert(0, str(HERE.parent / "fleet"))
import auto_export as AE  # noqa: E402
import grt_layer_table as T  # noqa: E402
import ot_m12_hold as H  # noqa: E402
from test_auto_export_foreign_local_odb_1129 import ODB, build, probe_unit  # noqa: E402

SHA = hashlib.sha256(ODB).hexdigest()
M9 = "export MAX_ROUTING_LAYER = M9\n"


OLD = 1_700_000_000 - 500          # older than the exported database of the foreign-host harness (t - 100)


def grt_log(kit, layer, mtime=None, extra=""):
    d = Path(kit) / "run" / "logs" / "asap7" / "u" / "base"
    d.mkdir(parents=True, exist_ok=True)
    (d / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: %s\n%s" % (layer, extra))
    if mtime:
        os.utime(d / "5_1_grt.log", (mtime, mtime))
    return d / "5_1_grt.log"


def set_config(kit, text=M9):
    (Path(kit) / "config.mk").write_text(text)


# ---- the table module
def test_header_is_created_exclusively_and_an_existing_file_is_never_touched(tmp_path):
    p = tmp_path / "evidence" / "GRT-LAYER-FINDINGS.tsv"
    assert T.ensure_file(p) is True and p.read_text() == T.HEADER
    p.write_text(T.HEADER + "keep\n")
    assert T.ensure_file(p) is False and p.read_text() == T.HEADER + "keep\n"


def row(i=0, finding="GRT-LAYER-MISMATCH"):
    return T.row_of("S81", "unit_%d" % i, "%064x" % (i + 1), {"finding": finding, "effective": "M9", "grt_0021": "M8"}, "/k/%d" % i)


def test_append_dedupes_and_reads_back_only_valid_rows(tmp_path):
    p = tmp_path / "t.tsv"
    assert T.append_row(row(1), p) is True and T.append_row(row(1), p) is False                 # the same (die, unit, sha, finding) is not repeated
    assert T.append_row(row(1, "clean"), p) is True                                              # another finding for the same database is a row of its own
    with open(p, "a") as fh:
        fh.write("S81\tonly_three\tcolumns\nS81\tu\tnotasha\tclean\tM9\tM9\t/k\tyes\nS81\tu\t%064x\tBOGUS\tM9\tM9\t/k\tyes\n# comment\n\n" % 5)
    rows, bad = T.read_rows(p)
    assert [r["finding"] for r in rows] == ["GRT-LAYER-MISMATCH", "clean"] and len(bad) == 3, (rows, bad)


def test_an_unterminated_last_line_is_not_glued_to_the_next_row(tmp_path):
    p = tmp_path / "t.tsv"
    T.ensure_file(p)
    with open(p, "a") as fh:
        fh.write("torn-partial-row")
    assert T.append_row(row(2), p) is True
    rows, bad = T.read_rows(p)
    assert len(rows) == 1 and len(bad) == 1


def _worker(args):
    p, i = args
    return T.append_row(row(i), p)


def test_concurrent_appenders_lose_and_tear_nothing(tmp_path):
    p = str(tmp_path / "t.tsv")
    with multiprocessing.Pool(6) as pool:
        got = pool.map(_worker, [(p, i % 20) for i in range(60)])
    rows, bad = T.read_rows(p)
    assert sum(got) == 20 and len(rows) == 20 and not bad and len({r["unit"] for r in rows}) == 20


def test_first_visible_header_is_complete_even_if_an_appender_wins(tmp_path, monkeypatch):
    p = tmp_path / "t.tsv"
    link = os.link

    def race(src, dest):
        assert Path(src).read_text() == T.HEADER
        monkeypatch.setattr(os, "link", link)
        assert T.append_row(row(1), p)
        link(src, dest)

    monkeypatch.setattr(os, "link", race)
    assert not T.ensure_file(p)
    assert T.read_rows(p) == ([row(1)], [])


def test_an_appender_waits_for_the_lock_holder(tmp_path):
    import threading
    import time
    p = tmp_path / "t.tsv"
    T.ensure_file(p)
    holder = subprocess.Popen([sys.executable, "-I", "-c", "import fcntl,sys,time\nf=open(sys.argv[1],'a')\nfcntl.flock(f.fileno(),fcntl.LOCK_EX)\nprint('locked',flush=True)\ntime.sleep(1.5)", str(p)],
                              stdout=subprocess.PIPE, text=True)
    assert holder.stdout.readline().strip() == "locked"
    done = []
    t0 = time.time()
    th = threading.Thread(target=lambda: done.append(T.append_row(row(7), p)))
    th.start()
    time.sleep(0.5)
    assert not done                                                  # blocked behind the holder
    th.join(10)
    holder.wait()
    assert done == [True] and time.time() - t0 >= 1.2


def test_row_of_refuses_incomplete_records():
    assert T.row_of("S81", "u", "0" * 63, {"finding": "clean"}) is None
    assert T.row_of("S81", "u", "%064x" % 1, {"finding": "other"}) is None
    assert T.row_of("", "u", "%064x" % 1, {"finding": "clean"}) is None
    r = T.row_of("S81", "u\tx\n", "%064x" % 1, {"finding": "clean", "effective": "M9\n", "grt_0021": "M9"}, "/k")
    assert "\t" not in r["unit"] and "\n" not in r["effective"] and r["checked"] == "yes"


# ---- the kit writes the checked record
def kit_dir(tmp_path, cfg=M9, name="kit"):
    k = tmp_path / name
    k.mkdir()
    set_config(k, cfg)
    return k


def test_a_compared_run_writes_the_checked_record_clean_or_not_and_an_unchecked_kit_writes_none(tmp_path, capsys):
    k = kit_dir(tmp_path)
    assert H.write_finding(k) is None and not (k / H.CHECKED_FILE).exists()                     # no log: not checked
    grt_log(k, "M9")
    assert H.write_finding(k) is None
    rec = json.loads((k / H.CHECKED_FILE).read_text())
    assert rec["finding"] == "clean" and rec["effective"] == "M9" and rec["grt_0021"] == "M9" and rec["checked"] == "yes"
    grt_log(k, "M8")
    assert H.write_finding(k)["finding"] == "GRT-LAYER-MISMATCH"
    rec = json.loads((k / H.CHECKED_FILE).read_text())
    assert rec["finding"] == "GRT-LAYER-MISMATCH" and rec["grt_0021"] == "M8"
    k2 = kit_dir(tmp_path, "# no layer\n", "nolayer")
    grt_log(k2, "M8")
    H.write_finding(k2)
    assert not (k2 / H.CHECKED_FILE).exists()                                                    # a layer nobody stated is not a comparison
    k3 = kit_dir(tmp_path, "export MAX_ROUTING_LAYER = M9\n", "noline")
    (k3 / "run" / "logs" / "asap7" / "u" / "base").mkdir(parents=True)
    (k3 / "run" / "logs" / "asap7" / "u" / "base" / "5_1_grt.log").write_text("[INFO GRT-0019] x\n")
    H.write_finding(k3)
    assert json.loads((k3 / H.CHECKED_FILE).read_text())["finding"] == "GRT-LAYER-NO-LINE"


# ---- the probe carries it, the hub writes the row
def routed_kit(tmp):
    so, orig = build(tmp, host=None, carried=SHA)
    rec = json.loads(so.read_text())
    kit = Path(rec["inputs"]["kit"])
    odb = kit / "run/results/asap7/u/base/6_final.odb"
    odb.parent.mkdir(parents=True)
    orig.rename(odb)
    rec["inputs"].update(odb=str(odb), design="u")
    so.write_text(json.dumps(rec))
    set_config(kit)
    os.utime(kit / "config.mk", (OLD - 1, OLD - 1))
    return so, odb, kit


def checked_kit(tmp, layer="M8", name="a"):
    """a kit as the harness builds it, with its GRT log (older than the database) and the record the kit's own check writes"""
    so, odb, kit = routed_kit(tmp / name)
    grt_log(kit, layer, OLD)
    H.write_finding(kit)
    return so, odb, kit


def test_the_probe_carries_the_checked_record_and_nothing_when_there_is_none(tmp_path):
    so, odb = build(tmp_path / "a", host=None)
    kit = Path(json.loads(so.read_text())["inputs"]["kit"])
    assert "grt_layer" not in probe_unit(tmp_path / "a", so)                                     # no check: nothing carried
    so, odb, kit = checked_kit(tmp_path, "M8", "b")
    u = probe_unit(tmp_path / "b", so)
    assert u["grt_layer"]["finding"] == "GRT-LAYER-MISMATCH" and u["grt_layer"]["effective"] == "M9" and u["grt_layer"]["grt_0021"] == "M8" and u["grt_layer"]["kit"] == str(kit), u.get("grt_layer")
    assert len(u["grt_layer"]["log_sha256"]) == 64
    real = tmp_path / "real.json"
    real.write_text((kit / H.CHECKED_FILE).read_text())
    (kit / H.CHECKED_FILE).unlink()
    (kit / H.CHECKED_FILE).symlink_to(real)                                                      # a symlink is not read
    assert "grt_layer" not in probe_unit(tmp_path / "b", so)


def test_a_stale_clean_record_is_not_attached_when_the_log_is_gone_or_replaced(tmp_path):
    so, odb, kit = checked_kit(tmp_path, "M9", "clean")
    assert probe_unit(tmp_path / "clean", so)["grt_layer"]["finding"] == "clean"
    log = kit / "run" / "logs" / "asap7" / "u" / "base" / "5_1_grt.log"
    log.unlink()                                                                                 # run 2: the log is gone, the OLD clean record stays in the kit
    assert (kit / H.CHECKED_FILE).exists() and "grt_layer" not in probe_unit(tmp_path / "clean", so)
    grt_log(kit, "M9", OLD, extra="[INFO GRT-0018] a different run\n")                         # a later GRT run: another log, the record was not refreshed
    assert "grt_layer" not in probe_unit(tmp_path / "clean", so)


def test_a_stale_mismatch_record_does_not_stick_to_a_later_export(tmp_path):
    so, odb, kit = checked_kit(tmp_path, "M8", "mm")
    assert probe_unit(tmp_path / "mm", so)["grt_layer"]["finding"] == "GRT-LAYER-MISMATCH"
    grt_log(kit, "M9", OLD)                                                                      # the kit was re-run at M9; its check did not run (or failed): the record still says MISMATCH
    assert "grt_layer" not in probe_unit(tmp_path / "mm", so)                                    # not attached: never a row for a log the record was not made from


def test_a_database_older_than_the_compared_log_is_not_attached(tmp_path):
    so, odb, kit = checked_kit(tmp_path, "M8", "old")
    log = kit / "run" / "logs" / "asap7" / "u" / "base" / "5_1_grt.log"
    t = odb.stat().st_mtime + 1000
    os.utime(log, (t, t))                                                                        # the log is newer than the exported database: it is not the run that made it
    assert "grt_layer" not in probe_unit(tmp_path / "old", so)


@pytest.mark.parametrize("case", ["sibling", "outside", "no_sha", "override", "regenerated", "same_bytes", "newer", "legacy", "link"])
def test_unbound_evidence_is_omitted_without_blocking_export(tmp_path, case):
    so, odb, kit = checked_kit(tmp_path)
    rec = json.loads(so.read_text())
    log = kit / "run/logs/asap7/u/base/5_1_grt.log"
    if case in ("sibling", "outside"):
        dst = (kit / "run/results/asap7/a/base" if case == "sibling" else tmp_path / "other") / odb.name
        dst.parent.mkdir(parents=True)
        odb.rename(dst)
        rec["inputs"].update(odb=str(dst), design="a")
        if case == "sibling":
            other = kit / "run/logs/asap7/a/base/5_1_grt.log"
            other.parent.mkdir(parents=True)
            other.write_bytes(log.read_bytes())
            os.utime(other, (OLD, OLD))
    elif case == "no_sha":
        del rec["inputs"]["odb_sha256"]
    elif case == "override":
        (kit / "run_kit.sh").write_text("make MAX_ROUTING_LAYER=M8\n")
        os.utime(kit / "run_kit.sh", (OLD - 1, OLD - 1))
    elif case == "regenerated":
        set_config(kit, M9.replace("M9", "M8"))
        H.write_finding(kit)
    elif case == "same_bytes":
        grt_log(kit, "M8", OLD + 1)
    elif case == "newer":
        grt_log(kit, "M8", odb.stat().st_mtime + 1)
        H.write_finding(kit)
    elif case == "legacy":
        check = json.loads((kit / H.CHECKED_FILE).read_text())
        check.pop("log_rel", None)
        (kit / H.CHECKED_FILE).write_text(json.dumps(check))
    elif case == "link":
        log.rename(tmp_path / "external")
        log.symlink_to(tmp_path / "external")
    so.write_text(json.dumps(rec))
    unit = probe_unit(tmp_path / "a", so)
    assert "err" not in unit and "grt_layer" not in unit


def test_ambiguous_log_and_changed_database_have_no_row(tmp_path, monkeypatch):
    so, odb, kit = checked_kit(tmp_path)
    u = probe_unit(tmp_path / "a", so)
    tbl = tmp_path / "findings.tsv"
    monkeypatch.setenv("OT_GRT_LAYER_TABLE", str(tbl))
    assert not AE.grt_layer_row("S81", "u", "0" * 64, u) and not tbl.exists()
    other = kit / "run/logs/asap7/a/base/5_1_grt.log"
    other.parent.mkdir(parents=True)
    other.write_text("[INFO GRT-0021] Max routing layer: M9\n")
    assert H.grt_layer_checked(kit) is None
    assert "grt_layer" not in probe_unit(tmp_path / "a", so)


def test_the_hub_appends_a_row_bound_to_the_exported_sha_and_never_blocks(tmp_path, monkeypatch, capsys):
    tbl = tmp_path / "ev" / "GRT-LAYER-FINDINGS.tsv"
    monkeypatch.setenv("OT_GRT_LAYER_TABLE", str(tbl))
    u = {"grt_layer": {"odb_sha256": SHA, "finding": "GRT-LAYER-MISMATCH", "effective": "M9", "grt_0021": "M8", "kit": "/k/x"}}
    assert AE.grt_layer_row("S81", "unit_a", SHA, u) is True
    assert AE.grt_layer_row("S81", "unit_a", SHA, u) is False                                    # a repeated export does not repeat the row
    rows, bad = T.read_rows(tbl)
    assert len(rows) == 1 and not bad and rows[0]["odb_sha256"] == SHA and rows[0]["unit"] == "unit_a" and rows[0]["kit"] == "/k/x" and rows[0]["checked"] == "yes"
    capsys.readouterr()
    assert AE.grt_layer_row("S81", "unit_b", SHA, {}) is False and len(T.read_rows(tbl)[0]) == 1   # no check carried: no row, and no noise
    out = capsys.readouterr().out
    assert "GRT-LAYER NOT-CHECKED S81/unit_b" in out and "no reason carried" in out          # even a record from an older probe is said, not silent
    assert AE.grt_layer_row("S81", "unit_b", "bad", u) is False                                  # a malformed record is said, not written
    assert "malformed check record" in capsys.readouterr().out
    monkeypatch.setenv("OT_GRT_LAYER_TABLE", str(tmp_path / "file" / "t.tsv"))
    (tmp_path / "file").write_text("a regular file where the directory should be")
    assert AE.grt_layer_row("S81", "unit_c", SHA, u) is False                                    # an unwritable table: a printed line, no exception
    assert "GRT-LAYER row not written" in capsys.readouterr().out


def test_end_to_end_kit_check_probe_and_hub_row(tmp_path, monkeypatch):
    tbl = tmp_path / "ev" / "GRT-LAYER-FINDINGS.tsv"
    monkeypatch.setenv("OT_GRT_LAYER_TABLE", str(tbl))
    outs = {}
    for name, layer in (("mismatch", "M8"), ("clean", "M9"), ("unchecked", None)):
        so, odb, kit = routed_kit(tmp_path / name)
        if layer:
            grt_log(kit, layer, OLD)
            r = subprocess.run([sys.executable, "-I", str(HERE.parent / "fleet" / "ot_m12_hold.py"), "grt-layer", str(kit)], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
        u = probe_unit(tmp_path / name, so)
        outs[name] = AE.grt_layer_row("S81", name, hashlib.sha256(odb.read_bytes()).hexdigest(), u)
    rows, bad = T.read_rows(tbl)
    assert outs == {"mismatch": True, "clean": True, "unchecked": False} and not bad
    assert {r["unit"]: r["finding"] for r in rows} == {"mismatch": "GRT-LAYER-MISMATCH", "clean": "clean"}      # the unchecked kit has NO row


def test_read_rows_refuses_a_prefix_sha_and_an_unchecked_column(tmp_path):
    p = tmp_path / "t.tsv"
    T.ensure_file(p)
    good = row(3)
    with open(p, "a") as fh:
        fh.write("\t".join(good[c] for c in T.COLUMNS) + "\n")
        fh.write("\t".join(dict(good, odb_sha256=good["odb_sha256"][:12])[c] for c in T.COLUMNS) + "\n")       # a 12-character prefix is not the counted sha
        fh.write("\t".join(dict(good, checked="no")[c] for c in T.COLUMNS) + "\n")
        fh.write("\t".join(dict(good, checked="")[c] for c in T.COLUMNS) + "\n")
    rows, bad = T.read_rows(p)
    assert len(rows) == 1 and len(bad) == 3


def test_the_export_path_calls_the_row_writer_after_the_die_is_known():
    src = (HERE / "auto_export.py").read_text()
    assert src.index("def grt_layer_row(") < src.index("grt_layer_row(die, el, osha, u)")
    i = src.index("grt_layer_row(die, el, osha, u)")
    assert "listed.append(u)" in src[i - 120:i] and "if a.list_only:" in src[i - 120:i]               # not for a list-only run


def test_resigned_replacement_cannot_inherit_old_layer_receipt(tmp_path):
    so, odb, kit = checked_kit(tmp_path, "M9")
    assert probe_unit(tmp_path / "a", so)["grt_layer"]["finding"] == "clean"
    data = b"R" * (2 << 20)
    odb.write_bytes(data)
    rec = json.loads(so.read_text())
    rec["inputs"]["odb_sha256"] = hashlib.sha256(data).hexdigest()
    so.write_text(json.dumps(rec))
    assert "grt_layer" not in probe_unit(tmp_path / "a", so)


def test_grt_only_observation_cannot_label_a_later_database(tmp_path):
    so, odb, kit = checked_kit(tmp_path, "M9")
    parked = odb.with_suffix(".saved")
    odb.rename(parked)
    H.write_finding(kit)
    parked.rename(odb)
    assert "grt_layer" not in probe_unit(tmp_path / "a", so)
