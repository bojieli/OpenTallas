import json
import os
from pathlib import Path

import stage1_backfill as B


def _kit(tmp_path, with_db=True):
    k = tmp_path / "kit"
    base = k / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    if with_db:
        (base / "6_final.odb").write_bytes(b"0" * 1024)
    return k, base


def _rec(k, sub, **kw):
    d = k / sub
    d.mkdir()
    (d / "signoff.json").write_text(json.dumps(kw))
    return str(d / "signoff.json")


def test_locate_from_kit_base_and_record(tmp_path):
    k, base = _kit(tmp_path)
    so = _rec(k, "signoff", name="t", inputs=dict(base=str(base)))
    for t in (k, base, so):
        loc = B.locate(t)
        assert loc["odb"] == str(base / "6_final.odb") and loc["kit"] == str(k), t
    assert B.locate(so)["record"] == so


def test_state_needs_then_ok_and_no_db(tmp_path):
    k, base = _kit(tmp_path)
    so = _rec(k, "signoff", name="t", good=False)
    ok = lambda r: bool(r.get("good"))
    assert B.state(B.locate(k), ok) == ("NEEDS", so)
    s1 = _rec(k, "stage1", name="t", good=True)
    os.utime(s1, (os.path.getmtime(so) + 5,) * 2)
    assert B.state(B.locate(k), ok) == ("OK", s1)
    k2, _ = _kit(tmp_path / "b", with_db=False)
    assert B.state(B.locate(k2), ok) == ("NO-DB", None)


def test_real_predicate_reads_a_stage1_record(tmp_path):
    k, base = _kit(tmp_path)
    sha = "cd" * 32
    _rec(k, "stage1", profile="stage1", verdict="NOT SIGNED", inputs=dict(odb_sha256=sha),
         checks=dict(drc=dict(count=4, source="5_2_route.json"), short_scan=dict(verdict="PASS", shorts=0, odb_sha256=sha),
                     pg_connectivity=dict(verdict="PASS")))
    assert B.state(B.locate(k))[0] == "OK"
    k3, _ = _kit(tmp_path / "c")
    _rec(k3, "signoff", profile="minimal", verdict="NOT SIGNED", checks=dict(drc=dict(count=0, source="5_2_route.json")),
         pg_connectivity=dict(verdict="NOT RUN"))
    assert B.state(B.locate(k3))[0] == "NEEDS"            # the SPINE-H10 L1b case: routed, no scan in the record, PG NOT RUN


def test_launch_goes_through_ot_run_with_the_kit_dir(tmp_path, capsys, monkeypatch):
    monkeypatch.delenv("OT_AUTO_EXPORT", raising=False)
    k, base = _kit(tmp_path)
    loc = B.locate(k)
    seen = []
    assert B.launch(loc, "/x/signoff.json", mem=None, call=lambda cmd, env: seen.append(cmd) or 0) == 0
    cmd = seen[0]
    assert cmd[2].endswith("ot-run") and cmd[cmd.index("--mem") + 1] == "8" and cmd[cmd.index("--dir") + 1] == str(k)
    tail = cmd[cmd.index("--") + 1:]
    assert tail[3] == "stage1" and tail[tail.index("--base") + 1] == str(base) and tail[tail.index("--record") + 1] == "/x/signoff.json"
    seen.clear()
    assert B.launch(loc, None, local=True, call=lambda cmd, env: seen.append(cmd) or 0) == 0 and seen[0][3] == "stage1" and "--record" not in seen[0]
    assert B.launch(loc, None, dry=True, call=lambda *a, **k: 1 / 0) == 0
    assert B.main(["plan", str(k)]) == 0 and "STAGE1-BACKFILL NEEDS" in capsys.readouterr().out


def test_launch_preserves_explicit_export_opt_out_across_ot_run(tmp_path, monkeypatch):
    k, _ = _kit(tmp_path)
    loc = B.locate(k)
    seen = []
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")
    B.launch(loc, None, call=lambda cmd, env: seen.append(cmd) or 0)
    cmd = seen.pop()
    # ot-run builds a new environment over SSH. The opt-out must be in the remote command.
    remote = cmd[cmd.index("--") + 1:]
    assert remote[:6] == ["env", "OT_AUTO_EXPORT=0", "python3", "-I", str(B.SIGNOFF), "stage1"]

    monkeypatch.delenv("OT_AUTO_EXPORT")
    B.launch(loc, None, call=lambda cmd, env: seen.append(cmd) or 0)
    cmd = seen.pop()
    remote = cmd[cmd.index("--") + 1:]
    assert remote[:4] == ["python3", "-I", str(B.SIGNOFF), "stage1"]
